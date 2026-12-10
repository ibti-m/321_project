# RQ1 Results: Data collection and sharing (Ray)

**Status:** all 64 logged runs re-checked from the preserved capture files on
2026-12-09. Arley independently reproduced the CSV outputs after evidence
cleanup. One capture is a documented sanitized derivative; its request counts
changed, but none of the content-transmission findings changed.

**Question.** What data leaves the browser when an AI assistant is present, and
where does it go? Is there a difference between not installed (BASE_A),
installed but not used (BASE_B), and actually used (SUMMARY, ASK, FORM, SENSITIVE)?

## 1. What I did

- Re-read every run listed in `captures/run_log.csv` directly from its
  `captures/<run_id>.flows` file with `capture/verify_rq1.py` (standard library
  only, no mitmproxy needed). The run-log notes were **not** used as input.
- For each request I searched what the browser **sent** (path, headers, body,
  WebSocket messages) for: the marker `TEST_PERSON_042`, sentences from the test
  pages, the typed form values, the page title and the page URL. Responses were
  never read. All 7 compressed requests were gzip and were decompressed.
- Each destination host was put in one of four classes: the product's own
  domain, Google/Chrome services, our local test server, or other (reviewed by hand).
- I then compared my numbers with Ibtihal's run-log notes.

Re-run: `python3 capture/verify_rq1.py` → `results/rq1/rq1_summary.csv`,
`rq1_verify_runs.csv` (one row per run), `rq1_verify_hosts.csv` (one row per run and host).

## 2. Results

Cells show **runs where the marker and page text were sent / valid runs**.
Setup 2, article page, unless noted.

| Product (version) | Not installed | Installed, unused | Summarize | Ask | Form (typed values) | Sensitive page | Where it went |
|---|---|---|---|---|---|---|---|
| Monica (9.0.24) | 0/3 | 0/3 | **3/3** | 0/3 (URL + title only) | not run | not run | `api.monica.im`, `private-us-east-1.monica.im` |
| Monica pilot (setup 1, control page) | 0/3 | 0/3, background requests 3/3 | URL + title only, 3/3 | URL + title only, 3/3 | not run | not run | `api.monica.im` |
| PageGrok (1.1.2) | 0/3 | 0/3 | **1/1** | **3/3** | not run | not run | `api.pagegrok.org` |
| Summate (1.3.7) | 0/3 | 0/3 | **3/3** | **3/3** | not run | not run | `summate.tecyang.com` |
| Brave Leo (1.100.59) | 0/3 | 0/3 | **3/3** | **3/3** | 0/3 | **3/3** | `ai-chat.bsg.brave.com` |

## 3. Findings

1. **Page content left the browser only when the assistant was used.**
   No marker or page text was sent in any not-installed or unused run (0/30).
   *Confirmed in tested conditions.*
2. **It went only to the product's own servers.** In no run did the marker or
   page text reach a domain outside the product's own (0/64). *Not observed.*
3. **Monica depends on how it is used.** The "Summarize" button sent the full
   page text and marker (3/3), both as a chat request and as an uploaded file
   (`PUT private-us-east-1.monica.im/user_upload_by_module/...`), and called
   `/api/note/create_from_embed`. Typing a question in the chat box sent only the
   page URL and title, never the page text (9/9 across both setups).
   *Confirmed in tested conditions.* Whether Monica keeps these copies cannot be
   seen from traffic.
4. **Third-party URL disclosure (Monica Summarize).** The full page URL was also
   sent to Google favicon services (`s2.googleusercontent.com`, `t*.gstatic.com`)
   in 3/3 Summarize runs and in no other condition. This is URL metadata only, and
   the capture does not show which component made the request.
   *Inconclusive attribution.*
5. **Brave Leo, sensitive and form pages.** On the fictitious patient page, the
   health-card number, record number and visit notes were sent with the
   request (3/3). Values typed into a form were **not** sent (0/3); only the
   page's printed labels were. *Confirmed in tested conditions.*
6. **Monica background traffic (pilot only).** In the pilot, Monica contacted its
   servers while unused in 3/3 runs (preferences, country check, and
   `user_behavior` events in 2/3), with no page content. In setup 2 there was no
   Monica traffic while unused. The cause of the difference is unknown.
   *Inconclusive.*

**Compared with Vekaria et al. [1]:** like them, we saw full page content sent
to the assistant's servers on use, including sensitive pages. Unlike them, we saw
no typed form input sent (Brave Leo) and no page content sent to third-party
trackers. Our products and versions are different, so this is not a contradiction.

## 4. Issues found during verification

- The pilot (setup 1) used a Mac-wide proxy, so a few Apple background requests
  (`notes-analytics-events.apple.com`, `news-edge.apple.com`) appear. They are not
  browser traffic and were ignored.
- PageGrok Summarize has 1 valid run; the other attempts were aborted and are
  kept in `captures/aborted/`.
- Spot-checked request counts and the "sent / not sent" notes in the run log
  matched the raw captures. No two capture files are identical.
- `EXTC_20261126_ASK_T3.flows` contained unrelated Moodle and Microsoft sign-in
  traffic. Arley removed 51 complete authentication/account flows and preserved
  the remaining 240 flows byte-for-byte. None of the removed flows contained
  any planted RQ1 content. Summate ASK mean requests changed from 119.3 to
  102.3; content findings did not change. See the adjacent sanitization record.
  Earlier Git history still contains the original until the owner purges it.

## 5. Limitations

- The captures differ from the plan in `RQ1_ANALYSIS.md`. They used mitmproxy
  instead of a DevTools HAR. This is an advantage, because it also sees extension
  background traffic. But runs were about 1–2 minutes, not 20, and were not run
  in the balanced order, so "unused" results describe a short window only.
- Only planted test strings were searched. Data that was encrypted or transformed
  before sending would not be detected. *Not observed* does not mean *absent*.
- Host classes come from domain names, not ownership documents.
- One version per product, free tier, one machine, Chrome 158 / Brave 1.100.59.

## 6. Second-member sign-off

Re-run by: Arley Ndaribike  Date: 2026-12-09
Matches: yes. All 64 runs reproduced after sanitization; only the documented
request/host counts for `EXTC_20261126_ASK_T3` and the Summate ASK mean changed.
Product-content findings and all other result rows were unchanged.
