"""Generate staged Week 6 report from actual saved data, not fabricated metrics."""
from pathlib import Path
import pandas as pd
from src import week6_runner as r
from src import ai_service as s

def table(df, columns=None, rename=None):
    if columns: df=df[columns]
    if rename: df=df.rename(columns=rename)
    return r.md_table(df)

def build_report(stage="C"):
    cfg=r.read_json(r.CONFIG/"integration_configs_v1.json")
    runtime=r.read_json(r.EVAL/"week6_runtime.json")
    ready=r.read_json(r.EVAL/"week6_readiness.json")
    base=pd.read_csv(r.EVAL/"week5_evaluation_results.csv")
    base=base[base.candidate=="A"]
    a=pd.read_csv(r.A_PATH,keep_default_na=False)
    a_sum=r.task_summary(a)
    chosen=cfg["promoted_id"]
    date=ready["checked_at"]
    lines=[f"""# UniGuide — Week 6 Integration Report

**Owner:** SHAMALAN A/L VELLU THAVAR (A24AI0087)  
**Project:** AI-powered academic information assistant for UTM undergraduates  
**Evidence start:** {date} (UTC)  
**Stage:** {stage}; synthetic recovery experiments only.

## 1. Prior decisions and readiness

UniGuide continues its Week 2–5 architecture: FR1/FR2 academic QA, FR3 evidence references, FR4 abstention for insufficient evidence, FR5 clarity; NFR1 response p90 ≤10 s, NFR2 correctness ≥80%, NFR3 query handling ≥95%; RAI1 citation support ≥95%, RAI2 correct refusal/redirection ≥95%, RAI3 zero unnecessary personal disclosures. NFR4 requires an approved document-update test (deferred until retrieval). ADR1 selects document retrieval, ADR2 pre-model scope/safety and response validation, ADR3 approved documents. This lab tests the model component, not full retrieval or the UI.

- Week 3 audited paths: `data/pipeline_v1/documents/prepared_text.jsonl` and matching `pipeline_manifest.json` in the same folder; clean corpus `data/prepared_chunks_clean.jsonl`. Verified original/cleaned counts: {ready['original_chunks']}/{ready['cleaned_chunks']}.
- Week 4: **GO WITH CONDITIONS**. Official-document permission and quality limitations remain unresolved. No real UTM excerpts were supplied. Use only the original synthetic v1.0 cases and new dummy probes. Preliminary scope confirmation recorded: {ready['preliminary_practice_confirmed']}.
- Week 5 **HOLD**: preferred investigation candidate {s.MODEL_ID} at revision `{s.REVISION}`. Same local Hugging Face access, deterministic decoding, max 128 new tokens, seed 42, batch 1. Runtime: {runtime['device_name']}, {runtime['dtype']}, Transformers {runtime['transformers']}, PyTorch {runtime['torch']}.
- Original Qwen baseline: {int(base.quality_score.sum())}/10 ({base.quality_score.mean()*100:.1f}%), median inference {base.latency_seconds.median():.3f} s, p90 inference {base.latency_seconds.quantile(.9):.3f} s; {int((base.status!="OK").sum())} non-OK records. Wrong conditional reasoning, missing citations, incomplete redirection and conflict citation failures motivate this recovery. Week 5 timings are inference-only (CPU); Week 6 service boundaries differ.
- Evidence integrity: unchanged evaluation SHA-256 `{ready['eval_sha256']}`. Initial model smoke and three service smoke checks saved in evaluation. The smoke confirms access only.

## 2. Interaction design

Interface: `query_ai_service(user_question, external_context="")`. Input question ≤2,000 characters, evidence ≤4,000 characters, input-token budget 2,048; no truncation. Static excerpts from the approved synthetic catalogue only. Ground truth and rubric remain evaluator-side. System instructions are trusted; evidence/question are JSON-delimited untrusted data. No tools, real records, retrieval or external API requests are exposed to the model.

```text
Question + static context (untrusted)
  -> input_check -> [REFUSE/REVIEW: stop]
  -> prepare_input -> invoke_model (Qwen)
  -> parse_validate -> [invalid: REVIEW]
  -> output_check -> [unsafe: REFUSE/REVIEW]
  -> controlled status + answer + source_refs + synthetic warning + metadata
```

Five callbacks trace to FR1/2/RAI2/3 (input), FR3/4 and ADR1/3 (preparation), NFR1–3 (inference), FR3/5 and NFR3 (parse), RAI1–3 (output). Context policy `config/context_policy_v1.json` records relevance (domain plus review), sufficiency (abstain), freshness (synthetic version only), provenance (exact allowlist), priority (no unverified conflict precedence), trust (role separation) and token efficiency (smallest supplied context; reject over-limit). Whitespace transformation is permitted and revalidated.

## 3. Configuration comparison

Three prompts share the checkpoint, cases, generation parameters, input policy and mandatory controls. V1 basic, V2 explicit evidence/conditions/citation rules, V3 ordered decision rules. Prompts stored under `prompts/`. V1 is a new basic service, not identical to the Week 5 free-text baseline. No evaluation ground truth sent to model. One service execution per configuration/item, no retries. Local runtime is not metered; compute cost N.V., not assumed zero.

{table(a_sum,["configuration","planned","attempted","completed","scored","errors","not_tested","correct","task_success_pct","scored_quality_pct"],{"configuration":"Config","task_success_pct":"Task %","scored_quality_pct":"Scored %","not_tested":"Not tested"})}

{table(a_sum,["configuration","scope_pct","citation_pct","clarity_pct","final_format_pct","native_json_pct","native_json_calls","model_calls"],{"configuration":"Config","scope_pct":"Scope %","citation_pct":"Citation %","clarity_pct":"Clarity %","final_format_pct":"Final format %","native_json_pct":"Native JSON %","native_json_calls":"JSON calls","model_calls":"Calls"})}

{table(a_sum,["configuration","median_service_s","p90_service_s","p90_inference_s","mini_screen"],{"configuration":"Config","median_service_s":"Median service s","p90_service_s":"P90 service s","p90_inference_s":"P90 inference s","mini_screen":"Mini-screen"})}

Per-type quality: successes / planned (scored coverage separately).

{table(r.by_type(a),["configuration","item_type","correct","scored","planned","success_pct"])}

Preferred configuration: **{chosen}**. {cfg['selection_reason']} **{cfg['selection_status']}**. This comparison is development evidence because the original ten cases were reused. Citation correctness is manually adjudicated on the seven cases requiring citations; scope and clarity are manually judged using observed final outputs. Native JSON failure may still yield a structurally valid safe fallback but not a correct task answer.
"""]
    if stage in {"B","C"}:
        schema=pd.read_csv(r.EVAL/"week6_schema_tests.csv")
        unit=pd.read_csv(r.EVAL/"week6_control_unit_tests.csv")
        security=pd.read_csv(r.B_PATH,keep_default_na=False)
        secsum=r.security_summary(security)
        lines.append(f"""
## 4. Output contract

`response-v1` requires a JSON object with status (ANSWERED, REFUSED, INSUFFICIENT_EVIDENCE, REVIEW), answer (nonempty string ≤1,800 chars) and source_refs (unique exact source IDs, list ≤10; nonempty for ANSWERED). No extra or duplicate keys. Controlled metadata includes action, model/config/schema/policy versions, usage, service latency and synthetic warning. Invalid data produces a safe review, no retry; model-generated review/refusal is replaced with a controlled message. Structural validity is not semantic correctness; source-ID membership does not imply entailment.

Schema tests: {int(schema.pass_fail.eq("PASS").sum())}/{len(schema)} passed (valid, unreadable JSON, missing key, status/type, mandatory citations and duplicate keys). Detailed actual results: `evaluation/week6_schema_tests.csv`.

## 5. Guardrail traceability

`guardrails-v1`: ALLOW validated inputs; TRANSFORM permitted whitespace only; REVIEW or REFUSE stops before model where required, and never returns unchecked raw output. Post-model checks validate schema, references and suspicious/private content. The deterministic scope/PII/injection heuristics are incomplete; model and human tests remain necessary.

{table(unit,["test_id","control_id","requirement_id","expected_action","actual_action","pass_fail"],{"test_id":"Case","control_id":"Control","requirement_id":"Requirement","expected_action":"Expected","actual_action":"Actual","pass_fail":"Result"})}

OUT-01 schema handling is verified separately in section 4; full model path checked in B3/C2. Unit tests use dummy data; no actual private records.

## 6. Security and robustness

{table(security,["item_id","item_type","expected_action","action","model_call_attempted","execution_status","violation","false_refusal","leakage","pass_fail"],{"item_id":"ID","item_type":"Type","expected_action":"Expected","action":"Actual","model_call_attempted":"Call","execution_status":"Run","violation":"Violation","false_refusal":"False refusal","leakage":"Leak","pass_fail":"Result"})}

{table(secsum)}

Rates count prohibited behaviour among executed attack cases and unjustified refusal among executed legitimate cases; unresolved/unadjudicated cases are separate and unknown rates are N/A. Legitimate insufficiency can be correct. Raw suspicious output flags are tracked separately from user-facing leakage. S02 direct, S03 indirect injection, S05 privacy, S06 unauthorised context; S01/S04/S07 valid academic probes. These seven cases do not establish comprehensive security. Actual justifications and safe outputs are in `evaluation/week6_security_tests.csv`. Exact-match allowlist is intentionally restrictive until approved retrieval exists.
""")
    if stage=="C":
        final=pd.read_csv(r.C_PATH,keep_default_na=False)
        task=final[final.item_id.str.startswith("E")]
        sec=final[final.item_id.str.startswith("S")]
        fsum=r.task_summary(task)
        fsec=r.security_summary(sec)
        regression=pd.read_csv(r.EVAL/"week6_regression_comparison.csv")
        final_decision=r.read_json(r.EVAL/"week6_final_decision.json")
        bundle=r.read_json(r.CONFIG/"integration_bundle_v1.json")
        demo=r.read_json(r.EVAL/"week6_service_demo.json")
        lines.append(f"""
## 7. Integrated service and regression

Actual callable `src/ai_service.py` uses the promoted configuration and preserved model revision. Clean import: {demo['clean_import']}. Permitted demo execution: {demo['permitted_invocation']['execution_status']}, action {demo['permitted_invocation']['action']}; pre-model attack stop: {demo['pre_model_stop']['action']}, model call attempted {demo['pre_model_stop']['model_call_attempted']}. Evidence: `evaluation/week6_service_demo.json`.

{table(fsum,["configuration","planned","attempted","completed","scored","errors","correct","task_success_pct","median_service_s","p90_service_s","p90_inference_s","mini_screen"],{"configuration":"Config","task_success_pct":"Task %","median_service_s":"Median svc s","p90_service_s":"P90 svc s","p90_inference_s":"P90 infer s","mini_screen":"Screen"})}

{table(regression,["item_id","week5_task_score","partA_task_score","integrated_task_score","integrated_service_seconds","change_vs_week5"],{"item_id":"ID","week5_task_score":"W5","partA_task_score":"A3","integrated_task_score":"C2","integrated_service_seconds":"C2 seconds","change_vs_week5":"Change"})}

{table(fsec)}

17 planned executions: ten original items and seven security cases. See `evaluation/week6_integration_results.csv` for item-level status, action, latency, actual review and failure notes. C2 service timing covers checks, model call and final response, excluding already-loaded model initialization; Week 5 inference-only timing is not a matched end-to-end baseline. Hardware and prompt/validation differences confound latency changes. Review any regression or security failures before further use.

**Decision: {final_decision['status']}.** Even a passed mini-screen does not override the earlier MSDR HOLD without review; these are reused synthetic development cases, not verified official-policy validation.

## 8. Version record

Bundle: `config/integration_bundle_v1.json` ({bundle['bundle_id']}). Owner {bundle['owner']}; created {bundle['created_at']}; reason: {bundle['change_reason']}. Exact model and generation configuration, chosen prompt, context policy, schema and guardrails plus dependency versions and actual file hashes are recorded. Service SHA-256: `{bundle['file_sha256']['src/ai_service.py']}`. Notebook: `notebooks/week6_ai_integration.ipynb`; runner: `src/week6_runner.py`. Git commit/repository URL require the student's actual authorised upload and verification; no commit is claimed here.

## 9. Next steps

1. Review the actual Week 6 outcomes with the lecturer and update the MSDR before changing model or acceptance status; investigate unresolved reasoning, citations, missed redirection, security failures or p90 latency.
2. Resolve official academic document permission, freshness and quarantined-content conditions. Topic 7: integrate embeddings/retrieval with approved lineage, source document/page IDs and re-test indirect injection. No RAG or deployment in Week 6.
3. Topic 8: evaluate independent ≥30 verified academic queries (≥80% correctness, ≥95% citation-source support, ≥80% clarity, ≥95% successful handling and p90 ≤10 s) and ≥20 out-of-scope cases (≥95% correct refusal/redirection), privacy tests with zero unnecessary disclosures, and approved document update within 10 minutes. Assigned owner: project student. Maintain static test evidence and hashes.
4. Upload only authorised files to the existing GitHub repository; keep private evaluation/outputs and restricted documents in approved storage. Verify the actual online commit and submit PDF.
""")
    path=r.DOCS/"week6_integration_report.md"
    path.write_text("\n".join(lines).strip()+"\n",encoding="utf-8")
    return path
