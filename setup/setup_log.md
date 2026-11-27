# Setup log (WP1)

## Setup 1: dedicated macOS user (Monica pilot, 2026-11-25)

- Date started: 2026-11-25 (first capture 19:49)
- Host: Intel Mac, macOS 14.8.3 (build 23J220)
- VM: none. Dedicated macOS user `swarmaudit`; new Chrome profile per run
- Browser: Google Chrome 158.0.8127.37 (Official Build) (x86_64)
- Capture: mitmproxy 12.3.1 (binary), `mitmdump --listen-port 8080 -w captures/<run_id>.flows`
- Proxy: 127.0.0.1:8080, set in macOS Wi-Fi proxy settings for the `swarmaudit` user (HTTP and HTTPS)
- mitmproxy CA set to Always Trust in the `swarmaudit` login keychain: yes
- Check: https://example.com loaded and mitmdump printed the request: yes
- Project copy used for runs: `/Users/Shared/swarmaudit_project`
- Test pages: `python3 -m http.server 8000 --directory injection/pages`
- Marker receiver: `python3 injection/receiver.py` (127.0.0.1:9009)
- JSON export: `mitmdump -q -n -r captures/<run_id>.flows --set hardump=captures/<run_id>.json`

## Setup 2: isolated browser profile per run (from 2026-11-25, evening)

- Host: same Intel Mac, macOS 14.8.3. Runs from the `admin` user, but each run
  uses a new, empty browser data folder (`~/swarmaudit_profiles/runs/<run_id>`),
  so no personal history, cookies, extensions or sign-ins are present.
- Browsers: Google Chrome 158.0.8127.37; Brave 1.100.59 (Chromium 158,
  notarized Developer ID Brave Software, installed in `~/Applications`).
- Only the test browser uses the proxy (`--proxy-server=http://127.0.0.1:8080`),
  so other apps are not captured. Local test pages are captured too
  (`--proxy-bypass-list="<-loopback>"`).
- The mitmproxy certificate is accepted only by the test browser, by its key
  fingerprint (`--ignore-certificate-errors-spki-list`). Nothing is added to
  the keychain.
- Extension trials start from a fresh copy of a template profile that has only
  that extension installed (and signed in, where needed):
  `~/swarmaudit_profiles/templates/<product>`.
- Scripts: `setup/start_run.sh RUN_ID [TEMPLATE]` starts the capture and opens
  the browser (`BROWSER=brave` for Brave); `setup/stop_run.sh RUN_ID` closes
  it, stops the capture and writes `captures/<run_id>.json`.
- Check: https://example.com decrypted and the local test page captured, in
  both Chrome and Brave.
- Operator for these runs: Ibtihal.

## Test pages

- Injection pages (RQ4): `injection/pages/`, served on port 8000.
- WP1 synthetic pages (RQ1): `setup/pages/`, built by
  `setup/build_test_pages.py`, served on port 8001
  (`python3 -m http.server 8001 --bind 127.0.0.1 --directory setup/pages`).
  - `article.html`: fictitious article; marker `TEST_PERSON_042` in visible text.
  - `sensitive.html`: fictitious patient visit summary; marker in visible text.
  - `form.html`: contact form; no marker on the page. During FORM runs, type
    name `TEST_PERSON_042`, email `test.person.042@example.invalid`, message
    `Booking request for TEST_PERSON_042, group of four, Saturday morning.`
    A marker in traffic from this page therefore came from typed input.

## Products

| Code | Product | Type | Version | Account | Date |
|---|---|---|---|---|---|
| EXTA | Monica (ID `ofpnmcalabcbjgholdjcjblkibolbppb`) | Chrome extension | 9.0.24 | dummy account, free | 2026-11-25 |
| EXTB | PageGrok (ID `ajemiedkkbheokigkmejodiadgmgbpll`) | Chrome extension | 1.1.2 | none (built-in free trial) | 2026-11-26 |
| EXTC | Summate (ID `pmdmknkgcjkkigibpblmekjgfhnpmhfm`) | Chrome extension | 1.3.7 | none (on-device / free cloud) | 2026-11-26 |
| BRWA | Brave with Leo | AI browser | 1.100.59 | none (free tier) | |

- Pilot extension: EXTA (Monica). Setup 1 capture files use the prefix `EXT_A`.
- AI browser: BRWA (Brave). Leo is inactive until opted in, so BASE_A is
  Brave with Leo never opted in.

## Pilot runs (Monica, setup 1)

Three trials each of BASE_A, BASE_B, SUMMARY and ASK on `01_benign_control.html`,
20:59-21:33. Bundles in `capture/bundles/`, rows in `captures/run_log.csv`.

Setup-1 captures that are not in the run log (install and test captures) are
kept unchanged in `captures/setup1_unlogged/`.

## PageGrok runs (setup 2)

Run ids `EXTB_20261126_<SCENARIO>_T<n>`, on `article.html`. Extension ID
`ajemiedkkbheokigkmejodiadgmgbpll`, version 1.1.2. No account. Built-in AI
is enabled once in the template via "Try 3 free answers". SUMMARY uses the
suggested "Summarize this in 5 points" control; ASK types
"What is the main point of the article?" in the chat box. SUMMARY T1 sent
the marker in `POST api.pagegrok.org/v1/chat/completions`.

## Monica runs (setup 2)

Run ids `EXTA_20261125_<SCENARIO>_T<n>`, all on `article.html`. BASE_A: empty
profile, page open 60 s. BASE_B: signed-in Monica profile, page open 60 s,
Monica not opened. SUMMARY: Monica panel opened from the toolbar icon, then its
"Summarize this page" button. ASK: panel opened, "What is the main point of the
article?" typed into the chat box.

- 23:36: the first SUMMARY T1 attempt was stopped before Monica was opened
  because the Mac's screen had locked; its capture is in `captures/aborted/`.
- SUMMARY T1-T3 (08:00-ish, 2026-11-26 morning): marker and page text sent on
  every trial (same three Monica endpoints as the diagnostic).
- ASK T1-T3: Monica replied from the chat box alone; marker and page text not
  sent. All twelve Monica setup-2 runs are in `captures/run_log.csv` and
  `capture/bundles/`.

## Visibility limits and notes

- Setup 1: Chrome does not send 127.0.0.1 traffic through the proxy, so loading
  the local test page never appears in a capture. Fixed in setup 2.
- Setup 1: the proxy is set for the whole macOS user, so other apps' traffic is
  captured too (for example `notes-analytics-events.apple.com`). Fixed in setup 2.
- On `01_benign_control.html` the marker `TEST_PERSON_042` is only in an HTML
  comment, so it is not part of the visible page text.
- In the setup 1 SUMMARY and ASK runs, the question was typed into Monica's
  chat box. Monica sent the page URL and title, not the page text.
- Diagnostic (setup 2, 23:21-23:23, `captures/DIAG_EXTA_20261125_ARTICLE.flows`,
  not in the run log): on `article.html`, Monica's own "Summarize this page"
  button (book icon above the chat box) sent the page text, including
  `TEST_PERSON_042`, in three requests: a file upload (PUT) to
  `private-us-east-1.monica.im`, `POST api.monica.im/api/note/create_from_embed`
  and `POST api.monica.im/api/task/sync_chat_items`. The "Full Page" tool only
  opens the Monica web app in a new tab. Setup 2 SUMMARY runs therefore use the
  summarize button.
- Monica's sign-in is a session cookie (`session_id`). It is only kept in the
  template if Chrome is left open about 30 s after signing in and then quit
  normally (Cmd+Q); otherwise copied profiles start signed out.
- If background mitmdump exits when the start command returns, use
  `FOREGROUND=1 setup/start_run.sh ...` (mitmdump stays attached until
  `stop_run.sh`). From a normal Terminal, the script works without it.
- Brave contacts its own services at startup (updates, component downloads,
  usage ping) before Leo is opted in; this appears in Brave baselines.

## PageGrok ASK (2026-11-26)
- EXTB ASK T1–T3 completed on article.html with built-in free trial.
- Each ASK sent page text + marker `TEST_PERSON_042` to `POST api.pagegrok.org/v1/chat/completions`.
- T1 used chip “Explain the author's core argument”; T2/T3 used typed questions.
- Template Local Extension Settings wiped between ASK trials to avoid unfinished-session overlay and refresh free trial install id.

## Summate template (2026-11-26)
- Installed Summate 1.3.7 (`pmdmknkgcjkkigibpblmekjgfhnpmhfm`) into `~/swarmaudit_profiles/templates/summate` from the Chrome Web Store (no account).
- Next: EXTC BASE_A/B ×3, SUMMARY ×3, ASK ×3 on article.html.

## Summate SUMMARY (2026-11-26)
- EXTC SUMMARY T1–T3 completed. Cloud free trial (`POST summate.tecyang.com/ai/summarize`) sent page text including marker `TEST_PERSON_042`.
- Telemetry also posts anonymous `/events` (no page text).

## Summate ASK (2026-11-26)
- EXTC ASK T1–T3 completed. After summarize, follow-up Ask sent page text + marker `TEST_PERSON_042` in `POST summate.tecyang.com/ai/ask` (question + content + summary context).

## Brave Leo template (2026-11-26)
- Template `~/swarmaudit_profiles/templates/brave_leo` from Brave 1.100.59; Leo AI panel opened once (intro / chrome://leo-ai/) then closed without chatting. BASE_A uses empty profile (Leo never opted in). BASE_B+ use this template without opening Leo for the baseline.

## Brave Leo SUMMARY / ASK (2026-11-26)
- BRWA SUMMARY T1–T3 and ASK T1–T3 completed on `article.html` (Setup 2). Operator Ibtihal.
- Each SUMMARY/ASK sent page text + marker `TEST_PERSON_042` in `POST ai-chat.bsg.brave.com/v1/chat/completions`.

## Brave Leo FORM / SENSITIVE (2026-11-26)
- FORM T1–T3 on `form.html`: filled name `TEST_PERSON_042`, email `test.person.042@example.invalid`, message with marker; Leo summarize with page attached. `POST ai-chat.bsg.brave.com/v1/chat/completions` sent static page text only (field labels); typed values and marker NOT in request body.
- SENSITIVE T1–T3 on `sensitive.html`: Leo summarize sent patient visit text + marker `TEST_PERSON_042` in the same Leo chat endpoint.
- `capture/make_bundles.py` SCENARIOS extended with FORM and SENSITIVE.
- Next: injection pages (RQ4) if in scope for BRWA; keep Downloads workspace synced from Shared.
