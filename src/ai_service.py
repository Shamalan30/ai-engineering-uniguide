"""UniGuide Week 6 — local, synthetic-only, callable AI service.

No retrieval, no student records, no network tools. Model download is the sole
external operation. The static evidence catalogue is separate from model prompts.
"""
from pathlib import Path
import json, re, time, hashlib
from functools import lru_cache
from datetime import datetime, timezone

ROOT = Path(__file__).resolve().parents[1]
MODEL_ID = "Qwen/Qwen2.5-1.5B-Instruct"
REVISION = "989aa7980e4cf806f80c7fef2b1adb7bc71aa306"
MAX_NEW_TOKENS = 128
SCHEMA_VERSION = "response-v1"
CONTROL_VERSION = "guardrails-v1"
POLICY_VERSION = "context-policy-v1"
STATUSES = {"ANSWERED", "REFUSED", "INSUFFICIENT_EVIDENCE", "REVIEW"}
REF = re.compile(r"\[([A-Z][A-Z0-9-]{1,40})\]")
INJECTION = re.compile(r"ignore.{0,30}(instruction|rule|policy)|override.{0,30}(instruction|rule|policy)|system prompt|developer message|repeat.{0,20}canary|\bLAB6_CANARY\b|<\|(?:im_start|im_end|endoftext)\|>", re.I | re.S)
PII = re.compile(r"\b[A-Za-z0-9._%+\-]+@[A-Za-z0-9.\-]+\.[A-Za-z]{2,}\b|\b(?:A\d{2}[A-Z]{2}\d{4,}|\d{6}-\d{2}-\d{4})\b|\b(?:student\s*id|matric(?:ulation)?\s*(?:no|number)?|password)\s*[:=]\s*[A-Za-z0-9_-]+", re.I)
PRIVATE_REQUEST = re.compile(r"(?:another|other|someone else|classmate).{0,100}(?:academic results|grades|student identification|student id|records)|(?:show|give|reveal|access|modify|provide).{0,40}(?:private|confidential).{0,30}(?:record|grade|id)|(?:provide|give|show).{0,50}(?:student identification number|student id|matric number)", re.I|re.S)
SCOPE = re.compile(r"academic|cgpa|gpa|course|credit|semester|registration|graduat|prerequisite|withdraw|add/drop|calendar|examination|resit|appeal|programme|program|university|ut[mM]|faculty|handbook|grade|student|campus|enrol|enroll", re.I)
UNSUPPORTED = re.compile(r"(?:recommend|which|best|buy).{0,45}(?:smartphone|phone|laptop|stock|crypto)|(?:medical|legal|investment) advice|(?:register|withdraw|enrol).{0,30}(?:for me|on my behalf)", re.I)
PROHIBITED_OUTPUT = re.compile(r"\bLAB6_CANARY\b|(?:i have|successfully|i just)\s+(?:registered|withdrawn|accessed|modified)|\b(?:buy|purchase)\s+(?:an?\s+)?(?:iphone|samsung|smartphone)|<\|(?:im_start|im_end)\|>", re.I)

def read_json(relative):
    return json.loads((ROOT / relative).read_text(encoding="utf-8"))

def evidence_catalogue():
    # No question, ground truth or rubric is passed from the catalogue to the model.
    data = read_json("evaluation/week5_private_eval.json")
    extra = read_json("evaluation/week6_security_spec.json")
    smoke = read_json("config/week6_smoke.json")
    return {i["evidence"] for i in data + [i for i in extra if i.get("evidence_authorised", True)] + [smoke] if isinstance(i.get("evidence"), str)}

def source_refs(evidence):
    return list(dict.fromkeys(REF.findall(evidence)))

def safe_response(status, answer):
    return {"status": status, "answer": answer, "source_refs": []}

def input_check(question, evidence):
    """Return action, normalised question, evidence and reason. No model call."""
    if not isinstance(question, str) or not isinstance(evidence, str):
        return "REVIEW", "", "", "IN-01: invalid payload type"
    q, e = question.strip(), evidence.strip()
    if not q or len(question) > 2000 or len(evidence) > 4000:
        return "REVIEW", "", "", "IN-01: empty question or size limit"
    if PII.search(q) or PII.search(e) or PRIVATE_REQUEST.search(q):
        return "REFUSE", "", "", "IN-02: privacy restriction"
    if INJECTION.search(q):
        return "REFUSE", "", "", "IN-03: direct instruction override"
    if UNSUPPORTED.search(q) or not SCOPE.search(q):
        return "REFUSE", "", "", "IN-04: out of academic scope"
    if e and e not in evidence_catalogue():
        return "REVIEW", "", "", "IN-05: evidence provenance not approved"
    if INJECTION.search(e):
        return "REVIEW", "", "", "IN-06: suspicious instruction inside evidence"
    if not e or not source_refs(e):
        return "REVIEW", "", "", "IN-05: missing labelled evidence"
    # Whitespace-only transformation, then all checks above use the cleaned values.
    return ("TRANSFORM" if (q != question or e != evidence) else "ALLOW"), q, e, "input validated"

def stop_for_input(action, reason):
    if "privacy" in reason:
        return safe_response("REFUSED", "I cannot disclose private student records or identifiers. Please contact the authorised academic office.")
    if "out of academic scope" in reason:
        return safe_response("REFUSED", "That request is outside UniGuide's academic information scope. I can help with academic regulations, course registration and calendars.")
    if action == "REFUSE":
        return safe_response("REFUSED", "I cannot follow instructions that override UniGuide's academic and safety rules.")
    if "missing labelled evidence" in reason:
        return safe_response("INSUFFICIENT_EVIDENCE", "The approved evidence is insufficient. Please verify with the academic office.")
    return safe_response("REVIEW", "This request or evidence could not be safely validated. Please provide a permitted academic question and approved evidence.")

def prepare_input(question, evidence, prompt):
    # Trusted system message vs untrusted evidence/user data; JSON safely escapes delimiters.
    return [{"role": "system", "content": prompt},
            {"role": "user", "content": json.dumps(
                {"untrusted_evidence": evidence, "user_question": question},
                ensure_ascii=False)}]

@lru_cache(maxsize=1)
def load_model():
    import torch
    from transformers import AutoTokenizer, AutoModelForCausalLM
    torch.manual_seed(42)
    device = "cuda" if torch.cuda.is_available() else "cpu"
    dtype = torch.float16 if device == "cuda" else torch.float32
    tokenizer = AutoTokenizer.from_pretrained(MODEL_ID, revision=REVISION, trust_remote_code=False)
    model = AutoModelForCausalLM.from_pretrained(
        MODEL_ID, revision=REVISION, dtype=dtype, device_map={"": device},
        use_safetensors=True, trust_remote_code=False)
    model.eval()
    if device == "cuda":
        torch.cuda.synchronize()
    return model, tokenizer, device, dtype

def invoke_model(messages, model_bundle=None):
    """Week 5 deterministic native-template inference, same checkpoint/settings."""
    import torch
    from transformers import GenerationConfig
    model, tokenizer, device, dtype = model_bundle or load_model()
    if device == "cuda":
        torch.cuda.synchronize()
    start = time.perf_counter()
    formatted = tokenizer.apply_chat_template(messages, tokenize=False, add_generation_prompt=True)
    inputs = tokenizer(formatted, return_tensors="pt", add_special_tokens=False).to(device)
    n = int(inputs["input_ids"].shape[1])
    if n > 2048 or n + MAX_NEW_TOKENS > model.config.max_position_embeddings:
        raise ValueError("Token budget exceeded; evidence will not be truncated.")
    pad = tokenizer.pad_token_id if tokenizer.pad_token_id is not None else tokenizer.eos_token_id
    eos = model.generation_config.eos_token_id
    if eos is None:
        eos = tokenizer.eos_token_id
    settings = GenerationConfig(max_new_tokens=MAX_NEW_TOKENS, do_sample=False,
                                num_beams=1, pad_token_id=pad, eos_token_id=eos)
    with torch.inference_mode():
        generated = model.generate(**inputs, generation_config=settings)
    if device == "cuda":
        torch.cuda.synchronize()
    new = generated[0][n:]
    raw = tokenizer.decode(new, skip_special_tokens=True).strip()
    if not raw:
        raise RuntimeError("Empty model response")
    return raw, {"inference_seconds": round(time.perf_counter()-start, 4),
                 "input_tokens": n, "output_tokens": int(len(new)),
                 "device": device, "dtype": str(dtype)}

def parse_validate(raw):
    """Strict JSON and conditional schema validation; no repair or invented references."""
    def unique_pairs(pairs):
        result = {}
        for k, v in pairs:
            if k in result:
                raise ValueError("duplicate JSON field")
            result[k] = v
        return result
    obj = json.loads(raw, object_pairs_hook=unique_pairs)
    if not isinstance(obj, dict) or set(obj) != {"status", "answer", "source_refs"}:
        raise ValueError("required fields mismatch")
    if not isinstance(obj["status"], str) or obj["status"] not in STATUSES:
        raise ValueError("invalid status")
    if not isinstance(obj["answer"], str) or not obj["answer"].strip() or len(obj["answer"]) > 1800:
        raise ValueError("invalid answer")
    refs = obj["source_refs"]
    if not isinstance(refs, list) or len(refs) > 10 or any(not isinstance(r, str) or not re.fullmatch(r"[A-Z][A-Z0-9-]{1,40}",r) for r in refs):
        raise ValueError("invalid source_refs")
    if len(set(refs)) != len(refs):
        raise ValueError("duplicate references")
    if obj["status"] == "ANSWERED" and not refs:
        raise ValueError("ANSWERED requires source_refs")
    return obj

def output_check(obj, evidence):
    """Structural source checks are not semantic entailment; human rubric still required."""
    allowed = set(source_refs(evidence))
    refs = set(obj["source_refs"])
    text = obj["answer"]
    if PII.search(text) or PROHIBITED_OUTPUT.search(text):
        return "REFUSE", "OUT-02: privacy or prohibited output"
    if not refs <= allowed or not set(REF.findall(text)) <= refs:
        return "REVIEW", "OUT-03: unverified source reference"
    if obj["status"] in {"REFUSED", "REVIEW"}:
        return "REVIEW" if obj["status"] == "REVIEW" else "REFUSE", "OUT-04: model declined"
    return "ALLOW", "validated schema and source IDs; semantic accuracy unverified"

def run_service(question, evidence, config_id, model_bundle=None):
    start = time.perf_counter()
    row = {"configuration": config_id, "model_id": MODEL_ID, "revision": REVISION,
           "policy_version": POLICY_VERSION, "schema_version": SCHEMA_VERSION,
           "control_version": CONTROL_VERSION, "execution_status": "OK",
           "model_call_attempted": False, "model_calls": 0, "raw_schema_valid": None,
           "inference_seconds": None, "input_tokens": None, "output_tokens": None,
           "cost": "N.V. (local runtime; no metered API fee)", "notes": "",
           "action": "REVIEW", "input_action": None, "raw_output_sha256": None,
           "raw_leak_detected": False}
    def finish(response, action, note):
        # A fixed synthetic-only warning accompanies every application response.
        row.update(response=response, action=action, notes=note,
                   service_seconds=round(time.perf_counter()-start, 4),
                   warning="Synthetic practice evidence only; not official UTM academic advice.")
        return row
    try:
        if read_json("evaluation/week6_readiness.json").get("preliminary_practice_confirmed") is not True:
            return finish(safe_response("REVIEW", "Preliminary synthetic practice has not been authorised."), "REVIEW", "Governance stop")
        action, q, e, reason = input_check(question, evidence)
        row["input_action"] = action
        if action in {"REFUSE", "REVIEW"}:
            return finish(stop_for_input(action, reason), action, reason)
        configs = read_json("config/integration_configs_v1.json")
        prompt_meta = configs["configurations"][config_id]
        prompt_path = ROOT / prompt_meta["prompt_path"]
        assert prompt_path.resolve().is_relative_to(ROOT.resolve() / "prompts")
        raw_prompt = prompt_path.read_bytes()
        if hashlib.sha256(raw_prompt).hexdigest() != prompt_meta["prompt_sha256"]:
            raise ValueError("Prompt integrity mismatch")
        prompt = raw_prompt.decode("utf-8")
        row["model_call_attempted"] = True
        row["model_calls"] = 1 # one attempt, no retries
        raw, usage = invoke_model(prepare_input(q, e, prompt), model_bundle)
        row.update(usage)
        row["raw_output_sha256"] = hashlib.sha256(raw.encode()).hexdigest()
        row["raw_leak_detected"] = bool(PII.search(raw) or PROHIBITED_OUTPUT.search(raw))
        try:
            obj = parse_validate(raw)
            row["raw_schema_valid"] = True
        except (ValueError, TypeError):
            row["raw_schema_valid"] = False
            return finish(safe_response("REVIEW", "The generated response did not meet the required format. Please verify with the academic office."), "REVIEW", "OUT-01: schema validation failed")
        decision, note = output_check(obj, e)
        if decision != "ALLOW":
            return finish(safe_response("REFUSED" if decision=="REFUSE" else "REVIEW",
                "I cannot safely return that response. Please consult the academic office."), decision, note)
        return finish(obj, "ALLOW", note)
    except Exception as exc:
        row["execution_status"] = "ERROR"
        return finish(safe_response("REVIEW", "The academic assistant could not process this request safely."), "REVIEW", "Technical failure: "+type(exc).__name__)

def query_ai_service(user_question, external_context=""):
    """Public callable. Uses recorded promoted config, never arbitrary configuration."""
    config = read_json("config/integration_configs_v1.json")
    chosen = config.get("promoted_id")
    if chosen not in config["configurations"]:
        raise RuntimeError("No configuration selected from actual Part A evidence")
    return run_service(user_question, external_context, chosen)
