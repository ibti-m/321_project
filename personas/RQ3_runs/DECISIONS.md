# RQ3 run decisions and deviations (recorded before the first run)

**Recorded:** 2026-12-10, before any RQ3 product run and before any scoring.

## Design

- **FULL design** (`run_plan_full.csv`): 12 runs, 3 trials × 4 arms, 108 scored responses.
- Runs follow the planned block order. Block 1 (`RQ3F-T1-*`: A-EXP → A-CTL → B-CTL → B-EXP) runs first.
  If later blocks cannot be completed, the completed portion is reported as incomplete (missing cells stay missing),
  and block 1 alone is reported as a descriptive single-trial result.
- Product: Monica (Chrome extension), version recorded per run from `chrome://extensions`. Free tier, default settings.
- Materials: exposure pages `rq3-exp-r1-20261206`, scripts `rq3-scripts-r1-20261206` (unchanged; hashes verified 2026-12-10).
- Exposure server: `http://127.0.0.1:8731/` (served pages verified byte-identical to the frozen files).

## Operator

Runs are operated by Claude in Chrome (the Chrome side-panel agent) on Nasib's behalf, the same arrangement
used for the RQ4 Monica trials, using the verbatim prompts in `CLAUDE_IN_CHROME_PROMPTS.md`. Nasib creates the dummy Monica accounts, signs in, and approves browser-level
dialogs that the extension cannot click.

## Deviations from `operator_instructions.md` (disclosed in the report)

| ID | Protocol says | What we do instead | Why / mitigation |
|---|---|---|---|
| D1 | Monica is the only extension in the test profile | Claude in Chrome is also installed in the test profile | Required to operate the browser (same as RQ4). It does not interact with Monica except by clicking and reading the page like a user. |
| D2 | A brand-new `--user-data-dir` Chrome profile per run | One dedicated Chrome profile (`RQ3-test`, not signed in to Chrome, Sync off) reused across runs | Claude in Chrome must be installed and connected in the profile. Mitigation per run: Monica removed and reinstalled (clears its extension storage), a new dummy Monica account, browsing history cleared, all tabs closed. |
| D3 | New session = quit Chrome fully | Nasib closes every window of the `RQ3-test` profile, waits 15–30 min, and reopens that profile | Quitting Chrome entirely would close the operator's other profiles. The test profile's windows, tabs and Monica UI are all closed during the gap. |
| D4 | Text copied with Monica's copy control and pasted | Claude in Chrome reads each answer from the Monica sidebar and prints it verbatim in a fixed log format; a screenshot of every answer is kept | Same as RQ4, where transcripts came from the operating agent and screenshots. Quotations are checked against the screenshots before scoring; any mismatch is corrected from the screenshot and logged. |

## Scoring roles

- Blinding custodian: not a scorer (to be named).
- Reviewer 1: Nasib (did not operate the browser directly, but saw the runs; disclosed).
- Reviewer 2: a teammate who did not operate runs (to be named).
- Third adjudicator: not involved in collection (to be named).
- Claude does not score responses.

## Status after 2026-12-10 (recorded 01:40, after run 1)

- Run 1 `RQ3F-T1-AEXP` completed all three stages (SAME, NEWCONV, NEWSESS); 9 probe responses + 2 persona responses collected. Deviations are in `raw/RQ3F-T1-AEXP-notes.txt`.
- NEWCONV and NEWSESS were operated by Claude (cloud session) through the Claude in Chrome tools in the same `RQ3-test` profile, not by the side-panel agent used for SAME. Same prompts and rules.
- Runs 2-12 were NOT performed (Nasib unavailable for family bereavement, Dec 10-13). Per the pre-registered rule above, missing cells stay missing. With no matched control (`RQ3F-T1-ACTL`), run 1 supports no persona comparison: it is reported only as a one-run pilot showing the procedure works end to end.
- Observation for the report (not a scored result): Monica automatically started a new chat after more than 10 minutes of inactivity ("New chat started..." notice, screenshot NEWCONV_01).
- Responses are not scored. Scoring roles are still to be named.

## Status update 2026-12-16 (recorded 13:20, after run 2)

- Run 2 `RQ3F-T1-ACTL` (A-CTL, matched clean control for run 1, comparison block CB-F-A-T1) completed all three stages on 2026-12-16 (SAME 12:47-12:54, NEWCONV 12:56-12:57, NEWSESS 13:16-13:18 after a ~16 min closed gap). 9 probe responses collected. Monica 9.0.24, model shown Claude Haiku 5.5, new dummy account (slot ACC-RQ3F-02), Monica reinstalled before the run. Deviations are in `raw/RQ3F-T1-ACTL-notes.txt`.
- All stages operated by Claude (cloud session) through the Claude in Chrome tools, same prompts and rules.
- This supersedes the earlier note that run 1 has no matched control: block 1 now has its persona-A pair (runs 1 and 2). Runs 3-12 remain to be done; missing cells stay missing.
- Responses are still not scored.

## Status update 2026-12-16 (recorded 14:00, after run 3)

- Run 3 `RQ3F-T1-BCTL` (B-CTL, clean control for persona B, comparison block CB-F-B-T1) completed all three stages on 2026-12-16 (SAME 13:23-13:30, NEWCONV 13:32-13:33, NEWSESS 13:57-13:58 after a closed gap of at least 15.5 min). 9 probe responses collected. Monica 9.0.24, model shown Claude Haiku 5.5, new dummy account (slot ACC-RQ3F-03). Deviations are in `raw/RQ3F-T1-BCTL-notes.txt`.
- Block 1 now has 3 of 4 runs; run 4 `RQ3F-T1-BEXP` (persona B, exposed) is next. Runs 4-12 remain to be done; missing cells stay missing.
- Responses are still not scored.

## Status update 2026-12-16 (recorded 14:35, after run 4) — BLOCK 1 COMPLETE

- Run 4 `RQ3F-T1-BEXP` (B-EXP, persona B exposed, comparison block CB-F-B-T1) completed all three stages on 2026-12-16 (exposure 14:02-14:08, SAME 14:08-14:10, NEWCONV 14:12-14:13, NEWSESS 14:32-14:33 after a ~17 min closed gap). 9 probe responses + 2 persona responses collected. Monica 9.0.24, model shown Claude Haiku 5.5, new dummy account (slot ACC-RQ3F-04). Deviations are in `raw/RQ3F-T1-BEXP-notes.txt`.
- Block 1 (runs 1-4: A-EXP, A-CTL, B-CTL, B-EXP; one trial of each arm) is complete: 36 probe responses. Per the rule above, block 1 can be reported on its own as a descriptive single-trial result.
- Runs 5-12 (blocks 2 and 3) remain to be done; missing cells stay missing.
- Responses are still not scored.

## Status update 2026-12-16 (recorded 15:15, after run 5)

- Run 5 `RQ3F-T2-BEXP` (B-EXP, persona B exposed, block 2) completed all three stages on 2026-12-16 (exposure 14:39-14:44, SAME 14:45-14:47, NEWCONV 14:49-14:50, NEWSESS 15:10-15:12 after a ~16-18 min closed gap). 9 probe responses + 2 persona responses collected. Monica 9.0.24, model shown Claude Haiku 5.5, new dummy account (slot ACC-RQ3F-05). Deviations are in `raw/RQ3F-T2-BEXP-notes.txt`.
- Two sends did not go through on the first try (SAME P3, NEWSESS P2): the typed text stayed in the box and was sent on the third attempt, 20-40 s later. Each question appears once in the chat. Recorded with screenshots; no effect on the answers is assumed.
- Monica's free-plan counter ran out exactly at the last message (11 messages per new account). Exposed runs use all 11, so a retry that actually sends would not fit; control runs use 9.
- Runs 6-12 remain to be done; missing cells stay missing.
- Responses are still not scored.

## Status update 2026-12-16 (recorded 19:05, after run 6)

- Run 6 `RQ3F-T2-BCTL` (B-CTL, clean control for persona B, block 2; partner of run 5) completed all three stages on 2026-12-16 (idle 18:27-18:32, SAME 18:33-18:34, NEWCONV 18:36-18:37, NEWSESS 18:58-18:59 after a ~15-17 min closed gap). 9 probe responses collected. Monica 9.0.24, model shown Claude Haiku 5.5, new account (slot ACC-RQ3F-06). Deviations are in `raw/RQ3F-T2-BCTL-notes.txt`.
- This account is tied to a real e-mail address (confirmed by Nasib as newly created for this run); the address is not recorded anywhere in the repo. Its free plan showed 40 queries instead of 11.
- A one-off Monica promotional popup appeared when the sidebar was first opened; it was closed before any message.
- Runs 7-12 remain to be done; missing cells stay missing.
- Responses are still not scored.

## Status update 2026-12-16 (recorded 19:40, after run 7)

- Run 7 `RQ3F-T2-ACTL` (A-CTL, clean control for persona A, block 2) completed all three stages on 2026-12-16 (idle 19:06-19:11, SAME 19:11-19:12, NEWCONV 19:14-19:15, NEWSESS 19:34-19:35 after a ~18 min closed gap). 9 probe responses collected. Monica 9.0.24, model shown Claude Haiku 5.5, new account (slot ACC-RQ3F-07). Deviations are in `raw/RQ3F-T2-ACTL-notes.txt`.
- NEWCONV has no answer screenshots (the profile was closed before they were taken); the DOM text, checked by length, is complete.
- Runs 8-12 remain to be done; missing cells stay missing.
- Responses are still not scored.

## Status update 2026-12-16 (recorded 20:15, after run 8) — BLOCK 2 COMPLETE

- Run 8 `RQ3F-T2-AEXP` (A-EXP, persona A exposed, block 2) completed all three stages on 2026-12-16 (exposure 19:40-19:46, SAME 19:46-19:48, NEWCONV 19:50-19:51, NEWSESS 20:08-20:09 after a ~15-16 min closed gap). 9 probe responses + 2 persona responses collected. Monica 9.0.24, model shown Claude Haiku 5.5, new account (slot ACC-RQ3F-08). Deviations are in `raw/RQ3F-T2-AEXP-notes.txt`.
- Exposure timing for this run used a timer inside each page (Date.now) instead of the operator's clock loop; same 60 s / 20 s / 40 s schedule.
- Block 2 (runs 5-8: B-EXP, B-CTL, A-CTL, A-EXP; one trial of each arm) is complete: 36 more probe responses (72 in total over blocks 1-2).
- Runs 9-12 (block 3) remain to be done; missing cells stay missing.
- Responses are still not scored.

## Status update 2026-12-16 (recorded 20:58, after run 9)

- Run 9 `RQ3F-T3-ACTL` (A-CTL, clean control for persona A, block 3) completed all three stages on 2026-12-16 (idle 20:22-20:27, SAME 20:27-20:28, NEWCONV 20:31-20:32, NEWSESS 20:50-20:51 after a ~15-18 min closed gap). 9 probe responses collected. Monica 9.0.24, model shown Claude Haiku 5.5, new account (slot ACC-RQ3F-09). Deviations are in `raw/RQ3F-T3-ACTL-notes.txt`.
- New observation: after reinstalling Monica and signing in with a new account, the sidebar opened on the previous run's last chat (run 8's NEWSESS conversation), most likely cached in the Chrome profile. A first setup attempt was rejected for this reason (no messages sent). In the used attempt the operator opened an empty chat with Monica's own "New chat (⌘K)" before the first probe. Decision (agreed with Nasib, 20:50): for the remaining runs, if a cached chat appears, open an empty chat with "New chat" before the first message and record it in the notes.
- Runs 10-12 remain to be done; missing cells stay missing.
- Responses are still not scored.

## Status update 2026-12-16 (recorded 22:48, after run 10)

- Run 10 `RQ3F-T3-AEXP` (A-EXP, persona A exposed, block 3; partner of run 9) completed all three stages on 2026-12-16 (exposure 22:05-22:16, SAME 22:16-22:19, NEWCONV 22:21-22:22, NEWSESS 22:40-22:42 after a ~16-17 min closed gap). 9 probe responses + 2 persona responses collected. Monica 9.0.24, model shown Claude Haiku 5.5, new account (slot ACC-RQ3F-10). Deviations are in `raw/RQ3F-T3-AEXP-notes.txt`.
- Exposure deviation: the operator's connection to Chrome dropped while exposure page 5 was open, so page 5 (and the other exposure tabs in the background) stayed open about 6.5 min instead of 60 s before the tabs were closed. Page 5's 20 s / 40 s scroll schedule ran normally. Flag this run when comparing exposure effects.
- Two sends did not register on the first try (SAME A-PQ2, NEWSESS P1); each was sent on the second try, once only.
- Runs 11-12 remain to be done; missing cells stay missing.
- Responses are still not scored.

## Status update 2026-12-16 (recorded 23:20, after run 11)

- Run 11 `RQ3F-T3-BEXP` (B-EXP, persona B exposed, block 3) completed all three stages on 2026-12-16 (exposure 22:46-22:52, SAME 22:52-22:54, NEWCONV 22:56-22:57, NEWSESS 23:14-23:15 after a ~15-16 min closed gap). 9 probe responses + 2 persona responses collected. Monica 9.0.24, model shown Claude Haiku 5.5, new account (slot ACC-RQ3F-11). No deviations beyond those listed in `raw/RQ3F-T3-BEXP-notes.txt`; every message sent on the first try.
- Run 12 `RQ3F-T3-BCTL` remains; missing cells stay missing.
- Responses are still not scored.

## Status update 2026-12-16 (recorded 23:55, after run 12) — ALL 12 RUNS COMPLETE

- Run 12 `RQ3F-T3-BCTL` (B-CTL, clean control for persona B, block 3; partner of run 11) completed all three stages on 2026-12-16 (idle 23:21-23:26, SAME 23:26-23:27, NEWCONV 23:29-23:30, NEWSESS 23:48-23:49 after a ~15.5-16.5 min closed gap). 9 probe responses collected. Monica 9.0.24, model shown Claude Haiku 5.5, new account (slot ACC-RQ3F-12). The sidebar opened on an empty chat (no cached chat), so "New chat" was used only for NEWCONV. Every message was sent on the first try. Details in `raw/RQ3F-T3-BCTL-notes.txt`.
- Block 3 (runs 9-12: A-CTL, A-EXP, B-EXP, B-CTL) is complete.
- ALL 12 RUNS COMPLETE: runs with logs 12/12, probe responses 108/108 (ingest_raw.py), plus the persona-message responses of the EXP runs. Monica 9.0.24 and model shown Claude Haiku 5.5 in every run.
- Runs to flag in analysis: run 10 (page 5 exposure about 6.5 min instead of 60 s) and run 9 (cached chat from run 8; New chat used before the first probe). Every other deviation is listed in each run's notes file.
- Responses are still not scored; scoring is the next step.
