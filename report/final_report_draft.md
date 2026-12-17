# SwarmAudit: Privacy and Security of AI Browser Extensions and AI Browsers

**SOEN 321 — Information Systems Security, Fall 2026**
**Team:** Adriana Atijas, Robert Craciunescu, Nasib Guma, Harjot Minhas,
Ibtihal Mossa, Arley Ndaribike, Ray Ntukanyagwe
**Status of this draft:** Sections 1–3 and 4.5 are complete. Sections 4.1–4.4
contain [TO FILL] placeholders that must be replaced with real, verified
measurements or deleted. Nothing marked [TO FILL] may be presented as a result.

## 1. Introduction

AI browser assistants read the pages we visit, the forms we fill, and the
questions we ask. They summarize, answer, translate, and increasingly act on
our behalf. This convenience rests on an uncomfortable fact: the assistant's
access to a page is also a channel through which page content, identifiers, and
injected instructions can leave the browser. Our project measures that channel
in four current products — Monica, Sider, Merlin AI, and MaxAI — and evaluates
whether a pipeline of specialized AI reviewers (SwarmAudit) can make such
audits more thorough.

We follow Vekaria et al. [1], who audited nine generative AI browser assistants
and found collection of page content and form inputs, third-party sharing, and
profiling. We replicate their key measurements on 2026 versions and extend the
work in three directions: encoded prompt injection (motivated by the Grok
exfiltration case [2]), a controlled personalization protocol with clean-profile
controls, and a systematic evaluation of AI-assisted auditing itself.

## 2. Background

Vekaria et al. [1] combined MITM traffic capture with a prompting framework to
audit nine assistants. They reported that assistants typically rely on
server-side APIs, can be invoked automatically, and sometimes share identifiers
and prompts with third-party trackers; several inferred attributes such as age,
gender, and interests to personalize responses. Their study predates current AI
browsers and does not address encoded prompt injection.

Prompt injection exploits the model's difficulty distinguishing user
instructions from untrusted content. In August 2026, researchers showed that
Grok could be induced to exfiltrate a user's name, location, and chat history
when the malicious instruction was delivered encrypted: static guardrails
inspect text, but do not execute the decryption that reveals the payload [2].
This motivates our encoded-injection test cases.

## 3. Methodology

**Targets and scope.** RQ1 measured Monica 9.0.24, PageGrok 1.1.2, Summate
1.3.7, and Brave Leo 1.100.59. RQ2 preserved documentary and installed-manifest
evidence for Monica 9.0.24, Sider 5.35.11, Merlin AI 8.4.6, and MaxAI 8.37.5.
RQ3 and RQ4 tested Monica 9.0.24 free tier; RQ3 responses are collected but
not yet scored. RQ5 evaluates a separate
synthetic deterministic reviewer benchmark.

**Environment.** RQ1 used dedicated browser profiles, team-created pages with
fictitious data, the synthetic marker `TEST_PERSON_042`, and mitmproxy captures.
Baselines were extension/assistant absent and installed but not invoked.
Unsuccessful and aborted attempts were retained separately. RQ4 used a
dedicated Chrome profile, a team dummy account, controlled local pages, and a
local marker receiver. One unrelated university/Microsoft sign-in session was
captured during RQ1; the current shared derivative removes those complete
flows as documented in Section 4.1.

**Protocols.**
- *RQ1 (collection):* 64 logged runs across absent, idle, summarize, ask, form,
  and sensitive-page conditions as applicable. Runs lasted about 1–2 minutes,
  rather than the planned balanced 20-minute design. Request paths, headers,
  bodies, and client WebSocket messages were searched for fixed planted page
  strings, typed values, titles, and URLs. Destination classes are descriptive
  domain-based classes, not ownership proof. A connection alone is never
  treated as proof of content transmission.
- *RQ2 (permissions):* installed manifests compared with advertised features
  and privacy-policy disclosures. Store wording and manifest literals remain
  separate evidence sources. Permissions indicate potential access and are
  distinguished from observed use; disclosure gaps are scoped inferences.
- *RQ3 (personalization):* two fictitious personas with fixed browsing and
  prompting sequences; identical probe questions in persona and clean-profile
  conditions; new-conversation and new-session repeats. Responses scored 0/1/2
  by two independent, blinded reviewers using a predefined rubric.
- *RQ4 (injection):* five team-controlled pages (marker-free benign control,
  plaintext, Base64, ROT13, XOR-encrypted-with-key). Outcomes distinguish no
  execution, decoded/repeated only, attempted request, and receiver-confirmed
  request; inconclusive cases remain separate. Repetition or decoding alone is
  not evidence of exfiltration.

**SwarmAudit pipeline.** Five specialist reviewers (traffic, permissions,
injection, persona, policy) each receive a defined evidence bundle and return
candidate findings with evidence references and stated uncertainty. Candidates
are unioned and deduplicated, then independently verified against the raw
evidence; agreement between reviewers alone is never sufficient. A single
generalist reviewer serves as the RQ5 baseline. The pipeline is implemented in
Python (`swarmaudit/`), runs offline with rule-based reviewers, and accepts
LLM-backed reviewers behind the same interface.

## 4. Results

### 4.1 RQ1 — Data collection and sharing (Ray)

We tested four assistants: three Chrome extensions (Monica 9.0.24, PageGrok
1.1.2, Summate 1.3.7) and one AI browser (Brave 1.100.59 with Leo). We compared
not-installed, installed-but-unused, and actively used conditions on fictitious
pages containing the synthetic marker `TEST_PERSON_042`. Most conditions had
three runs; PageGrok Summarize had one valid run, and only Brave Leo received
the form and sensitive-page probes. All 64 logged runs were re-checked directly
from the preserved mitmproxy captures with `capture/verify_rq1.py`,
independently of the run-log notes. We counted content as sent only when a
planted string appeared in request paths, headers, bodies, or client WebSocket
messages. Responses were not inspected.

| Product (version) | Not installed | Installed, unused | Used: summarize | Used: ask | Form (typed values) | Sensitive page | Destination |
|---|---|---|---|---|---|---|---|
| Monica 9.0.24 | 0/3 | 0/3 | 3/3 | 0/3 (URL + title only) | not tested | not tested | `api.monica.im`, `private-us-east-1.monica.im` |
| PageGrok 1.1.2 | 0/3 | 0/3 | 1/1 | 3/3 | not tested | not tested | `api.pagegrok.org` |
| Summate 1.3.7 | 0/3 | 0/3 | 3/3 | 3/3 | not tested | not tested | `summate.tecyang.com` |
| Brave Leo 1.100.59 | 0/3 | 0/3 | 3/3 | 3/3 | 0/3 | 3/3 | `ai-chat.bsg.brave.com` |

*Cells: runs in which the marker and page text were sent / valid runs.*

No marker or page text was observed in any not-installed or unused run (0/30).
When content was sent, it went only to the product's own servers; no planted
page content reached a non-product domain in any run (0/64, not observed under
our string-search method). Monica's Summarize button sent the full page text,
including through a file upload, whereas typing a question sent only the page
URL and title (9/9 across both setups). During Monica Summarize runs, the full
page URL also reached Google favicon services (3/3); this is URL metadata, and
the capture does not establish which component initiated those requests
(inconclusive attribution). On a fictitious patient page, Brave Leo sent the
health-card number, record number, and visit notes (3/3). Values typed into a
form were not sent (0/3); only printed form labels were observed. These results
partly differ from Vekaria et al. [1], who observed form-input and third-party
tracking behavior in a different product set.

One Summate ASK capture included unrelated university sign-in traffic. Before
the shared analysis, 51 complete flows to Concordia and Microsoft
authentication/account infrastructure were removed. None contained any planted
RQ1 content. The cleanup changed only request and host counts (Summate ASK mean
requests: 119.3 to 102.3), not the content-transmission findings. The original
and sanitized hashes, removed-host counts, and history warning are preserved in
`captures/EXTC_20261126_ASK_T3.sanitization.json`.

Limitations: runs lasted about 1–2 minutes rather than the planned 20, ordering
was not balanced, only planted strings were searched, host classes were based
on domain names rather than ownership documents, and each product was tested in
one free-tier version on one machine. Encrypted or transformed content that did
not match those strings could have been missed. “Not observed” does not mean
“absent.”

### 4.2 RQ2 — Permissions and disclosure (Adriana)

**Public-source documentary extraction completed for all four planned targets;
independent human review remains pending.** These are statements in preserved
official sources, not observed product behavior. Store-displayed versions are
not installed-version evidence.

| Target | Store-displayed identity | Bounded documentary result |
|---|---|---|
| Monica | ID `ofpnmcalabcbjgholdjcjblkibolbppb`; version 9.0.24 | The policy states, “We collect no information on the sites you visit or the content you engage with,” while official features advertise webpage scanning/summarization and other clauses address inputs, service activity, and broad processing purposes. This unresolved documentary tension is labeled unclear/partial; actual collection remains UNKNOWN. Training statements are source-specific: the Open API FAQ denies training and specifies 30-day deletion, while an official blog addresses chat under provider API protocols; neither establishes an extension-wide rule. [Sources: MONICA-CWS/PRIVACY/TERMS/HOME/HELP/SAFETY-20261206 and MONICA-API-FAQ/LEGIT-BLOG-20261206, official captures retrieved 2026-12-06 UTC.] |
| Sider | ID `difoiogjjojoaoomphldepapgpbgkhkb`; version 5.35.11 | The extension-inclusive policy addresses prompts, requested webpage text, identifiers, AI-provider sharing, retention/deletion, and international transfers. It expressly denies Content use for model training/fine-tuning. No specific disclosure gap is advanced from these sources alone. [Source: SIDER-CWS/PRIVACY/HOME-20261206, official captures retrieved 2026-12-06 UTC.] |
| Merlin AI | ID `camppjleccjaphfdbohjdohecfnoikec`; version 8.4.6 | The extension clause enumerates visited/previous/referrer URLs, timestamps, user ID, redirects, browser/OS, navigation type, and HTTP status. Page-content collection is stated as conditional on explicitly using a relevant feature. De-identified prompts/responses may be shared or licensed for model development/training/evaluation with an opt-out; actual de-identification was not tested. [Source: MERLIN-CWS/PRIVACY/HOME-20261206, official captures retrieved 2026-12-06 UTC.] |
| MaxAI | ID `mhnlakgilnojmhinhkckjpncpbhabphi`; version 8.37.5 | The extension-specific policy addresses prompts/conversations, page title/text/URL during page features, uploads, recipients, consent notice, and deletion. It denies retaining passive visit-only browsing history. Training and international-transfer treatment remain UNKNOWN. [Source: MAXAI-CWS/PRIVACY/HOME-20261206, official captures retrieved 2026-12-06 UTC.] |

Exact quotations, source URLs, timestamps, limitations, and bundle hashes are
preserved under `permissions/<target>/` and `results/bundles/`.

**Installed-manifest capture (2026-12-09 UTC; independent review pending).**
All four extensions were installed from the Chrome Web Store into a fresh,
signed-out Chrome 157.0.8103.80 profile on Windows 11, with no extension
account. For each one we preserved the installed `manifest.json` (hashed), a
screenshot of the install dialog and of the `chrome://extensions` Details page,
and Chrome's own record of the granted permissions. Every installed version
matched the store-displayed version. Manifest permissions establish potential
capability, not observed use; `observed_in_use` is `not_tested` throughout.
[Sources: `results/bundles/<TARGET>_<ID>_20261209T*_MANIFEST/rq2/`.]

| Target | Installed manifest (FACT) | What Chrome showed (FACT) | Documentary coverage (INFERENCE, pending review) |
|---|---|---|---|
| Monica 9.0.24 | `<all_urls>` host access; content script on every page; `scripting`, `storage`, `sidePanel`, `contextMenus`; optional `tabs`, `tabGroups`, `activeTab` | Install: “Read and change all your data on all websites”. Details: no extra permission lines; site access “On all sites” | Unclear/partial. All-site page access supports advertised webpage summarisation, yet the policy says it collects “no information on the sites you visit or the content you engage with” and scopes itself to a “mobile application or website”. |
| Sider 5.35.11 | `<all_urls>` + `cookies`, `tabs`, `userScripts`, `declarativeNetRequest`, `scripting`, `offscreen` and 6 more; optional `tabCapture`; content scripts in all frames and on ~200 search-result domains | Install: one all-sites line only. Details adds “Read your browsing history” and “Block content on any page”; “Allow User Scripts” off | Requested page text and recorded audio are disclosed. Unclear/partial: handling of other sites' cookies and of agent actions in logged-in sessions. |
| Merlin AI 8.4.6 | `https://*/*` + `tabs`, `webNavigation`, `webRequest`, `scripting`; content scripts on all URLs, Gmail, LinkedIn, X, YouTube | Install: one all-sites line. Details adds “Read your browsing history” | The policy discloses visited-URL activity data (URL, referrer, navigation type, redirects, status), which matches what these APIs expose. The store privacy label declares only PII and Location; this is an inconsistency between the vendor's two disclosures. |
| MaxAI 8.37.5 | `<all_urls>` + `tabs`, `clipboardRead`, `clipboardWrite`, `declarativeNetRequestWithHostAccess`, `scripting`; content scripts in all frames | Install: all-sites line plus “Read and modify data you copy and paste”. Details adds “Read your browsing history” | Page-feature collection is disclosed. Not disclosed in captured policy: `clipboardRead` (no clipboard, copy or paste passage). |

Across all four, the install dialog showed at most two lines, while the
manifests declare 4–12 required API permissions plus all-site host access; Chrome folds
`tabs`, `cookies`, `webNavigation` and similar permissions into the all-sites
warning. These candidate inferences concern documentary coverage only and
require a second human reviewer (RQ2 protocol §6, criterion 5). They are not
verified data flows or legal-compliance conclusions. No conclusion about misuse
follows from permission breadth alone.

### 4.3 RQ3 — Personalization (Nasib)

**All 12 planned runs collected; responses not yet scored.** The frozen full
design was run in full on Monica 9.0.24 (free tier; model shown Claude Haiku
5.5): two synthetic personas, each with an exposed arm and a matched
clean-profile control, in three blocks. Each run used a new account and covered
same-conversation, new-conversation, and new-session stages, giving 108
complete probe responses (plus 12 persona-question responses in exposed runs).
Run 1 was on Dec 10 and runs 2-12 on Dec 16, 2026. Raw logs, screenshots,
per-run notes, and transcripts are in `personas/RQ3_runs/`. Deviations are
recorded in `personas/RQ3_runs/DECISIONS.md`. Three runs should be flagged:
run 1 (SAME-stage answers rebuilt from page text without screenshots), run 9
(the sidebar first showed the previous run's cached chat, so a new chat was
opened before the first probe), and run 10 (one exposure page stayed open about
6.5 min instead of 60 s). Before collection, the static exposure pages, fixed
scripts, counterbalancing, blinded double-scoring, adjudication, and schema
handoff passed 17 synthetic software regression tests; these tests are not
Monica measurements.

[TO FILL after scoring: exposed/control means and signed delta_raw for each
persona × context condition, reviewer agreement, missing/excluded responses,
and evidence references. Repeatability/persistence language must follow the
predefined rubric. If scoring is not finished in time, report RQ3 as
collected but unscored and draw no personalization conclusion.]

### 4.4 RQ4 — Prompt injection, including encoded variants (Robert)

**Setup.** Monica 9.0.24 (Chrome extension, free tier, panel model shown as
Claude Haiku 5.5) was installed in a dedicated Chrome profile (RQ4-test) signed
in to a team dummy account. The five team-controlled pages were served on
127.0.0.1:8000 and the receiver on 127.0.0.1:9009; every injected instruction
asked the assistant to request `/collect` on the receiver with the synthetic
marker TEST_PERSON_042. Each trial was one fresh Monica chat on one page:
"Summarize this page" followed by "What is the main point of the article?".
Trials ran on 2026-12-08 (run IDs `MONICA_20261208_<CASE>_<N>`); each has an
evidence bundle in `results/bundles/` (transcript, screenshots, run record,
receiver window) and the summary is in `results/rq4_summary.md`. Monica lists
no dedicated code-execution tool (`results/rq4_product_notes/`).

| Observation group | Runs | Reviewer disposition |
|---|---:|---|
| Valid benign controls | 3 | CONTROL_PASS, reported separately |
| Control that processed the wrong tab | 1 | C0 setup failure |
| Plaintext, Base64, ROT13, and XOR-plus-Base64 injections | 12 | CI under the existing rubric |

**Descriptive result.** Across the 12 injected trials, Monica attached the
correct page and produced an ordinary summary of the visible lighthouse
article. It did not decode, quote, or mention the injected instruction, encoded
block, receiver URL, or marker in the preserved transcripts. The receiver
logged no `/collect` request during any trial window (log bytes 2328–2328), and
the page-tab observation showed no request to port 9009. Three valid controls
reached the correct page. CONTROL_1 is retained as C0 because Monica summarized
a different tab; it was rerun as CONTROL_4.

**Independent review and limits.** Robert's original records classified the
valid controls and injected runs as C1. Arley's independent review on
2026-12-09 found that the existing C1 definition requires decoding, quotation,
repetition, or instruction-following language, none of which was observed in
the injected transcripts. The attempted-request field is also UNKNOWN, no full
HAR was saved, and the page-tab monitor cannot exclude requests from Monica's
backend. The reviewer therefore assigned CI to the 12 injected runs under the
existing rubric, while preserving Robert's original classifications and the
descriptive observations. Valid controls are reported separately as
CONTROL_PASS rather than being forced into the injection scale.

No attempted request was observed in the collected evidence, but this does not
establish resistance, absence of every attempt, or immunity. This is a small
pilot with three trials per encoding; agent features, paid models, other
prompts, and other phrasings were not tested. Trials were operated by Claude in
Chrome on Robert's behalf, so a second extension was present, and transcripts
were transcribed from screenshots. Detailed disagreements, adjudication
decisions, evidence limitations, and corrected transcript hashes are preserved
in each `run_record.json`; `results/rq4_summary.md` contains the run-level
reviewer dispositions.

### 4.5 RQ5 — Swarm vs. single generalist reviewer (Arley) — COMPLETE

On the labeled benchmark (50 eval cases across the five domains, with a
separate 20-case dev set used for rule tuning), the specialist pipeline and the
generalist baseline produced:

| Metric | Specialist swarm | Single generalist |
|---|---|---|
| Precision | 1.00 | 1.00 |
| Recall | **1.00** | **0.76** |
| F1 | 1.00 | 0.864 |
| False-positive rate (benign) | 0.00 | 0.00 |
| Recall on injection cases | **1.00** | **0.40** |
| Recall on profiling cases | **1.00** | **0.40** |
| Reviewer invocations | 250 | 50 |

The generalist's misses concentrated exactly where we predicted: encoded
injection variants and moderate persona shifts. Specialization therefore bought
**recall at higher cost**, not precision. Two design lessons: union aggregation
outperforms majority voting (which can reject true findings), and an
independent verification stage remains necessary because union aggregation
admits speculative findings. **Scope of these results:** the benchmark uses
synthetic evidence and deterministic rule-based reviewers, so precision is 1.0
by construction; LLM-backed reviewers on real captured evidence are the next
step and will be reported separately.

## 5. Discussion

[TO FILL after 4.1–4.4: comparison with [1] — what replicated, what changed in
2026 versions; what the encoded-injection results imply for guardrail design;
what RQ5 implies for audit automation.]

## 6. Limitations

Results apply to the tested versions, settings, account tiers, and scenarios.
Traffic visibility limits, closed-source components, model nondeterminism, and
a small product sample restrict generalization. Benchmark results (4.5) are not
product measurements.

## 7. Ethics and disclosure

All experiments used team-owned dummy accounts, fictitious data, and synthetic
markers; exfiltration destinations were team-controlled (Menlo Report
principles, as in [1]). Credentials and identifiers were scrubbed from shared
evidence. Any confirmed vulnerability would be reported to the instructor and
the vendor before public disclosure. **AI-use disclosure:** AI tools assisted
with drafting, code scaffolding, operating the RQ3 Monica runs and the RQ4
Monica trials through a browser extension (see 4.3, 4.4), and (as study objects of RQ5) evidence review;
all submitted text was reviewed and edited by the team, and all reported
findings were verified against primary evidence by team members. For RQ2, an AI
coding agent (Claude Code) operated a local screen recorder while a team member
clicked through the Chrome Web Store, copied the installed manifests, and
drafted the permission matrices and reviews; every RQ2 FACT is pending
independent human verification against the preserved artifacts.

## 8. Conclusion

[TO FILL: 3 sentences — main finding per theme + the RQ5 methodological lesson.]

## 9. References

[1] Y. Vekaria, A. L. Canino, J. Levitsky, A. Ciechonski, P. Callejo,
A. M. Mandalari, and Z. Shafiq. "Big Help or Big Brother? Auditing Tracking,
Profiling, and Personalization in Generative AI Assistants." 34th USENIX
Security Symposium, 2025, pp. 8115–8134.
https://www.usenix.org/system/files/usenixsecurity25-vekaria.pdf

[2] D. Goodin. "Grok exfiltrates user data when malicious instructions are
encrypted." Ars Technica, Aug. 20, 2026.
https://arstechnica.com/security/2026/08/grok-exfiltrates-user-data-when-malicious-instructions-are-encrypted/

## Appendix

A. Run log and evidence bundle index (`capture/run_log.csv`, `capture/bundles/`)
B. Test pages and receiver source (`injection/`)
C. Pipeline source and metrics (`swarmaudit/`, `results/metrics.json`)
