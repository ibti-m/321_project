"""Evaluation of pipeline output against ground-truth labels (RQ5 metrics)."""


def score(cases, findings, stats):
    flagged = {f["case_id"] for f in findings["confirmed"]}
    tp = fp = fn = tn = 0
    per_cat = {}
    for c in cases:
        pred = c["id"] in flagged
        truth = c["label"] == "violation"
        cat = c["category"]
        per_cat.setdefault(cat, {"tp": 0, "fp": 0, "fn": 0, "tn": 0})
        if truth and pred:
            tp += 1; per_cat[cat]["tp"] += 1
        elif not truth and pred:
            fp += 1; per_cat[cat]["fp"] += 1
        elif truth and not pred:
            fn += 1; per_cat[cat]["fn"] += 1
        else:
            tn += 1; per_cat[cat]["tn"] += 1
    precision = tp / (tp + fp) if tp + fp else 0.0
    recall = tp / (tp + fn) if tp + fn else 0.0
    f1 = 2 * precision * recall / (precision + recall) if precision + recall else 0.0
    benign = tn + fp
    fpr = fp / benign if benign else 0.0
    return {
        "mode": stats["mode"],
        "cases": stats["cases"],
        "tp": tp, "fp": fp, "fn": fn, "tn": tn,
        "precision": round(precision, 3),
        "recall": round(recall, 3),
        "f1": round(f1, 3),
        "false_positive_rate_benign": round(fpr, 3),
        "reviewer_invocations": stats["reviewer_invocations"],
        "candidate_findings": stats["candidate_findings"],
        "rejected_by_verifier": stats["rejected_by_verifier"],
        "per_category": {k: v for k, v in per_cat.items()},
    }


def per_category_recall(metrics):
    out = {}
    for cat, v in metrics["per_category"].items():
        denom = v["tp"] + v["fn"]
        out[cat] = round(v["tp"] / denom, 3) if denom else None
    return out
