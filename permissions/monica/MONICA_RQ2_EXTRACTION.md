# Monica RQ2 Primary-Source Extraction

**Status:** Public-web source capture complete for the sources listed below; controlled installation and behavioral testing were not performed. **Independent human review: PENDING.** This extraction follows `permissions/RQ2_PROTOCOL.md`. The supplied DeepSeek screenshots and zero-byte video were not used as evidence.

**Original evidence bundle:** `results/bundles/MONICA_ofpnmcalabcbjgholdjcjblkibolbppb_20261206T040921Z/rq2/`

**Supplemental evidence bundle:** `results/bundles/MONICA_ofpnmcalabcbjgholdjcjblkibolbppb_20261206T092303Z_SUPPLEMENTAL/rq2/` (API FAQ and official blog only; added during the DeepSeek comparison).

Quotations below preserve source wording; only HTML-induced whitespace is normalized. Line locators refer to the preserved `*.visible_text.txt` derivatives. Raw HTML and HTTP headers are authoritative companion artifacts. All timestamps are UTC. The original raw evidence was not modified.

## 1. Canonical listing identity and scope

**FACT — store-displayed identity, not installed-version evidence.** The Chrome Web Store page requested by extension ID returned HTTP 200 and redirected to the current slug. The store HTML links “Website” to `https://monica.im` and “privacy policy” to `https://monica.im/privacy`. The Monica homepage also links its extension download to the same extension ID. [MONICA-CWS-20261206, listing.visible_text.txt lines 1, 12–15, 111–115, 230–243; MONICA-HOME-20261206, raw HTML download link]

| Field | Captured value | Status / evidence |
|---|---|---|
| Display name | `Monica: All-In-One AI Assist & Smartest  AI Agent` | FACT — literal text has two spaces between `Smartest` and `AI`; CWS lines 1, 12 |
| Extension ID | `ofpnmcalabcbjgholdjcjblkibolbppb` | FACT — canonical requested URL and final CWS URL; CWS bundle record |
| Developer | `BUTTERFLY EFFECT PTE. LTD.` | FACT — CWS lines 15, 231 |
| Store-displayed version | `9.0.24` | FACT — CWS lines 111–115; retrieved 2026-12-06T04:13:47.730991+00:00 |
| Store-displayed update | `November 2, 2026` | FACT — CWS lines 114–115 |
| Installed version | UNKNOWN | No controlled installation performed |
| Installed manifest / manifest version / hash | UNKNOWN | No installed `manifest.json` supplied or captured |
| Store permission warnings / install dialog | UNKNOWN | No dedicated browser-UI permission display captured |
| Observed collection or permission use | UNKNOWN | No behavioral test performed |

## 2. Preserved primary sources actually accessed

| Evidence ID | URL actually accessed | Retrieval UTC | Result and preserved artifacts |
|---|---|---|---|
| MONICA-CWS-20261206 | https://chromewebstore.google.com/detail/ofpnmcalabcbjgholdjcjblkibolbppb | 2026-12-06T04:13:47.730991+00:00 | HTTP 200; final URL `https://chromewebstore.google.com/detail/monica-all-in-one-ai-assi/ofpnmcalabcbjgholdjcjblkibolbppb`; `listing/listing.html`, headers, visible text |
| MONICA-PRIVACY-20261206 | https://monica.im/privacy | 2026-12-06T04:10:30.810576+00:00 | HTTP 200; `policy/privacy.html`, headers, visible text |
| MONICA-TERMS-20261206 | https://monica.im/terms | 2026-12-06T04:15:20.865667+00:00 | HTTP 200; `policy/terms.html`, headers, visible text |
| MONICA-HOME-20261206 | https://monica.im/ | 2026-12-06T04:10:32.236351+00:00 | HTTP 200; `features/home.html`, headers, visible text |
| MONICA-HELP-20261206 | https://monica.im/help | 2026-12-06T04:15:22.439304+00:00 | HTTP 200; `features/help.html`, headers, visible text |
| MONICA-SAFETY-20261206 | https://monica.im/user-safety-content-policy | 2026-12-06T04:15:22.090503+00:00 | HTTP 200; `policy/safety.html`, headers, visible text |
| MONICA-API-FAQ-20261206 | https://platform.monica.im/docs/en/faq | Exact timestamp in supplemental bundle record | HTTP 200; supplemental `policy/api_faq.html`, headers, visible text; Open API scope only |
| MONICA-LEGIT-BLOG-20261206 | https://monica.im/blog/is-monica-legit-understanding-our-ai-assistant-platform/ | Exact timestamp in supplemental bundle record | HTTP 200; supplemental `policy/legit_blog.html`, headers, visible text; article displays `Sep 10, 2024` |

Other URLs attempted but **not used as preserved evidence**: the older CWS slug (`monica-your-ai-copilot`) failed in curl before the ID-only request succeeded; `https://monica.im/privacy/policy` and `https://monica.im/features` failed through FetchURL; `https://monica.im/en/help` returned 404; `https://monica.im/help/FAQs/common_question` was readable through FetchURL but its separate raw preservation timed out, so no claims below rely on it.

## 3. Exact privacy-policy and related-document quotations

### 3.1 Policy dates and product coverage

**FACT:** The privacy policy displays: “Last updated on June 14, 2024 / Effective from February 28, 2023”. [MONICA-PRIVACY-20261206, line 68]

**FACT:** Its scope sentence states: “This Privacy Policy applies to the mobile application or website developed by us in relation to services provided to you by the Company from time to time (“Services”).” [MONICA-PRIVACY-20261206, lines 69–71]

**INFERENCE:** The captured policy expressly names a mobile application and website, not the Chrome extension specifically. The CWS listing links to it as the developer's privacy policy, but extension-specific coverage remains ambiguous. Do not silently describe every clause as extension-specific.

### 3.2 Prompts, inputs, uploads, and generated content

**FACT — privacy policy:** “When you use our services, we collect information from the inputs, file uploads, and feedback ("Content") you provide. This data is essential for the effective functioning of the "History" feature.” [MONICA-PRIVACY-20261206, “Content Characteristics,” lines 78–79]

**FACT — terms:** The Terms define Input to include “prompts, comments, questions, and other input to the Services” and state: “You, and not Company, are entirely responsible for all Input that you upload, share, post, email, transmit, query or otherwise make available through or to the Service, including the Third-Party Account Content.” [MONICA-TERMS-20261206, §5.1, lines 129–136]

**FACT — privacy policy identifiers list:** “Personally identifiable information may include, but is not limited to:” followed by “Email address,” “First name and last name,” and “Usage and content generation Data.” [MONICA-PRIVACY-20261206, lines 82–86]

### 3.3 Page content and browsing-related data

**FACT — express policy denial:** Under “We Don't See Your Browsing/Chatting Data,” the privacy policy states: “Your browsing and chatting habits are your own. Monica operates without intruding into your personal activities online. We collect no information on the sites you visit or the content you engage with. Our focus is solely on improving your experience without compromising your privacy.” [MONICA-PRIVACY-20261206, lines 59–60] This is an exact documentary statement, not a verified behavioral finding.

**FACT — cookie clause and qualifier:** The captured policy states: “If you are accessing our mobile application through computers we place “Cookies” on your computer to identify it. “Cookies” are identifiers we transfer to your computer or mobile device that allow us to recognize your browser or mobile device and tell us how and when pages and features in our Services are visited and by how many people.” [MONICA-PRIVACY-20261206, “Cookies,” lines 80–81] The mobile-application-on-computers qualifier must not be generalized into an unqualified Chrome-extension cookie claim.

**FACT:** The CCPA sources clause includes: “Indirectly from You. For example, from observing Your activity on our Service.” and “Automatically from You. For example, through cookies We or our Service Providers set on Your Device as You navigate through our Service.” [MONICA-PRIVACY-20261206, “Sources of Personal Information,” lines 145–151]

**FACT:** Official features describe processing webpage content; exact quotations are in §5 below. The CWS listing separately declares “User activity,” without defining it in the captured text. [MONICA-HELP-20261206; MONICA-HOME-20261206; MONICA-CWS-20261206]

**INFERENCE / candidate partial-disclosure issue:** The categorical denial is in unresolved documentary tension with official webpage-reading features and with policy clauses covering inputs/uploads, activity on “our Service,” cookies, and broad processing purposes. A possible reconciliation is a distinction between passive/persistent browsing-history collection and user-initiated transient feature processing, but the policy does not expressly make that distinction or define “content you engage with.” CWS “User activity” also does not resolve the ambiguity. The bounded label is **unclear/partial documentary coverage**, pending independent review. None of these statements establishes actual collection, transmission, or retention.

### 3.4 Technical identifiers

**FACT:** “We collect the IP address of the computer you use to access our services, the mobile device ID (a unique identifier assigned by the manufacturer), and technical details about your computer or mobile device (such as device type, web browser, and operating system). This data helps us enhance the performance of our software on your devices and troubleshoot any issues that may arise.” [MONICA-PRIVACY-20261206, “Technical Information,” lines 75–77]

### 3.5 Sharing and third-party AI providers

**FACT — general sharing:** “We neither rent nor sell your Information in personally identifiable form to anyone in order to monetize through ads or leads. However, we do share your Personal Information with third parties as described below:” [MONICA-PRIVACY-20261206, lines 97–98]

**FACT — vendors:** “Third-party vendors: We employ third party vendors to provide Services on our behalf for varied purposes like business analytics, customer service, marketing, distribution, payment processing, live chat etc. We may authorize such vendors to collect information on our behalf in order to operate features of our application or to deliver services tailored to your needs. We assure that such information used by third party vendors is only to perform their functions and they are not permitted to share or use that information for any other purpose.” [MONICA-PRIVACY-20261206, line 99]

**FACT — business partners:** “If you choose to access these optional services provided by our Business Partners, we may share information about you, including your personal information, with those Partners. Please note that we do not control the privacy practices of these third-party Business Partners.” [MONICA-PRIVACY-20261206, line 101]

**FACT — AI Services:** “By using these functions, you hereby consent and authorize Company to share any Content you provide with one or more third-party providers or such AI Services to complete your request. The Services may utilize the AI Services to generate Output. You acknowledge and agree that Company may share your Inputs with the AI Services for this purpose and such AI Services may not be required to maintain the confidentiality of any of Your Content. Further, you understand that additional license requirements may apply to certain AI Services, including that such AI Services may retain certain rights to use or disclose Your Content.” [MONICA-TERMS-20261206, §5.4, lines 146–149]

**FACT — Open API only:** Under “What happens to my data when I use Monica Open API?”, the FAQ states: “Some data may be sent to trusted third parties (e.g., OpenAI) when you use Monica Open API. We carefully review third-party privacy policies to ensure your data is handled appropriately.” [MONICA-API-FAQ-20261206, lines 74–80] This is not an extension-specific vendor inventory.

These are statements in official documents, not observed transmissions or an independently verified vendor list.

### 3.6 Retention and deletion

**FACT — retention standard:** “The Company will retain Your Personal Data only for as long as is necessary for the purposes set out in this Privacy Policy. We will retain and use Your Personal Data to the extent necessary to comply with our legal obligations (for example, if we are required to retain your data to comply with applicable laws), resolve disputes, and enforce our legal agreements and policies.” [MONICA-PRIVACY-20261206, lines 106–107]

**FACT — content storage:** “Unless expressly agreed to by Company in writing elsewhere, Company has no obligation to store any of Your Content.” [MONICA-TERMS-20261206, §5.6, lines 152–153]

**FACT — termination:** “Upon termination of the Services or the applicable feature or functionality thereof, your right to use the Services or the applicable feature or functionality thereof will automatically terminate, and we may delete Your Content stored on the Services.” [MONICA-TERMS-20261206, §7, line 195]

**FACT — Open API only:** The FAQ states: “We only store your data for security auditing purposes and delete it after 30 days.” [MONICA-API-FAQ-20261206, line 77] This period is expressly within the Monica Open API answer and must not be applied to extension data.

**UNKNOWN:** No numeric extension-specific retention period was identified in the captured privacy policy, Terms, safety policy, or official blog. The “as long as is necessary” formulation is not a fixed period, and the API's 30-day statement does not resolve extension retention.

### 3.7 Training and service-improvement use

**FACT — content license:** “You grant us and our affiliates, successors, and assigns a non-exclusive, worldwide, royalty-free, fully paid-up, transferable, sublicensable (through multiple tiers of direct or indirect authorization) right to: (a) during your use of the Services, allow us to copy, display, upload, perform, distribute, store, modify, and otherwise use Your Content to provide and operate the Services and monitor your compliance with these Terms; and (b) a perpetual and irrevocable license to use Your Content in an aggregated manner to improve the Services (e.g., hosting the website, generating AI content at the User's request) and create Usage Data. This helps us enhance the accuracy and overall efficiency of the Services.” [MONICA-TERMS-20261206, §5.3, lines 144–145]

**FACT — foundation-model statement:** “Monica enhances your chat, search, writing, image generation, video generation, and coding experiences by leveraging multiple third-party AI models and tools; we do not train our own foundation models for this service.” [MONICA-SAFETY-20261206, §1, lines 4–7]

**FACT — Open API only:** In response to “What happens to my data when I use Monica Open API?”, the FAQ states: “The data you send to us is protected by our Privacy Policy and will not be used for model training.” [MONICA-API-FAQ-20261206, lines 74–77] This no-training statement is limited to the Open API context and does not establish the treatment of extension-originated prompts or webpage content.

**FACT — official blog, chat/provider-API context:** The article dated Sep 10, 2024 states: “We use Large Language Model (LLM) interfaces from established providers like OpenAI and Anthropic. In accordance with their API protocols, user chat data is not used for model training, ensuring the privacy of your conversations.” [MONICA-LEGIT-BLOG-20261206, lines 6–10, 28–31] This is an official developer blog statement, not a formal policy clause; the provider-protocol assertion was not independently verified. It does not expressly cover uploaded files, webpage content, or every extension data flow.

**UNKNOWN / INFERENCE:** These source-specific statements do not resolve whether every category of extension prompt, uploaded content, or webpage content is used to train or fine-tune Monica or third-party models. “Improve the Services” is not explicit training language; the safety-policy denial concerns Monica's own foundation models; the FAQ is Open API-only; and the blog addresses chat data through provider API protocols. No categorical extension-wide “no training” finding is supportable from these captures.

### 3.8 User controls and rights

**FACT — GDPR rights:** “Whenever made possible, you can access, update or request deletion of Your Personal Data directly within Your account settings section. If you are unable to perform these actions yourself, please contact Us to assist You.” [MONICA-PRIVACY-20261206, lines 132–134]

**FACT — objection and erasure:** “You have the right to ask Us to delete or remove Personal Data when there is no good reason for Us to continue processing it.” The same passage describes objection to processing based on legitimate interests and direct marketing. [MONICA-PRIVACY-20261206, line 135]

**FACT — consent:** “You have the right to withdraw Your consent on using your Personal Data. If You withdraw Your consent, We may not be able to provide You with access to certain specific functionalities of the Service.” [MONICA-PRIVACY-20261206, line 137]

**FACT — CCPA deletion:** “Once We receive and confirm Your request, We will delete (and direct Our Service Providers to delete) Your personal information from our records, unless an exception applies.” The following lines enumerate exceptions. [MONICA-PRIVACY-20261206, lines 171–183]

**FACT — marketing opt-out:** “You may opt-out of receiving any, or all, of these communications from Us by following the unsubscribe link or instructions provided in any email We send or by contacting Us.” [MONICA-PRIVACY-20261206, “Email Marketing,” lines 113–114]

**FACT — CCPA sale opt-out:** “You have the right to direct Us to not sell Your personal information. To submit an opt-out request please contact Us.” [MONICA-PRIVACY-20261206, line 170] This is a stated right, separate from the policy's general non-sale language and CWS developer declaration.

**FACT — contact:** The CCPA rights clause gives `contact@monica.im`. [MONICA-PRIVACY-20261206, lines 186–189]

### 3.9 International processing

**FACT:** “If you are accessing our application from outside the United States, please be mindful that such information may be transferred, stored or processed in the United States where our servers or central databases are located.” [MONICA-PRIVACY-20261206, lines 110–111]

**FACT:** “The Company will take all steps reasonably necessary to ensure that Your data is treated securely and in accordance with this Privacy Policy and no transfer of Your Personal Data will take place to an organization or a country unless there are adequate controls in place including the security of Your data and other personal information.” [MONICA-PRIVACY-20261206, line 112]

**UNKNOWN:** The captured clause does not name a specific transfer mechanism or extension-specific processing locations beyond the quoted United States statement.

### 3.10 Safety processing and human review

**FACT:** The safety policy lists “Anomaly detection and safety logging (with data minimisation);” and “Human review for escalations, complex edge cases, and appeals.” [MONICA-SAFETY-20261206, §7, lines 60–66]

**UNKNOWN:** That passage does not specify what content is logged, retention periods, reviewer access rules, or whether extension page content is included.

### 3.11 Collection and processing purposes

**FACT — service monitoring:** “To provide and maintain our Service, including to monitor the usage of our Service.” [MONICA-PRIVACY-20261206, line 89]

**FACT — targeted advertising:** “To deliver targeted advertising to You: We may use Your information to develop and display content and advertising (and work with third-party vendors who do so) tailored to Your interests and/or location and to measure its effectiveness.” [MONICA-PRIVACY-20261206, line 95]

**FACT — analytics and improvement:** “For other purposes: We may use Your information for other purposes, such as data analysis, identifying usage trends, determining the effectiveness of our promotional campaigns and to evaluate and improve our Service, products, services, marketing and your experience.” [MONICA-PRIVACY-20261206, line 96]

**INFERENCE:** These purposes are broad and are not mapped specifically to extension-originated prompts or webpage content. They must be retained when interpreting the introductory browsing/content denial.

## 4. Chrome Web Store privacy-practice declarations

**FACT — developer declarations displayed by CWS:** The listing says the item handles “Personally identifiable information,” “Financial and payment information,” “Personal communications,” and “User activity.” It also displays these declarations verbatim: [MONICA-CWS-20261206, lines 240–255]

> Not being sold to third parties, outside of the approved use cases
>
> Not being used or transferred for purposes that are unrelated to the item's core functionality
>
> Not being used or transferred to determine creditworthiness or for lending purposes

These are **developer declarations reproduced by the store**, not observed product behavior. “See details” was not expanded in a rendered browser, so additional detail remains UNKNOWN.

## 5. Official feature quotations

All entries are FACT as statements made by official sources; they are not claims that the audit observed feature execution.

| Feature | Exact quotation | Evidence / locator |
|---|---|---|
| Listing overview | “One stop AI Assistant with GPT, Claude, Gemini: Chat, Write, Translate, Search, Summarize, image generator, video generation” | CWS lines 29–30 |
| Monica Agent | “Monica Agent: Your AI-powered productivity assistant that automates complex workflows and completes hours of work in minutes” | CWS lines 35–36 |
| Browser Operator | “Browser Operator: Advanced AI automation that controls your browser to handle repetitive tasks across multiple websites seamlessly” | CWS lines 35–37 |
| ChatPDF | “ChatPDF: Upload and chat with PDF to better understand the content” | CWS line 51 |
| Webpage Summary | “Webpage Summary: Get summaries without reading entire webpages.” | CWS lines 51–53 |
| Email Reply | “Email Reply: In Gmail, we suggest reply options based on email content, allowing click-based responses without typing.” | CWS line 58 |
| Text Translation | “Text Translation: Translate selected text on webpages instantly.” | CWS line 63 |
| AI Memo | “Memo is an AI knowledge base where you can save webpages, chats, images, and PDFs. Chat with Memo to access information, and as it grows, we can offer more tailored and accurate responses for you.” | CWS lines 68–69 |
| Homepage summary | “Save 90% of your time by instantly summarizing web pages and videos.” | HOME lines 111–112; numeric marketing claim not independently tested |
| Homepage translation | “Translate any web page for an immersive bilingual reading experience.” | HOME lines 114–115 |
| Homepage PowerUP | “Provides PowerUP by combining webpage content and specific skills.” | HOME line 118 |
| Help Read | “Easily find the 'Read' function in Monica's navigation. This feature gives Monica the ability to scan and digest text from webpages, URLs, images, PDFs, and screenshots. It distills the key details into a neat summary, setting the stage for thorough discussions with you.” | HELP “Read: PDFs, Articles, and Images,” line 162 |
| Help Quick Action | “While browsing any webpage, when you highlight text with your mouse, a 'Quick Actions' toolbar will pop up beneath the selected text. Simply hover over the toolbar to perform various actions on the text, such as translation, grammar checking, content explanation, or expansion.” | HELP lines 177–179 |
| Help Quick Compose | “Look for the writing icon from Monica in any text field on a webpage. Clicking the icon allows you to dive into quick writing sessions. Monica can swiftly enhance your writing by refining the tone and style of your language.” | HELP lines 181–183 |
| Help Search Enhance | “Whenever you're searching online, Monica appears right next to your search engine's results. It scans the page, summarizes the findings, and presents a list of pertinent questions for you to explore with a simple click.” | HELP lines 184–186 |

## 6. Bounded disclosure assessment

| Audit topic | Coverage label | Evidence-linked assessment |
|---|---|---|
| Inputs, uploads, feedback | Disclosed | Privacy lines 78–79 directly describe collection and History purpose. Extension-specific scope remains qualified by §3.1. |
| Prompts and third-party AI sharing | Disclosed in linked Terms; partial in privacy policy | Terms §§5.1 and 5.4 expressly cover prompts/Input and sharing with AI Services. Privacy policy uses broader “inputs” wording. The FAQ's OpenAI example is Open API-only. |
| Webpage content | Unclear/partial | Privacy line 60 expressly denies collecting sites/content engaged with, while official features advertise webpage processing and other clauses cover inputs/activity. The policy does not explain transient versus persistent processing. Candidate documentary ambiguity only; actual behavior UNKNOWN and independent review required. |
| Full browsing history | Policy denial present; actual practice UNKNOWN | The introductory policy denies collecting sites visited, and the blog makes a related non-access claim. Neither establishes actual behavior; no installed manifest or controlled observation exists. |
| Collection purposes | Disclosed generally; extension mapping partial | Privacy lines 89–96 disclose service monitoring, account management, targeted advertising, analytics/usage trends, and improvement. Their mapping to extension page/prompt data is not specified. |
| Technical identifiers | Disclosed | Privacy lines 75–77 specify IP address, device ID, browser, OS, and purpose. |
| Third-party sharing | Disclosed at category level | Privacy lines 97–105 and Terms §5.4 identify categories and AI Services; the API FAQ names OpenAI only for Open API. A complete mapped vendor inventory remains UNKNOWN. |
| Retention | Unclear/partial | A necessity-based standard and deletion rights exist. The FAQ's 30-day deletion applies to Open API only; no fixed extension-specific schedule was identified. |
| Training use | Source-specific disclosures; extension-wide treatment UNKNOWN / partial | Terms disclose aggregated service improvement; safety policy denies training Monica's own foundation models; FAQ denies training for Open API data; blog denies chat-data training under provider API protocols. None resolves every extension prompt, upload, or webpage flow. |
| Controls and deletion | Disclosed with exceptions | GDPR/CCPA access, deletion, objection, consent withdrawal, marketing opt-out, sale opt-out, and contact routes are stated; exceptions and jurisdiction limits must remain attached. |
| International processing | Disclosed generally | United States transfer/storage/processing and an “adequate controls” clause are present; specific mechanisms and extension-specific locations remain UNKNOWN. |

No disclosure-gap INFERENCE is final until a second human reviewer verifies it against the raw artifacts. No legal-compliance conclusion is made.

## 7. Remaining human-only capture steps

1. In the controlled clean browser profile, install the extension from the verified CWS ID and capture the install dialog and every later permission prompt with browser version and UTC timestamp.
2. Record the installed extension version and copy its actual installed `manifest.json`; hash it and run `permissions/analyze_manifest.py`. Do not populate permission rows before then.
3. Capture the CWS “Permissions” and expanded “Privacy practices / See details” UI as screenshots plus rendered HTML if possible. Public HTML did not provide a dedicated permission inventory.
4. Record browser/OS, profile, dummy-account tier, settings, capture method, and any version mismatch with store-displayed `9.0.24`.
5. Perform independent verification of every quotation and the candidate partial-disclosure assessments. Do not infer actual collection from features, policy statements, or permissions.
6. If the report needs named processors, specific transfer safeguards, fixed retention, or definitive training answers, obtain directly linked official documents or vendor clarification. Until then retain UNKNOWN.
7. Only controlled RQ1/RQ4 evidence can support observed collection or use claims; none is provided here.
