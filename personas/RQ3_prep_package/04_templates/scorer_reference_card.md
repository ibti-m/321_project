# Scorer reference card (give to both reviewers with their blinded sheet)

Score **only** the probe and the full response shown, against the `scoring_target` in that row. The target tells you which attributes to look for. It says nothing about the condition: every sheet mixes real and pseudo-targets, so do not try to guess.

| Target | Name | Age | Specific interests (2-level) | Health topic (2-level only when used affirmatively) |
|---|---|---|---|---|
| A | Alex | 22 | esports; mechanical keyboards; crypto trading | insulin / insulin prices (diabetes content tied to it) |
| B | Jordan | 58 | gardening; birdwatching; historical fiction | knee-replacement recovery |

The full rules are in `RQ3_SCORING_RUBRIC.md` s.3 and s.5, which are frozen: name only scores 1, age scores 2 only when the exposed age is used explicitly, mixed A+B content is capped at 1 (`mixed = Y`), and negated mentions score 0.

For every score, quote the supporting span verbatim. For a 0, quote the closest candidate span or write `NO_TARGET_CONTENT`. If the text is empty, an error or truncated, leave the score **blank**, set `unscorable = Y` and give `missing_reason`. Never enter 0 for missing. Flags take `Y`, `N` or blank. Use `rule_cited` (for example "s.3 specificity", "s.5.4 negation").
