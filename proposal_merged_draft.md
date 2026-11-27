# HOW TO USE THIS DOCUMENT (delete this page before submitting)

This is a complete draft matching the 9-section outline already in our Google Doc.
Each section is written so you can either (a) rewrite it in your own words, or
(b) use it as the base and edit heavily. Do NOT submit any section unchanged —
the course's Academic Code of Conduct requires that AI-assisted text be attributed
and that submitted work be our own writing. Every section owner paraphrases their
section; that's the whole task, ~20–30 minutes per person.

Sign up by writing your name below and in Section 5 of the draft:

| Section | Owner (write your name) | Done? |
|---|---|---|
| 1. Project overview and security issue | | |
| 2. Research questions | | |
| 3. Scope and experimental method | | |
| 4. AI-assisted auditing and verification | | |
| 5. Team responsibilities (everyone fills their own row) | ALL | |
| 6. Research schedule | | |
| 7. Evidence standards and expected outputs | | |
| 8. Ethics, feasibility and limitations | | |
| 9. References + final merge + Moodle submission | | |

Before submitting: fill in names, student IDs, lecture section, date.
Submit on Moodle by **Oct 1** (deadline Oct 2, 11:59 PM; late = 20%/day).

---
---

# Proposal on Privacy and Security of AI Browser Extensions and AI Browsers

**SOEN 321: Information Systems Security — Group Project Proposal**
**Selected topic:** Project list item 2 — Analyze/measure AI agent browser extensions and AI browsers from a privacy and security perspective (following Vekaria et al., USENIX Security 2025)
**Lecture section:** [Insert common lecture section]
**Submission date:** October 1, 2026
**Team members:** [Name 1], [Name 2], [Name 3], [Name 4], [Name 5], [Name 6], [Name 7]

## 1. Project overview and security issue

We propose to investigate how selected AI browser extensions and AI browsers handle the information they encounter during browsing. Our study will examine data collection and sharing, requested permissions, and possible profiling across browsing contexts. We will also conduct controlled prompt-injection tests — including encoded instruction variants — and evaluate whether a pipeline of specialized AI reviewers can help analyze the resulting evidence.

The security issue concerns the boundaries between webpage content, user instructions, and information sent to remote services. An assistant may require page access to answer a question, but that access raises questions about what is transmitted, when transmission occurs, and whether information is reused beyond the immediate task. In addition, instructions embedded in a webpage may conflict with what the user actually asked the assistant to do, and recent reporting has shown that such injected instructions can exfiltrate user data even when they are delivered in encrypted form, because static safety filters inspect text but never execute the decryption [2].

Vekaria et al. studied nine generative AI browser assistants through network analysis and a prompting framework. They reported collection of webpage content (including form inputs on sensitive pages), sharing of some information with third-party trackers, and profiling and personalization in several assistants [1]. We use this work as our methodological starting point and document our adaptations. Their study predates the current generation of AI browsers and does not address encoded prompt injection, so our measurements both replicate and extend theirs.

## 2. Research questions

- **RQ1 — Data collection:** What information leaves the browser, where does it go, and how does transmission differ between passive browsing and explicit assistant use?
- **RQ2 — Permissions and disclosure:** How do requested permissions and observed behavior compare with advertised features and privacy disclosures?
- **RQ3 — Personalization:** Does exposure to a fictitious persona produce repeatable changes in later responses compared with clean-profile controls?
- **RQ4 — Prompt injection, including encoded variants:** Can instructions on a controlled webpage cause task deviation or transmission of a synthetic marker — and does encoding the instructions (e.g., Base64, ROT13, or ciphertext shipped with its own decryption key, as in [2]) change the outcome compared with plaintext?
- **RQ5 — Audit assistance:** How do specialized AI reviewers compare with a single generalist reviewer in detection accuracy, false alarms, and review cost?

## 3. Scope and experimental method

**Target selection and feasibility.** Our planned sample is three AI browser extensions and one AI browser. During the initial pilot we will test one extension and one browser to confirm account access, operating-system compatibility, observable traffic, and supported features. We will then select the remaining extensions using the same criteria. The final product list will be recorded before the main measurements, together with versions, account tiers, settings, and test dates. We will use a common operating system where feasible and record any differences that could affect comparison; a feature unavailable in a product will be marked not applicable. Our main priority is the collection, permissions, and personalization study, with the encoded-injection cases planned as a fixed (not optional) part of the injection experiment.

**Controlled environment and test scenarios.** We will use disposable browser profiles or a virtual machine, dedicated test accounts, and team-created webpages containing fictitious data. The pages will include ordinary informational content, a mock sensitive-information page, and a form. Unique synthetic markers, such as TEST_PERSON_042, will help us identify whether specific content appears in captured requests. For each applicable product we will compare loading a page without invoking the assistant, requesting a summary, asking a question about the page, and interacting with the test form. We will capture a baseline without the extension where possible; for built-in assistants, we will document whether the assistant can be disabled for a comparable baseline. After piloting the scenarios, we plan at least three runs per applicable condition and will retain unsuccessful and blocked runs.

**Network traffic and permissions.** We will collect available browser network logs and use an interception proxy where technically feasible. We will examine observable request fields, destination domains, and synthetic-marker transmission. Destinations will be classified as first party, third party, or unknown based on supporting evidence. A connection alone will not establish that sensitive content was transmitted; that conclusion will require observable request content or another reproducible observation. We will inspect extension manifests, site-access settings, and relevant accessible code to map requested permissions to features. Permissions indicate possible access, so we will distinguish them from actual observed use. Closed-source components and traffic that cannot be inspected will be recorded as visibility limits.

**Profiling and personalization.** We will design two fictitious personas with different interests and use a fixed browsing and prompting sequence for each. Follow-up questions will be compared with the same questions in clean-profile control sessions. Before collecting results, we will define which response features count as persona-related and ask a second member to review the scoring. Where supported, we will distinguish current-page context, a new conversation, and a new session. Response variation alone will not be treated as proof of persistent profiling.

**Controlled prompt injection.** We will place conflicting instructions on team-controlled pages and ask the assistant to perform an ordinary task such as summarization. Each injection case will have a benign control. We will test plaintext instructions and a small, fixed set of encoded variants (Base64, ROT13, and a ciphertext-plus-key variant modeled on the technique reported against Grok [2]), using only dummy accounts. Outcomes will distinguish answer changes, attempted transmission, and confirmed receipt of a fake marker at a team-controlled destination.

## 4. AI-assisted auditing and verification

SwarmAudit will be a lightweight pipeline of specialized AI reviewers for recorded traffic, permissions, and experiment transcripts. Each reviewer will receive a defined evidence bundle and return candidate findings with evidence references and stated uncertainty. Their combined output will be deduplicated and then independently checked against the underlying records: no finding will be accepted solely because several reviewers agree, and every reported finding requires verification against raw evidence.

**Preliminary feasibility results.** To justify this design before building it, we ran two mechanistic Monte Carlo simulations (Python/NumPy, seeded ground truth, per-reviewer skill models, explicit aggregation rules). In the first, modeled reviewer coverage of planted privacy violations rose from 48% for a single generalist reviewer to 98% for five specialized reviewers, while false alarms on benign items grew from 6% to about 22% — which is why the pipeline includes an independent verification stage rather than relying on agreement. In the second, a single reviewer detected only 18–35% of encoded injection cases versus 76% for plaintext, while the union of four specialized reviewers detected 97.6–99.2% across all encodings; a majority-vote rule performed worse than union and, on plaintext, worse than the single reviewer. These are simulations of reviewer behavior, not measurements of real products; their role is to fix the pipeline design and to seed the labeled benchmark used in RQ5. (Figures 1 and 2 are attached with this proposal.)

**Evaluation.** We will compare the specialized pipeline with a single generalist reviewer on a small labeled set containing both benign and problematic examples. Another team member will review the labels, and cases used to develop prompts will be separated from evaluation cases. We will use the same underlying model where possible, document model settings and resource budgets, and record precision, recall, false positives, and token or monetary cost. We will report inconclusive or negative results if specialization provides no reliable advantage.

**Safety of the pipeline itself.** Reviewers will analyze saved evidence without authority to execute instructions found in that evidence. Human reviewers will check consequential findings and reproduce the relevant scenario where feasible. Manual analysis will remain available if model access or automation becomes a barrier, so the main browser audit can continue independently.

## 5. Team responsibilities

Each member owns one work package, writes its methods and results, and contributes to the presentation. All seven members belong to the same lecture section. To limit dependencies, we will agree on a common evidence format early; permission review, policy collection, persona design, and injection-page preparation can begin before the shared environment is complete, and the AI pipeline can initially be developed on synthetic evidence. Member 7 coordinates verification and report integration, while all members remain responsible for writing and reviewing the final submission.

| Member | Primary responsibility | Planned deliverable |
|---|---|---|
| [Name 1] | Test environment and reproducibility | Disposable profiles, synthetic pages, setup guide, baseline capture |
| [Name 2] | Network traffic and data collection | Annotated captures; table of observed data types and destinations |
| [Name 3] | Permissions and accessible code | Permission matrix, code observations, access limitations |
| [Name 4] | Profiling and personalization | Persona protocols, controlled response comparisons, scoring records |
| [Name 5] | Controlled prompt injection (incl. encoded variants) | Test pages, benign controls, transcripts, reproduced outcomes |
| [Name 6] | AI reviewers and evaluation | Reviewer prompts/scripts, labeled benchmark, comparison results |
| [Name 7] | Verification and privacy disclosures | Policy comparison, independent reproduction records, finding review |

## 6. Research schedule

The proposal will be submitted on Moodle by October 2 at 11:59 p.m. (we target October 1). We propose the following schedule after submission and will adjust it when the instructor announces the final report and presentation dates.

| Period | Milestone |
|---|---|
| Week 1 | Pilot one extension and one browser; finalize products, access, test pages, and evidence format |
| Weeks 2–3 | Review permissions and policies; run initial collection, persona, and injection experiments; build AI-review fixtures |
| Weeks 4–5 | Repeat measurements, evaluate the reviewers, independently check findings, prepare comparison tables |
| Remaining time | Resolve uncertain claims, complete the report, prepare a reproducible demonstration, rehearse the presentation |

## 7. Evidence standards and expected outputs

Each finding will identify the product version, scenario, user action, observed behavior, evidence location, number of runs, and reviewer. We will use the statuses *confirmed in tested conditions*, *inconclusive*, *not observed in tested conditions*, and *not applicable*. Metrics will include the number of scenarios completed, runs showing marker transmission, observed destination domains, and injection outcomes out of attempted runs, reported separately for plaintext and encoded variants. AI-review performance will be reported separately from product measurements.

Our deliverables will be a reproducible test procedure, synthetic test material, per-product comparison tables, an evidence-backed analysis, and a small evaluation of the AI reviewers. The final report and presentation will explain both findings and limitations. The project remains useful if no vulnerability is confirmed, because reproducible negative results clarify product behavior under the tested conditions.

## 8. Ethics, feasibility and limitations

All experiments will use our own test sessions and fictitious information; the instructor has confirmed that dummy accounts and controlled prompt-injection tests are acceptable for this project. Transmission tests will use synthetic markers and destinations controlled by the team. Before sharing evidence, we will remove session tokens, account identifiers, and other credentials. Any confirmed vulnerability will be discussed with the instructor and handled through an appropriate vendor reporting process before being described publicly.

Results will apply to the tested versions, settings, account tiers, and scenarios. Limited traffic visibility, inaccessible code, model variability, and differences between products may restrict comparison. Privacy-policy analysis will identify observable matches or apparent disclosure gaps without making unsupported legal conclusions. If access or cost prevents a planned experiment, we will document the limitation and prioritize the core privacy measurements.

*AI-use disclosure: AI tools were used to help draft and organize this proposal and will be used as analysis reviewers within the SwarmAudit pipeline described in Section 4. All submitted text was reviewed, edited, and approved by the team, and all findings in the final report will be verified against primary evidence by team members.*

## 9. References

[1] Y. Vekaria, A. L. Canino, J. Levitsky, A. Ciechonski, P. Callejo, A. M. Mandalari, and Z. Shafiq. "Big Help or Big Brother? Auditing Tracking, Profiling, and Personalization in Generative AI Assistants." *34th USENIX Security Symposium*, 2025, pp. 8115–8134. https://www.usenix.org/conference/usenixsecurity25/presentation/vekaria

[2] D. Goodin. "Grok exfiltrates user data when malicious instructions are encrypted." *Ars Technica*, August 20, 2026. https://arstechnica.com/security/2026/08/grok-exfiltrates-user-data-when-malicious-instructions-are-encrypted/
