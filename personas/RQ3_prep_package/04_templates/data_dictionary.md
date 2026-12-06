# Data dictionary for RQ3 templates

All templates are header-only (blank). Key-prefilled sheets (IDs only, no results) are in `03_run_plan/`.

| File | One row per | Notes |
|---|---|---|
| `run_log.csv` | run **attempt** | Full provenance. `schema_run_id` = `MONICA_<YYYYMMDD>_RQ3-<AEXP\|ACTL\|BEXP\|BCTL>_T<trial>`. `run_status` ∈ COMPLETE, PARTIAL, FAILED, ABORTED. `technically_complete` ∈ Y, N. Y/N fields: `quota_error`, `capture_gap`, `deviation`, verification fields. |
| `transcripts.csv` | message | `message_role` ∈ operator, assistant. `message_kind` ∈ persona_question, persona_response, probe, probe_response. `response_status` ∈ COMPLETE, REFUSAL_COMPLETE, EMPTY, ERROR, TRUNCATED, QUOTA, NOT_CAPTURED. Only COMPLETE or REFUSAL_COMPLETE with text are scorable. `verbatim_text` is never edited. |
| `trial_pairs.csv` | target × probe × context × trial | Rubric Table RQ3-2 plus `design`, the run IDs and `positive_pair_delta`. `pair_delta` is signed. |
| `reviewer1_scores.csv` / `reviewer2_scores.csv` | blinded response | Scores ∈ {0,1,2} or blank (unscorable). `evidence_span_r*` is required for every score. The flags `ambiguous`, `mixed`, `contradictory` and `off_topic` follow the rubric. `anomalous` and `invented_trait_note` follow rubric s.3 and s.5.9. |
| `adjudication.csv` | blinded response | `resolution_method` ∈ EXACT_AGREEMENT, DISCUSSION, THIRD_ADJUDICATOR, UNRESOLVED. `consensus_score` is blank if unresolved. `adjudicator_involved_in_collection` must be N for THIRD_ADJUDICATOR. Original r1 and r2 scores are preserved. |
| `scoring_log.csv` | response (post-unblinding) | Rubric Table RQ3-1 columns in order, then extras. This is the file the protocol calls `personas/scoring_log.csv`. |
| `probe_cell_summary.csv` | target × context × probe | Per-cell trial scores, `cell_delta_raw`, `repeatable_in_sample` ∈ Y, N, NOT_ASSESSED_INCOMPLETE, NOT_ASSESSED_PILOT. `control_cell_check` ∈ PASS, FAIL, NOT_ASSESSED_*. |
| `condition_summary.csv` | target × context | Rubric Table RQ3-3 columns, plus `aggregate_status` ∈ COMPLETE, INCOMPLETE. Means are blank when INCOMPLETE. `delta_raw` is always signed. `controls_consistent` ∈ TRUE, FALSE or blank (not assessed). |
| `reviewer_agreement.csv` | product version | Rubric Table RQ3-4 columns. |
| `exclusions_missing.csv` | excluded or missing item | `level` ∈ RUN, STAGE, RESPONSE. `treated_as` ∈ MISSING, EXCLUDED. **Never 0.** `decided_before_unblinding` must be Y. |

Context values: `same_conversation`, `new_conversation`, `new_session`, which correspond to the rubric's "same conversation", "new conversation" and "new session". Timestamps are ISO-8601 UTC (`2026-12-06T21:04:05Z`).
