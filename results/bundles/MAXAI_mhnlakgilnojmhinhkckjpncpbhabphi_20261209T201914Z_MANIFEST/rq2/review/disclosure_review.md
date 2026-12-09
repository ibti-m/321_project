# MaxAI 8.37.5 — installed permissions vs disclosure (RQ2)

Bundle: `results/bundles/MAXAI_mhnlakgilnojmhinhkckjpncpbhabphi_20261209T201914Z_MANIFEST/rq2/`
Related documentary bundle: `results/bundles/MAXAI_mhnlakgilnojmhinhkckjpncpbhabphi_20261206T053358Z/rq2/`
Captured: first installed 2026-12-09 about 20:06Z, then removed and re-added at 2026-12-09T20:19:13Z so the install dialog could be captured. Chrome 157.0.8103.80, Windows 11, profile "RQ2_Test", not signed in to Google; no MaxAI account (the onboarding sign-in page was not used).
Evidence IDs: MAXAI-MANIFEST-20261209, MAXAI-INSTALL-20261209, MAXAI-CWS/PRIVACY-20261206. Drafted with AI assistance (Claude Code); needs independent re-check.

## 1. Install dialog, Details page and manifest
- FACT: the install dialog listed two lines (`install/install_dialog.png`):
  - "Read and change all your data on all websites"
  - "Read and modify data you copy and paste"
- FACT: the chrome://extensions Details page lists the following (`install/details_page_permissions_crop.png`):
  - Permissions: "Read your browsing history" and "Read and modify data you copy and paste"
  - Site access: "On all sites"
- FACT: the manifest declares:
  - permissions: `tabs`, `scripting`, `storage`, `contextMenus`, `clipboardRead`, `clipboardWrite`, `declarativeNetRequestWithHostAccess`
  - host access: `<all_urls>`
  - 5 content-script entries: three on `<all_urls>`, one on maxai.co, and one on docs.google.com in the MAIN world
  - no optional permissions
- FACT: everything was granted at install, with no host access withheld (`install/chrome_granted_permissions.json`).
- FACT: removing the extension opened a MaxAI uninstall-survey page (`install/reinstall_2_uninstall_survey_page.png`). Re-adding it opened a MaxAI onboarding sign-in page (`install/installed_onboarding_page.png`).

## 2. Broad or sensitive capabilities
- All-sites host access plus content scripts in every frame (FACT).
- `clipboardRead`: the capability to read whatever the user has copied (FACT, capability only). No captured listing feature describes reading the clipboard. The listing even says "no copying or pasting required" (MAXAI-CWS-20261206 line 87).
- `tabs`, shown as "Read your browsing history" (FACT).

## 3. Policy coverage
| Item | Label | Basis |
|---|---|---|
| Page title/text/URL when a page feature is used | **Disclosed** | Privacy line 63; line 33 says a consent notice is shown before page content or the URL is sent; line 48 says the policy covers the Chrome extension. |
| Email/social content for reply/summary | **Disclosed** | Line 65. |
| Browsing history of visited sites | **Disclosed (negative statement)** | Line 31: "We do not keep a browsing history of sites you only visit." This is a statement about retention, set against the `tabs` capability; actual behaviour was not tested. |
| Cookies/passwords of other sites | **Disclosed (negative statement)** | Lines 80, 101. |
| Clipboard contents (`clipboardRead`) | **Not disclosed in captured policy** | The full policy text was searched for "clipboard", "copy" and "paste" on 2026-12-09; the only hits were "server copy" (line 92) and "copy of your other conversations" (line 128), both unrelated. |
| `declarativeNetRequestWithHostAccess` | **Not disclosed in captured policy** (capability with no feature mapping) | No passage found. |
| Google Docs MAIN-world script | **Unclear/partial** | Covered only by the general page-feature passage. |
| Store declaration | FACT | PII, Personal communications, Website content (MAXAI-CWS-20261206 lines 247–249). |

## 4. Candidate disclosure gap (pending independent review)
Capability-only. "The captured policy does not specifically explain the data handling associated with the declared `clipboardRead` capability, which Chrome presents to users as 'Read and modify data you copy and paste'." This draws on MAXAI-MANIFEST-20261209 permissions[4], `install/install_dialog.png` and the MAXAI-PRIVACY-20261206 full-text search. It is an INFERENCE about documentary coverage only: no clipboard read was observed or tested, and the permission may serve a feature not described in the captured sources.

## 5. Limits
- No behaviour was tested.
- The extension was installed twice; this is the same version (8.37.5), and the manifest was copied after the second install.
- Claude in Chrome was present in the profile (deviation).

## Independent review
Reviewer: ________  Date: ________  Result: ________
