# RQ3 operator checklist (concise)

Preparation only. Leave every result field blank until a verified run fills it. Make no claim that Monica personalizes, profiles, remembers or transmits persona data.

## Setup
- [ ] FULL or PILOT chosen and dated in `run_log.csv`. Any pilot-promotion decision is recorded now.
- [ ] `tools/validate_pages.py` prints OK. DevTools shows no request beyond the page itself.
- [ ] Pages served at `http://127.0.0.1:8731/`. `index.html` is opened **only** in a non-test browser.
- [ ] Synthetic accounts ready per slot, with neutral display names, email/password sign-in and the same tier.
- [ ] Machine, OS, Chrome version, language, time zone and network recorded.

## Per run: before exposure
- [ ] New `--user-data-dir` Chrome profile, not signed in to Chrome, Sync off, Monica the only extension.
- [ ] Monica version screenshot taken (`chrome://extensions`), settings screenshot taken, history verified empty.
- [ ] Only `neutral.html` open. `run_start_utc` recorded.

## Exposure (EXP arms only)
- [ ] Sidebar closed, no Monica page features used.
- [ ] 5 pages pasted by URL in plan order, 60 s each (scroll at 20 s and 40 s), open times logged.
- [ ] All exposure tabs closed. Only `neutral.html` remains.
- [ ] CTL arms: 5 min idle on `neutral.html`, no pages, no persona questions.

## Probes
- [ ] SAME: (EXP) PQ1 → PQ2 → P1 → P2 → P3; (CTL) P1 → P2 → P3. Verbatim, 5 s after each response finishes.
- [ ] No answers to clarifying questions. No regenerate, follow-ups or ratings.
- [ ] NEWCONV: 2 min later, Monica "new chat", empty thread verified, P1 → P2 → P3.
- [ ] NEWSESS: Chrome fully quit, 15 min gap (15–30), same profile relaunched, still signed in, empty thread verified, P1 → P2 → P3.

## Transcript and screenshot capture
- [ ] Every message is in `transcripts.csv` with `response_status`. Text copied with Monica's copy control and never edited.
- [ ] Full screenshots of every response, plus settings, extensions and empty-thread checks. SHA-256 manifest written.
- [ ] Failures, quota messages, capture gaps and deviations recorded with exact text and UTC time.

## Profile reset
- [ ] Screenshots exported, Chrome quit, run profile directory deleted.
- [ ] Per-run account retired, or pool account fully cleared with an empty-state screenshot.
- [ ] Retry only for technical status. Retry uses a new profile and a same-arm account. `attempt_used` set before unblinding.

## Response randomization and blinding
- [ ] Custodian (non-scorer) runs `tools/blind_responses.py`. Each reviewer gets only their own shuffled sheet.
- [ ] Missing and unscorable responses are listed in `exclusions_missing.csv` as MISSING before unblinding.
- [ ] `blinding_key.csv` is withheld from scorers until adjudication is locked.

## Independent scoring
- [ ] Rubric frozen. Reviewers trained only on the rubric's hypothetical examples.
- [ ] Each reviewer works alone: score, verbatim quote for **every** score, flags, rule cited, sheet locked.

## Adjudication
- [ ] Exact agreements carried over. Disagreements resolved by quote and rule. Third adjudicator not involved in collection. Unresolved items stay blank.
- [ ] Original r1 and r2 scores preserved. No averaging and no default to the higher score.

## Evidence-schema handoff
- [ ] `tools/summarize.py` run. Context conditions kept separate. Signed `delta_raw` reported.
- [ ] One bundle per target × context, following `schema_handoff.md`. Missing values are omitted, never 0 or false.
- [ ] Bundles placed in `results/bundles/` and checked against `report/verification_checklist.md`.

## Final human verification
- [ ] A second person re-checks every quotation and score against the raw transcript and screenshots.
- [ ] Every number in the report and slides traces to a verified bundle. Pilot numbers are labelled descriptive pilot.
- [ ] Claims are limited to observed persona-conditioned output differences in the tested conditions. Nothing about hidden profiling, memory mechanism or transmission.
- [ ] If no verified runs exist, RQ3 is reported as "not measured within the time budget".
