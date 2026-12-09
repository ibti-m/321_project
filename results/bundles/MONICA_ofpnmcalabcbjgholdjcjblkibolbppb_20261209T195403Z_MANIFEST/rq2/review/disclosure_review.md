# Monica 9.0.24 — installed permissions vs disclosure (RQ2)

Bundle: `results/bundles/MONICA_ofpnmcalabcbjgholdjcjblkibolbppb_20261209T195403Z_MANIFEST/rq2/`
Related documentary bundle: `results/bundles/MONICA_ofpnmcalabcbjgholdjcjblkibolbppb_20261206T040921Z/rq2/` (listing, policy, terms, help)
Captured: installed 2026-12-09T19:59:45Z, Chrome 157.0.8103.80, Windows 11, new profile "RQ2_Test" not signed in to Google; no Monica account.
Evidence IDs used here: MONICA-MANIFEST-20261209 (`manifest/manifest.json`), MONICA-INSTALL-20261209 (`install/*`), MONICA-CWS/PRIVACY/HELP-20261206.
Status labels follow `permissions/RQ2_PROTOCOL.md` §2 and §6. Drafted with AI assistance (Claude Code); every FACT must be re-checked by the independent reviewer.

## 1. Install dialog vs manifest
- FACT: the install dialog listed one line only: "Read and change all your data on all websites" (`install/install_dialog_crop.png`).
- FACT: the manifest declares `storage`, `scripting`, `sidePanel`, `contextMenus`, host `<all_urls>`, one content script on `<all_urls>`, and optional `tabs`, `tabGroups`, `activeTab` (`manifest/manifest_inventory.json`).
- FACT: Chrome recorded the four API permissions and `<all_urls>` as granted, with no host access withheld (`install/chrome_granted_permissions.json`); "Site access" therefore defaulted to all sites.
- INFERENCE: the dialog wording is consistent with the manifest; the optional `tabs` permission would only be requested later and was not shown.
- FACT: the chrome://extensions Details page lists no permission lines under "Permissions" and shows Site access "On all sites" (`install/details_page_permissions_crop.png`, `install/details_page_site_access.png`). Optional permissions are not shown because they were not granted.

## 2. Broad or sensitive capabilities
- FACT: host access to every site plus an automatic content script on every page (`<all_urls>`, run at `document_end`).
- INFERENCE: these support advertised in-page features — "Webpage Summary" (listing line 53), selected-text translation (line 63), the Quick Actions toolbar "While browsing any webpage" (help line 179). Whether narrower, invocation-only access would suffice is UNKNOWN.
- Capability only: no behaviour was observed in this RQ2 capture.

## 3. Optional permissions and content scripts
- `tabs`, `tabGroups`, `activeTab` are optional and were not granted at install (FACT). Their triggering features are UNKNOWN.
- `externally_connectable` lets pages on monica.im, powerup.monica.im and monica.butterfly-effect.dev message the extension (FACT); purpose UNKNOWN.

## 4. Policy coverage
| Item | Label | Basis |
|---|---|---|
| Webpage content read via `<all_urls>` / content script | **Unclear/partial** | Privacy line 60: "We collect no information on the sites you visit or the content you engage with." Line 79 covers "inputs, file uploads, and feedback" only. Line 71: the policy "applies to the mobile application or website", so extension coverage itself is unclear. |
| Tab URLs/titles (optional `tabs`) | **Unclear/partial** | Same passages; nothing specific to tabs. |
| Device/browser technical data | **Disclosed** | Line 77: IP address, device ID, "web browser, and operating system". |
| Store "Privacy practices" declaration | FACT, not a policy item | Declares PII, Financial and payment info, Personal communications, User activity (`install/listing_details_and_privacy.png`). "Website content" is not declared. |

## 5. Candidate disclosure gap (pending independent review — criterion 5 not yet met)
**Contradiction, not silence.** The manifest grants access to the content of every page (MONICA-MANIFEST-20261209) and the listing advertises webpage summarisation (MONICA-CWS-20261206 line 53), while the policy states it collects "no information on the sites you visit or the content you engage with" (MONICA-PRIVACY-20261206 line 60) and scopes itself to a mobile app or website (line 71). The audit question is whether the captured policy explains handling of webpage content processed by the extension. Label: unclear/partial (INFERENCE).
Cross-reference only, not RQ2 evidence: RQ1 captures `capture/bundles/EXTA_20261125_SUMMARY_T1-T3.json` record the synthetic marker from page text in requests to `api.monica.im` when "Summarize this page" was used. Those bundles are still `unlabeled` pending RQ1 review.
Also worth noting: the store declaration omits "Website content" although the product advertises page summarisation (INFERENCE).

## 6. Limits
Permissions show capability, not use. No behaviour was tested in RQ2. No Monica account was used. Expanded store "See details" text was captured only partially (`install/listing_privacy_see_details.png`). A second extension, Claude in Chrome, was installed in the same profile to assist with the capture (deviation); it does not change Monica's manifest.

## Independent review
Reviewer: ________  Date: ________  Result: ________
