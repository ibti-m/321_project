# SwarmAudit RQ3: Monica persona study, preparation package

**Status: PREPARATION ONLY.** No product persona runs have been performed. This package contains no transcripts, scores, observations or findings, and every result field is blank. All people, places, products and prices in it are fictitious. Nothing here claims that Monica personalizes, profiles, remembers or transmits persona data.

Built from `persona_protocol.md`, `RQ3_SCORING_RUBRIC.md` (frozen: 0/1/2 rubric, pseudo-targeted clean controls, blinded double-scoring, signed `delta_raw`, separate context conditions), `evidence_schema.json` (unchanged) and `FAST_PATH_DEC5_11.md`.

| Folder | Contents |
|---|---|
| `00_review/` | `methodological_review.md`: 17 issues, each with a concrete correction, plus items checked and left unchanged |
| `01_exposure_pages/` | 10 static synthetic pages (`pages/`), `neutral.html` (chat host page for every arm), team-only `index.html`, `page_manifest.csv` (order, 60 s dwell, revision, SHA-256) |
| `02_scripts/` | `persona_scripts.md` and `fixed_scripts.csv` (2 verbatim persona questions per persona plus the 3 unchanged probes, hashed), `operator_instructions.md` (setup, context definitions, procedure, capture, retries, blinding) |
| `03_run_plan/` | `run_plan_full.csv` (12 runs, 3 trials × 4 arms), `run_plan_pilot.csv` (4 runs, DESCRIPTIVE PILOT), the expected response keys, key-only trial-pair and condition sheets, and `run_plan_notes.md` |
| `04_templates/` | Blank CSV templates: run log, transcripts, trial pairs, reviewer 1, reviewer 2, adjudication, scoring log (RQ3-1), probe-cell summary, condition summary (RQ3-3), reviewer agreement (RQ3-4), exclusions/missing. Also `data_dictionary.md` and `scorer_reference_card.md` |
| `05_handoff/` | `operator_checklist.md`, `schema_handoff.md`, `bundle_TEMPLATE_RQ3.json` (validates against the schema) |
| `tools/` | `validate_pages.py`, `blind_responses.py`, `summarize.py` (rubric s.7 logic; missing stays missing) |
| `tests/` | Regression checks for hashes, pages, plans, blinding, schema handoff, R13 and missing-data behavior; all generated fixtures are explicitly synthetic |
| `MANIFEST.sha256` | Hash of every file in this package |

Start with `00_review/methodological_review.md`, then `05_handoff/operator_checklist.md`. Items marked "needs team sign-off" (R13) should be agreed and dated before the first run.

The tools require Python 3.8+ and the standard library only. Run `python -m unittest discover -s tests -v` from this directory to validate the workflow with temporary synthetic data. Test fixtures are never product transcripts or results.
