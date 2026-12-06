# Sider RQ2 primary-source extraction draft

**Status:** Public-web capture; independent human review PENDING. No controlled installation or behavior test was performed. Quotations preserve wording; HTML whitespace is normalized. Line locators refer to the bundle's visible-text derivatives.

**Bundle:** `results/bundles/SIDER_difoiogjjojoaoomphldepapgpbgkhkb_20261206T053358Z/rq2/`

## Identity and sources

**FACT — store display only:** `Sider: AI Sidebar with Chat & Browser Agent - ChatGPT, Claude, Gemini`; ID `difoiogjjojoaoomphldepapgpbgkhkb`; developer `Vidline Inc.`; version `5.35.11`; updated `December 2, 2026`. [SIDER-CWS-20261206, listing text lines 1, 12–15, 83–86, 201–202; retrieved 2026-12-06T05:35:01.651350+00:00]

| Evidence | Official URL accessed | Retrieved UTC |
|---|---|---|
| SIDER-CWS-20261206 | https://chromewebstore.google.com/detail/difoiogjjojoaoomphldepapgpbgkhkb (final slug `sider-ai-sidebar-with-cha`) | 2026-12-06T05:35:01.651350+00:00 |
| SIDER-PRIVACY-20261206 | https://sider.ai/privacy.html → https://sider.ai/policies/privacy | 2026-12-06T05:40:13.073902+00:00 |
| SIDER-HOME-20261206 | https://sider.ai | 2026-12-06, exact timestamp in bundle record |

Initial non-browser-header policy/home requests returned HTTP 403. Browser-header retries returned HTTP 200 and are the sole policy/home evidence used. An earlier tool-rendered policy variant is not relied upon.

## Policy extraction

**FACT — scope/date:** The policy expressly includes “our website, browser extensions, mobile and desktop applications” in Services and displays “Last updated: October 19, 2026.” [SIDER-PRIVACY-20261206, lines 22–24, 196]

**FACT — prompts/page content:** “When you use AI features we process the prompts you type, files and images you upload, web-page text you ask us to read or summarize, audio you record, the conversation history needed for context, and the outputs generated for you.” [lines 54–55]

**FACT — identifiers/usage:** The policy lists “device type, operating system, browser type, language, IP address (from which we derive an approximate location), device identifiers, crash and performance data,” feature actions, activity times, and analytics information. [lines 52–53]

**FACT — browsing/cookies:** Advertising cookies “collect identifiers and information about your visits to our Services”; the clause distinguishes those visits from interests/activity that advertising platforms combine from other sites. It also says: “We do not use Content from the AI chat features for advertising.” [lines 90–91] Full third-party browsing-history collection is not established by this text.

**FACT — AI-provider sharing:** “When you use AI features, we send the Content needed to process your request through Sider's servers to the third-party AI provider corresponding to the model you select, including OpenAI, Anthropic, Google, xAI, DeepSeek, or Moonshot AI.” Depending on feature, this can include web content, attachments, audio, and conversation history. [lines 113–116]

**FACT — other recipients:** Service-provider categories/name examples include AWS, Cloudflare, Google, Apple, Stripe, Antom, Amazon SES, and AI providers. [lines 104–110]

**FACT — training:** “We do not use your Content to train or fine-tune AI models, and we do not use it for research, public demonstrations, marketing or case studies.” [lines 65–67]

**FACT — retention:** Account data/chats/files/outputs are retained until deletion/account closure, “then deleted within 30 days”; usage/analytics data “3 months, then anonymized or deleted”; backups “are overwritten within 90 days.” Legal and billing exceptions are separately stated. [lines 122–136]

**FACT — controls/deletion:** Users can delete accounts/data at `sider.ai/my`, delete individual chats/files, request access/correction/restriction, and withdraw consent where applicable. [lines 137–150]

**FACT — international processing:** Sider locates itself and most providers in the United States and DeepSeek/Moonshot AI in China; the policy names EU–U.S. Data Privacy Framework certification where applicable and Standard Contractual Clauses/UK Addendum otherwise for EEA/UK/Swiss transfers. [lines 117–121]

**FACT — limited human review:** Content use for abuse/fraud/security “may involve limited review by our staff of flagged Content.” [line 66] The explicit pre-send consent sentence at line 115 is limited to the **Sider iOS app** and must not be attributed to the Chrome extension.

## Official features and store declarations

**FACT — official advertising only, not observed execution:**

- “Chat with leading AI models on any page.” [SIDER-CWS-20261206, line 32]
- Sider Hand “researches, extracts, and compares across sites” and produces tables/reports/files. [line 35]
- “Sider Hand is an AI browser agent that opens pages, compares information, and completes multi-step web tasks using your logged-in sessions when needed.” [line 40]
- “Translate webpages, PDFs, images, and selected text across 50+ languages — a full AI translator in your sidebar.” [line 57]
- Homepage: “Summarize, explain, translate, and explore any content: web pages, PDFs, YouTube videos, and more.” [SIDER-HOME-20261206, line 296]
- Homepage: “Research, compare, extract, and organize information across the websites you already use.” [line 299]

**FACT — CWS developer declarations:** The item handles “Personally identifiable information” and “Website content”; declarations include not selling outside approved use cases, no unrelated use/transfer, and no credit/lending use. [SIDER-CWS-20261206, lines 221–232] These are declarations, not behavioral observations; expanded “See details” remains UNKNOWN.

## Bounded assessment

**INFERENCE — pending independent review:** The captured extension-inclusive policy directly addresses prompts, requested webpage text, AI-provider routing, training denial, retention, controls, and international processing. No specific disclosure-gap finding is advanced from these sources alone. Permission necessity and actual data flows remain UNKNOWN without an installed manifest and controlled traffic.

**UNKNOWN:** Installed version/manifest, all permissions and host access, install prompts, account tier/settings, expanded store details, free-tier availability, and observed collection/use.

## Human-only completion

Capture the controlled install dialog and installed manifest; record actual version/browser/profile/tier/settings; expand store permission/privacy UI; independently verify all quotations; and use RQ1/RQ4 artifacts for any behavioral claim.
