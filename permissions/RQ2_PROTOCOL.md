# RQ2 Protocol — Permissions, Advertised Features, and Privacy Disclosure

## 1. Status and scope

**Evidence status (updated 2026-12-09):** All four targets now have two kinds of preserved evidence.
- 2026-12-06 documentary bundles (`results/bundles/<TARGET>_<ID>_20261206T*/rq2/`): store listing, official features, privacy policy.
- 2026-12-09 installed-manifest bundles (`results/bundles/<TARGET>_<ID>_20261209T*_MANIFEST/rq2/`): installed `manifest.json`, install dialog, `chrome://extensions` Details page, Chrome's granted-permission record, permission matrix, disclosure review.

Every candidate disclosure finding is **pending independent review** (§6 criterion 5). Observed use was not tested in RQ2 and remains UNKNOWN.

This protocol operationalizes report §3 and §4.2: compare the installed extension's manifest with advertised features and privacy-policy disclosures. Permissions describe **potential capability**, not observed use. Store-listing permission text and the installed manifest are separate evidence sources and must not be treated as interchangeable.

Do not turn the examples in `permission_matrix_template.csv` into product findings. Do not report a result until its underlying evidence has been captured and independently checked.

## 2. Evidence labels and decision rules

Label every material statement and table cell with one of these statuses:

- **FACT:** Directly supported by a cited, preserved primary artifact (for example, a literal manifest key, listing text, or policy passage). Include the evidence ID and exact location. A fact remains scoped to the captured version and access time.
- **INFERENCE:** An analyst interpretation explicitly derived from named FACTs. State the reasoning and plausible alternatives. Examples include whether a capability appears related to a feature or whether a disclosure is specific enough for this audit.
- **UNKNOWN:** Evidence is missing, inaccessible, ambiguous, contradictory, or not yet reviewed. Do not convert silence, an empty field, a failed fetch, or absence of observed use into `no`.

Additional rules:

1. Quote only text visible in the preserved artifact; record surrounding context and never silently repair wording.
2. A store listing, install dialog, manifest, policy, and observed network behavior can disagree. Preserve and report the disagreement rather than choosing the most convenient source.
3. `not observed` means only that use was not observed in documented tests. It does not prove that a permission is unused.
4. `not applicable` is reserved for a feature or data type demonstrably absent from the product's advertised/tested scope. Otherwise use UNKNOWN.
5. A second reviewer must verify each final FACT and each disclosure-gap INFERENCE against the evidence ID. Reviewer agreement alone does not create evidence.

## 3. Bundle layout and provenance

Create one bundle per target under `results/bundles/` using a stable extension ID and capture timestamp. A suggested RQ2 structure is:

```text
results/bundles/<TARGET>_<EXTENSION_ID>_<UTC_TIMESTAMP>/rq2/
  bundle_record.json
  listing/listing.html
  listing/listing.png
  listing/permissions.png
  manifest/manifest.json
  manifest/install-dialog.png
  features/features.md
  policy/policy.html
  policy/policy.pdf-or-text.txt
  policy/policy-context.png
  review/permission_matrix.csv
  review/disclosure_review.md
```

Preserve original artifacts; put annotations and redactions in separate copies. Do not include cookies, tokens, account credentials, personal browsing data, or unrelated downloads.

For each bundle, `bundle_record.json` or an equivalent evidence index should record:

- target, Chrome Web Store extension ID, canonical listing URL, and installed version exactly as observed;
- manifest `manifest_version`, manifest SHA-256, and source path;
- browser name/version, operating system, clean-profile identifier, account tier, and relevant settings;
- capture timestamps in UTC with timezone explicitly stated, capture tool/method, and capturer;
- policy URL, any linked policy documents, access timestamp, redirects, and retrieval failures;
- evidence IDs, filenames, SHA-256 hashes, page/section/JSON-pointer locations, and reviewer/check date;
- deviations, inaccessible sources, substitutions, and unresolved contradictions.

Hash raw files at capture and again before reporting. A filename or screenshot alone is not sufficient provenance.

## 4. Capture procedure

### A. Chrome Web Store listing and official features

1. Start in the designated clean test profile. Navigate to the canonical listing by extension ID; check that the product identity and developer identity match the intended target.
2. Record the full URL, extension ID, access timestamp, displayed version if present, and any listing update date exactly as displayed. Do not infer dates from download metadata.
3. Save the complete rendered page where feasible and screenshots of identity, feature description, and the listing's permission/privacy disclosures. Record the UI route used to open each disclosure.
4. Transcribe listing permission labels/warnings verbatim into the listing table. Keep them separate from manifest entries. If the store supplies no permission text, mark UNKNOWN/unavailable with the attempted route, not `none`.
5. Capture official feature claims from the listing and linked official product documentation. Record exact quotations, URLs, sections, and access times. Avoid third-party reviews as evidence of official features.
6. Note paywalls, login requirements, dynamic content, locale, and truncated UI. Archive enough context for a reviewer to reproduce the interpretation.

### B. Installed `manifest.json` and install-time evidence

1. Install the exact listing target in the clean profile. Capture the install dialog and any subsequent permission prompts verbatim, with timestamp and browser version.
2. Record the installed version and internal extension ID from the browser's extension details. Enable developer details only as needed; do not alter the extension.
3. Copy the installed `manifest.json` from that browser profile into the evidence bundle without modifying it. Record its original path separately from the bundle copy and compute SHA-256.
4. Run `python permissions/analyze_manifest.py path/to/manifest.json --output path/to/manifest_inventory.json`. Treat this output only as an inventory, not a risk assessment.
5. Inventory top-level `permissions`, `host_permissions`, `optional_permissions`, and `optional_host_permissions`. Also inspect `content_scripts[*].matches` and other manifest-declared site access separately so it is not mistaken for `host_permissions`.
6. For MV2, distinguish host/match patterns embedded in `permissions` from API permission names. Preserve the raw manifest so automated classification can be checked.
7. Capture externally_connectable, content security, or web-accessible-resource declarations only if relevant to a specific research question; do not silently expand the matrix's definition of “permission.”
8. If installation or extraction fails, retain screenshots/logs and mark the corresponding entries UNKNOWN. Never substitute an online manifest or another version without a separately documented comparison.

### C. Privacy policy and related disclosure documents

1. Follow the listing/developer's official privacy-policy link. Save the policy at the time of access, its final URL after redirects, access timestamp, and a readable text/PDF rendering. Capture screenshots for text whose context would otherwise be lost.
2. Follow clearly linked data-use, retention, subprocessors, security, cookie, or terms documents only when needed to interpret the policy. Record each as a separate artifact; do not merge their authors or dates.
3. Record displayed effective/update dates verbatim. If absent, say absent; access date is not an effective date.
4. Search with context for: page/content and prompt collection; browsing history, URLs, cookies, and identifiers; form inputs; feature processing; purposes; legal/product terminology; third-party/service-provider sharing; retention; deletion; user controls; international processing; and policy changes. Search terms are discovery aids, not findings.
5. For each relevant passage, preserve an exact quotation with nearby qualifiers and exceptions plus a section heading or stable locator. Record explicit denials as well as disclosures. Absence after a documented full-document review may support “not found in captured policy,” not proof that no practice occurs.
6. If the policy is generic across multiple products, inaccessible, dynamically rendered, or does not clearly cover the extension, record that limitation and avoid attributing product-specific coverage without support.

## 5. Feature-to-permission and use review

For each manifest permission or host pattern, create one matrix row. Deduplicate repeated strings within the same source field but retain their original fields in the inventory. Keep optional and granted-at-install capabilities distinguishable.

Populate `what_it_enables` with a conservative capability description tied to browser documentation or the manifest syntax, citing the documentation in notes. Do not claim that the extension actually reads, transmits, retains, or shares data from this field alone.

For `required_by_advertised_feature(yes/no)`:

- `yes` requires an INFERENCE linking a cited official feature to the capability and explaining why it is needed for the documented operation.
- `no` requires affirmative evidence that no advertised feature requires it, not merely failure to find an explanation.
- If the relationship is plausible but alternatives remain, leave the CSV field blank and mark `UNKNOWN` in notes pending team review; do not force a binary classification.
- Broad host access may support multiple features. Do not assume a narrower technical implementation was available without checking browser constraints.

For `observed_in_use(yes/no/not_tested)`:

- Use `yes` only for a cited RQ1/RQ4 observation that demonstrates the specific capability, not just a network connection.
- Use `no` only where a defined test could have exercised the capability and directly observed its absence with adequate instrumentation; this remains scoped to that test.
- Otherwise use `not_tested` and explain visibility limits. RQ2 alone normally cannot establish observed use.

### Permission-risk reasoning

Assess **capability exposure**, **functional justification**, **observed behavior**, and **disclosure** as separate dimensions:

1. **Capability:** What data or actions could the declared access technically permit, under which user gesture/site/optional-grant conditions?
2. **Scope and context:** Is access broad or narrow, host-specific or all-site, required or optional, and invoked only after user action or potentially persistent?
3. **Functional rationale:** Which cited advertised features could require it? Are there plausible benign explanations or less-privileged designs? Mark the assessment INFERENCE.
4. **Behavior:** What did controlled tests actually show? Keep this distinct from manifest capability.
5. **Disclosure:** Which captured passages describe related collection/use/sharing, and with what specificity?

Broad access is neither evidence of abuse nor proof of maliciousness. Conversely, a plausible feature rationale is not proof of necessity, safety, actual use, or adequate disclosure. Avoid “spyware,” “exfiltration,” “unnecessary,” and legal/compliance conclusions unless independently supported under a separately defined standard.

## 6. Disclosure-gap criteria

A disclosure gap is a **scoped INFERENCE about documentary coverage**, not a legal conclusion. For each permission/feature/data practice, compare the capability or verified observation with all captured policy context.

Use these labels in `review/disclosure_review.md`:

- **Disclosed:** A specific passage reasonably describes the relevant data/capability and enough of the collection/use context to map it to the item. Record quotation and mapping rationale.
- **Unclear/partial:** A passage exists but is generic, internally ambiguous, qualified, product-scope unclear, or omits a material element needed for this audit's mapping (for example, the relevant data type or feature relationship). Identify exactly what remains unresolved.
- **Not disclosed in captured policy:** After full-document and linked-document review, no passage addressing the relevant item was found. State documents searched, search/review method, and access times. This does not establish that the practice occurs or that another policy does not exist.
- **Not applicable:** There is verified evidence that the item/data practice is outside scope. Do not use this merely because evidence is missing.
- **UNKNOWN:** Policy capture or review is incomplete.

Call something a candidate **disclosure gap** only when:

1. a manifest capability, official feature, or verified observation is anchored to an evidence ID;
2. the relevant data/action and audit question are stated precisely;
3. all captured policy documents and relevant qualifiers have been reviewed;
4. no adequate passage is found (`not disclosed`) or the passage fails the stated specificity requirement (`unclear/partial`);
5. an independent reviewer confirms the quotation mapping and the absence/ambiguity claim.

Do not infer collection from a permission alone and then call that collection undisclosed. Phrase capability-only findings as, for example, “The captured policy does not specifically explain the data handling associated with this declared capability,” and state the inferential nature. Separate policy silence, vague wording, and contradictions.

## 7. Blank evidence tables for the four targets

Filled 2026-12-09 from the preserved bundles (drafted with AI assistance). Every cell must be re-checked by the independent reviewer against the cited evidence.

### 7.1 Capture and source inventory

| Target | Extension ID | Installed version | Manifest version / SHA-256 | Listing evidence ID / accessed UTC | Install-dialog evidence ID | Policy URL / evidence ID / accessed UTC | Status |
|---|---|---|---|---|---|---|---|
| Monica | `ofpnmcalabcbjgholdjcjblkibolbppb` | 9.0.24 | MV3 / `82ed32127a8812189ba2f2ae46392de834c0dd14b6940e5d72d88c69afc0e6c9` | MONICA-CWS-20261206 / 2026-12-06T04:13:47Z; screenshots MONICA-INSTALL-20261209 / 2026-12-09 19:57–19:59Z | MONICA-INSTALL-20261209 `install/install_dialog.png` (2026-12-09T19:58:55Z) | https://monica.im/privacy / MONICA-PRIVACY-20261206 / 2026-12-06T04:10:30Z | Captured; review pending |
| Sider | `difoiogjjojoaoomphldepapgpbgkhkb` | 5.35.11 | MV3 / `3b50bb2b20e18962773caa45341163e1e5587014e2275910d2c05450509fc21d` | SIDER-CWS-20261206 / 2026-12-06T05:35:01Z; screenshots SIDER-INSTALL-20261209 / 2026-12-09 20:00–20:02Z | SIDER-INSTALL-20261209 `install/install_dialog.png` (2026-12-09T20:00:59Z) | https://sider.ai/policies/privacy / SIDER-PRIVACY-20261206 / 2026-12-06T05:40:13Z | Captured; review pending |
| Merlin AI | `camppjleccjaphfdbohjdohecfnoikec` | 8.4.6 | MV3 / `ab80433358af07e8e9c96611d6fac9a9d499e493cf690b63afa75c0e31379c21` | MERLIN-CWS-20261206 / 2026-12-06T05:35:02Z; screenshots MERLIN-INSTALL-20261209 / 2026-12-09 20:03–20:04Z | MERLIN-INSTALL-20261209 `install/install_dialog.png` (2026-12-09T20:04:10Z) | https://www.getmerlin.in/privacy-policy / MERLIN-PRIVACY-20261206 / 2026-12-06T05:40:13Z | Captured; review pending |
| MaxAI | `mhnlakgilnojmhinhkckjpncpbhabphi` | 8.37.5 | MV3 / `2736b508068044d85dfaf334f0c37c672cf541a130db017c910d93e675e3cd81` | MAXAI-CWS-20261206 / 2026-12-06T05:35:02Z; screenshots MAXAI-INSTALL-20261209 / 2026-12-09 20:05–20:19Z | MAXAI-INSTALL-20261209 `install/install_dialog.png` (second install, 2026-12-09T20:18:33Z) | https://www.maxai.co/privacy/ / MAXAI-PRIVACY-20261206 / 2026-12-06T05:39:07Z | Captured; review pending |

Bundles: `results/bundles/MONICA_ofpnmcalabcbjgholdjcjblkibolbppb_20261209T195403Z_MANIFEST/rq2/`; `results/bundles/SIDER_difoiogjjojoaoomphldepapgpbgkhkb_20261209T200828Z_MANIFEST/rq2/`; `results/bundles/MERLIN_AI_camppjleccjaphfdbohjdohecfnoikec_20261209T200828Z_MANIFEST/rq2/`; `results/bundles/MAXAI_mhnlakgilnojmhinhkckjpncpbhabphi_20261209T201914Z_MANIFEST/rq2/`. Environment: Chrome 157.0.8103.80, Windows 11, fresh profile, not signed in, no extension accounts. Store-displayed version on 2026-12-09 matched the installed version for all four.

### 7.2 Listing permissions versus installed manifest

| Target | Listing permission/warning (verbatim) | Listing evidence locator | Manifest field and literal value | Manifest evidence locator | Match / mismatch / not comparable | Review status |
|---|---|---|---|---|---|---|
| All four | The store listing showed no permission list; only the Privacy data-type labels | `install/listing_details_and_privacy.png` in each bundle | — | — | Not comparable: the store has no permission text, so the install dialog and Details page are the browser-displayed sources | Pending review |
| Monica | Install dialog: “Read and change all your data on all websites”. Details page: no permission lines; Site access “On all sites” | MONICA-INSTALL-20261209 `install/install_dialog_crop.png`, `install/details_page_permissions_crop.png` | `host_permissions: ["<all_urls>"]`; `permissions: storage, scripting, sidePanel, contextMenus`; optional `tabs, tabGroups, activeTab` | MONICA-MANIFEST-20261209 `#/host_permissions`, `#/permissions`, `#/optional_permissions` | Partial: the one dialog line corresponds to `<all_urls>`; the API permissions produce no warning | Pending review |
| Sider | Install dialog: “Read and change all your data on all websites”. Details page: “Read your browsing history”, “Block content on any page”; “Allow User Scripts” off | SIDER-INSTALL-20261209 `install/install_dialog_crop.png`, `install/details_page_permissions_crop.png`, `install/details_page_user_scripts_crop.png` | `<all_urls>`, `https://*.openai.com/`; 12 API permissions incl. `cookies`, `tabs`, `userScripts`, `declarativeNetRequest`; optional `tabCapture`, `tabGroups` | SIDER-MANIFEST-20261209 | Partial: `cookies`, `tabs`, `userScripts` and `declarativeNetRequest` are not named in the install dialog | Pending review |
| Merlin AI | Install dialog: “Read and change all your data on all websites”. Details page: “Read your browsing history” | MERLIN-INSTALL-20261209 `install/install_dialog_crop.png`, `install/details_page_permissions_crop.png` | `https://*/*`; `tabs`, `webNavigation`, `webRequest`, `scripting` and 4 more; optional `identity`, optional host `<all_urls>` | MERLIN-MANIFEST-20261209 | Partial: `tabs`/`webNavigation`/`webRequest` not named in the install dialog | Pending review |
| MaxAI | Install dialog: “Read and change all your data on all websites”, “Read and modify data you copy and paste”. Details page adds “Read your browsing history” | MAXAI-INSTALL-20261209 `install/install_dialog.png`, `install/details_page_permissions_crop.png` | `<all_urls>`; `tabs`, `clipboardRead`, `clipboardWrite`, `declarativeNetRequestWithHostAccess`, `scripting`, `storage`, `contextMenus` | MAXAI-MANIFEST-20261209 | Partial: the clipboard line corresponds to `clipboardRead`; `tabs` appears only on the Details page | Pending review |

Add one row per literal item; use more than one row per target when evidence exists. Similar wording alone does not establish a source-to-source match.

### 7.3 Official features

| Target | Official feature quotation | Official URL / section | Evidence ID / accessed UTC | Feature availability/tier notes | Analyst interpretation |
|---|---|---|---|---|---|
| Monica | “Webpage Summary: Get summaries without reading entire webpages.” | Chrome Web Store listing, line 53 of `listing.visible_text.txt` | MONICA-CWS-20261206 / 2026-12-06T04:13:47Z | Tier UNKNOWN; full feature list in `permissions/monica/MONICA_RQ2_EXTRACTION.md` | INFERENCE: page features plausibly use all-site host access |
| Sider | “Chat with PDFs, images, webpages, and multiple tabs” | Chrome Web Store listing, line 55 | SIDER-CWS-20261206 / 2026-12-06T05:35:01Z | Tier UNKNOWN; see `permissions/sider/SIDER_RQ2_EXTRACTION.md` | INFERENCE: supports `<all_urls>` and `tabs` |
| Merlin AI | “Chat with Webpages: Open the extension as a sidebar on any website” | Chrome Web Store listing, line 45 | MERLIN-CWS-20261206 / 2026-12-06T05:35:02Z | Tier UNKNOWN; see `permissions/merlin/MERLIN_RQ2_EXTRACTION.md` | INFERENCE: supports host access; no feature text found for `webNavigation`/`webRequest` |
| MaxAI | “With the AI sidebar, you can ask questions about the webpage you're viewing” | Chrome Web Store listing, line 34 | MAXAI-CWS-20261206 / 2026-12-06T05:35:02Z | Tier UNKNOWN; see `permissions/maxai/MAXAI_RQ2_EXTRACTION.md` | INFERENCE: supports host access; no feature text found for `clipboardRead` |

Per-permission feature links, with line references, are in each bundle's `review/permission_matrix.csv`.

### 7.4 Permission matrix (summary rows)

Use `permissions/permission_matrix_template.csv` for the full row-level matrix. The following is a report-facing summary, not a substitute for that matrix.

| Target | Permission / host pattern | Capability (FACT) | Required by advertised feature? (INFERENCE + feature ref) | Observed in use? (test ref) | Policy discloses related collection? (policy ref) | Assessment status |
|---|---|---|---|---|---|---|
| Monica | `<all_urls>` + `<all_urls>` content script | Read/change data on every site; script on every page | Yes — Webpage Summary (CWS line 53) | not_tested | Unclear — privacy line 60 denies collecting site/content data; line 71 scope | Pending review |
| Sider | `cookies` with `<all_urls>` | Read/change cookies of any site | UNKNOWN — possibly Hand “logged-in sessions” (CWS line 40) | not_tested | Unclear — lines 85–95 cover Sider's own cookies only | Pending review |
| Sider | `tabCapture` (optional) | Capture tab audio/video if granted | Yes — recording (CWS line 68) | not_tested | Yes — privacy line 55 “audio you record” | Pending review |
| Merlin AI | `tabs`, `webNavigation`, `webRequest` with `https://*/*` | URL/title of tabs, navigation events, request metadata | UNKNOWN for `webNavigation`/`webRequest` | not_tested | Yes — privacy lines 91–106 list visited URLs, referrer, navigation type, redirects, status | Pending review |
| MaxAI | `clipboardRead` | Read clipboard contents | UNKNOWN — no feature text; listing line 87 “no copying or pasting required” | not_tested | No — no clipboard/copy/paste passage in captured policy | Pending review |
| MaxAI | `<all_urls>` + content scripts in all frames | Read/change data on every site | Yes — sidebar page questions (CWS line 34) | not_tested | Yes — privacy line 63 page title/text/URL when a page feature is used | Pending review |

Full row-level matrices: `review/permission_matrix.csv` in each 2026-12-09 bundle (Monica 10 rows, Sider 22, Merlin AI 16, MaxAI 11).

### 7.5 Policy and disclosure-gap review

| Target | Capability/feature/observation ref | Relevant policy quotation + locator | Coverage label | Gap rationale and alternatives (INFERENCE) | Independent reviewer / status |
|---|---|---|---|---|---|
| Monica | MONICA-MANIFEST-20261209 `#/host_permissions/0`; MONICA-CWS-20261206 line 53 | “We collect no information on the sites you visit or the content you engage with.” (MONICA-PRIVACY-20261206 line 60); policy “applies to the mobile application or website” (line 71) | Unclear/partial (contradiction) | All-site page access plus advertised summarisation versus a blanket denial; alternative: the denial may refer only to passive browsing, or the extension may be covered elsewhere | Not reviewed |
| Sider | SIDER-MANIFEST-20261209 `#/permissions/1` (`cookies`), `#/host_permissions/1`; SIDER-CWS-20261206 line 40 | Cookie section lines 85–95 (Sider's own site/apps); line 55 page text “you ask us to read” | Unclear/partial | Policy does not specifically explain handling of other sites' cookies or agent actions in logged-in sessions; alternative: cookies may be used only locally | Not reviewed |
| Merlin AI | MERLIN-INSTALL-20261209 `install/listing_details_and_privacy.png` (store label: PII, Location) | Privacy §2.5 lines 91–106 (browsing activity data transmitted to servers) | Disclosed in policy; store label inconsistent | The vendor's two disclosures disagree; this is not a policy gap | Not reviewed |
| MaxAI | MAXAI-MANIFEST-20261209 `#/permissions/4` (`clipboardRead`); MAXAI-INSTALL-20261209 `install/install_dialog.png` | None found: full-text search for clipboard/copy/paste on 2026-12-09 (only unrelated hits, lines 92, 128) | Not disclosed in captured policy (capability only) | No clipboard read observed; permission may serve an undocumented feature | Not reviewed |

Details and limits: `review/disclosure_review.md` in each 2026-12-09 bundle.

## 8. Verification and reporting checklist

Before replacing report §4.2 placeholders:

Ticked 2026-12-09 by the RQ2 owner (drafted with AI assistance); the independent reviewer should confirm each tick. The independent-review item stays open until the reviewer signs each `disclosure_review.md`.

- [x] All four targets have an evidence bundle, or missing targets are explicitly reported as not measured.
- [x] Listing identity, installed extension ID, version, timestamps, and manifest hash are recorded.
- [x] Store wording and manifest literals are transcribed exactly and compared without conflation.
- [x] Automated inventories were checked against raw manifests, including optional and MV2 host entries.
- [x] Every feature link and observed-use claim has a primary evidence reference.
- [x] Policy quotations preserve qualifiers and policy coverage/access limitations.
- [x] Every product-specific statement is traceable as FACT, INFERENCE, or UNKNOWN.
- [ ] Candidate gaps passed §6 and independent review; no legal conclusions are made.
- [x] Broad permissions are described as capabilities, not abuse; absence of evidence is not reported as absence of practice.
- [x] Failed captures, version drift, inaccessible policies, and untested behavior remain visible in limitations.

If evidence is not available by the results lock, report RQ2 as **not measured** rather than filling tables from memory, search snippets, other versions, or unverified claims.

## 9. Report wording template (not a result)

> We compared the installed manifests and Chrome Web Store disclosures for [captured targets/versions] with official feature descriptions and privacy-policy snapshots accessed on [dates]. Manifest permissions establish potential capability, not observed use. [Evidence-linked summary of broad capabilities and functional rationales.] [Independently verified disclosure coverage/gaps, labeled as documentary inferences.] [Missing captures, untested behavior, and policy ambiguity.] No conclusion about misuse or legal compliance follows from permission breadth alone.
