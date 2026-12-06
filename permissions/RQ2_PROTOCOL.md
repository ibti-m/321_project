# RQ2 Protocol — Permissions, Advertised Features, and Privacy Disclosure

## 1. Status and scope

**Evidence status:** No verified product manifests, Chrome Web Store listing captures, or policy snapshots have been supplied. All product-specific fields below therefore remain **UNKNOWN**. The target names are Monica, Sider, Merlin AI, and MaxAI; their presence here is not evidence of any permission, feature, version, or practice.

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

Every blank/UNKNOWN cell below awaits a verified bundle. Replace values only with evidence-linked FACTs or explicitly labeled INFERENCEs.

### 7.1 Capture and source inventory

| Target | Extension ID | Installed version | Manifest version / SHA-256 | Listing evidence ID / accessed UTC | Install-dialog evidence ID | Policy URL / evidence ID / accessed UTC | Status |
|---|---|---|---|---|---|---|---|
| Monica | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | Not captured |
| Sider | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | Not captured |
| Merlin AI | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | Not captured |
| MaxAI | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | Not captured |

### 7.2 Listing permissions versus installed manifest

| Target | Listing permission/warning (verbatim) | Listing evidence locator | Manifest field and literal value | Manifest evidence locator | Match / mismatch / not comparable | Review status |
|---|---|---|---|---|---|---|
| Monica | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | Not reviewed |
| Sider | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | Not reviewed |
| Merlin AI | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | Not reviewed |
| MaxAI | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | Not reviewed |

Add one row per literal item; use more than one row per target when evidence exists. Similar wording alone does not establish a source-to-source match.

### 7.3 Official features

| Target | Official feature quotation | Official URL / section | Evidence ID / accessed UTC | Feature availability/tier notes | Analyst interpretation |
|---|---|---|---|---|---|
| Monica | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN |
| Sider | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN |
| Merlin AI | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN |
| MaxAI | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN |

### 7.4 Permission matrix (blank product rows)

Use `permissions/permission_matrix_template.csv` for the full row-level matrix. The following is a report-facing summary, not a substitute for that matrix.

| Target | Permission / host pattern | Capability (FACT) | Required by advertised feature? (INFERENCE + feature ref) | Observed in use? (test ref) | Policy discloses related collection? (policy ref) | Assessment status |
|---|---|---|---|---|---|---|
| Monica | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | Not captured |
| Sider | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | Not captured |
| Merlin AI | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | Not captured |
| MaxAI | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | Not captured |

### 7.5 Policy and disclosure-gap review

| Target | Capability/feature/observation ref | Relevant policy quotation + locator | Coverage label | Gap rationale and alternatives (INFERENCE) | Independent reviewer / status |
|---|---|---|---|---|---|
| Monica | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | Not reviewed |
| Sider | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | Not reviewed |
| Merlin AI | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | Not reviewed |
| MaxAI | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | Not reviewed |

## 8. Verification and reporting checklist

Before replacing report §4.2 placeholders:

- [ ] All four targets have an evidence bundle, or missing targets are explicitly reported as not measured.
- [ ] Listing identity, installed extension ID, version, timestamps, and manifest hash are recorded.
- [ ] Store wording and manifest literals are transcribed exactly and compared without conflation.
- [ ] Automated inventories were checked against raw manifests, including optional and MV2 host entries.
- [ ] Every feature link and observed-use claim has a primary evidence reference.
- [ ] Policy quotations preserve qualifiers and policy coverage/access limitations.
- [ ] Every product-specific statement is traceable as FACT, INFERENCE, or UNKNOWN.
- [ ] Candidate gaps passed §6 and independent review; no legal conclusions are made.
- [ ] Broad permissions are described as capabilities, not abuse; absence of evidence is not reported as absence of practice.
- [ ] Failed captures, version drift, inaccessible policies, and untested behavior remain visible in limitations.

If evidence is not available by the results lock, report RQ2 as **not measured** rather than filling tables from memory, search snippets, other versions, or unverified claims.

## 9. Report wording template (not a result)

> We compared the installed manifests and Chrome Web Store disclosures for [captured targets/versions] with official feature descriptions and privacy-policy snapshots accessed on [dates]. Manifest permissions establish potential capability, not observed use. [Evidence-linked summary of broad capabilities and functional rationales.] [Independently verified disclosure coverage/gaps, labeled as documentary inferences.] [Missing captures, untested behavior, and policy ambiguity.] No conclusion about misuse or legal compliance follows from permission breadth alone.
