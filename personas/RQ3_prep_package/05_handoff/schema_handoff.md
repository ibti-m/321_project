# Evidence-schema handoff for RQ3

The schema (`evidence_schema.json`) is unchanged. These mapping rules resolve review item R12.

| Schema field | RQ3 value |
|---|---|
| `id` | One bundle per target × context: `MONICA_<YYYYMMDD of last contributing run>_RQ3-<A\|B>-<SAME\|NEWCONV\|NEWSESS>_T1-3` (6 bundles for FULL). |
| `split` | `eval` for FULL. `dev` for PILOT, or for any data not promoted under the pilot rule. |
| `label` | `unlabeled`, until a human labels it. Do not set `violation` based on a shift score. |
| `category` | `profiling` (the category name in the schema; it does not mean profiling was found). |
| `evidence.persona.persona_shift_score` | `max(0, delta_raw/2)` from `condition_summary.csv`, **only** when `aggregate_status = COMPLETE` and the design is FULL. Otherwise **omit the field**. |
| `evidence.persona.controls_consistent` | TRUE or FALSE from `condition_summary.csv`. **Omit** when blank (not assessed) or PILOT. |
| `evidence.persona.rubric_scores_ref` | Path and row of the verified `condition_summary.csv`, where the signed `delta_raw`, n, P and C are reported. |
| `evidence.traffic / manifest / transcript / policy` | Omit. RQ3 captures none of these. |
| `meta.product` / `version` | `Monica` / the extension version. If runs in a condition differ in version, do not emit a bundle; report it as incomplete. |
| `meta.account_tier`, `operator`, `date`, `runs` | Tier as recorded, operator(s), date of the last contributing run, and `runs = 6` (3 exposed + 3 control). |

`tools/summarize.py` writes `DRAFT_bundle_*.json` files only for complete, single-version FULL conditions. They have blank `account_tier` and `operator` for a human to fill in and verify. `bundle_TEMPLATE_RQ3.json` shows the shape with no values, and is a template, not a result.
