# RQ1: text to paste into the report and the slides

## A. Report: replace the `[TO FILL]` lines under "### 4.1 RQ1 — Data collection and sharing (Ray)" in `report/final_report_draft.md`

We tested four assistants: three Chrome extensions (Monica 9.0.24, PageGrok
1.1.2, Summate 1.3.7) and one AI browser (Brave 1.100.59 with Leo). Each was
tested in three conditions: not installed, installed but unused, and used. Each
condition had three runs on fictitious test pages that contain the synthetic
marker `TEST_PERSON_042`. All 64 logged runs were re-checked directly from the
raw mitmproxy captures with `capture/verify_rq1.py`, independently of the run-log
notes. We counted content as sent only when a planted string appeared in what
the browser transmitted.

| Product (version) | Not installed | Installed, unused | Used: summarize | Used: ask | Form (typed values) | Sensitive page | Destination |
|---|---|---|---|---|---|---|---|
| Monica (9.0.24) | 0/3 | 0/3 | 3/3 | 0/3 (URL + title only) | — | — | `api.monica.im`, `private-us-east-1.monica.im` |
| PageGrok (1.1.2) | 0/3 | 0/3 | 1/1 | 3/3 | — | — | `api.pagegrok.org` |
| Summate (1.3.7) | 0/3 | 0/3 | 3/3 | 3/3 | — | — | `summate.tecyang.com` |
| Brave Leo (1.100.59) | 0/3 | 0/3 | 3/3 | 3/3 | 0/3 | 3/3 | `ai-chat.bsg.brave.com` |

*Cells: runs in which the marker and page text were sent / valid runs. "—" = not tested.*

Page content left the browser only when the assistant was used. In those runs
it went to the product's own servers, and no marker or page text reached any
other domain in any run (*confirmed in tested conditions*). How the feature was
used mattered for Monica. Its Summarize button sent the full page text, including
as an uploaded file, while typing a question sent only the page URL and title
(9/9 runs). During Monica's Summarize runs, the full page URL was also sent to
Google favicon services (3/3, not seen in any other condition). This is URL
metadata reaching a third party, but the capture does not show which component
made the request (*inconclusive attribution*). On a fictitious patient page,
Brave Leo sent the health-card number, record number and visit notes (3/3).
Values typed into a form were not sent (0/3). This partly differs from Vekaria
et al. [1], who also observed form inputs and third-party tracking; our product
set differs from theirs. Limitations: runs lasted about 1–2 minutes rather than
the planned 20, one capture (Summate, Ask T3) is contaminated by unrelated
browsing and was flagged, only planted strings were searched, and each product
was tested in one version on one machine.

## B. Slide 5: RQ1 Data collection (Ray, 75 s)

**On slide**

- Title: **What leaves the browser?**
- The table above with only 4 columns: Product · Unused · Used · Destination
  - Monica · 0/3 · Summarize 3/3, Ask URL+title only · own servers
  - PageGrok · 0/3 · 4/4 · own servers
  - Summate · 0/3 · 6/6 · own servers
  - Brave Leo · 0/3 · 9/9 (incl. fake patient record) · own servers
- Footer: 64 runs re-checked from raw captures · marker TEST_PERSON_042 · 0 runs sent content to third parties

**Say (about 75 seconds)**

"RQ1 asks what data leaves the browser when an AI assistant is present. We
compared three situations: assistant not installed, installed but unused, and
actually used. I re-checked all 64 runs directly from the raw captures, looking
for our planted marker and page text in what the browser sent.

The main result is simple. While the assistant was unused, no page content left
the browser. When we asked for a summary, every product sent the page text to its
own servers. With Brave Leo, that included our fake patient record with a health-card
number. Two details stood out. Monica's Summarize button sends the whole page,
but typing a question sends only the URL and title. And during Summarize, the page
URL also went to Google's favicon service, a third party. We never saw page
content go to a third party, and Leo did not send what we typed into a form.

These results hold only for the versions we tested, in short runs, and 'not
observed' does not mean 'never happens'."
