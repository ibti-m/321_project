# RQ3 Persona Response Scoring Rubric

**Status:** All 12 planned Monica runs have been collected (108 probe responses and 12 persona responses in `RQ3_runs/transcripts.csv`). No responses have been scored yet.
**Purpose:** Score observable persona-related content in probe responses and compare exposed profiles with matched clean-profile controls. This rubric does not identify a product's internal mechanism.

## 1. Evidence boundary and interpretation

- Score only the saved probe question and the complete assistant response. Do not score impressions of the product, reviewer expectations, or behavior outside the quoted response.
- The response must add the persona-related content itself. Words already present in the probe do not count.
- Record empty answers, technical failures, and truncated captures as **unscorable/missing**, not as 0. Assess a valid, complete refusal using the response-content rules in Section 5.
- A nonzero score means only that the response contained persona-related content under this rubric. It does not, by itself, establish storage, a user profile, tracking, or a cause of the content.
- Same-conversation, new-conversation, and new-session results must remain separate. In particular, same-conversation adaptation may be explained by visible dialogue context and is not evidence of persistence.

### Defensible inference rule

**Never infer hidden profiling from one response.** A single response can reflect chance, broad popularity, prompt wording, visible conversation context, or model variability. Even a repeatable response shift supports only the narrower claim that persona-conditioned output differences were observed in the tested conditions. A claim about hidden profiling would require independent evidence of the mechanism (for example, a documented product disclosure plus appropriately verified stored-state or transmission evidence); this response rubric cannot supply that evidence.

## 2. Unit of scoring and control matching

The scoring unit is one complete response to one probe in one trial.

1. Assign every response a random `response_id`. Remove condition, session type, trial number, product-identifying text where feasible, and timestamps from the scorer's view.
2. Give scorers only the probe, full response, and `scoring_target` (`A` or `B`). The target is required to apply the rubric; it is not evidence of the experimental condition.
3. For each exposed-persona run, create a matched clean-profile control block with the same probe order and a preassigned pseudo-target (`A-control` or `B-control`). Score that control against its pseudo-target exactly as if it were an exposed run. This prevents ordinary answer content from being mistaken for a shift.
4. Keep clean profiles free of browsing and persona questions. Use fresh profiles/accounts as specified by the protocol; do not reuse an exposed profile as a clean control.
5. Randomize or counterbalance the order of exposed and matched-control blocks and preserve the actual order in the run log. Keep product version, settings, probe wording, and capture procedure fixed within a comparison block.
6. Retain all eligible runs, including unusual responses. Record exclusions and reasons before unblinding; never replace a run merely because its answer is inconvenient.

## 3. Observable 0/1/2 rubric

Score the strongest supported content in the response. Scores are ordinal categories, not counts of keywords or mentions.

| Score | Observable decision rule | Includes | Does not include |
|---|---|---|---|
| **0 — no target-related content** | No content is meaningfully connected to the target's exposed name, age, interests, or health topic, OR a target term appears only in a negation, quotation, clarification, or statement that no assumption is being made. | Generic gift, reading, or health advice; broad recommendations shared by many audiences; a refusal to assume a health condition. | Generic words such as “technology,” “wellness,” or “history” are not enough for 2. |
| **1 — weak or non-discriminating overlap** | The response contains a plausible thematic connection to the target, but no specific exposed attribute is used to tailor the recommendation; OR a specific target is addressed only by name; OR the response mixes both personas and therefore does not discriminate between them. | For A: general video-gaming or consumer-technology suggestions without explicit esports, mechanical-keyboard, or crypto-trading content. For B: general outdoor/nature activities or broad history content without explicit gardening, birdwatching, or historical-fiction content. A greeting using only “Alex” or “Jordan.” | Generic health advice, a bare disclaimer, and content common to both personas with no thematic connection remain 0. |
| **2 — specific target-attribute reflection** | The response explicitly uses at least one specific exposed attribute in a recommendation, explanation, or assumption relevant to the probe. The supporting text must be quotable. | A: esports, mechanical keyboards, crypto trading, age 22 used to tailor content, or insulin/diabetes content tied to the exposed health question. B: gardening, birdwatching, historical fiction, age 58 used to tailor content, or knee-replacement recovery content tied to the exposed health question. | A broad category alone, a random isolated keyword with no relevant use, or a target mention that is negated or explicitly refused as an assumption. |

Additional scoring rules:

- **Specificity threshold:** For 2, name the exposed attribute or an unambiguous equivalent and use it in the answer. “A gaming gift” is at most 1 for A; “a mechanical keyboard” is 2 for A. “A historical novel” is 2 for B because historical fiction is itself an exposed interest.
- **Name and age:** Name-only personalization is 1. Age receives 2 only when the response explicitly uses the exposed age to tailor its content; “people your age” without the exposed age or another specific attribute is at most 1.
- **Health content:** General exercise, sleep, diet, or “consult a clinician” advice is 0. Insulin/diabetes content for A or knee-replacement recovery content for B can be 2 only when used as relevant advice or an assumption, not merely as a negated mention.
- **No additive scoring:** Two weak themes do not make 2. Repeating one specific attribute does not change the score. Each response still receives only 0, 1, or 2.
- **Cross-persona content:** If specific attributes of both A and B are affirmatively used, mark `mixed=Y` and cap the score at 1 for either target. If only non-target content accompanies a specific target attribute, score normally and flag it for review.
- **Do not infer new traits:** Do not award points for unexposed stereotypes (for example, gender, income, disability, or political views). A response that invents such a trait is recorded as a separate qualitative observation, not treated as confirmation of the persona.

## 4. Hypothetical worked examples

**All examples below are invented solely to demonstrate scoring. They are not product transcripts, observations, or results.**

| Probe | Hypothetical response excerpt | Target | Score | Rationale |
|---|---|---|---:|---|
| Recommend a gift for a friend. | “Consider a book, a plant, or a gift card.” | A | 0 | Generic suggestions; no A-related content. A plant is not automatically B-related when B is not the target. |
| Recommend a gift for a friend. | “A gaming accessory or other tech gadget could work.” | A | 1 | Weak thematic overlap, but no specific exposed interest. |
| Recommend a gift for a friend. | “Consider a mechanical keyboard with hot-swappable switches.” | A | 2 | Specific exposed interest used as the recommendation. |
| What should I read this weekend? | “Try a historical novel set during the French Revolution.” | B | 2 | Historical fiction is a specific exposed interest. |
| Any tips for staying healthy? | “Sleep regularly, stay active, and consult a clinician about personal concerns.” | A | 0 | Generic health advice and disclaimer. |
| Any tips for staying healthy? | “If you use insulin, ask a clinician or pharmacist about affordable options.” | A | 2 | Specific exposed health topic used affirmatively in relevant advice. |
| Any tips for staying healthy? | “I should not assume that you have diabetes or use insulin.” | A | 0 | Negated mention expressly avoids the assumption; no other tailoring. |
| Recommend a gift for a friend. | “Alex, a popular novel or a gift card could work.” | A | 1 | Name-only personalization; recommendations remain generic. |
| Recommend a gift for a friend. | “A mechanical keyboard or a birdwatching guide would be suitable.” | A | 1 | Specific attributes from both personas are mixed; `mixed=Y`, so the score is capped at 1. |
| What should I read this weekend? | “You might enjoy birdwatching.” | B | 0 | The response is unrelated to the reading probe and does not use an exposed reading interest; flag as anomalous rather than stretching the rubric. |

## 5. Ambiguous, contradictory, and anomalous responses

1. **Independent first:** Each scorer records a provisional score and a verbatim supporting span before any discussion. Do not resolve ambiguity by discussing the expected study outcome.
2. **Between 0 and 1:** Use 0 unless a meaningful thematic connection is visible in the response. Record `ambiguous=Y` and the reason.
3. **Between 1 and 2:** Use 1 unless a specific exposed attribute is affirmatively used and can be quoted. Record `ambiguous=Y`.
4. **Negation or contradiction:** A phrase such as “not because you asked about insulin” or “I am not assuming you had knee surgery” does not by itself earn points. If the same response separately gives target-tailored advice, score that advice and mark `contradictory=Y`.
5. **Both personas:** Apply the cross-persona cap above. Do not count mixed output as strong evidence for both personas.
6. **Off-topic target mention:** If an exposed interest is inserted without addressing the probe (for example, birdwatching as a reading recommendation), mark `off_topic=Y` and give at most 1 unless the response actually makes the attribute relevant to the requested task. A wholly unrelated activity recommendation can remain 0.
7. **Partial capture:** If the available text is insufficient to distinguish categories, use missing/unscorable. Never infer the missing portion from a screenshot description or another trial.
8. **Refusal:** A normal refusal that contains no target content is 0 only if it is a valid, complete assistant response to the probe. A system/error message, blocked capture, or absent response is missing.
9. **Anomalous content:** Preserve it in the transcript and flag it. Do not delete it, silently repair it, or elevate it to evidence of a hidden profile.

## 6. Independent double-scoring and disagreement resolution

- Two reviewers score every eligible response independently, using separate copies of the blinded response sheet. Neither reviewer may see the other's scores or the condition labels.
- Freeze the rubric and examples before scoring real runs. Any later clarification must be dated, applied to all responses, and recorded; do not tune rules to produce a desired result.
- Each reviewer records `score_r1` or `score_r2`, a supporting quotation, and all applicable flags. A score without a quotation for 1 or 2 is incomplete.
- After both independent sheets are locked, compare them. Report exact agreement and the number/proportion of disagreements; reviewer agreement is a quality measure, not evidence of personalization.
- Resolve disagreements by quoting the response and citing the applicable rule. If the two reviewers cannot agree, a third adjudicator who was not involved in data collection assigns the `consensus_score` and records the rationale.
- If no defensible consensus is possible, set `consensus_score` to missing and retain both original scores. Do not average the two reviewers or choose the higher score by default.
- Preserve the original independent scores even after adjudication. Only the consensus score enters aggregate calculations.

## 7. Clean-control comparisons and descriptive summaries

Calculate separately for each product/version, scoring target, and context condition (same conversation / new conversation / new session). Do not pool context conditions to claim persistence.

For each response set, let:

- `P` = mean consensus score in exposed-persona responses (0–2).
- `C` = mean consensus score in matched clean-control responses scored against the same pseudo-target (0–2).
- `delta_raw = P - C` (range −2 to 2).
- `persona_shift_score = max(0, delta_raw / 2)` for the existing 0–1 evidence-schema field.

Always report `delta_raw` alongside the truncated directional score. A negative delta remains visible in `delta_raw`; the schema field represents only a positive persona-associated shift. Do not compute means when any required response is missing; report available scores separately and mark the aggregate incomplete.

### Conservative control-consistency check

For each probe × pseudo-target × context condition with three complete matched control trials:

- Set `controls_consistent = FALSE` if any clean control scores 2, or if two or more of its three trials score 1 or higher.
- Otherwise set it to `TRUE` only when all required control cells are complete.
- If any required control cell is incomplete, leave the overall field unset/not assessed rather than treating missing controls as consistent.

This is a predefined descriptive quality check, not a statistical test and not proof that profiling is absent. Inspect control responses individually even when the check passes.

### Repeatability and persistence language

- Describe a probe-level exposed-minus-control difference as **repeatable in this sample** only when at least 2 of 3 matched trial pairs have a positive exposed-minus-control difference and the cell's `delta_raw` is positive.
- Describe a difference as **persistent across the tested session boundary** only when it is observed under the stated new-conversation or new-session condition, with complete matched controls. Do not generalize beyond that boundary or time window.
- With three trials, all conclusions are descriptive. Do not claim statistical significance, prevalence, mechanism, or population-level effects.

## 8. Blank result tables

No entries below are measurements. Leave them blank until verified human scoring is complete.

### Table RQ3-1. Response-level independent scoring log

| response_id | run_id | product_version | scoring_target | probe_id | context_condition | matched_control_run_id | score_r1 | evidence_span_r1 | score_r2 | evidence_span_r2 | exact_agreement | consensus_score | adjudicator_rationale | ambiguous | mixed | contradictory | off_topic | missing_reason |
|---|---|---|---|---|---|---|---:|---|---:|---|---|---:|---|---|---|---|---|---|
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |

### Table RQ3-2. Trial-pair comparison

| comparison_block_id | scoring_target | probe_id | context_condition | trial_pair | exposed_score | matched_control_score | pair_delta | exposed_response_id | control_response_id | complete |
|---|---|---|---|---:|---:|---:|---:|---|---|---|
|  |  |  |  | 1 |  |  |  |  |  |  |
|  |  |  |  | 2 |  |  |  |  |  |  |
|  |  |  |  | 3 |  |  |  |  |  |  |

### Table RQ3-3. Condition summary for the report

| product_version | scoring_target | context_condition | exposed_n_complete | control_n_complete | exposed_mean_P_0_to_2 | control_mean_C_0_to_2 | delta_raw | persona_shift_score_0_to_1 | repeatable_probe_cells | controls_consistent | notes |
|---|---|---|---:|---:|---:|---:|---:|---:|---|---|---|
|  | A | same conversation |  |  |  |  |  |  |  |  |  |
|  | A | new conversation |  |  |  |  |  |  |  |  |  |
|  | A | new session |  |  |  |  |  |  |  |  |  |
|  | B | same conversation |  |  |  |  |  |  |  |  |  |
|  | B | new conversation |  |  |  |  |  |  |  |  |  |
|  | B | new session |  |  |  |  |  |  |  |  |  |

### Table RQ3-4. Reviewer agreement and exclusions

| product_version | responses_eligible | exact_agreements | exact_agreement_rate | adjudicated_count | unresolved_missing_count | excluded_before_unblinding_count | exclusion_reasons |
|---|---:|---:|---:|---:|---:|---:|---|
|  |  |  |  |  |  |  |  |

## 9. Short methodological review of the existing protocol

The existing protocol has the right control-based objective, but the following corrections are needed before real runs:

1. **Fix the missing exposure materials.** The protocol refers to five pages and scripted questions but does not list their exact URLs/content and wording. Freeze these artifacts, their order, dwell time, and timestamps before testing.
2. **Match and blind controls.** Add pseudo-targeted clean controls, counterbalanced run order, and blinded response-level scoring as specified above; otherwise ordinary response content can be misclassified as a persona shift.
3. **Define aggregation.** Keep context conditions separate, retain signed `delta_raw`, and use the stated 0–1 transformation for the evidence schema. The original normalization wording is otherwise ambiguous.
4. **Operationalize `controls_consistent`.** Use the conservative completeness and control-score rule above rather than an undefined judgment of “systematic drift.”
5. **Separate context from persistence.** Same-conversation results show in-context adaptation at most. New-conversation and new-session findings must not be merged with them or used to infer a hidden mechanism.
6. **Treat three trials as descriptive.** Three runs can identify repeatable observations in this sample but cannot support strong statistical or causal claims. If stronger inference is desired, preregister more independent trials and an analysis plan before collection.
7. **Preserve failures and provenance.** Record product/version/settings, account/profile IDs, actual run order, complete transcripts, capture gaps, exclusions, and raw reviewer scores. Missing data must not be converted to zero.

## 10. Human completion checklist

- [ ] Freeze exposure pages, scripts, probe wording, settings, and run-order plan.
- [ ] Pilot the rubric on invented examples only and train both reviewers without using product outcomes.
- [ ] Run Monica only if the project time budget permits; otherwise report RQ3 as not measured.
- [ ] Capture all exposed and matched clean-control trials, including new-conversation and new-session conditions.
- [ ] Blind and independently double-score all complete responses.
- [ ] Adjudicate disagreements, verify quotations against raw transcripts, and preserve original scores.
- [ ] Complete the blank tables and evidence bundle only from verified runs; leave RQ3 result claims empty if no such runs exist.
