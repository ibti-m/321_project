# RQ5 reproducibility and limitations

SOEN 321, Concordia University, Fall 2026

This guide reproduces the synthetic results in Section 5.5 and Appendix B of the final SwarmAudit report. The benchmark uses deterministic Python rule reviewers, version 0.1.0. It does not evaluate live LLM reviewers or establish the security of any tested product. The RQ5 supplement contains no traffic captures, browser profiles, or test-account records.

## Requirements and commands

Run from the repository root with Python 3.10 or later. No network, API key, or third-party package is required.

```bash
python -m swarmaudit run
python check_results.py
```

The first command writes `results/findings_specialists.json`, `results/findings_generalist.json`, and `results/metrics.json`. The second command writes `results/diagnostics.json`. The saved console outputs are in `original_output.txt` and `checks_output.txt`.

## Benchmark design

The generator creates 20 development cases with seed 11 and 50 evaluation cases with seed 42. Development and evaluation case IDs are disjoint, and thresholds were tuned only on development cases. The evaluation contains five positive and five benign cases in each of five categories. One call means one rule-function invocation, including early returns.

The original comparison evaluates:

- **Specialists:** five category-specific reviewers applied to every case.
- **Generalist:** one reviewer with uniform, more conservative thresholds across all categories.
- **Routed specialist:** only the reviewer matching the category supplied by the benchmark case.

All candidate findings pass through the same evidence verifier. Agreement among reviewers alone is not treated as verification.

## Verified results

| Approach | Issues found | False alarms | Reviewer calls |
|---|---:|---:|---:|
| Specialists | 25/25 | 0/25 | 250 |
| Generalist | 19/25 | 0/25 | 50 |
| Routed specialist | 25/25 | 0/25 | 50 |

The follow-up diagnostics also establish:

- Only 20 distinct evidence objects occur in the 50 evaluation cases.
- 34 evaluation rows match development evidence after IDs, split names, and labels are ignored.
- Across seeds 1000–1999, mean generalist recall is 73.69%, with a range of 60%–96%.
- Routed and full specialist decisions match for every tested seed.

These values were independently regenerated on December 18, 2026 using the two commands above.

## Interpretation and limitations

1. The original specialist/generalist comparison changes both reviewer rules and call count. Its recall difference must not be attributed solely to specialization or reviewer diversity.
2. Known-category routing retains the specialist predictions while saving 200 of 250 calls on the seed-42 evaluation.
3. The benchmark supplies the correct category in advance. Accuracy, cost, and error recovery for routing real unlabeled evidence remain untested.
4. Repeated evidence and development/evaluation overlap limit generalization. Separate case IDs alone do not establish independent evidence.
5. Seed sensitivity shows that the single seed-42 result is not a stable performance guarantee.
6. Counts depend on the synthetic definitions in `swarmaudit/fixtures.py` and `swarmaudit/reviewers.py`. They do not measure language-model performance or live-product security.
7. These synthetic results must remain separate from real RQ1–RQ4 product measurements.

## AI assistance disclosure

AI tools assisted with code scaffolding, report drafting, and the supplementary diagnostic analysis. Team members regenerated the outputs and checked the report claims against the saved code and results. The follow-up `check_results.py` analysis was prepared with ChatGPT and independently rerun during final verification.
