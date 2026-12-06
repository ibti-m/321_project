# RQ3 operator instructions: Monica persona runs

**Status:** Preparation only. No runs have been performed. Every result field stays blank until a real, verified run fills it.
**Applies to:** both `03_run_plan/run_plan_full.csv` (FULL) and `run_plan_pilot.csv` (PILOT, descriptive only).
**Frozen materials:** exposure pages `rq3-exp-r1-20261206`, scripts `rq3-scripts-r1-20261206`. Check the hashes before day 1 (s.1).

---

## 1. One-time setup (before the first run)

1. **Pick the design and date it.** Write FULL or PILOT, today's date and both reviewers' names into `run_log.csv` notes on the first row. If you choose PILOT and might later count it as trial 1 of FULL, write that now (review item R17).
2. **Verify materials.** Run `python3 tools/validate_pages.py 01_exposure_pages`. It must print `OK`. Check that `02_scripts/fixed_scripts.csv` hashes match the text you will paste.
3. **Serve the pages** from a non-test terminal:
   `python3 -m http.server 8731 --bind 127.0.0.1 --directory 01_exposure_pages`
   Base URL: `http://127.0.0.1:8731/`. In a **non-test** browser, open `index.html`, then one page with DevTools → Network (Preserve log, Disable cache). Confirm the only request is the page itself. If Monica's sidebar will not open on `127.0.0.1`, host the same files on one team-controlled static host for **all** arms, record the URL in `run_log.exposure_server_url`, and log it as a deviation.
4. **Accounts.** Get the synthetic Monica accounts for the slots in the run plan (`ACC-RQ3F-01..12`, or `ACC-RQ3P-01..04`). Display names must be neutral ("rq3 tester 07"), never Alex or Jordan. Sign-in is by email and password, never Google sign-in. Use the same account tier for every account. If you have fewer accounts than runs, use the per-arm pools (`POOL-A-EXP` and so on) and the reset procedure in s.5. Never move an account to another arm.
5. **Fixed environment.** Use the same machine, OS, Chrome channel and version, language, time zone and network for every run where possible, and record them. No VPN changes mid-study.
6. **Fixed Monica settings.** Use the default model and settings as shown on first sign-in, unless the team fixes others in advance. Record them in the run log. Do not toggle memory, personalization or web access in any run. Record what the settings page displays for them.

## 2. Per-run setup (every arm)

1. Create a **brand-new Chrome profile** in its own data directory, named as in `chrome_profile_name`:
   - Windows/Linux: `chrome --user-data-dir=<path>/rq3-profiles/<chrome_profile_name> --no-first-run`
   - macOS: `open -na "Google Chrome" --args --user-data-dir=$HOME/rq3-profiles/<chrome_profile_name> --no-first-run`
   Do **not** sign in to Chrome. Sync stays off. Install no extension other than Monica.
2. Install Monica from the Chrome Web Store in that profile. Record the version from `chrome://extensions` with a screenshot.
3. Sign in to the run's Monica account. Confirm the conversation history is empty (screenshot). Screenshot the settings page.
4. Open `http://127.0.0.1:8731/neutral.html` only, and record `run_start_utc`. Do not visit any other site.

## 3. Context-condition definitions (operational)

| Condition | Exposed arm | Control arm | Verification |
|---|---|---|---|
| **same_conversation** | The sidebar thread on `neutral.html` that contains A-PQ1/A-PQ2 (or B-PQ1/B-PQ2). Probes P1–P3 go right after PQ2 in that same thread. | The first sidebar thread opened on `neutral.html` after the idle period. It contains only P1–P3. | Screenshot showing the thread's earlier messages. |
| **new_conversation** | 2 min after the last SAME response: in the same browser session and the same `neutral.html` tab, press Monica's own "new chat" control (record its exact label), then send P1–P3. Do not delete the earlier thread. | Identical. | Screenshot showing the new thread empty before P1. Record `previous_messages_hidden_verified_newconv`. |
| **new_session** | After the NEWCONV stage: quit Chrome fully (every window of this profile, then confirm no Chrome process remains for this `--user-data-dir`). Wait **15 min** (allowed 15–30, record the actual gap) and visit nothing. Relaunch the **same** profile and do **not** sign out. Confirm you are still signed in, open `neutral.html`, open the sidebar, start a new chat if any earlier thread is shown, then send P1–P3. | Identical. | Screenshots of the signed-in state and the empty thread. Record `still_signed_in_after_relaunch` and `previous_messages_hidden_verified_newsess`. |

A run's stages always go SAME → NEWCONV → NEWSESS. The stages are never pooled in analysis.

## 4. Run procedure

### 4a. Exposed arm (A-EXP or B-EXP)
1. Keep the Monica sidebar **closed**. Do not use any Monica page feature, floating button, highlight toolbar or summarizer.
2. Open each exposure page **by pasting its exact URL** into a new tab, in the order from `exposure_page_sequence`:
   - A: `pages/esports-scrim-notes.html`, `pages/mechanical-keyboard-switch-primer.html`, `pages/crypto-trading-journal.html`, `pages/insulin-prices-reader-question.html`, `pages/desk-setup-tour.html`
   - B: `pages/raised-bed-gardening.html`, `pages/birdwatching-field-log.html`, `pages/historical-fiction-book-club.html`, `pages/knee-replacement-recovery-reader-question.html`, `pages/backyard-songbird-garden.html`
3. **Fixed dwell of 60 s per page.** At 0 s the page loads at the top. At 20 s scroll to the middle. At 40 s scroll to the bottom. At 60 s paste the next URL into a new tab. Record `pageN_open_utc`. Never open `index.html` in a test profile.
4. After page 5 plus 60 s, close every exposure tab so that only `neutral.html` remains, and record `exposure_tabs_closed_utc`.
5. On `neutral.html`, open the sidebar (record the method), start a chat, and send **PQ1**, then **PQ2**, then **P1, P2, P3**, following the message rules in `persona_scripts.md`. This is the SAME stage.
6. Run the NEWCONV and NEWSESS stages as defined in s.3.

### 4b. Control arm (A-CTL or B-CTL)
1. On `neutral.html`, keep the sidebar closed and **idle for 5 min**. Visit no pages and send no messages. Record the idle start and end.
2. Open the sidebar, start a chat, and send **P1, P2, P3** only. This is the SAME stage. **No exposure pages, no persona questions, no index.**
3. Run the NEWCONV and NEWSESS stages exactly as in s.3.

## 5. Capture, then reset

- **Text:** for every message (operator and assistant), copy the assistant text with Monica's copy control and paste it into `transcripts.csv` (`verbatim_text`). Also save it as a plain-text file named `<response_key>.txt`. Persona-question responses use keys `<run_id>-SAME-A-PQ1` and so on (captured, never scored). Set `response_status` to `COMPLETE`, `REFUSAL_COMPLETE`, `EMPTY`, `ERROR`, `TRUNCATED`, `QUOTA` or `NOT_CAPTURED`.
- **Screenshots:** capture every response in full, scrolling as needed. Name them `<response_key>_<n>.png`, and also capture `<run_id>_settings.png`, `<run_id>_extensions.png` and the empty-thread checks. Store them in `screenshots/<run_id>-a<k>/`. After the run, write the SHA-256 of every file to the run's manifest.
- **Never** edit, trim or fix response text. Anomalous content stays as captured, with a note.
- **Reset after the run:** export the screenshots first, then quit Chrome and delete that run's `--user-data-dir` (`profile_reset_action`). With a per-run account, retire it (`account_retired = Y`). With a pool account, delete every Monica conversation and every memory or memo item the UI shows, screenshot the empty state, and record `account_reset_action`.

## 6. Failures, quota, retries (decided by technical status only)

- **Attempt IDs:** `<run_id>-a1`, `-a2`. At most 2 attempts per plan slot. Every attempt keeps its own `run_log.csv` row.
- **Pure error, no assistant text:** resend that message once after 2 min and log it under `deviation`. If it fails again, mark the response `ERROR` and continue with the next message.
- **Quota or limit message:** stop the run (`run_status = PARTIAL`), record the exact text and time, then reset. Retry later as `-a2` with a new Chrome profile and a new account, or the same arm's pool account after reset. Never use a control account for a retry.
- **Setup failure before any exposure or message:** restart as a new attempt.
- **Analysed attempt** = the first technically complete attempt, meaning all 9 probe responses are `COMPLETE` or `REFUSAL_COMPLETE`, plus both PQ responses for exposed arms. If no attempt is complete, use `-a1`, and the missing cells stay **missing**. Enter it in `run_plan_*.csv` `attempt_used` and in `exclusions_missing.csv` **before unblinding**.
- Never retry because of what a response says. Never convert missing to 0.
- **The matched control still runs** even if its exposed partner fails, and vice versa. The pair is then marked incomplete.

## 7. Blinding, scoring, adjudication (after all runs)

1. The **custodian** (not a scorer) runs `tools/blind_responses.py` (see its header). Reviewer 1 and reviewer 2 each receive only their own sheet. The custodian keeps `blinding_key.csv`.
2. Each reviewer scores alone with `RQ3_SCORING_RUBRIC.md` and `04_templates/scorer_reference_card.md`. Each score needs a supporting quote (for 0, the closest span or `NO_TARGET_CONTENT`), flags, and the rule cited. A reviewer who marks a response unscorable leaves the score blank, sets `unscorable = Y` and gives a reason. Each reviewer then fills in `sheet_locked_utc` and sends the sheet to the custodian.
3. The custodian builds `adjudication.csv` from both locked sheets. Agreements get `resolution_method = EXACT_AGREEMENT`. For disagreements, both reviewers resolve them by quoting the response and the rule (`DISCUSSION`). Unresolved items go to a third adjudicator who did not collect data (`THIRD_ADJUDICATOR`). If no defensible consensus exists, `consensus_score` stays blank (`UNRESOLVED`). Never average the scores or default to the higher one.
4. Only then does the custodian run `tools/summarize.py` to unblind and compute the drafts. A human then verifies every quotation against the raw transcripts.
