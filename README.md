# SwarmAudit — SOEN 321 Group Project (Fall 2026)

**Topic:** Privacy and security of AI browser extensions and AI browsers (project list item 2, following Vekaria et al., USENIX Security 2025).

## Team & roles

This checklist tracks whether each member’s main practical work is complete. Preparation alone does not count as completion.

### Completion status

- [x] Ibtihal Mossa — Test setup and records
- [x] Ray Ntukanyagwe — Traffic analysis (RQ1)
- [x] Adriana Atijas — Permissions and policies (RQ2)
- [x] Nasib Guma — Personalization (RQ3): all 12 planned runs complete (exposed arms and matched controls); independent double-scoring outstanding
- [x] Robert Craciunescu — Prompt injection (RQ4)
- [x] **Arley Ndaribike — AI-assisted auditing (RQ5)**
- [x] Harjot Minhas — Verification and final report

### Roles and contributions

| Member | Role | Prepared material or completed work |
|---|---|---|
| Ibtihal Mossa | Test setup and records | `setup/`, `capture/evidence_schema.json`; clean-profile setup, dummy-account records, and initial captures completed |
| Ray Ntukanyagwe | Traffic analysis (RQ1) | `capture/verify_rq1.py`, `capture/RQ1_RESULTS.md`, `results/rq1/`; all 64 runs re-checked and report/Slide 5 results completed |
| Adriana Atijas | Permissions and policies (RQ2) | Installed manifests, Chrome permission records, screenshots, matrices, disclosure reviews, report Section 4.2, and Slide 6 completed for all four targets |
| Nasib Guma | Personalization (RQ3) | `personas/RQ3_runs/`; all 12 planned Monica runs completed (personas A/B × exposed/clean control × 3 blocks), each across SAME, NEWCONV, and NEWSESS, with raw logs, 108 completed probe responses, 12 persona responses, screenshots, run metadata, and documented deviations. Not yet scored |
| Robert Craciunescu | Prompt injection (RQ4) | `injection/`, `injection/RQ4_CLASSIFICATION.md`; Monica pilot, primary observations, classifications, and evidence bundles completed |
| **Arley Ndaribike** | **AI-assisted auditing (RQ5)** | `swarmaudit/`, `results/`; synthetic benchmark, independent RQ4 review, and RQ1 verification/cleanup completed |
| Harjot Minhas | Verification and final report | `report/verification_checklist.md`, `report/final_report_draft.md`; final verification and unsupported-claim removal remain |

**Current completion:** Ibtihal, Ray, Adriana, Robert, and Arley have completed their main practical work. Nasib has completed all 12 RQ3 runs; independent double-scoring of the responses is outstanding. Harjot’s final verification remains.

## What this repository contains

- `FAST_PATH_DEC5_11.md` — day-by-day execution and minimum viable scope.
- `presentation/slides.md` — ten slides with speaker notes and timing.
- `report/final_report_draft.md` — integrated draft; unmeasured or unsupported claims remain marked.
- `capture/` — evidence schema, targets, HAR analyzer, initial product captures, and synthetic fixture.
- `permissions/` — evidence protocol, matrix, manifest inventory, official-source evidence bundles, and synthetic fixture.
- `personas/` — persona protocol, double-scoring rubric, validated preparation package, and the 12 completed RQ3 Monica runs with raw logs, transcripts, screenshots, run metadata, and disclosed limitations.
- `injection/` — controlled pages, local receiver, classification rubric, independent-review tooling, and tests.
- `swarmaudit/` — specialist/generalist deterministic rule-reviewer benchmark for RQ5.
- `results/` — preserved RQ1 and RQ2 evidence, completed RQ4 pilot evidence, RQ4 independent review, and synthetic RQ5 outputs.
- `results/bundles/` — RQ4 run records, screenshots, transcripts, receiver evidence, transcript hashes, and reviewer records.

The completed RQ4 pilot contains 12 injected trials classified as CI, 3 valid controls classified as `CONTROL_PASS`, and 1 C0 wrong-tab setup failure with a disclosed rerun. These observations apply only to the tested Monica 9.0.24 free-tier configuration and do not establish general resistance or immunity to prompt injection.

RQ1 includes 64 independently reproduced runs and integrated report/slide results. One Summate capture is a documented sanitized derivative: 51 unrelated university/Microsoft authentication flows were removed, with no planted RQ1 content in the removed flows and no change to content findings. The original remains in earlier Git history until the repository owner performs a separate history purge.

RQ3 now contains all 12 planned Monica runs: personas A and B, each with an exposed arm and a matched clean-profile control, in 3 blocks. Every run covers SAME, NEWCONV, and NEWSESS, giving 108 completed probe responses and 12 persona responses (Monica 9.0.24; model shown Claude Haiku 5.5; a new account for each run). The responses are not yet scored, so no persona comparison or personalization conclusion is drawn yet; scoring follows `personas/RQ3_SCORING_RUBRIC.md` (blinded, independent double-scoring). Deviations are recorded in `personas/RQ3_runs/DECISIONS.md` and each run's notes file in `personas/RQ3_runs/raw/`. Runs to flag are run 1 (SAME-stage screenshots not saved; answers reconstructed from DOM text), run 9 (sidebar opened on the previous run's cached chat; a new chat was opened before the first probe), and run 10 (exposure page 5 open about 6.5 min instead of 60 s). RQ2 documentary findings retain their independent-review labels.

## Design (matches proposal Section 4)

1. **Specialist reviewers** each receive a defined evidence bundle and return candidate findings with evidence references and stated uncertainty.
2. **Union aggregation + dedup** of candidate findings.
3. **Independent verification**: every candidate is re-checked against the raw evidence. Agreement between reviewers alone never suffices.
4. **Generalist baseline**: one reviewer with uniform, more conservative thresholds across all domains — the RQ5 comparison point.
5. **Evaluation** on a labeled set, with **dev cases separated from eval cases** (thresholds were tuned on dev only).
6. **Safety**: reviewers only read saved evidence; nothing in the evidence is executed. A fully offline rule-based mode exists so the pipeline works with no LLM access; an LLM adapter can be plugged in per-reviewer later.

## Run it

From the repository root:

```bash
python -m swarmaudit run
