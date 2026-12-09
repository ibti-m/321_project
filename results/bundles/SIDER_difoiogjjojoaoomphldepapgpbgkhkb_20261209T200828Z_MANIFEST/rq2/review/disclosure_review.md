# Sider 5.35.11 — installed permissions vs disclosure (RQ2)

Bundle: `results/bundles/SIDER_difoiogjjojoaoomphldepapgpbgkhkb_20261209T200828Z_MANIFEST/rq2/`
Related documentary bundle: `results/bundles/SIDER_difoiogjjojoaoomphldepapgpbgkhkb_20261206T053358Z/rq2/`
Captured: installed 2026-12-09T20:02:36Z, Chrome 157.0.8103.80, Windows 11, profile "RQ2_Test" not signed in to Google; no Sider account.
Evidence IDs: SIDER-MANIFEST-20261209, SIDER-INSTALL-20261209, SIDER-CWS/PRIVACY-20261206. Drafted with AI assistance (Claude Code); needs independent re-check.

## 1. Install dialog vs manifest
- FACT: the install dialog listed one line only: "Read and change all your data on all websites" (`install/install_dialog_crop.png`).
- FACT: the manifest declares 12 API permissions — `storage`, `cookies`, `contextMenus`, `scripting`, `userScripts`, `activeTab`, `unlimitedStorage`, `tabs`, `sidePanel`, `offscreen`, `alarms`, `declarativeNetRequest` — plus hosts `<all_urls>` and `https://*.openai.com/`, optional `tabCapture` and `tabGroups`, and 9 content-script entries (`manifest/manifest_inventory.json`). All required (non-optional) permissions and hosts were granted at install with no host access withheld (`install/chrome_granted_permissions.json`).
- INFERENCE: the dialog names none of `cookies`, `tabs`, `userScripts` or `declarativeNetRequest` separately. Chrome folds them into the single all-sites warning, so a user installing it sees one line for a much larger set of capabilities. This describes how Chrome presents permissions, not something Sider hid.
- FACT: the chrome://extensions Details page lists Permissions "Read your browsing history" and "Block content on any page", Site access "On all sites", and an "Allow User Scripts" toggle that is off (`install/details_page_permissions_crop.png`, `install/details_page_user_scripts_crop.png`). INFERENCE: those two permission lines appeared on the Details page but not in the install dialog; `userScripts` code cannot run until the user turns that toggle on.

## 2. Broad or sensitive capabilities
- FACT: all-sites host access plus `cookies` gives the capability to read and change cookies of any site.
- FACT: `<all_urls>` content scripts run in all frames, including `about:blank` frames, two of them from `document_start` (content_scripts[2] and [6]).
- FACT: there are content scripts on about 200 search-engine result pages, YouTube, Netflix, zaobao.com, Google Docs and chat.openai.com.
- FACT: `userScripts` lets the extension run user-script code in pages (Chrome requires a separate user toggle).
- Other FACT: the extension-pages CSP allows scripts from `http://localhost:8097/`. Purpose UNKNOWN; no claim is made.

## 3. Optional permissions and content scripts
- `tabCapture` (optional) maps to "Record meetings, lectures, videos, or web audio" (listing line 68) and the manifest command "Record the current tab" (INFERENCE).
- Netflix and zaobao.com content scripts: no captured feature text explains them (UNKNOWN).

## 4. Policy coverage
| Item | Label | Basis |
|---|---|---|
| Page text the user asks Sider to read | **Disclosed** | Privacy line 24 includes "browser extensions"; line 55: "web-page text you ask us to read or summarize"; line 67: no training on Content. |
| Recorded audio (`tabCapture`) | **Disclosed** | Line 55: "audio you record". |
| Other sites' cookies accessible via `cookies` + `<all_urls>` | **Unclear/partial** | Lines 85–95 describe cookies Sider sets on its own website/apps; no passage explains extension access to cookies of other sites. |
| Agent actions in "logged-in sessions" (Sider Hand) | **Unclear/partial** | Listing line 40 advertises use of logged-in sessions; no policy passage specifically addresses agent browsing data. |
| Tab URLs/titles (`tabs`), search-result pages, site customisations (`userScripts`) | **Unclear/partial** | No specific passage; line 55 covers only text the user asks to be read. |
| Store declaration | FACT | PII and Website content (`install/listing_details_and_privacy.png`). |

## 5. Candidate disclosure gap (pending independent review)
Capability-only: "The captured policy does not specifically explain the data handling associated with the declared `cookies` capability across all sites, or with agent actions in the user's logged-in sessions" (INFERENCE; SIDER-MANIFEST-20261209 permissions[1], host_permissions[1]; SIDER-CWS-20261206 line 40; SIDER-PRIVACY-20261206 lines 55, 85–95). No collection is claimed.

## 6. Limits
Capability only; no behaviour tested; no account. Claude in Chrome was present in the profile (deviation).

## Independent review
Reviewer: ________  Date: ________  Result: ________
