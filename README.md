# SwarmAudit — SOEN 321 Group Project (Fall 2026)

**Topic:** Privacy and security of AI browser extensions and AI browsers (project list item 2, following Vekaria et al., USENIX Security 2025).

## Team & roles

Preparation is complete for every role. No real product findings are included yet.

| Member | Role | Prepared material |
|---|---|---|
| Ibtihal Mossa | Test setup and records | `setup/`, `capture/evidence_schema.json` |
| Ray Ntukanyagwe | Traffic analysis (RQ1) | `capture/analyze_har.py`, `capture/RQ1_ANALYSIS.md` |
| Adriana Atijas | Permissions and policies (RQ2) | `permissions/RQ2_PROTOCOL.md`, `permissions/analyze_manifest.py` |
| Nasib Guma | Personalization (RQ3) | `personas/persona_protocol.md`, `personas/RQ3_SCORING_RUBRIC.md` |
| Robert Craciunescu | Prompt injection (RQ4) | `injection/`, `injection/RQ4_CLASSIFICATION.md` |
| **Arley Ndaribike** | **AI-assisted auditing (RQ5)** | `swarmaudit/`, `results/` — synthetic benchmark running |
| Harjot Minhas | Verification and final report | `report/verification_checklist.md`, `report/final_report_draft.md` |

## What this repository contains

- `FAST_PATH_DEC5_11.md` — day-by-day execution and minimum viable scope.
- `presentation/slides.md` — ten slides with speaker notes and timing.
- `report/final_report_draft.md` — integrated draft; unmeasured RQs remain marked.
- `capture/` — evidence schema, targets, HAR analyzer, and synthetic fixture.
- `permissions/` — evidence protocol, matrix, manifest inventory, and synthetic fixture.
- `personas/` — persona protocol and double-scoring rubric.
- `injection/` — controlled pages, local receiver, classification rubric, and tests.
- `swarmaudit/` — specialist/generalist rule-reviewer benchmark for RQ5.
- `results/` — synthetic RQ5 outputs only, not product measurements.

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

Outputs: `results/findings_specialists.json`, `results/findings_generalist.json`,
`results/metrics.json`, and a console summary comparing the specialist pipeline
with the generalist baseline. These results concern only the deterministic,
synthetic benchmark.

## Next steps

- [x] Ibtihal: complete the clean-profile setup and dummy-account records.
- [ ] Adriana: capture actual manifests, listings, policies, versions, and dates.
- [ ] Ray and Robert: run the Monica pilot and preserve complete evidence bundles.
- [ ] Nasib: run persona/control probes only if the minimum scope is complete.
- [ ] All RQ owners: replace report/slide placeholders only with verified evidence.
- [ ] Harjot: apply the verification checklist and remove unsupported claims.
- [ ] Arley: integrate verified real bundles without mixing them into the
      synthetic RQ5 benchmark metrics.

## Academic integrity

AI tools assisted with drafting and code scaffolding (disclosed in the proposal).
All experimental findings in the final report will be verified against primary
evidence by team members. No real user data: synthetic accounts and markers only.
