# SwarmAudit — SOEN 321 Group Project (Fall 2026)

**Topic:** Privacy and security of AI browser extensions and AI browsers (project list item 2, following Vekaria et al., USENIX Security 2025).

## Team & roles (from proposal Section 5)

| Member | Role (RQ) | Status |
|---|---|---|
| Member 1 | Test setup and records | not started |
| Ray Ntukanyagwe | Data collection (RQ1) | not started |
| Adriana Atijas | Permissions and privacy policies (RQ2) | not started |
| Nasib Guma | Personalization (RQ3) | not started |
| Robert Craciunescu | Prompt injection incl. encoded variants (RQ4) | not started |
| **Arley Ndaribike** | **AI-assisted auditing (RQ5) — this package** | **prototype running** |
| Member 7 | Verification and final report | not started |

## What this repository contains

```
swarmaudit_project/
├── README.md                  ← this file
├── swarmaudit/                ← the audit pipeline (RQ5 work package)
│   ├── __main__.py            ← CLI: python -m swarmaudit run
│   ├── fixtures.py            ← synthetic labeled benchmark (dev/eval split)
│   ├── reviewers.py           ← specialist reviewers + generalist baseline
│   ├── pipeline.py            ← union aggregation + independent verification
│   └── evaluate.py            ← precision / recall / FP rate / cost
├── results/                   ← generated findings + metrics (after a run)
└── ../simulations.py          ← preliminary Monte Carlo studies (proposal Sec. 4)
```

## Design (matches proposal Section 4)

1. **Specialist reviewers** each receive a defined evidence bundle and return
   candidate findings with evidence references and stated uncertainty.
2. **Union aggregation + dedup** of candidate findings.
3. **Independent verification**: every candidate is re-checked against the raw
   evidence. Agreement between reviewers alone never suffices.
4. **Generalist baseline**: one reviewer with uniform, more conservative
   thresholds across all domains — the RQ5 comparison point.
5. **Evaluation** on a labeled set, with **dev cases separated from eval cases**
   (thresholds were tuned on dev only).
6. **Safety**: reviewers only read saved evidence; nothing in the evidence is
   executed. A fully offline rule-based mode exists so the pipeline works with
   no LLM access; an LLM adapter can be plugged in per-reviewer later.

## Run it

```bash
cd swarmaudit_project
python -m swarmaudit run          # offline mode, no API keys needed
```

Outputs: `results/findings.json`, `results/metrics.json`, and a console summary
comparing the specialist pipeline vs. the generalist baseline.

## Next steps

- [ ] Member 1: replace synthetic fixtures with real captured evidence bundles
      (same JSON schema — see `swarmaudit/fixtures.py` for the format).
- [ ] Arley: add optional LLM-backed reviewers behind the same interface;
      document model, settings, and cost per run.
- [ ] All: labeled real cases get appended to the eval set; dev/eval separation
      must be preserved.
- [ ] Member 7: verification reports land in `results/findings.json` for the
      final report tables.

## Academic integrity

AI tools assisted with drafting and code scaffolding (disclosed in the proposal).
All experimental findings in the final report will be verified against primary
evidence by team members. No real user data: synthetic accounts and markers only.
