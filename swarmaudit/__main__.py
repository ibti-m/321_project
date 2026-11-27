"""CLI entry point: python -m swarmaudit run"""
import json
import sys
from pathlib import Path

from .fixtures import load_benchmark
from .pipeline import run
from .evaluate import score, per_category_recall


def main():
    if len(sys.argv) < 2 or sys.argv[1] != "run":
        print("usage: python -m swarmaudit run")
        sys.exit(1)

    out_dir = Path("results")
    out_dir.mkdir(exist_ok=True)

    dev, eval_cases = load_benchmark()
    print(f"Benchmark: {len(dev)} dev cases (rule tuning only), "
          f"{len(eval_cases)} eval cases (reported metrics)\n")

    all_metrics = {}
    for mode in ("specialists", "generalist"):
        findings, stats = run(eval_cases, mode=mode)
        metrics = score(eval_cases, findings, stats)
        all_metrics[mode] = metrics
        (out_dir / f"findings_{mode}.json").write_text(json.dumps(findings, indent=2))

        print(f"=== {mode.upper()} ===")
        print(f"  precision={metrics['precision']}  recall={metrics['recall']}  "
              f"f1={metrics['f1']}  FP-rate(benign)={metrics['false_positive_rate_benign']}")
        print(f"  TP={metrics['tp']} FP={metrics['fp']} FN={metrics['fn']} TN={metrics['tn']}")
        print(f"  reviewer invocations={metrics['reviewer_invocations']}  "
              f"candidates={metrics['candidate_findings']}  "
              f"rejected_by_verifier={metrics['rejected_by_verifier']}")
        print(f"  per-category recall: {per_category_recall(metrics)}\n")

    (out_dir / "metrics.json").write_text(json.dumps(all_metrics, indent=2))
    print(f"Wrote {out_dir}/findings_specialists.json, findings_generalist.json, metrics.json")


if __name__ == "__main__":
    main()
