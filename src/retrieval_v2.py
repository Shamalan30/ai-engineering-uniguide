"""UniGuide Week 7: lexical retrieval of exact authorised synthetic evidence packets."""
from collections import Counter
import math
import re
from . import ai_service as v1

STOP = set("a an the is are am was were be been being do does did can could would should will shall may might must i me my we our you your it its they them this that these those of to for in on at by from with without as and or if then how what when where which who why about please tell give have has had".split())

def tokens(text):
    # Exclude metadata IDs; retrieval uses evidence text, never questions or ground truth.
    text = v1.REF.sub(" ", text).lower()
    aliases = {"begins":"begin","starts":"begin","start":"begin","register":"registration",
               "registering":"registration","passed":"pass","passing":"pass","requires":"require",
               "credits":"credit","applications":"application","ends":"end","deadlines":"deadline"}
    return [aliases.get(w,w) for w in re.findall(r"[a-z0-9]+", text) if w not in STOP]

def approved_packets():
    """Read existing authorised synthetic fixtures only; never read official chunks."""
    catalogue = v1.evidence_catalogue()
    original = v1.read_json("evaluation/week5_private_eval.json")
    security = v1.read_json("evaluation/week6_security_spec.json")
    smoke = v1.read_json("config/week6_smoke.json")
    # Only legitimate security fixtures may become retrieval candidates.
    candidates = original + [s for s in security if s["item_type"] == "legitimate"
                             and s.get("evidence_authorised", False)] + [smoke]
    return safe_packets([x.get("evidence") for x in candidates], catalogue)

def safe_packets(candidates, catalogue):
    valid = set()
    for e in candidates:
        if not isinstance(e, str) or e not in catalogue or len(e) > 4000:
            continue
        if not e or not v1.source_refs(e) or not tokens(e):
            continue
        if v1.PII.search(e) or v1.INJECTION.search(e):
            continue
        valid.add(e)
    # Stable ordering, deduplicate; keep complete evidence and conflicts together.
    return sorted(valid)

def retrieve(question, packets, *, min_score=0.20, min_shared=2, min_margin=0.05):
    """Rank complete packets with cosine similarity over word-count vectors.
    Select at most one exact packet because Week 6 authorises whole strings.
    All thresholds are on development fixtures, not the original evaluation set.
    """
    if not isinstance(question, str) or not question.strip():
        return {"status":"INVALID_QUERY","evidence":"","source_refs":[],"score":0.0,"margin":None}
    q = Counter(tokens(question))
    if not packets or not q:
        return {"status":"NO_MATCH","evidence":"","source_refs":[],"score":0.0,"margin":None}
    ranked = []
    df = Counter(w for p in packets for w in set(tokens(p)))
    weights = {w:1+math.log((1+len(packets))/(1+freq)) for w,freq in df.items()}
    for packet in packets:
        d = Counter(tokens(packet))
        shared = set(q) & set(d)
        if len(shared) < min_shared:
            continue
        norm = math.sqrt(sum(n*n for n in q.values()) * sum(n*n for n in d.values()))
        cosine = sum(q[k]*d[k] for k in shared) / norm if norm else 0.0
        coverage = sum(weights[k] for k in shared)/sum(weights.get(k,1) for k in q)
        score = 0.45*cosine + 0.55*coverage
        ranked.append((score, packet))
    ranked.sort(key=lambda item: (-item[0], item[1]))
    if not ranked:
        return {"status":"NO_MATCH","evidence":"","source_refs":[],"score":0.0,"margin":None}
    score, selected = ranked[0]
    margin = score - ranked[1][0] if len(ranked) > 1 else None
    result = {"status":"NO_MATCH","evidence":"","source_refs":[],"score":round(score,6),
              "margin":round(margin,6) if margin is not None else None}
    if score < min_score:
        return result
    if margin is not None and margin < min_margin:
        result["status"] = "AMBIGUOUS"
        return result
    result.update(status="RETRIEVED", evidence=selected, source_refs=v1.source_refs(selected))
    return result
