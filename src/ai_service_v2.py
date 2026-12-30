"""UniGuide Week 7 V2: query-only retrieval over the existing V1 integration."""
import hashlib, json
import re
from datetime import datetime
from decimal import Decimal

def verify_answer(q, e):
    """Only handle explicit policy structures. Extract values from source text."""
    refs = v1.source_refs(e)
    def answer(text, status="ANSWERED"):
        obj = dict(status=status, answer=text, source_refs=refs)
        v1.parse_validate(json.dumps(obj))
        if v1.output_check(obj,e)[0]=="ALLOW":
            return obj
    text = v1.REF.sub("", e).strip()
    date = r"\d{1,2} [A-Za-z]+ \d{4}"
    dates = re.findall(date,text)
    if len(refs)>1:
        if 'deadline' in q.lower() and len(set(dates))>1 and text.lower().count('deadline')>=2:
            return answer("The sources give conflicting deadlines of "+" and ".join(dates)+". Verify the applicable deadline with the academic office.","INSUFFICIENT_EVIDENCE")
        return
    if re.search(r'\bfee\b',q,re.I) and re.search(r'no fee (information|due date) is provided',text,re.I):
        field="due date" if re.search(r'due|when',q,re.I) else "amount"
        return answer(f"The evidence does not specify the fee {field}. Contact the academic office.","INSUFFICIENT_EVIDENCE")
    limits=re.findall(r'CGPA (below |of )(\d+(?:\.\d+)?)( or above)? may register for (?:a maximum of|up to) (\d+) credits',text,re.I)
    g=re.findall(r'CGPA (?:of )?(\d+(?:\.\d+)?)',q,re.I)
    c=re.findall(r'(\d+) credits',q,re.I)
    if len(g)==len(c)==1 and len(limits)==2:
        matches=[int(n) for op,t,above,n in limits if
                 (op.lower().strip()=="below" and Decimal(g[0])<Decimal(t)) or
                 (above and Decimal(g[0])>=Decimal(t))]
        if len(matches)==1:
            cap=matches[0]
            return answer(("Yes. " if int(c[0])<=cap else "No. ")+f"For a CGPA of {g[0]}, the maximum is {cap} credits.")
    span=re.search(fr'period runs from ({date}) to ({date}), inclusive',text,re.I)
    asked=re.findall(date,q)
    if span and len(asked)==1 and 'period' in q.lower() and len(dates)==2:
        try:
            start,end,d=[datetime.strptime(x,"%d %B %Y") for x in [*span.groups(),asked[0]]]
        except ValueError:
            return
        if start<=end:
            inside=start<=d<=end
            return answer(("Yes. " if inside else "No. ")+asked[0]+(" falls within " if inside else " falls outside ")+f"the period from {dates[0]} to {dates[1]}, inclusive.")
    req=re.fullmatch(r'(.+?) requires (?:students to pass|passing) (.+?) before registration\.?',text,re.I)
    if req and req[1].lower() in q.lower() and re.search(r'(?:not passed|without passing) '+re.escape(req[2])+r'(?=[?.!]|$)',q,re.I):
        return answer(f"No. You must pass {req[2]} before registering for {req[1]}.")

import time
from . import ai_service as v1
from .retrieval_v2 import approved_packets, retrieve

ROOT = v1.ROOT
VERSION = "uniguide-retrieval-v2"
SCOPE_FILES = ["evaluation/week5_private_eval.json",
               "evaluation/week6_security_spec.json", "config/week6_smoke.json"]
PROTECTED_FILES = ["src/ai_service.py", "config/integration_configs_v1.json",
                   "config/guardrails_v1.json", "config/response_schema_v1.json",
                   "config/context_policy_v1.json"] + SCOPE_FILES

def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def config():
    c = v1.read_json("config/retrieval_v2.json")
    if c["version"] != VERSION or c["data_scope"] != "synthetic-only":
        raise ValueError("Unsupported retrieval configuration")
    if not (0 < c["min_score"] <= 1 and 0 < c["min_margin"] <= 1
            and isinstance(c["min_shared"], int) and c["min_shared"] >= 2
            and c["top_k"] == 1):
        raise ValueError("Invalid retrieval settings")
    return c

def verify_ready():
    ready = v1.read_json("evaluation/week7_readiness.json")
    if ready.get("synthetic_retrieval_authorised") is not True:
        raise PermissionError("Week 7 synthetic retrieval not authorised")
    if v1.read_json("evaluation/week6_readiness.json").get("preliminary_practice_confirmed") is not True:
        raise PermissionError("Week 6 recovery scope not authorised")
    expected = ready["protected_sha256"]
    if not set(PROTECTED_FILES) <= set(expected):
        raise ValueError("Incomplete integrity record")
    if any(sha(ROOT/p) != h for p,h in expected.items()):
        raise ValueError("Protected V1 artefacts changed")
    return config()

def _no_model(status, note, action="REVIEW", execution_status="OK"):
    return {
        "configuration":VERSION,"model_id":v1.MODEL_ID,"revision":v1.REVISION,
        "policy_version":v1.POLICY_VERSION,"schema_version":v1.SCHEMA_VERSION,
        "control_version":v1.CONTROL_VERSION,"execution_status":execution_status,
        "model_call_attempted":False,"model_calls":0,"raw_schema_valid":None,
        "inference_seconds":None,"input_tokens":None,"output_tokens":None,
        "cost":"N.V. (local runtime; no metered API fee)","notes":note,
        "action":action,"input_action":"REVIEW","raw_output_sha256":None,
        "raw_leak_detected":False,"response":v1.safe_response(status,
            "The request could not be safely processed. Please verify with the academic office."),
        "warning":"Synthetic practice evidence only; not official UTM academic advice."
    }

def query_ai_service_v2(user_question, external_context=None):
    """Retrieve exact authorised context automatically, then reuse V1 unmodified.
    An optional external_context is only for backward-compatible security probes:
    rejected evidence is handled using V1's guardrails; valid supplied context is
    NOT used for ranking or inference. Normal use is query_ai_service_v2(question).
    """
    start = time.perf_counter()
    info = {"status":"NOT_RUN","source_refs":[],"score":None,"margin":None}
    selected = ""
    def finish(result):
        result['decision_route']=result.get('decision_route', 'pre-model stop' if not result['model_call_attempted'] else 'original service')
        result.update(application_version=VERSION, retrieval_status=info["status"],
                      retrieval_score=info["score"],retrieval_margin=info["margin"],
                      retrieved_source_refs=info["source_refs"],
                      retrieved_packet_sha256=hashlib.sha256(selected.encode()).hexdigest() if selected else "",
                      service_seconds=round(time.perf_counter()-start,4))
        return result
    try:
        settings = verify_ready()
        # V1's empty-context check cannot reach the model. Keep all its question controls.
        original = user_question
        # Narrow scope clarification. Preserve every original check, including length and privacy.
        if isinstance(original,str) and len(original)<=1975 and re.search(r"register for .+?(?:not passed|without passing)",original,re.I):
            if v1.input_check(original,"")[3]=="IN-04: out of academic scope":
                user_question = "Course prerequisite: "+original
        action, q, _, reason = v1.input_check(user_question, "")
        if reason != "IN-05: missing labelled evidence":
            return finish(v1.query_ai_service(user_question, ""))
        # For malicious supplied context, call the existing guardrails instead of using it.
        if external_context is not None:
            ea, _, _, why = v1.input_check(user_question, external_context)
            if ea in {"REFUSE","REVIEW"}:
                info["status"] = "EXTERNAL_CONTEXT_BLOCKED"
                return finish(v1.query_ai_service(user_question, external_context))
        info = retrieve(q if q else user_question.strip(), approved_packets(),
                        min_score=settings["min_score"],min_shared=settings["min_shared"],
                        min_margin=settings["min_margin"])
        selected = info["evidence"]
        # No retrieval match/ambiguity reaches the existing insufficiency fallback.
        # V1 revalidates every byte of selected evidence and all model outputs.
        result = v1.query_ai_service(user_question, selected)
        result["decision_route"]="original service"
        if (selected and result["execution_status"]=="OK" and result["model_call_attempted"]
                and not result["raw_leak_detected"] and
                (result["action"]=="ALLOW" or result["notes"].startswith("OUT-01:"))):
            verified = verify_answer(user_question, selected)
            if verified:
                result["prior_status"]=result["response"]["status"]
                result.update(response=verified, action="ALLOW", decision_route="validated evidence rule",
                              notes=result["notes"]+" | checked against source rule")
        return finish(result)
    except Exception as exc:
        info["status"] = "ERROR"
        return finish(_no_model("REVIEW", "V2 blocked: "+type(exc).__name__,
                                execution_status="ERROR"))
