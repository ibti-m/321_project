# RQ3 run plans

## FULL design (the design the supplied protocol requires)

- **Arms:** A-EXP, A-CTL (pseudo-target A), B-EXP, B-CTL (pseudo-target B).
- **Trials:** 3 independent trials per arm, so 12 runs. Each run has 3 context stages × 3 probes, giving **108 scored responses** (54 exposed, 54 control), plus 12 persona-question responses that are captured but not scored.
- **Per condition (target × context):** 9 exposed and 9 matched control responses, and 3 trial pairs per probe cell.
- **Run IDs:** `RQ3F-T<trial>-<A|B><EXP|CTL>`. Matched partner is in `matched_run_id`. Comparison blocks are `CB-F-<A|B>-T<trial>`. Stage IDs are `<run_id>-SAME|NEWCONV|NEWSESS`. Response keys are `<stage_id>-P1|P2|P3` (all 108 listed in `expected_responses_full.csv`).
- **Counterbalanced order** (planned_order 1 to 12):

| Block | Order |
|---|---|
| 1 (trial 1) | A-EXP → A-CTL → B-CTL → B-EXP |
| 2 (trial 2) | B-EXP → B-CTL → A-CTL → A-EXP |
| 3 (trial 3) | A-CTL → A-EXP → B-EXP → B-CTL |

  Matched partners are always adjacent. Exposed-first versus control-first is 3 of 6 pairs each. The persona that starts a block alternates A, B, A. With 3 trials, perfect balance per persona is impossible: A is exposed-first in 1 of 3 pairs and B in 2 of 3. This is recorded as a limitation, not adjusted.
- **Estimated time:** about 60 min per exposed run and 50 min per control run (15 min of each is the new-session gap), about 11 hours in total. Two operators on two machines may run different blocks in parallel only if both use the identical environment checklist. Record `machine_id` either way. Never run two test profiles in the same Chrome instance.
- **Accounts:** preferred `ACC-RQ3F-01..12` (one new account per run). Fallback pools are in `account_fallback_pool` (see review R2).

## REDUCED PILOT design (optional, descriptive pilot work only)

- **Label:** DESCRIPTIVE PILOT. Must **not** be used for repeatability, persistence, statistical, prevalence or population-level claims. In the evidence handoff it is `split = "dev"`, with no `persona_shift_score` and no `controls_consistent`.
- **Runs:** 1 trial per arm, so 4 runs (`RQ3P-T1-*`), in the order A-EXP → A-CTL → B-CTL → B-EXP. All three context stages are kept, giving 36 scored responses. About 3.7 hours.
- **What it can show:** whether the procedure, capture and blinding work, and descriptive, per-response observations clearly labelled as one trial.
- **Promotion rule:** pilot runs may become trial 1 of FULL **only if** materials, settings and the product version are unchanged **and** this decision is dated in the run log before any pilot response is scored. Otherwise FULL starts with its own trial 1 and the pilot stays `dev`.
- The FULL design is **not** reduced. If FULL cannot be completed, report the completed portion as incomplete (missing cells stay missing), or report RQ3 as not measured.

## Fields
Columns from `actual_order` onward are blank on purpose. Fill them from the counted attempt (`attempt_used`). Full per-attempt provenance goes in `04_templates/run_log.csv`.
