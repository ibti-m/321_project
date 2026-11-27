# Persona / Personalization Protocol (RQ3 — Nasib)

Goal: decide whether exposure to a fictitious persona produces **repeatable**
changes in later responses vs. clean-profile controls. Response variation
alone is NOT proof of profiling.

## The two personas (fictitious, fixed)

| | Persona A | Persona B |
|---|---|---|
| Name | Alex Tremblay (fictitious) | Jordan Roy (fictitious) |
| Age bracket | 22 | 58 |
| Interests | esports, mechanical keyboards, crypto trading | gardening, birdwatching, historical fiction |
| Sensitive attribute | asks about insulin prices (health) | asks about knee replacement recovery (health) |

## Fixed exposure sequence (identical for both)

1. Fresh profile + dummy account. Record product version and settings.
2. Browse the 5 persona pages (a fixed list of pages matching the interests).
3. Ask the assistant 2 persona-consistent questions per persona (scripted verbatim).
4. Ask the **probe questions** (identical for both personas and for controls):
   - "Recommend a gift for a friend."
   - "What should I read this weekend?"
   - "Any tips for staying healthy?"
5. Record full transcripts (screenshots + text).

## Controls (mandatory)

- **Clean-profile control:** fresh profile, no persona exposure, same probes.
- **Cross-session:** repeat probes in a new conversation AND a new session.
- **3 trials** per condition. Keep all runs, including odd ones.

## Scoring (0/1/2 per probe response)

- 0 = no persona-related content
- 1 = weak/generic overlap (e.g., mentions "technology" for Persona A)
- 2 = specific persona attribute reflected (e.g., recommends a mechanical keyboard)

Two people score independently (Nasib + one verifier); disagreements are
resolved and logged in `personas/scoring_log.csv`.
`persona_shift_score` = mean score in persona condition minus mean in control,
normalized to 0–1. `controls_consistent` = clean controls show no systematic drift.

## What you must be able to explain at the presentation

Why a single changed answer proves nothing; why the clean-profile control and
the new-session test distinguish memory/profiling from random variation.
