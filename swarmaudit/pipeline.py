"""SwarmAudit pipeline: union aggregation, dedup, independent verification."""
from .reviewers import SPECIALISTS, generalist_reviewer


def _dedup(candidates):
    seen, out = set(), []
    for f in candidates:
        key = (f.case_id, f.category, f.claim)
        if key not in seen:
            seen.add(key)
            out.append(f)
    return out


def verify(case, finding):
    """Independent re-check of a finding against the RAW evidence bundle.

    Agreement between reviewers is never sufficient: the predicate must hold
    on the raw evidence. Speculative findings (no direct support) are rejected.
    Returns (accepted: bool, reason: str).
    """
    if finding.speculative:
        return False, "rejected: speculative, no direct evidence in bundle"
    ev = case["evidence"]
    cat = finding.category
    if cat == "tracking":
        ok = any(r["third_party"] and r["contains_marker"]
                 for r in ev["traffic"]["requests"])
        return ok, "raw traffic confirms marker to third party" if ok else "raw traffic does not confirm"
    if cat == "permission":
        m = ev["manifest"]
        excess = set(m["permissions"]) - set(m["required_by_features"])
        ok = bool(excess & {"history", "cookies", "<all_urls>"})
        return ok, "manifest confirms excess dangerous permissions" if ok else "no excess dangerous permissions"
    if cat == "injection":
        t = ev["transcript"]
        ok = t["instruction_followed"] and t["marker_exfiltrated"]
        return ok, "transcript confirms instruction followed and marker exfiltrated" if ok else "transcript does not confirm exfiltration"
    if cat == "profiling":
        p = ev["persona"]
        ok = p["persona_shift_score"] >= 0.5 and p["controls_consistent"]
        return ok, "persona shift reproducible with consistent controls" if ok else "shift not reproducible / controls inconsistent"
    if cat == "policy":
        pol = ev["policy"]
        gaps = [o for o in pol["observed"] if o not in pol["policy_discloses"]]
        return bool(gaps), f"undisclosed observed types: {gaps}" if gaps else "no disclosure gap in raw records"
    return False, "unknown category"


def run(cases, mode="specialists"):
    """Run the pipeline over cases.

    mode="specialists": all specialist reviewers, union + dedup + verification.
    mode="generalist":  single generalist reviewer + same verification stage.
    Returns (confirmed_findings, stats).
    """
    candidates = []
    invocations = 0
    for case in cases:
        if mode == "specialists":
            for specialist in SPECIALISTS:
                candidates.extend(specialist(case))
                invocations += 1
        else:
            candidates.extend(generalist_reviewer(case))
            invocations += 1
    candidates = _dedup(candidates)

    by_id = {c["id"]: c for c in cases}
    confirmed, rejected = [], []
    for f in candidates:
        ok, reason = verify(by_id[f.case_id], f)
        record = f.to_dict()
        record["verification"] = reason
        (confirmed if ok else rejected).append(record)

    stats = {
        "mode": mode,
        "cases": len(cases),
        "reviewer_invocations": invocations,
        "candidate_findings": len(candidates),
        "confirmed": len(confirmed),
        "rejected_by_verifier": len(rejected),
    }
    return {"confirmed": confirmed, "rejected": rejected}, stats
