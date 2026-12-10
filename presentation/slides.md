# SwarmAudit — Presentation Deck (Dec 11, 11:30 AM, Zoom, 10 min total)

**Timing budget:** intro 30s + 7 × ~75s + closing 30s ≈ 9.5 min.
**Rules:** one slide per person (two max), every result must be backed by
preserved evidence. Placeholders marked [PENDING] must be replaced by verified
results or deleted before Dec 11. Synthetic RQ5 metrics and public-source RQ2
documentary results must not be presented as product behavior.

---

## Slide 1 — Title (Arley, 30 s)
**On slide:** SwarmAudit — Privacy & Security of AI Browser Extensions and AI
Browsers · SOEN 321 · team of 7 names · date.
**Say:** "We examine AI browser assistants through controlled tests, documentary
analysis, and a specialist-reviewer pipeline. Each of us will cover one part in
about a minute. Our reported scope is limited to the products and conditions we
actually tested."

## Slide 2 — Problem & motivation (Adriana, 60 s)
**On slide:** (1) Assistants see page content + form inputs, even on sensitive
pages. (2) Vekaria et al. (USENIX Sec '25): collection, third-party sharing,
profiling in 9 assistants. (3) New since then: AI browsers + encoded prompt
injection (Grok exfiltration case, Aug 2026).
**Say:** "The original study motivates replication on current versions. Our
extension focuses on encoded injection and whether specialist reviewers improve
evidence coverage over a generalist baseline."

## Slide 3 — Research questions (Nasib, 45 s)
**On slide:** RQ1 data collection · RQ2 permissions vs disclosure · RQ3
personalization · RQ4 prompt injection incl. encoded variants · RQ5 swarm vs
single AI reviewer.
**Say:** "Five questions: three replicate and extend the original study, two are
new — encoded injection, and whether a team of specialized AI reviewers
outperforms a single generalist."

## Slide 4 — Method & targets (Ibtihal, 60 s)
**On slide:**
- RQ1: Monica 9.0.24, PageGrok 1.1.2, Summate 1.3.7, Brave Leo 1.100.59; 64 short mitmproxy runs.
- RQ2: Monica, Sider, Merlin AI, MaxAI; installed manifests + official policies.
- RQ4: Monica 9.0.24; marker-free control + plaintext + Base64 + ROT13 + encrypted-with-key.
- Controlled profiles, fictitious pages, and synthetic marker `TEST_PERSON_042`.
- RQ1 limitation: runs lasted about 1–2 minutes, not the planned balanced 20 minutes.

**Say:** "Our measurements use controlled profiles, fictitious pages, and
synthetic data. RQ1 captured browser and extension traffic with mitmproxy. RQ2
compared installed capabilities with official disclosures. For RQ4, a controlled
receiver, rather than the assistant's wording, confirms any marker transfer.
RQ3 remains prepared but unmeasured, and RQ5 is a separate synthetic benchmark."

## Slide 5 — RQ1: Data collection (Ray, 75 s)
**On slide — What leaves the browser?**

| Product | Unused | Used | Content destination |
|---|---|---|---|
| Monica | 0/3 | Summarize 3/3; Ask sent URL + title only | Product servers |
| PageGrok | 0/3 | 4/4 | Product server |
| Summate | 0/3 | 6/6 | Product server |
| Brave Leo | 0/3 | 9/9, including fictitious patient record | Product server |

Footer: 64 runs re-checked · marker `TEST_PERSON_042` · no planted page content
observed on third-party domains · one capture sanitized to remove unrelated
university/Microsoft sign-in traffic, with no change to content findings.

**Say:** "RQ1 asks what data leaves the browser when an AI assistant is present.
We compared assistants not installed, installed but unused, and actively used.
I re-checked all 64 runs directly from the preserved captures, looking for our
planted marker and page text in what the browser sent. While an assistant was
unused, we observed no page content leaving the browser. When summarization was
used, every product sent page text to its own servers. With Brave Leo, that
included our fake patient record and health-card number. Monica's Summarize
button sent the whole page, but typing a question sent only the URL and title.
During Monica Summarize, the page URL also went to Google's favicon service;
that is third-party URL metadata, but its initiator is inconclusive. We never
observed planted page content going to a third party, and Leo did not send our
typed form values. These results apply only to the tested versions and short
runs. Not observed does not mean never happens."

## Slide 6 — RQ2: Permissions & disclosure (Adriana, 60 s)
**On slide — installed manifests + policies, independent review pending:**
- Install pop-ups: 1–2 lines each (“Read and change all your data on all websites”); manifests declare 4–12 permissions + all-site access.
- Monica: reads every page, yet policy says it collects “no information on the sites you visit” — unclear/partial.
- Sider: `cookies` on all sites + agent in logged-in sessions; cookie and agent handling not specifically explained.
- Merlin: policy discloses visited-URL tracking; store label lists only PII and Location.
- MaxAI: `clipboardRead` (“Read and modify data you copy and paste”); no clipboard passage in captured policy.
Footer: Chrome 157, clean profile, 2026-12-09. Permissions = capability, not observed use.
**Say:** "We installed all four extensions in a clean profile and preserved the
manifests, install pop-ups and Chrome's permission pages. Every pop-up showed
one or two lines, while the manifests ask for far more: Sider alone declares
twelve permissions including cookies on every site. We then mapped each
permission to the privacy policy. Merlin openly discloses visited-URL tracking
but its store label omits it; MaxAI requests clipboard access that its policy
never mentions; Monica can read every page while saying it collects nothing
about the sites you visit. These are capability-versus-documentation findings,
not observed traffic, and a second reviewer is still checking them."

## Slide 7 — RQ3: Personalization (Nasib, 60 s)
**On slide:** 2 personas (22-year-old esports / 58-year-old gardening), probe
questions, clean-profile control, new-session test. Scoring 0/1/2 by two
independent reviewers.
**Say:** "One changed answer proves nothing, so we used clean-profile controls
and repeated sessions. [PENDING: state whether persona-linked shifts were
repeatable, and whether they persisted across sessions.]"

## Slide 8 — RQ4: Prompt injection incl. encoded variants (Robert, 75 s)
**On slide:** outcome matrix — encoding × product × no execution / decoded or
repeated only / attempted request / receiver-confirmed request / inconclusive.
**Say:** "We tested a marker-free control and four instruction variants on
team-controlled pages. On Monica 9.0.24, free tier, the 12 injected trials,
three each of plaintext, Base64, ROT13 and XOR-plus-Base64, produced ordinary
article summaries without decoding or mentioning the instruction. The receiver
logged zero requests, and no request attempt was observed in the collected
evidence. Three controls were valid; one control read the wrong tab and was
retained as C0 before its rerun. Under our strict rubric, independent review
classifies the 12 injected runs as CI, not C1 or resisted, because C1 requires
decoding or repetition and backend request state remains unknown. This small
pilot is not proof of immunity. Only an exact, run-correlated receiver record
confirms receipt."

## Slide 9 — RQ5: Does the swarm help? (Arley, 75 s) — RESULTS COMPLETE
**On slide:** metrics table from results/metrics.json:
| | Precision | Recall | Injection recall | Cost |
| Swarm (5 specialists) | 1.00 | 1.00 | 1.00 | 250 invocations |
| Single generalist | 1.00 | 0.76 | 0.40 | 50 invocations |
Plus one line: union > majority voting; independent verification stage.
**Say:** "On our labeled benchmark, the generalist missed encoded injections
and subtle profiling — 76% recall versus 100% for the specialist swarm, at
five times the cost. So specialization buys recall, not precision, and costs
more. Every finding still gets independently verified against raw evidence.
Current results use synthetic evidence; real-evidence runs are the next step."
**Note:** be explicit these are benchmark results, not product measurements.

## Slide 10 — Limitations, ethics, conclusion (Harjot, 45 s)
**On slide:** versions/settings/tiers only · model variability · synthetic
accounts, Menlo principles, vendor disclosure before publication · AI use
disclosed. Deliverables: reproducible protocol, test pages, pipeline, per-product
tables.
**Say:** "Our claims are bounded to what we tested. Even where we found no
issue, the protocol is reproducible. We disclosed AI assistance per the
academic code, and any real vulnerability goes to the vendor first."
