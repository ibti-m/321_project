# Monica RQ2 — DeepSeek extraction comparison

**Status:** Analyst comparison against preserved official sources. Independent human review: **PENDING**. No controlled installation or behavioral testing was performed. Copied UI/navigation text, third-party permission sites, and search snippets were excluded.

**Compared input:** `incoming/deepseek_rq2/Monica_RQ2_extraction.txt` (1,138 lines, final claims at lines 760–1138).

**Original preserved bundle:** `results/bundles/MONICA_ofpnmcalabcbjgholdjcjblkibolbppb_20261206T040921Z/rq2/`

**New supplemental bundle:** `results/bundles/MONICA_ofpnmcalabcbjgholdjcjblkibolbppb_20261206T092303Z_SUPPLEMENTAL/rq2/`

## 1. Additional official sources verified and preserved

Both requested URLs returned HTTP 200 and yielded complete readable page text. Raw HTML, response headers, visible-text derivatives, SHA-256 hashes, timestamps, and scope limitations are recorded in the supplemental `bundle_record.json`.

| Evidence ID | Official source | Verified scope and quotation |
|---|---|---|
| MONICA-API-FAQ-20261206 | https://platform.monica.im/docs/en/faq | Under “What happens to my data when I use Monica Open API?”: “The data you send to us is protected by our Privacy Policy and will not be used for model training. We only store your data for security auditing purposes and delete it after 30 days.” The next sentence states: “Some data may be sent to trusted third parties (e.g., OpenAI) when you use Monica Open API.” [visible text lines 74–80] |
| MONICA-LEGIT-BLOG-20261206 | https://monica.im/blog/is-monica-legit-understanding-our-ai-assistant-platform/ | The article displays “Sep 10, 2024” and states: “We use Large Language Model (LLM) interfaces from established providers like OpenAI and Anthropic. In accordance with their API protocols, user chat data is not used for model training, ensuring the privacy of your conversations.” [visible text lines 6–10, 28–31] It also states: “Your browsing and chat data remain private and are not accessed by us.” [line 19] |

**Scope limit:** The FAQ answer is expressly API-specific. The blog is an official developer article, not a formal policy clause; its no-training sentence is framed around provider API protocols and chat data. Neither source establishes an extension-wide no-training rule, an extension retention period, or actual behavior. The blog's provider-protocol assertion was not independently verified against provider terms.

## 2. Confirmed additions and corrections

| DeepSeek row(s) | Result against preserved evidence | Action taken |
|---|---|---|
| C06 / C19 | **Confirmed omission.** The exact sentence “We collect no information on the sites you visit or the content you engage with.” appears in the original policy capture at `privacy.visible_text.txt` line 60, under “We Don't See Your Browsing/Chatting Data.” | Added the exact denial and surrounding context to §3.3; revised the bounded webpage/browsing assessment. |
| C12 / C15 | **Confirmed with API-only scope.** The FAQ contains the complete no-training and 30-day deletion sentences, not merely the shortened fragments in the final claim table. | Added to §§3.6–3.7 with the Open API question and explicit non-generalization. |
| C13 | **Confirmed with chat/API-protocol scope.** The blog contains the no-training phrase within the fuller sentence quoted above. | Added to §3.7 with article date and limitations. |
| C18 and §5.10 | **Confirmed omission.** The policy contains marketing opt-out language at line 114 and a CCPA sale opt-out at line 170. | Added both to §3.8. |
| DeepSeek §5.6 | **Confirmed omission.** The original policy expressly lists service usage monitoring, account management, targeted advertising, analytics/usage trends, and service improvement at lines 89–96. | Added a collection-purposes subsection and bounded assessment row. |
| DeepSeek §5.7 | **Confirmed with API-only scope.** The FAQ says some API data may be sent to trusted third parties, exemplified by OpenAI. | Added to §3.5 without treating it as an extension vendor inventory. |
| F1, F4, F6, F7 | **Confirmed supported feature omissions.** The preserved CWS listing contains Monica Agent, ChatPDF, selected-text webpage translation, and Gmail Email Reply claims at lines 35–36, 51, 58, and 63. | Added exact feature quotations to §5. These are advertisements, not observed execution. |
| C07 | **Already supported.** The store declares “User activity,” but that category is not defined in the captured listing. | Retained the declaration; added it to the documentary-tension analysis without equating it to browsing history. |
| C08 | **Supported only with its qualifier.** The cookie sentence begins “If you are accessing our mobile application through computers”; DeepSeek's shortened cookie quotation omits this condition. | Added the qualifier to §3.3; no general Chrome-extension cookie claim is made. |
| C02–C04, C09–C10, C14, C16–C17, C20–C23 | **Already supported or correctly UNKNOWN in substance.** Device/account data, retention standard, US processing, vendor sharing, missing prompt-specific policy wording, missing permissions/manifest, and untested behavior agree with the original evidence. | No substantive reversal. Prompt handling remains expressly covered by the linked Terms, even though the privacy policy itself does not use “prompt.” |

## 3. Documentary tension: denial versus advertised webpage processing

The policy's categorical denial must now be reported, but it does **not** prove that the extension never accesses, transmits, or transiently processes webpage content. The same captured policy also:

- collects information from “inputs, file uploads, and feedback” for History (line 79);
- describes cookies showing how and when pages/features in “our Services” are visited (line 81), with a mobile-application-on-computers qualifier;
- describes observing activity on “our Service” and automatic collection through cookies (lines 145–151);
- broadly permits use for service monitoring, analytics, advertising, and improvement (lines 89–96).

Official features separately advertise webpage summaries, scanning/digesting webpage text, selected-text actions, search-page scanning, Gmail content-based replies, and saving webpages to Memo. The Terms also authorize sharing user-provided Content/Inputs with AI Services. These statements establish advertised processing and documentary terms, not actual network flows.

**INFERENCE — pending independent review:** The denial and the feature/policy language create unresolved documentary ambiguity about what “sites you visit,” “content you engage with,” “collect,” and transient feature-time processing mean. A possible reconciliation is that Monica intends to deny passive or persistent browsing-history collection while allowing user-initiated feature processing, but the captured policy does not expressly draw that distinction. “User activity” in CWS is also undefined and does not itself resolve the issue. Therefore “Disclosed (as a denial)” alone is inadequate for the audit mapping; **Unclear/partial documentary coverage** is the bounded label. Actual collection remains UNKNOWN.

## 4. Rejected, unsupported, or needs-correction claims

| DeepSeek statement | Assessment |
|---|---|
| C01 calls the single-spaced title the “Exact product name.” | The preserved CWS title has **two spaces** in `Smartest  AI Agent`. The main extraction already preserves this literal detail. |
| C05 quotes `2 November 2026` as the displayed date. | The captured store displays `November 2, 2026`. Same apparent date, but not an exact quotation. |
| C08/C19 notes imply unqualified cookie use or a categorical behavioral denial. | Cookies require the quoted mobile/computer condition. Policy and blog denials are documentary statements only; no behavior was tested. |
| C11 “may include form data” / form-input category | This is an inference, not a disclosed form-input practice. The policy says “inputs”; automatic form-field reading remains UNKNOWN. Official Quick Compose advertising establishes a text-field feature, not collection. |
| Page content and URLs labeled simply “Disclosed (as a denial).” | Rejected as an adequate final audit mapping because it suppresses the unresolved feature/policy tension. Use Unclear/partial, with actual behavior UNKNOWN. |
| Retention labeled simply “Disclosed.” | Too strong for RQ2: necessity-based retention exists, but no fixed extension-specific schedule was identified. The API's “delete it after 30 days” cannot fill that gap. |
| “No specific subprocessors” / no providers named | Overbroad. The policy names Amazon SES in email marketing and FastSpring as a payment example; Terms/API/blog also identify AI-provider examples. A complete, mapped subprocessor inventory remains unavailable. |
| Blog has “No date displayed.” | Incorrect for the new capture: it displays “Sep 10, 2024.” No separate policy effective date is displayed. |
| Safety-policy capture remains incomplete beyond DeepSeek line 53. | Not applicable to our preserved bundle: its visible-text derivative contains the complete page through §11 at line 89 and was used for safety logging/human review. |
| Third-party permission inventories | Ignored as instructed. Store permissions and installed manifest remain UNKNOWN. |
| Any inference of misuse, collection, necessity, or legal compliance | Unsupported. Features, policy statements, and store declarations do not establish observed behavior. |

## 5. Exact changes made to the main Monica extraction

`permissions/monica/MONICA_RQ2_EXTRACTION.md` was updated to:

1. cite the separate supplemental bundle and both new source records;
2. add the line-60 browsing/content denial and explain its unresolved scope;
3. preserve the cookie clause's mobile/computer qualifier;
4. add API-only OpenAI sharing, no-training, and 30-day deletion statements;
5. add the blog's dated chat no-training statement and its provider-API context;
6. add marketing and sale opt-outs;
7. add explicit collection/processing purposes;
8. add the four omitted CWS feature quotations;
9. revise webpage content, browsing history, retention, training, purposes, and controls rows in the bounded assessment; and
10. retain UNKNOWN for installed permissions, account/settings, and observed behavior.

## 6. Required report integration — parent action only

The report/slides were **not changed**. When integrating the report, the parent should:

- add the line-60 denial verbatim and describe the documentary tension with advertised webpage processing and other policy clauses;
- avoid saying Monica “does not collect webpage data” as an observed or resolved fact;
- describe training as source- and data-scope-specific: Open API no-training, blog chat/provider-API no-training, safety-policy denial of training Monica's own foundation models, and Terms-based aggregated service improvement;
- attribute the 30-day deletion solely to Monica Open API and retain UNKNOWN for extension-specific retention;
- add marketing/sale opt-outs and broad collection purposes where those topics are summarized;
- retain the independent-review PENDING label and all installation/behavior limitations.
