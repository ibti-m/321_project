# Merlin AI RQ2 primary-source extraction draft

**Status:** Public-web capture; independent human review PENDING. No controlled installation or behavior test was performed. Quotations preserve wording; HTML whitespace is normalized.

**Bundle:** `results/bundles/MERLIN_AI_camppjleccjaphfdbohjdohecfnoikec_20261206T053358Z/rq2/`

## Identity and sources

**FACT — store display only:** `Merlin AI`; ID `camppjleccjaphfdbohjdohecfnoikec`; developer `Foyer Tech`; version `8.4.6`; updated `November 19, 2026`. [MERLIN-CWS-20261206, listing lines 1, 12–15, 96–99, 216–217; retrieved 2026-12-06T05:35:02.284958+00:00]

| Evidence | Official URL accessed | Retrieved UTC |
|---|---|---|
| MERLIN-CWS-20261206 | https://chromewebstore.google.com/detail/camppjleccjaphfdbohjdohecfnoikec | 2026-12-06T05:35:02.284958+00:00 |
| MERLIN-PRIVACY-20261206 | https://merlin.foyer.work/privacy-policy/ → https://www.getmerlin.in/privacy-policy | 2026-12-06T05:40:13.680757+00:00 |
| MERLIN-HOME-20261206 | https://getmerlin.in → https://www.getmerlin.in/ | Exact timestamp in bundle record |

Initial non-browser-header requests returned HTTP 403. Browser-header retries returned HTTP 200 and supply the English policy used below. An earlier Chinese tool rendering is not relied upon.

## Policy extraction

**FACT — scope/date:** The policy expressly covers “browser extensions (Chrome, Edge, Firefox, Safari)” and displays “Effective Date: 02 December 2026” and “Last Updated: 02 December 2026.” [MERLIN-PRIVACY-20261206, lines 12–21]

**FACT — prompts/content:** “We collect the content you provide when using our Services,” including “Text inputs, prompts, and queries you submit,” uploads, AI conversation history, and feedback. [lines 34–42]

**FACT — identifiers:** Automatically collected device information includes device/OS/browser type, “IP address and approximate location,” device/advertising IDs, and network information. [lines 51–65]

**FACT — extension activity:** The extension-specific clause states that, when installed/enabled with required permissions, Activity Data may include visited URL, previous URL, referrer, timestamp, user ID, redirects, browser, OS, navigation type, and HTTP status. “Activity Data is transmitted to our servers and stored in our backend systems and databases.” [lines 91–105]

**FACT — page content condition:** “We do not collect the content of the webpages you visit unless you explicitly use a feature that requires us to process page content (and we will disclose that separately).” [line 106]

**FACT — use/minimisation:** Activity Data is used for page-linked user features, security/fraud troubleshooting, performance, analytics and internal research. The policy says it is limited to what is necessary and not used for profiles or personalized advertising; URLs support page-aware features. [lines 107–108, 138–144]

**FACT — sharing:** The policy says personal information is not sold, identifies service-provider and integration sharing, and says Activity Data may go to vetted processors only as necessary for service improvement, law, or fraud/abuse protection. [lines 169–217]

**FACT — training/de-identified conversations:** “We may share or license de-identified data derived from your use of Merlin’s chat features, such as prompts and AI-generated responses with names, email addresses, account and user IDs and other direct identifiers removed, with selected third parties, including data partners and AI developers, for research, analytics and the development, training and evaluation of AI models.” It warns that conversations are free text and offers an onward opt-out in Settings/email. The same paragraph says browsing activity collected through the extension is not sold or shared. [lines 218–221]

**FACT — retention:** User Content is retained 30 days after deletion request unless law requires longer; Usage Data up to two years; extension browsing logs only as necessary, with shorter raw-log periods “where feasible” and aggregate/de-identified analytics thereafter. [lines 222–238]

**FACT — controls:** Account access/export, correction, deletion, marketing/cookie controls, and disabling/signing out/uninstalling for consent withdrawal are described. Withdrawal stops future processing unless law requires otherwise. [lines 208–215, 239–254]

**FACT — international processing:** Transfers may be to other countries, with safeguards including “Standard contractual clauses,” “Adequacy decisions,” and other approved mechanisms. [lines 262–266]

## Official features and store declarations

**FACT — official advertising only:**

- “Real-Time Web & File Integration - Access live data, webpages, and documents without leaving Merlin.” [MERLIN-CWS-20261206, line 35]
- “Chat with Webpages: Open the extension as a sidebar on any website. Summarize, translate, extract key points, and more—right on the spot.” [line 45]
- “Webpages: Interact directly with single or multiple site tabs—summarizing or extracting info on the fly.” [line 64]
- Homepage: “Summarize, search, repurpose and create content out of any website you visit.” [MERLIN-HOME-20261206, line 30]
- Homepage: “With Projects, add any context, create reusable knowledge bases and query repeatedly for tailored responses.” [line 42]

**FACT — CWS developer declarations:** The item handles “Personally identifiable information” and “Location”; standard declarations cover sale outside approved use cases, unrelated use/transfer, and credit/lending. [MERLIN-CWS-20261206, lines 235–246] These are not observed practices; expanded details remain UNKNOWN.

## Bounded assessment

**INFERENCE — pending independent review:** The captured policy is expressly extension-specific and unusually detailed about visited-page activity, conditional page-content processing, controls, and de-identified chat-data sharing for model training/evaluation. These disclosures are not evidence that the audited installation actually collected or transmitted data. The policy's “we will disclose that separately” wording leaves the location/mechanism of feature-time page-content disclosure UNKNOWN in this capture. No permission-to-feature necessity assessment is possible without the installed manifest.

**UNKNOWN:** Installed version/manifest/permissions, install prompts, actual consent/settings state, account tier, expanded store details, observed collection, recipients in any tested run, and actual de-identification effectiveness.

## Human-only completion

Capture the installed manifest and all prompts/settings; verify the separate page-content notice during controlled feature use; record free-tier and version details; independently check the policy mapping; and test behavior through RQ1/RQ4 without treating policy statements as observations.
