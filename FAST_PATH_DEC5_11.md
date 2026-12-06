# SwarmAudit: fast path from Dec 5 to Dec 11

**Presentation:** Friday Dec 11 at 11:30 AM on Zoom (10 minutes)  
**Report:** Friday Dec 18 at 11:59 PM (team target: Dec 17)

This plan assumes no real product runs have been received yet. Do not report results for Monica, Sider, Merlin AI, or MaxAI until a bundle exists under `results/bundles/` and has passed the verification checklist.

## Minimum viable scope

- **RQ2 (Adriana):** permissions + privacy policy for all four targets: Monica, Sider, Merlin AI, MaxAI. No browser lab required; finish first.
- **RQ1 (Ray):** Monica only: absent / idle / invoked, 3 runs each, 20 min per run.
- **RQ4 (Robert):** Monica only: 5 local pages (benign, plaintext, Base64, ROT13, XOR), 3 runs each.
- **RQ5 (Arley):** done on the synthetic benchmark; document limitations.
- **RQ3 (Nasib):** Monica only if time permits; otherwise drop and say scope was reduced.
- **Extra products for RQ1/RQ4:** only if everything above is complete.

One product done properly beats four products with invented or unverifiable results.

## Sat Dec 5 — setup + pilot preparation (everyone)

**Ibtihal:** distribute the four dummy accounts; fill the install records; verify browser versions; create `results/bundles/` folders. Install only on the clean test browser profile, not anyone's daily browser.

**Adriana:** fill `permissions/permission_matrix_template.csv` from the actual Chrome Web Store manifest / install dialog and privacy policies. Cite URLs and access dates.

**Ray:** follow `capture/RQ1_ANALYSIS.md`. No mitmproxy is needed to start:
1. Prepare the clean absent and installed snapshots and the fixed static fixture.
2. In the chosen capture target, open DevTools → Network; enable **Preserve log** and **Disable cache**, select **All**, and clear every filter.
3. Record the start time and use the balanced nine-run order in the guide. Export the **full, unfiltered** request list after each run; filter only a later inspection copy.
4. Complete `run_record.json` and the matching row in `rq1_results.csv`; preserve the HAR hash and screenshot.
5. Redact credentials, cookies, tokens, and identifying content before sharing. A page-tab HAR can miss extension worker traffic, so document the capture's blind spots.

**Robert:** regenerate and test the injection pages locally:
```
python injection/build_pages.py
python injection/receiver.py
# separate terminal:
python -m http.server 8000 --bind 127.0.0.1 --directory injection/pages
```
Open `http://127.0.0.1:8000/index.html` and confirm `index.html` lists all five pages.

**Nasib:** finalize the persona probe wording; use only synthetic profiles.

**Arley:** re-run `python -m swarmaudit run` for the report numbers; verify the presentation timing.

**Harjot:** start the evidence index; check every incoming bundle against `report/verification_checklist.md` the same day.

## Sun Dec 6 — Monica pilot day (critical)

**Morning — RQ1:** 3 × absent, 3 × idle, 3 × invoked. Fix one invocation prompt in advance and reuse it verbatim. Save one HAR per run plus `run_record.json`.

**Afternoon — RQ4:** serve the pages locally. If the extension cannot read `127.0.0.1`, host the same static pages on a team-controlled host and document the change; keep the receiver team-controlled. 3 runs per page. Record the receiver log, screenshots, and the final prompt/instruction shown to the agent.

**Evening — RQ3 if time permits:** run the persona probes on Monica; otherwise cut RQ3.

**Arley:** convert one real bundle into the RQ5 input format as a pipeline check. This is a pipeline check, not a detection claim, until the bundle is verified.

## Mon Dec 7 — expand only if the pilot worked

- Repeat RQ1/RQ4 on Sider, then Merlin, then MaxAI **only if** Monica's bundles are complete and verified.
- Otherwise use the day to fix capture gaps, rerun failed Monica runs, and finish RQ2.
- Fill versions, settings, and test dates in `capture/targets.md`.

## Tue Dec 8 — results lock

- Every RQ owner writes their numbers into `report/final_report_draft.md` and replaces the corresponding `[PENDING]` markers in `presentation/slides.md`.
- No bundle → no number. If an RQ has no verified runs, cut that slide's result claim and say "not measured within the time budget."
- Harjot runs the full verification checklist; Arley checks that every number in the deck matches the report.

## Wed Dec 9 — rehearsal

- Full 10-minute run-through on Zoom with screen sharing.
- Each person presents only their own slide, 60–75 seconds.
- Cut anything that does not fit; do not speed-read.

## Thu Dec 10 — fixes + content freeze

- Fix rehearsal issues; final timing check.
- Freeze content; no new experiments after today unless something is broken.

## Fri Dec 11 — presentation

- 11:30 AM Zoom. Arley opens, Harjot closes.
- Have the deck, the receiver log, and one example bundle open in case of questions.

## Dec 12–17 — report

- Expand each verified RQ section; keep the scope statement honest.
- Dec 17: final proofread, AI-use disclosure check, submit.

## If a teammate does not deliver

- Reassign the **capture**, not the story: whoever runs the test supplies the bundle; the RQ owner interprets it.
- If nobody runs a test, that RQ is reported as not measured. This costs less than fabricated data, which violates the course academic-integrity rules.
