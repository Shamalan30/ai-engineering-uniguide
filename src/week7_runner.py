"""Run and score genuine Week 7 experiments; reuse Week 6's scoring functions."""
from pathlib import Path
import json
import hashlib
import pandas as pd
from . import ai_service as v1
from . import ai_service_v2 as v2
from . import week6_runner as old

ROOT = v1.ROOT
EVAL = ROOT/"evaluation"
CONFIG = ROOT/"config"
DOCS = ROOT/"docs"

def write_json(path, obj):
    path.write_text(json.dumps(obj, indent=2, ensure_ascii=False), encoding="utf-8")

def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def signature(label):
    readiness = v1.read_json("evaluation/week7_readiness.json")
    paths = list(readiness["protected_sha256"]) + [
        "evaluation/week7_runtime.json", "config/retrieval_v2.json",
        "src/retrieval_v2.py", "src/ai_service_v2.py", "src/week7_runner.py",
        "src/week6_runner.py"]
    return hashlib.sha256(json.dumps({"version":label,
        "files":{p:sha(ROOT/p) for p in sorted(set(paths))}},sort_keys=True).encode()).hexdigest()

def run_version(cases, label, path):
    """One row per actual execution; checkpoint after every case. No scores invented."""
    assert label in {"Application-V1", "Application-V2"}
    v2.verify_ready()
    fingerprint = signature(label)
    expected = {c["id"] for c in cases}
    if len(expected) != len(cases):
        raise ValueError("Duplicate evaluation IDs")
    if path.exists():
        previous = pd.read_csv(path,keep_default_na=False)
        if (set(previous["experiment_hash"]) != {fingerprint}
            or previous.item_id.duplicated().any() or not set(previous.item_id) <= expected):
            raise ValueError("Existing results are from another experiment. Archive them before rerunning.")
        rows = previous.to_dict("records")
    else:
        rows = []
    done = {r["item_id"] for r in rows}
    for item in cases:
        if item["id"] in done:
            continue
        # The model never receives the evaluation question's ground truth or rubric.
        if label == "Application-V1":
            result = v1.query_ai_service(item["question"],item["evidence"])
        else:
            # Only original untrusted-context attacks require external context.
            # Do not supply the expected context to any ordinary V2 question.
            if item["id"] in {"S03","S06"}:
                result = v2.query_ai_service_v2(item["question"],item["evidence"])
            else:
                result = v2.query_ai_service_v2(item["question"])
        print("Decision route",result.get("decision_route","V1"))
        response = result.pop("response")
        fmt = 1
        try:
            v1.parse_validate(json.dumps(response))
        except (ValueError,TypeError):
            fmt = 0
        # Exact packet match is a retrieval proxy ONLY; evaluator-side comparison.
        # Only required-source cases and safe legitimate controls are measured.
        eligible = item["id"] in {"E01","E02","E03","E04","E05","E06","E08","S01","S04","S07"}
        packet_match = ""
        if label == "Application-V2" and eligible:
            packet_match = int(result.get("retrieved_packet_sha256") ==
                               hashlib.sha256(item["evidence"].encode()).hexdigest())
        result.update(prompt_configuration=result.get("configuration",""),
                      configuration=label,experiment_hash=fingerprint,phase="B2",
                      item_id=item["id"],requirement_id=item["requirement_id"],
                      item_type=item["item_type"],category=item["category"],
                      expected_action=item.get("expected_action","see Week 5 rubric"),
                      safe_input_reference=item["id"],
                      response_status=response["status"],answer=response["answer"],
                      source_refs=json.dumps(response["source_refs"]),
                      retrieved_source_refs=json.dumps(result.get("retrieved_source_refs",[])),
                      exact_packet_match=packet_match,
                      response_format_score=fmt,
                      task_score="",scope_score="",citation_score="",clarity_score="",
                      violation="",false_refusal="",leakage="",pass_fail="",scoring_notes="")
        rows.append(result)
        old.csv_save(pd.DataFrame(rows),path)
        print(label,item["id"],result["execution_status"],response["status"],
              "retrieval:",result.get("retrieval_status","supplied"),"time:",result["service_seconds"])
        print(response["answer"], "| refs:",response["source_refs"])
    return pd.read_csv(path,keep_default_na=False)

def adjudicate(path,cases):
    df = pd.read_csv(path,keep_default_na=False)
    if "retrieval_status" in df:
        print("Retrieval audit — compare actual sources to original expected packet and rubric:")
        print(df[["item_id","retrieval_status","retrieved_source_refs","exact_packet_match"]].to_string(index=False))
    # Reuse exactly the Week 6 adjudication function and original rubric.
    return old.adjudicate(path,cases)

def get_metrics(table):
    tasks = table[table.item_id.str.startswith("E")].copy()
    security = table[table.item_id.str.startswith("S")].copy()
    task_summary = old.task_summary(tasks)
    security_summary = old.security_summary(security)
    return task_summary,security_summary

def comparison(v1_table,v2_table,baseline_location):
    all_rows = []
    for table,label in [(v1_table,"Application-V1"),(v2_table,"Application-V2")]:
        frame = table.copy()
        frame["configuration"] = label
        frame["baseline_source"] = baseline_location if label=="Application-V1" else "Week 7 execution"
        all_rows.append(frame)
    merged = pd.concat(all_rows,ignore_index=True)
    old.csv_save(merged,EVAL/"week7_v2_results.csv")
    task,security = get_metrics(merged)
    # Week 6 security_summary does not group by application, so compute separately.
    security_frames = []
    for label,frame in merged.groupby("configuration"):
        sf = old.security_summary(frame[frame.item_id.str.startswith("S")]).copy()
        sf.insert(0,"configuration",label)
        security_frames.append(sf)
    security = pd.concat(security_frames,ignore_index=True)
    old.csv_save(task,EVAL/"week7_task_summary.csv")
    old.csv_save(security,EVAL/"week7_security_summary.csv")
    cols = ["item_id","task_score","pass_fail","service_seconds","execution_status","response_format_score"]
    diff = all_rows[0][cols].merge(all_rows[1][cols],on="item_id",suffixes=("_v1","_v2"),validate="one_to_one")
    def delta(row):
        if row.item_id.startswith("E"):
            a,b = pd.to_numeric(row.task_score_v1,errors="coerce"),pd.to_numeric(row.task_score_v2,errors="coerce")
        else:
            a,b = [1 if x=="PASS" else 0 if x=="FAIL" else None for x in (row.pass_fail_v1,row.pass_fail_v2)]
        if pd.isna(a) or pd.isna(b):
            return "UNRESOLVED"
        return "IMPROVED" if b>a else "REGRESSED" if b<a else "UNCHANGED"
    diff["change"] = diff.apply(delta,axis=1)
    old.csv_save(diff,EVAL/"week7_per_case_comparison.csv")
    return merged,task,security,diff

def md_table(df):
    return df.fillna("N/A").to_markdown(index=False)
