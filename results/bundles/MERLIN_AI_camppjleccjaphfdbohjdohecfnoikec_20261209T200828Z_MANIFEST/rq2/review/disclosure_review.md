# Merlin AI 8.4.6 — installed permissions vs disclosure (RQ2)

Bundle: `results/bundles/MERLIN_AI_camppjleccjaphfdbohjdohecfnoikec_20261209T200828Z_MANIFEST/rq2/`
Related documentary bundle: `results/bundles/MERLIN_AI_camppjleccjaphfdbohjdohecfnoikec_20261206T053358Z/rq2/`
Captured: installed 2026-12-09T20:04:35Z, Chrome 157.0.8103.80, Windows 11, profile "RQ2_Test" not signed in to Google; no Merlin account (the "Register" tab Merlin opened was closed).
Evidence IDs: MERLIN-MANIFEST-20261209, MERLIN-INSTALL-20261209, MERLIN-CWS/PRIVACY-20261206. Drafted with AI assistance (Claude Code); needs independent re-check.

## 1. Install dialog vs manifest
- FACT: the install dialog listed one line only: "Read and change all your data on all websites" (`install/install_dialog_crop.png`).
- FACT: the manifest declares `sidePanel`, `storage`, `contextMenus`, `tabs`, `alarms`, `webNavigation`, `webRequest`, `scripting`, host `https://*/*`, optional `identity` and optional host `<all_urls>`, and 6 content-script entries (all URLs, Gmail, LinkedIn, X/Twitter, YouTube). The API permissions and `https://*/*` were granted at install (`install/chrome_granted_permissions.json`).
- INFERENCE: `tabs`, `webNavigation` and `webRequest` are not named in the dialog; Chrome folds them into the all-sites warning.
- FACT: the chrome://extensions Details page lists Permission "Read your browsing history" and Site access "On all sites" (`install/details_page_permissions_crop.png`). INFERENCE: this line, which corresponds to `tabs`/`webNavigation`, did not appear in the install dialog.

## 2. Broad or sensitive capabilities
- FACT: `tabs` + `webNavigation` + `webRequest` on all HTTPS sites give the capability to see each tab's URL and title, every navigation and its type, and request/response metadata such as redirects and status codes.
- FACT: one YouTube content script runs in the page's MAIN world at `document_start`.

## 3. Policy coverage
| Item | Label | Basis |
|---|---|---|
| Visited-page activity (URLs, previous URL, referrer, redirects, navigation type, HTTP status) | **Disclosed** | Privacy lines 91–106 (§2.5) list these fields and state "Activity Data is transmitted to our servers"; lines 138–144 give uses; line 212: not used for personalised advertising. |
| Mapping of those fields to `tabs`/`webNavigation`/`webRequest` | INFERENCE | The listed fields correspond to data these APIs expose (lines 95–104). This is a documentary match, not observed collection. |
| Page content (Gmail, LinkedIn, X, YouTube, any page) | **Unclear/partial** | Line 106: content is not collected "unless you explicitly use a feature that requires us to process page content (and we will disclose that separately)". The separate disclosure was not found in captured sources. |
| Google sign-in (`identity`, optional) | **Disclosed** | Lines 283–288. |

## 4. Store declaration vs policy (preserved disagreement, protocol §2 rule 2)
- FACT: the Chrome Web Store privacy section declares only "Personally identifiable information" and "Location" (`install/listing_details_and_privacy.png`; MERLIN-CWS-20261206 lines 238–240).
- FACT: the policy says the extension collects visited-page URLs and related activity data (lines 91–106).
- INFERENCE (candidate, pending independent review): the store's data-type declaration does not list a category for browsing activity ("Web history" / "User activity") that the policy itself says the extension collects, and that the declared permissions make technically possible. This is an inconsistency between two of the vendor's own disclosures, not a policy gap.

## 5. Limits
Capability and documentary statements only; actual collection was not tested in RQ2. Expanded "See details" text was not captured for Merlin. Claude in Chrome was present in the profile (deviation).

## Independent review
Reviewer: ________  Date: ________  Result: ________
