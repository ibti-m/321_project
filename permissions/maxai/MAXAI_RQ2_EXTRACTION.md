# MaxAI RQ2 primary-source extraction draft

**Status:** Public-web capture; independent human review PENDING. No controlled installation or behavior test was performed. Quotations preserve wording; HTML whitespace is normalized.

**Bundle:** `results/bundles/MAXAI_mhnlakgilnojmhinhkckjpncpbhabphi_20261206T053358Z/rq2/`

## Identity and sources

**FACT — store display only:** `MaxAI: Ask AI anything as you browse (GPT, Gemini, Claude, Grok, etc.)`; ID `mhnlakgilnojmhinhkckjpncpbhabphi`; publisher display `maxai.co`; version `8.37.5`; updated `December 2, 2026`. [MAXAI-CWS-20261206, listing lines 1, 12–15, 116–119; retrieved 2026-12-06T05:35:02.951496+00:00] The public page displays `maxai.co`, not a fuller legal entity name; none is inferred.

| Evidence | Official URL accessed | Retrieved UTC |
|---|---|---|
| MAXAI-CWS-20261206 | https://chromewebstore.google.com/detail/mhnlakgilnojmhinhkckjpncpbhabphi | 2026-12-06T05:35:02.951496+00:00 |
| MAXAI-PRIVACY-20261206 | https://www.maxai.co/privacy/ | 2026-12-06T05:39:07.137515+00:00 |
| MAXAI-HOME-20261206 | https://maxai.co → https://www.maxai.co/ | Exact timestamp in bundle record |

## Policy extraction

**FACT — scope/date:** “This policy covers the MaxAI Chrome extension and the MaxAI websites at maxai.me and maxai.co.” Displayed update: “Last updated: November 30, 2026.” [MAXAI-PRIVACY-20261206, lines 47–50]

**FACT — account identifiers:** After sign-in, the extension stores access/refresh tokens, user ID, and email in extension storage. [lines 53–57] Requests also include browser/extension versions and a device ID. [lines 72–73]

**FACT — prompts/conversations:** “The text you send, the prompt name and inputs, and the model name are posted to the MaxAI API.” The full message is posted to the conversation API and saved in IndexedDB on the device. [lines 58–61]

**FACT — page content:** “When you use a page feature, we collect that page's title, text, and URL.” The clause enumerates summarize/ask/instant-reply/context-menu/search/upload cases and states: “We do not keep a browsing history of sites you only visit.” [lines 62–63]

**FACT — communications/uploads:** Email reply/summary can involve sender, recipients, subject and body; attached files/images/screenshots and voice recordings go to the MaxAI API. [lines 64–71]

**FACT — consent notice:** “Before the extension sends page content, a conversation, email or a message, or the current page URL, it shows what is sent and how it is handled, and it asks you to agree.” The same clause says signing in can send account email before that agreement and is separate. [line 86]

**FACT — storage/retention:** Browser copies remain until removed on the device. “Prompts, conversations, uploaded files, and account records are sent to the MaxAI API (production host https://api.maxai.me). We keep a server copy until you delete that content or delete the account.” [lines 88–94] No separate fixed numeric retention schedule is stated in the captured policy.

**FACT — recipients/sharing:** The recipient table describes MaxAI API, sign-in Google, website Google Analytics/Ads, Stripe, Rewardful, object storage, and YouTube caption requests. It distinguishes website analytics from extension page content. [lines 102–129]

**FACT — model-provider limitation:** “The browser sends the prompt to the MaxAI API with a model name. It does not call these providers directly. The client code does not show the provider receiving the prompt.” [lines 110–112] This is policy wording about client visibility, not proof that no server-side provider receives it.

**FACT — human access:** “A person may read user content only if you agreed for one support request, for a security investigation, when the law requires it, or when the data is aggregated and no longer identifies you.” [line 87]

**FACT — deletion/control:** Account/data deletion uses the account page's “Deactivate account” or `hello@maxai.me`; browser-only copies remain until removed locally. [lines 132–137]

**UNKNOWN — training and international processing:** No explicit user-content training/fine-tuning statement or international-transfer clause was identified in the full captured policy text. This is documentary silence, not proof of either practice or its absence.

## Official features and store declarations

**FACT — official advertising only:**

- Store: “With the AI sidebar, you can ask questions about the webpage you're viewing, such as summarizing content, finding information, analyzing data, or getting answers to your questions.” [MAXAI-CWS-20261206, line 34]
- Store: The context menu can “improve your writing, translate, explain, or answer the selected text with a single click.” [line 34]
- Homepage: “Save time with MaxAI browser extension, your AI assistant for everyday work. Read, write, and search faster wherever you work online.” [MAXAI-HOME-20261206, line 29]
- Homepage Contextual AI: “Ask about any webpage. No more copy-pasting.” [lines 43–44]
- Homepage also advertises AI writing assistance, bilingual translation, reusable prompts, and image generation. [lines 38–54]

**FACT — CWS developer declarations:** The item handles “Personally identifiable information,” “Personal communications,” and “Website content”; standard declarations cover sale outside approved use cases, unrelated use/transfer, and credit/lending. [MAXAI-CWS-20261206, lines 243–255] These are declarations, not observed behavior; expanded details remain UNKNOWN.

## Bounded assessment

**INFERENCE — pending independent review:** The extension-specific policy directly maps page features to title/text/URL collection, prompts/conversations, storage, recipients, notice/agreement, and deletion. Training use and international processing remain documentary UNKNOWNs. The consent claim and model-provider/client-code statements require controlled UI and traffic/source verification before being reported as observed behavior.

**UNKNOWN:** Installed version/manifest/permissions, actual notice/consent UI, account tier/settings, expanded store details, free-tier availability, observed collection, server-side providers, and actual deletion timing.

## Human-only completion

Capture the installed manifest, consent notice, install prompts, settings and version; test page-feature transmission under RQ1/RQ4; verify account deletion and local/server retention only through an approved controlled procedure; and independently review all source mappings.
