"""Reproduce the two published modes and check the effect of routing and repeated evidence.
Run from this folder using Python 3.10 or later. Uses the standard library only.
"""
import json
from collections import Counter
from pathlib import Path
from statistics import mean

from swarmaudit.evaluate import score
from swarmaudit.fixtures import load_benchmark, make_cases
from swarmaudit.pipeline import run, verify
from swarmaudit.reviewers import (
    injection_reviewer, permission_reviewer, persona_reviewer, policy_reviewer, traffic_reviewer
)

ROUTES = {"tracking": traffic_reviewer, "permission": permission_reviewer,
          "injection": injection_reviewer, "profiling": persona_reviewer, "policy": policy_reviewer}


def evidence_key(case):
    # Ignore bookkeeping fields and the answer key. Preserve all evidence values.
    return json.dumps(case["evidence"], sort_keys=True, separators=(",", ":"))


def run_routed(cases):
    records = {"confirmed": [], "rejected": []}
    for case in cases:
        reviewer = ROUTES[case["category"]]
        for finding in reviewer(case):
            passed, reason = verify(case, finding)
            records["confirmed" if passed else "rejected"].append(
                dict(finding.to_dict(), verification=reason))
    return records


def compare(cases):
    rows = {}
    predictions = {}
    for name in ("specialists", "generalist"):
        findings, stats = run(cases, mode=name)
        rows[name] = score(cases, findings, stats)
        predictions[name] = {f["case_id"] for f in findings["confirmed"]}
    routed = run_routed(cases)
    predictions["routed"] = {f["case_id"] for f in routed["confirmed"]}
    rows["routed"] = score(cases, routed, dict(
        mode="routed", cases=len(cases), reviewer_invocations=len(cases),
        candidate_findings=len(routed["confirmed"])+len(routed["rejected"]),
        rejected_by_verifier=len(routed["rejected"])))
    if predictions["routed"] != predictions["specialists"]:
        raise AssertionError("Routed and full specialist predictions differ.")
    return rows, predictions


def main():
    dev, cases = load_benchmark()
    dev_keys = {evidence_key(c) for c in dev}
    eval_keys = [evidence_key(c) for c in cases]
    metrics, predicted = compare(cases)
    if {c["id"] for c in dev} & {c["id"] for c in cases}:
        raise AssertionError("Dev and evaluation case IDs overlap.")
    if len(dev) != 20 or len(cases) != 50 or len({c["id"] for c in cases}) != 50:
        raise AssertionError("Unexpected case count.")
    baseline = json.loads(Path("results/metrics.json").read_text(encoding="utf-8"))
    if any(metrics[m] != baseline[m] for m in ("specialists", "generalist")):
        raise AssertionError("The benchmark results differ from the supplied metrics.")
    misses = [dict(id=c["id"], category=c["category"], evidence=c["evidence"])
              for c in cases if c["label"] == "violation" and c["id"] not in predicted["generalist"]]
    # Keep the original seed-42 evaluation separate from this additional sensitivity analysis.
    recall = []
    for seed in range(1000, 2000):
        trial, _ = compare(make_cases("eval", n_per_cat=10, seed=seed))
        recall.append(trial["generalist"]["recall"])
    details = dict(dev_count=len(dev), evaluation_count=len(cases), seed=42,
                   distinct_evaluation_evidence=len(set(eval_keys)),
                   evaluation_rows_matching_dev=sum(k in dev_keys for k in eval_keys),
                   extra_seeds_inclusive=[1000, 1999], mean_generalist_recall=round(mean(recall), 6),
                   minimum_generalist_recall=min(recall), maximum_generalist_recall=max(recall),
                   generalist_recall_frequencies=dict(sorted(Counter(recall).items())),
                   routed_equal_to_specialists_all_seeds=True,
                   seed_42_generalist_misses=sorted(misses, key=lambda c:c["id"]),
                   seed_42_metrics=metrics)
    Path("results/diagnostics.json").write_text(json.dumps(details, indent=2)+"\n", encoding="utf-8")
    for name, m in metrics.items():
        print(f'{name:12}  hits {m["tp"]:2}/25   false alarms {m["fp"]}/25   calls {m["reviewer_invocations"]:3}')
    print("Distinct evaluation evidence objects:", len(set(eval_keys)))
    print("Evaluation rows with a development match:", details["evaluation_rows_matching_dev"])
    print(f"Generalist recall across 1,000 extra seeds: {mean(recall):.2%} (range {min(recall):.0%} to {max(recall):.0%})")
    print("Routed and full specialist decisions matched for every tested seed.")


if __name__ == "__main__":
    main()
