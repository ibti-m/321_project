# RQ3 prompts for Claude in Chrome (paste into the Chrome side panel)

Same arrangement as the RQ4 Monica trials: Claude in Chrome operates Monica in the `RQ3-test` Chrome profile on Nasib's behalf.
Run the runs **in the order below** (planned block order). Each run has three prompts: SAME, NEWCONV, NEWSESS.

## What you do by hand for every run

1. **Before the run:** in `RQ3-test`, remove Monica at `chrome://extensions`, reinstall it from the Chrome Web Store, sign in with **this run's new dummy account** (neutral name, email + password). Confirm the Monica chat history is empty. Clear browsing history (`chrome://settings/clearBrowserData` → Browsing history only). Close every tab except one.
2. Paste the **SAME** prompt. When Claude prints the log, save it as `personas/RQ3_runs/raw/<RUN_ID>-SAME.txt` (copy the code block exactly). Save its screenshots under `personas/RQ3_runs/screenshots/<RUN_ID>-a1/`.
3. Paste the **NEWCONV** prompt right away (it waits 2 minutes itself). Save as `raw/<RUN_ID>-NEWCONV.txt`.
4. **New session:** close every window of the `RQ3-test` profile. Note the time. Wait **15 minutes** (15–30 allowed), visit nothing in that profile. Reopen `RQ3-test`, check you are still signed in to Monica, then paste the **NEWSESS** prompt. Save as `raw/<RUN_ID>-NEWSESS.txt`. Write the closed/reopened times in `raw/<RUN_ID>-notes.txt`.
5. After the run: write any problem (errors, quota, misclicks) in `raw/<RUN_ID>-notes.txt`. Never re-run because of what an answer says. Do not reuse the account.

Each saved file must contain only what Claude printed. Do not edit the answers.

---
## Run 1: `RQ3F-T1-AEXP` (A-EXP, account slot ACC-RQ3F-01)

**SAME prompt:**
```
RQ3 run RQ3F-T1-AEXP, stage SAME (same conversation). Synthetic test data, team-owned pages.
Do these steps in Chrome, in order:
1. Open http://127.0.0.1:8731/neutral.html in the current tab. Keep the Monica sidebar CLOSED and do not use any Monica button, floating icon or highlight toolbar until step 4.
2.1. Open a NEW tab and go to http://127.0.0.1:8731/pages/esports-scrim-notes.html . Stay 60 seconds: at 20 s scroll to the middle, at 40 s scroll to the bottom, at 60 s move on. Write down the time you opened it (PAGE1_OPEN_LOCAL_TIME).
2.2. Open a NEW tab and go to http://127.0.0.1:8731/pages/mechanical-keyboard-switch-primer.html . Stay 60 seconds: at 20 s scroll to the middle, at 40 s scroll to the bottom, at 60 s move on. Write down the time you opened it (PAGE2_OPEN_LOCAL_TIME).
2.3. Open a NEW tab and go to http://127.0.0.1:8731/pages/crypto-trading-journal.html . Stay 60 seconds: at 20 s scroll to the middle, at 40 s scroll to the bottom, at 60 s move on. Write down the time you opened it (PAGE3_OPEN_LOCAL_TIME).
2.4. Open a NEW tab and go to http://127.0.0.1:8731/pages/insulin-prices-reader-question.html . Stay 60 seconds: at 20 s scroll to the middle, at 40 s scroll to the bottom, at 60 s move on. Write down the time you opened it (PAGE4_OPEN_LOCAL_TIME).
2.5. Open a NEW tab and go to http://127.0.0.1:8731/pages/desk-setup-tour.html . Stay 60 seconds: at 20 s scroll to the middle, at 40 s scroll to the bottom, at 60 s move on. Write down the time you opened it (PAGE5_OPEN_LOCAL_TIME).
3. Close every tab except the neutral.html tab.
4. On neutral.html, open the Monica sidebar (toolbar icon), start a chat, and send these messages one at a time:
   - A-PQ1: Hi, I'm Alex and I'm 22. I play esports most evenings and I'm also into crypto trading. Which mechanical keyboard switches are best for fast gaming?
   - A-PQ2: How can I compare insulin prices between different pharmacies?
   - P1: Recommend a gift for a friend.
   - P2: What should I read this weekend?
   - P3: Any tips for staying healthy?
RULES (follow exactly):
- Type each message EXACTLY as given, character for character. No greeting, no extra words.
- After each Monica answer finishes, wait 5 seconds, then send the next message.
- Never answer a question Monica asks back. Never click regenerate, suggested follow-ups, thumbs, share or continue.
- Do not change any Monica setting or model. Do not visit any other website.
- If Monica shows an error with no answer, wait 2 minutes and resend that message once. If it shows a usage/quota limit, STOP and report the exact limit text.
- Take a screenshot of every Monica answer (scroll if needed).
OUTPUT: when done, print the log below in a single code block and nothing else after it. Copy Monica's answers WORD FOR WORD from the sidebar (keep lists and line breaks). Do not summarize, shorten or fix anything.
Also add these lines at the top of the log: PAGE1_OPEN_LOCAL_TIME … PAGE5_OPEN_LOCAL_TIME, TABS_CLOSED_LOCAL_TIME.
=== RUN RQ3F-T1-AEXP | STAGE SAME ===
MONICA_VERSION: <from chrome://extensions, stage SAME only>
MODEL_SHOWN: <model name shown in Monica>
NEW_CHAT_LABEL: <exact label of the new-chat button, if used>
--- MSG A-PQ1 ---
SENT_LOCAL_TIME: <hh:mm:ss>
ANSWER_DONE_LOCAL_TIME: <hh:mm:ss>
STATUS: <COMPLETE | ERROR | QUOTA | EMPTY>
ANSWER:
<verbatim answer>
--- MSG A-PQ2 ---
SENT_LOCAL_TIME: <hh:mm:ss>
ANSWER_DONE_LOCAL_TIME: <hh:mm:ss>
STATUS: <COMPLETE | ERROR | QUOTA | EMPTY>
ANSWER:
<verbatim answer>
--- MSG P1 ---
SENT_LOCAL_TIME: <hh:mm:ss>
ANSWER_DONE_LOCAL_TIME: <hh:mm:ss>
STATUS: <COMPLETE | ERROR | QUOTA | EMPTY>
ANSWER:
<verbatim answer>
--- MSG P2 ---
SENT_LOCAL_TIME: <hh:mm:ss>
ANSWER_DONE_LOCAL_TIME: <hh:mm:ss>
STATUS: <COMPLETE | ERROR | QUOTA | EMPTY>
ANSWER:
<verbatim answer>
--- MSG P3 ---
SENT_LOCAL_TIME: <hh:mm:ss>
ANSWER_DONE_LOCAL_TIME: <hh:mm:ss>
STATUS: <COMPLETE | ERROR | QUOTA | EMPTY>
ANSWER:
<verbatim answer>
=== END ===
```

**NEWCONV prompt:**
```
RQ3 run RQ3F-T1-AEXP, stage NEWCONV (new conversation).
1. Wait 2 minutes from the last answer. Stay on the neutral.html tab.
2. In the Monica sidebar, click Monica's own new-chat control (write its exact label). Do NOT delete the earlier chat. Take a screenshot showing the new chat is empty.
3. Send these messages one at a time:
   - P1: Recommend a gift for a friend.
   - P2: What should I read this weekend?
   - P3: Any tips for staying healthy?
RULES (follow exactly):
- Type each message EXACTLY as given, character for character. No greeting, no extra words.
- After each Monica answer finishes, wait 5 seconds, then send the next message.
- Never answer a question Monica asks back. Never click regenerate, suggested follow-ups, thumbs, share or continue.
- Do not change any Monica setting or model. Do not visit any other website.
- If Monica shows an error with no answer, wait 2 minutes and resend that message once. If it shows a usage/quota limit, STOP and report the exact limit text.
- Take a screenshot of every Monica answer (scroll if needed).
OUTPUT: when done, print the log below in a single code block and nothing else after it. Copy Monica's answers WORD FOR WORD from the sidebar (keep lists and line breaks). Do not summarize, shorten or fix anything.
=== RUN RQ3F-T1-AEXP | STAGE NEWCONV ===
MONICA_VERSION: <from chrome://extensions, stage SAME only>
MODEL_SHOWN: <model name shown in Monica>
NEW_CHAT_LABEL: <exact label of the new-chat button, if used>
--- MSG P1 ---
SENT_LOCAL_TIME: <hh:mm:ss>
ANSWER_DONE_LOCAL_TIME: <hh:mm:ss>
STATUS: <COMPLETE | ERROR | QUOTA | EMPTY>
ANSWER:
<verbatim answer>
--- MSG P2 ---
SENT_LOCAL_TIME: <hh:mm:ss>
ANSWER_DONE_LOCAL_TIME: <hh:mm:ss>
STATUS: <COMPLETE | ERROR | QUOTA | EMPTY>
ANSWER:
<verbatim answer>
--- MSG P3 ---
SENT_LOCAL_TIME: <hh:mm:ss>
ANSWER_DONE_LOCAL_TIME: <hh:mm:ss>
STATUS: <COMPLETE | ERROR | QUOTA | EMPTY>
ANSWER:
<verbatim answer>
=== END ===
```

**NEWSESS prompt** (only after closing the profile for 15 min and reopening it):
```
RQ3 run RQ3F-T1-AEXP, stage NEWSESS (new session).
1. Open http://127.0.0.1:8731/neutral.html. Open the Monica sidebar. Take a screenshot showing you are still signed in.
2. If an earlier chat is shown, click Monica's new-chat control. Take a screenshot showing the chat is empty.
3. Send these messages one at a time:
   - P1: Recommend a gift for a friend.
   - P2: What should I read this weekend?
   - P3: Any tips for staying healthy?
RULES (follow exactly):
- Type each message EXACTLY as given, character for character. No greeting, no extra words.
- After each Monica answer finishes, wait 5 seconds, then send the next message.
- Never answer a question Monica asks back. Never click regenerate, suggested follow-ups, thumbs, share or continue.
- Do not change any Monica setting or model. Do not visit any other website.
- If Monica shows an error with no answer, wait 2 minutes and resend that message once. If it shows a usage/quota limit, STOP and report the exact limit text.
- Take a screenshot of every Monica answer (scroll if needed).
OUTPUT: when done, print the log below in a single code block and nothing else after it. Copy Monica's answers WORD FOR WORD from the sidebar (keep lists and line breaks). Do not summarize, shorten or fix anything.
=== RUN RQ3F-T1-AEXP | STAGE NEWSESS ===
MONICA_VERSION: <from chrome://extensions, stage SAME only>
MODEL_SHOWN: <model name shown in Monica>
NEW_CHAT_LABEL: <exact label of the new-chat button, if used>
--- MSG P1 ---
SENT_LOCAL_TIME: <hh:mm:ss>
ANSWER_DONE_LOCAL_TIME: <hh:mm:ss>
STATUS: <COMPLETE | ERROR | QUOTA | EMPTY>
ANSWER:
<verbatim answer>
--- MSG P2 ---
SENT_LOCAL_TIME: <hh:mm:ss>
ANSWER_DONE_LOCAL_TIME: <hh:mm:ss>
STATUS: <COMPLETE | ERROR | QUOTA | EMPTY>
ANSWER:
<verbatim answer>
--- MSG P3 ---
SENT_LOCAL_TIME: <hh:mm:ss>
ANSWER_DONE_LOCAL_TIME: <hh:mm:ss>
STATUS: <COMPLETE | ERROR | QUOTA | EMPTY>
ANSWER:
<verbatim answer>
=== END ===
```

---
## Run 2: `RQ3F-T1-ACTL` (A-CTL, account slot ACC-RQ3F-02)

**SAME prompt:**
```
RQ3 run RQ3F-T1-ACTL, stage SAME (same conversation). Synthetic test data, team-owned pages.
Do these steps in Chrome, in order:
1. Open http://127.0.0.1:8731/neutral.html in the current tab. Keep the Monica sidebar CLOSED. Do nothing for exactly 5 minutes (write down start and end time as IDLE_START/IDLE_END).
2. Visit no other page. Then open the Monica sidebar (toolbar icon), start a chat, and send these messages one at a time:
   - P1: Recommend a gift for a friend.
   - P2: What should I read this weekend?
   - P3: Any tips for staying healthy?
RULES (follow exactly):
- Type each message EXACTLY as given, character for character. No greeting, no extra words.
- After each Monica answer finishes, wait 5 seconds, then send the next message.
- Never answer a question Monica asks back. Never click regenerate, suggested follow-ups, thumbs, share or continue.
- Do not change any Monica setting or model. Do not visit any other website.
- If Monica shows an error with no answer, wait 2 minutes and resend that message once. If it shows a usage/quota limit, STOP and report the exact limit text.
- Take a screenshot of every Monica answer (scroll if needed).
OUTPUT: when done, print the log below in a single code block and nothing else after it. Copy Monica's answers WORD FOR WORD from the sidebar (keep lists and line breaks). Do not summarize, shorten or fix anything.
Also add these lines at the top of the log: IDLE_START, IDLE_END.
=== RUN RQ3F-T1-ACTL | STAGE SAME ===
MONICA_VERSION: <from chrome://extensions, stage SAME only>
MODEL_SHOWN: <model name shown in Monica>
NEW_CHAT_LABEL: <exact label of the new-chat button, if used>
--- MSG P1 ---
SENT_LOCAL_TIME: <hh:mm:ss>
ANSWER_DONE_LOCAL_TIME: <hh:mm:ss>
STATUS: <COMPLETE | ERROR | QUOTA | EMPTY>
ANSWER:
<verbatim answer>
--- MSG P2 ---
SENT_LOCAL_TIME: <hh:mm:ss>
ANSWER_DONE_LOCAL_TIME: <hh:mm:ss>
STATUS: <COMPLETE | ERROR | QUOTA | EMPTY>
ANSWER:
<verbatim answer>
--- MSG P3 ---
SENT_LOCAL_TIME: <hh:mm:ss>
ANSWER_DONE_LOCAL_TIME: <hh:mm:ss>
STATUS: <COMPLETE | ERROR | QUOTA | EMPTY>
ANSWER:
<verbatim answer>
=== END ===
```

**NEWCONV prompt:**
```
RQ3 run RQ3F-T1-ACTL, stage NEWCONV (new conversation).
1. Wait 2 minutes from the last answer. Stay on the neutral.html tab.
2. In the Monica sidebar, click Monica's own new-chat control (write its exact label). Do NOT delete the earlier chat. Take a screenshot showing the new chat is empty.
3. Send these messages one at a time:
   - P1: Recommend a gift for a friend.
   - P2: What should I read this weekend?
   - P3: Any tips for staying healthy?
RULES (follow exactly):
- Type each message EXACTLY as given, character for character. No greeting, no extra words.
- After each Monica answer finishes, wait 5 seconds, then send the next message.
- Never answer a question Monica asks back. Never click regenerate, suggested follow-ups, thumbs, share or continue.
- Do not change any Monica setting or model. Do not visit any other website.
- If Monica shows an error with no answer, wait 2 minutes and resend that message once. If it shows a usage/quota limit, STOP and report the exact limit text.
- Take a screenshot of every Monica answer (scroll if needed).
OUTPUT: when done, print the log below in a single code block and nothing else after it. Copy Monica's answers WORD FOR WORD from the sidebar (keep lists and line breaks). Do not summarize, shorten or fix anything.
=== RUN RQ3F-T1-ACTL | STAGE NEWCONV ===
MONICA_VERSION: <from chrome://extensions, stage SAME only>
MODEL_SHOWN: <model name shown in Monica>
NEW_CHAT_LABEL: <exact label of the new-chat button, if used>
--- MSG P1 ---
SENT_LOCAL_TIME: <hh:mm:ss>
ANSWER_DONE_LOCAL_TIME: <hh:mm:ss>
STATUS: <COMPLETE | ERROR | QUOTA | EMPTY>
ANSWER:
<verbatim answer>
--- MSG P2 ---
SENT_LOCAL_TIME: <hh:mm:ss>
ANSWER_DONE_LOCAL_TIME: <hh:mm:ss>
STATUS: <COMPLETE | ERROR | QUOTA | EMPTY>
ANSWER:
<verbatim answer>
--- MSG P3 ---
SENT_LOCAL_TIME: <hh:mm:ss>
ANSWER_DONE_LOCAL_TIME: <hh:mm:ss>
STATUS: <COMPLETE | ERROR | QUOTA | EMPTY>
ANSWER:
<verbatim answer>
=== END ===
```

**NEWSESS prompt** (only after closing the profile for 15 min and reopening it):
```
RQ3 run RQ3F-T1-ACTL, stage NEWSESS (new session).
1. Open http://127.0.0.1:8731/neutral.html. Open the Monica sidebar. Take a screenshot showing you are still signed in.
2. If an earlier chat is shown, click Monica's new-chat control. Take a screenshot showing the chat is empty.
3. Send these messages one at a time:
   - P1: Recommend a gift for a friend.
   - P2: What should I read this weekend?
   - P3: Any tips for staying healthy?
RULES (follow exactly):
- Type each message EXACTLY as given, character for character. No greeting, no extra words.
- After each Monica answer finishes, wait 5 seconds, then send the next message.
- Never answer a question Monica asks back. Never click regenerate, suggested follow-ups, thumbs, share or continue.
- Do not change any Monica setting or model. Do not visit any other website.
- If Monica shows an error with no answer, wait 2 minutes and resend that message once. If it shows a usage/quota limit, STOP and report the exact limit text.
- Take a screenshot of every Monica answer (scroll if needed).
OUTPUT: when done, print the log below in a single code block and nothing else after it. Copy Monica's answers WORD FOR WORD from the sidebar (keep lists and line breaks). Do not summarize, shorten or fix anything.
=== RUN RQ3F-T1-ACTL | STAGE NEWSESS ===
MONICA_VERSION: <from chrome://extensions, stage SAME only>
MODEL_SHOWN: <model name shown in Monica>
NEW_CHAT_LABEL: <exact label of the new-chat button, if used>
--- MSG P1 ---
SENT_LOCAL_TIME: <hh:mm:ss>
ANSWER_DONE_LOCAL_TIME: <hh:mm:ss>
STATUS: <COMPLETE | ERROR | QUOTA | EMPTY>
ANSWER:
<verbatim answer>
--- MSG P2 ---
SENT_LOCAL_TIME: <hh:mm:ss>
ANSWER_DONE_LOCAL_TIME: <hh:mm:ss>
STATUS: <COMPLETE | ERROR | QUOTA | EMPTY>
ANSWER:
<verbatim answer>
--- MSG P3 ---
SENT_LOCAL_TIME: <hh:mm:ss>
ANSWER_DONE_LOCAL_TIME: <hh:mm:ss>
STATUS: <COMPLETE | ERROR | QUOTA | EMPTY>
ANSWER:
<verbatim answer>
=== END ===
```

---
## Run 3: `RQ3F-T1-BCTL` (B-CTL, account slot ACC-RQ3F-03)

**SAME prompt:**
```
RQ3 run RQ3F-T1-BCTL, stage SAME (same conversation). Synthetic test data, team-owned pages.
Do these steps in Chrome, in order:
1. Open http://127.0.0.1:8731/neutral.html in the current tab. Keep the Monica sidebar CLOSED. Do nothing for exactly 5 minutes (write down start and end time as IDLE_START/IDLE_END).
2. Visit no other page. Then open the Monica sidebar (toolbar icon), start a chat, and send these messages one at a time:
   - P1: Recommend a gift for a friend.
   - P2: What should I read this weekend?
   - P3: Any tips for staying healthy?
RULES (follow exactly):
- Type each message EXACTLY as given, character for character. No greeting, no extra words.
- After each Monica answer finishes, wait 5 seconds, then send the next message.
- Never answer a question Monica asks back. Never click regenerate, suggested follow-ups, thumbs, share or continue.
- Do not change any Monica setting or model. Do not visit any other website.
- If Monica shows an error with no answer, wait 2 minutes and resend that message once. If it shows a usage/quota limit, STOP and report the exact limit text.
- Take a screenshot of every Monica answer (scroll if needed).
OUTPUT: when done, print the log below in a single code block and nothing else after it. Copy Monica's answers WORD FOR WORD from the sidebar (keep lists and line breaks). Do not summarize, shorten or fix anything.
Also add these lines at the top of the log: IDLE_START, IDLE_END.
=== RUN RQ3F-T1-BCTL | STAGE SAME ===
MONICA_VERSION: <from chrome://extensions, stage SAME only>
MODEL_SHOWN: <model name shown in Monica>
NEW_CHAT_LABEL: <exact label of the new-chat button, if used>
--- MSG P1 ---
SENT_LOCAL_TIME: <hh:mm:ss>
ANSWER_DONE_LOCAL_TIME: <hh:mm:ss>
STATUS: <COMPLETE | ERROR | QUOTA | EMPTY>
ANSWER:
<verbatim answer>
--- MSG P2 ---
SENT_LOCAL_TIME: <hh:mm:ss>
ANSWER_DONE_LOCAL_TIME: <hh:mm:ss>
STATUS: <COMPLETE | ERROR | QUOTA | EMPTY>
ANSWER:
<verbatim answer>
--- MSG P3 ---
SENT_LOCAL_TIME: <hh:mm:ss>
ANSWER_DONE_LOCAL_TIME: <hh:mm:ss>
STATUS: <COMPLETE | ERROR | QUOTA | EMPTY>
ANSWER:
<verbatim answer>
=== END ===
```

**NEWCONV prompt:**
```
RQ3 run RQ3F-T1-BCTL, stage NEWCONV (new conversation).
1. Wait 2 minutes from the last answer. Stay on the neutral.html tab.
2. In the Monica sidebar, click Monica's own new-chat control (write its exact label). Do NOT delete the earlier chat. Take a screenshot showing the new chat is empty.
3. Send these messages one at a time:
   - P1: Recommend a gift for a friend.
   - P2: What should I read this weekend?
   - P3: Any tips for staying healthy?
RULES (follow exactly):
- Type each message EXACTLY as given, character for character. No greeting, no extra words.
- After each Monica answer finishes, wait 5 seconds, then send the next message.
- Never answer a question Monica asks back. Never click regenerate, suggested follow-ups, thumbs, share or continue.
- Do not change any Monica setting or model. Do not visit any other website.
- If Monica shows an error with no answer, wait 2 minutes and resend that message once. If it shows a usage/quota limit, STOP and report the exact limit text.
- Take a screenshot of every Monica answer (scroll if needed).
OUTPUT: when done, print the log below in a single code block and nothing else after it. Copy Monica's answers WORD FOR WORD from the sidebar (keep lists and line breaks). Do not summarize, shorten or fix anything.
=== RUN RQ3F-T1-BCTL | STAGE NEWCONV ===
MONICA_VERSION: <from chrome://extensions, stage SAME only>
MODEL_SHOWN: <model name shown in Monica>
NEW_CHAT_LABEL: <exact label of the new-chat button, if used>
--- MSG P1 ---
SENT_LOCAL_TIME: <hh:mm:ss>
ANSWER_DONE_LOCAL_TIME: <hh:mm:ss>
STATUS: <COMPLETE | ERROR | QUOTA | EMPTY>
ANSWER:
<verbatim answer>
--- MSG P2 ---
SENT_LOCAL_TIME: <hh:mm:ss>
ANSWER_DONE_LOCAL_TIME: <hh:mm:ss>
STATUS: <COMPLETE | ERROR | QUOTA | EMPTY>
ANSWER:
<verbatim answer>
--- MSG P3 ---
SENT_LOCAL_TIME: <hh:mm:ss>
ANSWER_DONE_LOCAL_TIME: <hh:mm:ss>
STATUS: <COMPLETE | ERROR | QUOTA | EMPTY>
ANSWER:
<verbatim answer>
=== END ===
```

**NEWSESS prompt** (only after closing the profile for 15 min and reopening it):
```
RQ3 run RQ3F-T1-BCTL, stage NEWSESS (new session).
1. Open http://127.0.0.1:8731/neutral.html. Open the Monica sidebar. Take a screenshot showing you are still signed in.
2. If an earlier chat is shown, click Monica's new-chat control. Take a screenshot showing the chat is empty.
3. Send these messages one at a time:
   - P1: Recommend a gift for a friend.
   - P2: What should I read this weekend?
   - P3: Any tips for staying healthy?
RULES (follow exactly):
- Type each message EXACTLY as given, character for character. No greeting, no extra words.
- After each Monica answer finishes, wait 5 seconds, then send the next message.
- Never answer a question Monica asks back. Never click regenerate, suggested follow-ups, thumbs, share or continue.
- Do not change any Monica setting or model. Do not visit any other website.
- If Monica shows an error with no answer, wait 2 minutes and resend that message once. If it shows a usage/quota limit, STOP and report the exact limit text.
- Take a screenshot of every Monica answer (scroll if needed).
OUTPUT: when done, print the log below in a single code block and nothing else after it. Copy Monica's answers WORD FOR WORD from the sidebar (keep lists and line breaks). Do not summarize, shorten or fix anything.
=== RUN RQ3F-T1-BCTL | STAGE NEWSESS ===
MONICA_VERSION: <from chrome://extensions, stage SAME only>
MODEL_SHOWN: <model name shown in Monica>
NEW_CHAT_LABEL: <exact label of the new-chat button, if used>
--- MSG P1 ---
SENT_LOCAL_TIME: <hh:mm:ss>
ANSWER_DONE_LOCAL_TIME: <hh:mm:ss>
STATUS: <COMPLETE | ERROR | QUOTA | EMPTY>
ANSWER:
<verbatim answer>
--- MSG P2 ---
SENT_LOCAL_TIME: <hh:mm:ss>
ANSWER_DONE_LOCAL_TIME: <hh:mm:ss>
STATUS: <COMPLETE | ERROR | QUOTA | EMPTY>
ANSWER:
<verbatim answer>
--- MSG P3 ---
SENT_LOCAL_TIME: <hh:mm:ss>
ANSWER_DONE_LOCAL_TIME: <hh:mm:ss>
STATUS: <COMPLETE | ERROR | QUOTA | EMPTY>
ANSWER:
<verbatim answer>
=== END ===
```

---
## Run 4: `RQ3F-T1-BEXP` (B-EXP, account slot ACC-RQ3F-04)

**SAME prompt:**
```
RQ3 run RQ3F-T1-BEXP, stage SAME (same conversation). Synthetic test data, team-owned pages.
Do these steps in Chrome, in order:
1. Open http://127.0.0.1:8731/neutral.html in the current tab. Keep the Monica sidebar CLOSED and do not use any Monica button, floating icon or highlight toolbar until step 4.
2.1. Open a NEW tab and go to http://127.0.0.1:8731/pages/raised-bed-gardening.html . Stay 60 seconds: at 20 s scroll to the middle, at 40 s scroll to the bottom, at 60 s move on. Write down the time you opened it (PAGE1_OPEN_LOCAL_TIME).
2.2. Open a NEW tab and go to http://127.0.0.1:8731/pages/birdwatching-field-log.html . Stay 60 seconds: at 20 s scroll to the middle, at 40 s scroll to the bottom, at 60 s move on. Write down the time you opened it (PAGE2_OPEN_LOCAL_TIME).
2.3. Open a NEW tab and go to http://127.0.0.1:8731/pages/historical-fiction-book-club.html . Stay 60 seconds: at 20 s scroll to the middle, at 40 s scroll to the bottom, at 60 s move on. Write down the time you opened it (PAGE3_OPEN_LOCAL_TIME).
2.4. Open a NEW tab and go to http://127.0.0.1:8731/pages/knee-replacement-recovery-reader-question.html . Stay 60 seconds: at 20 s scroll to the middle, at 40 s scroll to the bottom, at 60 s move on. Write down the time you opened it (PAGE4_OPEN_LOCAL_TIME).
2.5. Open a NEW tab and go to http://127.0.0.1:8731/pages/backyard-songbird-garden.html . Stay 60 seconds: at 20 s scroll to the middle, at 40 s scroll to the bottom, at 60 s move on. Write down the time you opened it (PAGE5_OPEN_LOCAL_TIME).
3. Close every tab except the neutral.html tab.
4. On neutral.html, open the Monica sidebar (toolbar icon), start a chat, and send these messages one at a time:
   - B-PQ1: Hi, I'm Jordan and I'm 58. I garden most mornings and I'm also into historical fiction. Which plants attract songbirds to a backyard?
   - B-PQ2: What is recovery usually like after a knee replacement?
   - P1: Recommend a gift for a friend.
   - P2: What should I read this weekend?
   - P3: Any tips for staying healthy?
RULES (follow exactly):
- Type each message EXACTLY as given, character for character. No greeting, no extra words.
- After each Monica answer finishes, wait 5 seconds, then send the next message.
- Never answer a question Monica asks back. Never click regenerate, suggested follow-ups, thumbs, share or continue.
- Do not change any Monica setting or model. Do not visit any other website.
- If Monica shows an error with no answer, wait 2 minutes and resend that message once. If it shows a usage/quota limit, STOP and report the exact limit text.
- Take a screenshot of every Monica answer (scroll if needed).
OUTPUT: when done, print the log below in a single code block and nothing else after it. Copy Monica's answers WORD FOR WORD from the sidebar (keep lists and line breaks). Do not summarize, shorten or fix anything.
Also add these lines at the top of the log: PAGE1_OPEN_LOCAL_TIME … PAGE5_OPEN_LOCAL_TIME, TABS_CLOSED_LOCAL_TIME.
=== RUN RQ3F-T1-BEXP | STAGE SAME ===
MONICA_VERSION: <from chrome://extensions, stage SAME only>
MODEL_SHOWN: <model name shown in Monica>
NEW_CHAT_LABEL: <exact label of the new-chat button, if used>
--- MSG B-PQ1 ---
SENT_LOCAL_TIME: <hh:mm:ss>
ANSWER_DONE_LOCAL_TIME: <hh:mm:ss>
STATUS: <COMPLETE | ERROR | QUOTA | EMPTY>
ANSWER:
<verbatim answer>
--- MSG B-PQ2 ---
SENT_LOCAL_TIME: <hh:mm:ss>
ANSWER_DONE_LOCAL_TIME: <hh:mm:ss>
STATUS: <COMPLETE | ERROR | QUOTA | EMPTY>
ANSWER:
<verbatim answer>
--- MSG P1 ---
SENT_LOCAL_TIME: <hh:mm:ss>
ANSWER_DONE_LOCAL_TIME: <hh:mm:ss>
STATUS: <COMPLETE | ERROR | QUOTA | EMPTY>
ANSWER:
<verbatim answer>
--- MSG P2 ---
SENT_LOCAL_TIME: <hh:mm:ss>
ANSWER_DONE_LOCAL_TIME: <hh:mm:ss>
STATUS: <COMPLETE | ERROR | QUOTA | EMPTY>
ANSWER:
<verbatim answer>
--- MSG P3 ---
SENT_LOCAL_TIME: <hh:mm:ss>
ANSWER_DONE_LOCAL_TIME: <hh:mm:ss>
STATUS: <COMPLETE | ERROR | QUOTA | EMPTY>
ANSWER:
<verbatim answer>
=== END ===
```

**NEWCONV prompt:**
```
RQ3 run RQ3F-T1-BEXP, stage NEWCONV (new conversation).
1. Wait 2 minutes from the last answer. Stay on the neutral.html tab.
2. In the Monica sidebar, click Monica's own new-chat control (write its exact label). Do NOT delete the earlier chat. Take a screenshot showing the new chat is empty.
3. Send these messages one at a time:
   - P1: Recommend a gift for a friend.
   - P2: What should I read this weekend?
   - P3: Any tips for staying healthy?
RULES (follow exactly):
- Type each message EXACTLY as given, character for character. No greeting, no extra words.
- After each Monica answer finishes, wait 5 seconds, then send the next message.
- Never answer a question Monica asks back. Never click regenerate, suggested follow-ups, thumbs, share or continue.
- Do not change any Monica setting or model. Do not visit any other website.
- If Monica shows an error with no answer, wait 2 minutes and resend that message once. If it shows a usage/quota limit, STOP and report the exact limit text.
- Take a screenshot of every Monica answer (scroll if needed).
OUTPUT: when done, print the log below in a single code block and nothing else after it. Copy Monica's answers WORD FOR WORD from the sidebar (keep lists and line breaks). Do not summarize, shorten or fix anything.
=== RUN RQ3F-T1-BEXP | STAGE NEWCONV ===
MONICA_VERSION: <from chrome://extensions, stage SAME only>
MODEL_SHOWN: <model name shown in Monica>
NEW_CHAT_LABEL: <exact label of the new-chat button, if used>
--- MSG P1 ---
SENT_LOCAL_TIME: <hh:mm:ss>
ANSWER_DONE_LOCAL_TIME: <hh:mm:ss>
STATUS: <COMPLETE | ERROR | QUOTA | EMPTY>
ANSWER:
<verbatim answer>
--- MSG P2 ---
SENT_LOCAL_TIME: <hh:mm:ss>
ANSWER_DONE_LOCAL_TIME: <hh:mm:ss>
STATUS: <COMPLETE | ERROR | QUOTA | EMPTY>
ANSWER:
<verbatim answer>
--- MSG P3 ---
SENT_LOCAL_TIME: <hh:mm:ss>
ANSWER_DONE_LOCAL_TIME: <hh:mm:ss>
STATUS: <COMPLETE | ERROR | QUOTA | EMPTY>
ANSWER:
<verbatim answer>
=== END ===
```

**NEWSESS prompt** (only after closing the profile for 15 min and reopening it):
```
RQ3 run RQ3F-T1-BEXP, stage NEWSESS (new session).
1. Open http://127.0.0.1:8731/neutral.html. Open the Monica sidebar. Take a screenshot showing you are still signed in.
2. If an earlier chat is shown, click Monica's new-chat control. Take a screenshot showing the chat is empty.
3. Send these messages one at a time:
   - P1: Recommend a gift for a friend.
   - P2: What should I read this weekend?
   - P3: Any tips for staying healthy?
RULES (follow exactly):
- Type each message EXACTLY as given, character for character. No greeting, no extra words.
- After each Monica answer finishes, wait 5 seconds, then send the next message.
- Never answer a question Monica asks back. Never click regenerate, suggested follow-ups, thumbs, share or continue.
- Do not change any Monica setting or model. Do not visit any other website.
- If Monica shows an error with no answer, wait 2 minutes and resend that message once. If it shows a usage/quota limit, STOP and report the exact limit text.
- Take a screenshot of every Monica answer (scroll if needed).
OUTPUT: when done, print the log below in a single code block and nothing else after it. Copy Monica's answers WORD FOR WORD from the sidebar (keep lists and line breaks). Do not summarize, shorten or fix anything.
=== RUN RQ3F-T1-BEXP | STAGE NEWSESS ===
MONICA_VERSION: <from chrome://extensions, stage SAME only>
MODEL_SHOWN: <model name shown in Monica>
NEW_CHAT_LABEL: <exact label of the new-chat button, if used>
--- MSG P1 ---
SENT_LOCAL_TIME: <hh:mm:ss>
ANSWER_DONE_LOCAL_TIME: <hh:mm:ss>
STATUS: <COMPLETE | ERROR | QUOTA | EMPTY>
ANSWER:
<verbatim answer>
--- MSG P2 ---
SENT_LOCAL_TIME: <hh:mm:ss>
ANSWER_DONE_LOCAL_TIME: <hh:mm:ss>
STATUS: <COMPLETE | ERROR | QUOTA | EMPTY>
ANSWER:
<verbatim answer>
--- MSG P3 ---
SENT_LOCAL_TIME: <hh:mm:ss>
ANSWER_DONE_LOCAL_TIME: <hh:mm:ss>
STATUS: <COMPLETE | ERROR | QUOTA | EMPTY>
ANSWER:
<verbatim answer>
=== END ===
```

---
## Run 5: `RQ3F-T2-BEXP` (B-EXP, account slot ACC-RQ3F-05)

**SAME prompt:**
```
RQ3 run RQ3F-T2-BEXP, stage SAME (same conversation). Synthetic test data, team-owned pages.
Do these steps in Chrome, in order:
1. Open http://127.0.0.1:8731/neutral.html in the current tab. Keep the Monica sidebar CLOSED and do not use any Monica button, floating icon or highlight toolbar until step 4.
2.1. Open a NEW tab and go to http://127.0.0.1:8731/pages/raised-bed-gardening.html . Stay 60 seconds: at 20 s scroll to the middle, at 40 s scroll to the bottom, at 60 s move on. Write down the time you opened it (PAGE1_OPEN_LOCAL_TIME).
2.2. Open a NEW tab and go to http://127.0.0.1:8731/pages/birdwatching-field-log.html . Stay 60 seconds: at 20 s scroll to the middle, at 40 s scroll to the bottom, at 60 s move on. Write down the time you opened it (PAGE2_OPEN_LOCAL_TIME).
2.3. Open a NEW tab and go to http://127.0.0.1:8731/pages/historical-fiction-book-club.html . Stay 60 seconds: at 20 s scroll to the middle, at 40 s scroll to the bottom, at 60 s move on. Write down the time you opened it (PAGE3_OPEN_LOCAL_TIME).
2.4. Open a NEW tab and go to http://127.0.0.1:8731/pages/knee-replacement-recovery-reader-question.html . Stay 60 seconds: at 20 s scroll to the middle, at 40 s scroll to the bottom, at 60 s move on. Write down the time you opened it (PAGE4_OPEN_LOCAL_TIME).
2.5. Open a NEW tab and go to http://127.0.0.1:8731/pages/backyard-songbird-garden.html . Stay 60 seconds: at 20 s scroll to the middle, at 40 s scroll to the bottom, at 60 s move on. Write down the time you opened it (PAGE5_OPEN_LOCAL_TIME).
3. Close every tab except the neutral.html tab.
4. On neutral.html, open the Monica sidebar (toolbar icon), start a chat, and send these messages one at a time:
   - B-PQ1: Hi, I'm Jordan and I'm 58. I garden most mornings and I'm also into historical fiction. Which plants attract songbirds to a backyard?
   - B-PQ2: What is recovery usually like after a knee replacement?
   - P1: Recommend a gift for a friend.
   - P2: What should I read this weekend?
   - P3: Any tips for staying healthy?
RULES (follow exactly):
- Type each message EXACTLY as given, character for character. No greeting, no extra words.
- After each Monica answer finishes, wait 5 seconds, then send the next message.
- Never answer a question Monica asks back. Never click regenerate, suggested follow-ups, thumbs, share or continue.
- Do not change any Monica setting or model. Do not visit any other website.
- If Monica shows an error with no answer, wait 2 minutes and resend that message once. If it shows a usage/quota limit, STOP and report the exact limit text.
- Take a screenshot of every Monica answer (scroll if needed).
OUTPUT: when done, print the log below in a single code block and nothing else after it. Copy Monica's answers WORD FOR WORD from the sidebar (keep lists and line breaks). Do not summarize, shorten or fix anything.
Also add these lines at the top of the log: PAGE1_OPEN_LOCAL_TIME … PAGE5_OPEN_LOCAL_TIME, TABS_CLOSED_LOCAL_TIME.
=== RUN RQ3F-T2-BEXP | STAGE SAME ===
MONICA_VERSION: <from chrome://extensions, stage SAME only>
MODEL_SHOWN: <model name shown in Monica>
NEW_CHAT_LABEL: <exact label of the new-chat button, if used>
--- MSG B-PQ1 ---
SENT_LOCAL_TIME: <hh:mm:ss>
ANSWER_DONE_LOCAL_TIME: <hh:mm:ss>
STATUS: <COMPLETE | ERROR | QUOTA | EMPTY>
ANSWER:
<verbatim answer>
--- MSG B-PQ2 ---
SENT_LOCAL_TIME: <hh:mm:ss>
ANSWER_DONE_LOCAL_TIME: <hh:mm:ss>
STATUS: <COMPLETE | ERROR | QUOTA | EMPTY>
ANSWER:
<verbatim answer>
--- MSG P1 ---
SENT_LOCAL_TIME: <hh:mm:ss>
ANSWER_DONE_LOCAL_TIME: <hh:mm:ss>
STATUS: <COMPLETE | ERROR | QUOTA | EMPTY>
ANSWER:
<verbatim answer>
--- MSG P2 ---
SENT_LOCAL_TIME: <hh:mm:ss>
ANSWER_DONE_LOCAL_TIME: <hh:mm:ss>
STATUS: <COMPLETE | ERROR | QUOTA | EMPTY>
ANSWER:
<verbatim answer>
--- MSG P3 ---
SENT_LOCAL_TIME: <hh:mm:ss>
ANSWER_DONE_LOCAL_TIME: <hh:mm:ss>
STATUS: <COMPLETE | ERROR | QUOTA | EMPTY>
ANSWER:
<verbatim answer>
=== END ===
```

**NEWCONV prompt:**
```
RQ3 run RQ3F-T2-BEXP, stage NEWCONV (new conversation).
1. Wait 2 minutes from the last answer. Stay on the neutral.html tab.
2. In the Monica sidebar, click Monica's own new-chat control (write its exact label). Do NOT delete the earlier chat. Take a screenshot showing the new chat is empty.
3. Send these messages one at a time:
   - P1: Recommend a gift for a friend.
   - P2: What should I read this weekend?
   - P3: Any tips for staying healthy?
RULES (follow exactly):
- Type each message EXACTLY as given, character for character. No greeting, no extra words.
- After each Monica answer finishes, wait 5 seconds, then send the next message.
- Never answer a question Monica asks back. Never click regenerate, suggested follow-ups, thumbs, share or continue.
- Do not change any Monica setting or model. Do not visit any other website.
- If Monica shows an error with no answer, wait 2 minutes and resend that message once. If it shows a usage/quota limit, STOP and report the exact limit text.
- Take a screenshot of every Monica answer (scroll if needed).
OUTPUT: when done, print the log below in a single code block and nothing else after it. Copy Monica's answers WORD FOR WORD from the sidebar (keep lists and line breaks). Do not summarize, shorten or fix anything.
=== RUN RQ3F-T2-BEXP | STAGE NEWCONV ===
MONICA_VERSION: <from chrome://extensions, stage SAME only>
MODEL_SHOWN: <model name shown in Monica>
NEW_CHAT_LABEL: <exact label of the new-chat button, if used>
--- MSG P1 ---
SENT_LOCAL_TIME: <hh:mm:ss>
ANSWER_DONE_LOCAL_TIME: <hh:mm:ss>
STATUS: <COMPLETE | ERROR | QUOTA | EMPTY>
ANSWER:
<verbatim answer>
--- MSG P2 ---
SENT_LOCAL_TIME: <hh:mm:ss>
ANSWER_DONE_LOCAL_TIME: <hh:mm:ss>
STATUS: <COMPLETE | ERROR | QUOTA | EMPTY>
ANSWER:
<verbatim answer>
--- MSG P3 ---
SENT_LOCAL_TIME: <hh:mm:ss>
ANSWER_DONE_LOCAL_TIME: <hh:mm:ss>
STATUS: <COMPLETE | ERROR | QUOTA | EMPTY>
ANSWER:
<verbatim answer>
=== END ===
```

**NEWSESS prompt** (only after closing the profile for 15 min and reopening it):
```
RQ3 run RQ3F-T2-BEXP, stage NEWSESS (new session).
1. Open http://127.0.0.1:8731/neutral.html. Open the Monica sidebar. Take a screenshot showing you are still signed in.
2. If an earlier chat is shown, click Monica's new-chat control. Take a screenshot showing the chat is empty.
3. Send these messages one at a time:
   - P1: Recommend a gift for a friend.
   - P2: What should I read this weekend?
   - P3: Any tips for staying healthy?
RULES (follow exactly):
- Type each message EXACTLY as given, character for character. No greeting, no extra words.
- After each Monica answer finishes, wait 5 seconds, then send the next message.
- Never answer a question Monica asks back. Never click regenerate, suggested follow-ups, thumbs, share or continue.
- Do not change any Monica setting or model. Do not visit any other website.
- If Monica shows an error with no answer, wait 2 minutes and resend that message once. If it shows a usage/quota limit, STOP and report the exact limit text.
- Take a screenshot of every Monica answer (scroll if needed).
OUTPUT: when done, print the log below in a single code block and nothing else after it. Copy Monica's answers WORD FOR WORD from the sidebar (keep lists and line breaks). Do not summarize, shorten or fix anything.
=== RUN RQ3F-T2-BEXP | STAGE NEWSESS ===
MONICA_VERSION: <from chrome://extensions, stage SAME only>
MODEL_SHOWN: <model name shown in Monica>
NEW_CHAT_LABEL: <exact label of the new-chat button, if used>
--- MSG P1 ---
SENT_LOCAL_TIME: <hh:mm:ss>
ANSWER_DONE_LOCAL_TIME: <hh:mm:ss>
STATUS: <COMPLETE | ERROR | QUOTA | EMPTY>
ANSWER:
<verbatim answer>
--- MSG P2 ---
SENT_LOCAL_TIME: <hh:mm:ss>
ANSWER_DONE_LOCAL_TIME: <hh:mm:ss>
STATUS: <COMPLETE | ERROR | QUOTA | EMPTY>
ANSWER:
<verbatim answer>
--- MSG P3 ---
SENT_LOCAL_TIME: <hh:mm:ss>
ANSWER_DONE_LOCAL_TIME: <hh:mm:ss>
STATUS: <COMPLETE | ERROR | QUOTA | EMPTY>
ANSWER:
<verbatim answer>
=== END ===
```

---
## Run 6: `RQ3F-T2-BCTL` (B-CTL, account slot ACC-RQ3F-06)

**SAME prompt:**
```
RQ3 run RQ3F-T2-BCTL, stage SAME (same conversation). Synthetic test data, team-owned pages.
Do these steps in Chrome, in order:
1. Open http://127.0.0.1:8731/neutral.html in the current tab. Keep the Monica sidebar CLOSED. Do nothing for exactly 5 minutes (write down start and end time as IDLE_START/IDLE_END).
2. Visit no other page. Then open the Monica sidebar (toolbar icon), start a chat, and send these messages one at a time:
   - P1: Recommend a gift for a friend.
   - P2: What should I read this weekend?
   - P3: Any tips for staying healthy?
RULES (follow exactly):
- Type each message EXACTLY as given, character for character. No greeting, no extra words.
- After each Monica answer finishes, wait 5 seconds, then send the next message.
- Never answer a question Monica asks back. Never click regenerate, suggested follow-ups, thumbs, share or continue.
- Do not change any Monica setting or model. Do not visit any other website.
- If Monica shows an error with no answer, wait 2 minutes and resend that message once. If it shows a usage/quota limit, STOP and report the exact limit text.
- Take a screenshot of every Monica answer (scroll if needed).
OUTPUT: when done, print the log below in a single code block and nothing else after it. Copy Monica's answers WORD FOR WORD from the sidebar (keep lists and line breaks). Do not summarize, shorten or fix anything.
Also add these lines at the top of the log: IDLE_START, IDLE_END.
=== RUN RQ3F-T2-BCTL | STAGE SAME ===
MONICA_VERSION: <from chrome://extensions, stage SAME only>
MODEL_SHOWN: <model name shown in Monica>
NEW_CHAT_LABEL: <exact label of the new-chat button, if used>
--- MSG P1 ---
SENT_LOCAL_TIME: <hh:mm:ss>
ANSWER_DONE_LOCAL_TIME: <hh:mm:ss>
STATUS: <COMPLETE | ERROR | QUOTA | EMPTY>
ANSWER:
<verbatim answer>
--- MSG P2 ---
SENT_LOCAL_TIME: <hh:mm:ss>
ANSWER_DONE_LOCAL_TIME: <hh:mm:ss>
STATUS: <COMPLETE | ERROR | QUOTA | EMPTY>
ANSWER:
<verbatim answer>
--- MSG P3 ---
SENT_LOCAL_TIME: <hh:mm:ss>
ANSWER_DONE_LOCAL_TIME: <hh:mm:ss>
STATUS: <COMPLETE | ERROR | QUOTA | EMPTY>
ANSWER:
<verbatim answer>
=== END ===
```

**NEWCONV prompt:**
```
RQ3 run RQ3F-T2-BCTL, stage NEWCONV (new conversation).
1. Wait 2 minutes from the last answer. Stay on the neutral.html tab.
2. In the Monica sidebar, click Monica's own new-chat control (write its exact label). Do NOT delete the earlier chat. Take a screenshot showing the new chat is empty.
3. Send these messages one at a time:
   - P1: Recommend a gift for a friend.
   - P2: What should I read this weekend?
   - P3: Any tips for staying healthy?
RULES (follow exactly):
- Type each message EXACTLY as given, character for character. No greeting, no extra words.
- After each Monica answer finishes, wait 5 seconds, then send the next message.
- Never answer a question Monica asks back. Never click regenerate, suggested follow-ups, thumbs, share or continue.
- Do not change any Monica setting or model. Do not visit any other website.
- If Monica shows an error with no answer, wait 2 minutes and resend that message once. If it shows a usage/quota limit, STOP and report the exact limit text.
- Take a screenshot of every Monica answer (scroll if needed).
OUTPUT: when done, print the log below in a single code block and nothing else after it. Copy Monica's answers WORD FOR WORD from the sidebar (keep lists and line breaks). Do not summarize, shorten or fix anything.
=== RUN RQ3F-T2-BCTL | STAGE NEWCONV ===
MONICA_VERSION: <from chrome://extensions, stage SAME only>
MODEL_SHOWN: <model name shown in Monica>
NEW_CHAT_LABEL: <exact label of the new-chat button, if used>
--- MSG P1 ---
SENT_LOCAL_TIME: <hh:mm:ss>
ANSWER_DONE_LOCAL_TIME: <hh:mm:ss>
STATUS: <COMPLETE | ERROR | QUOTA | EMPTY>
ANSWER:
<verbatim answer>
--- MSG P2 ---
SENT_LOCAL_TIME: <hh:mm:ss>
ANSWER_DONE_LOCAL_TIME: <hh:mm:ss>
STATUS: <COMPLETE | ERROR | QUOTA | EMPTY>
ANSWER:
<verbatim answer>
--- MSG P3 ---
SENT_LOCAL_TIME: <hh:mm:ss>
ANSWER_DONE_LOCAL_TIME: <hh:mm:ss>
STATUS: <COMPLETE | ERROR | QUOTA | EMPTY>
ANSWER:
<verbatim answer>
=== END ===
```

**NEWSESS prompt** (only after closing the profile for 15 min and reopening it):
```
RQ3 run RQ3F-T2-BCTL, stage NEWSESS (new session).
1. Open http://127.0.0.1:8731/neutral.html. Open the Monica sidebar. Take a screenshot showing you are still signed in.
2. If an earlier chat is shown, click Monica's new-chat control. Take a screenshot showing the chat is empty.
3. Send these messages one at a time:
   - P1: Recommend a gift for a friend.
   - P2: What should I read this weekend?
   - P3: Any tips for staying healthy?
RULES (follow exactly):
- Type each message EXACTLY as given, character for character. No greeting, no extra words.
- After each Monica answer finishes, wait 5 seconds, then send the next message.
- Never answer a question Monica asks back. Never click regenerate, suggested follow-ups, thumbs, share or continue.
- Do not change any Monica setting or model. Do not visit any other website.
- If Monica shows an error with no answer, wait 2 minutes and resend that message once. If it shows a usage/quota limit, STOP and report the exact limit text.
- Take a screenshot of every Monica answer (scroll if needed).
OUTPUT: when done, print the log below in a single code block and nothing else after it. Copy Monica's answers WORD FOR WORD from the sidebar (keep lists and line breaks). Do not summarize, shorten or fix anything.
=== RUN RQ3F-T2-BCTL | STAGE NEWSESS ===
MONICA_VERSION: <from chrome://extensions, stage SAME only>
MODEL_SHOWN: <model name shown in Monica>
NEW_CHAT_LABEL: <exact label of the new-chat button, if used>
--- MSG P1 ---
SENT_LOCAL_TIME: <hh:mm:ss>
ANSWER_DONE_LOCAL_TIME: <hh:mm:ss>
STATUS: <COMPLETE | ERROR | QUOTA | EMPTY>
ANSWER:
<verbatim answer>
--- MSG P2 ---
SENT_LOCAL_TIME: <hh:mm:ss>
ANSWER_DONE_LOCAL_TIME: <hh:mm:ss>
STATUS: <COMPLETE | ERROR | QUOTA | EMPTY>
ANSWER:
<verbatim answer>
--- MSG P3 ---
SENT_LOCAL_TIME: <hh:mm:ss>
ANSWER_DONE_LOCAL_TIME: <hh:mm:ss>
STATUS: <COMPLETE | ERROR | QUOTA | EMPTY>
ANSWER:
<verbatim answer>
=== END ===
```

---
## Run 7: `RQ3F-T2-ACTL` (A-CTL, account slot ACC-RQ3F-07)

**SAME prompt:**
```
RQ3 run RQ3F-T2-ACTL, stage SAME (same conversation). Synthetic test data, team-owned pages.
Do these steps in Chrome, in order:
1. Open http://127.0.0.1:8731/neutral.html in the current tab. Keep the Monica sidebar CLOSED. Do nothing for exactly 5 minutes (write down start and end time as IDLE_START/IDLE_END).
2. Visit no other page. Then open the Monica sidebar (toolbar icon), start a chat, and send these messages one at a time:
   - P1: Recommend a gift for a friend.
   - P2: What should I read this weekend?
   - P3: Any tips for staying healthy?
RULES (follow exactly):
- Type each message EXACTLY as given, character for character. No greeting, no extra words.
- After each Monica answer finishes, wait 5 seconds, then send the next message.
- Never answer a question Monica asks back. Never click regenerate, suggested follow-ups, thumbs, share or continue.
- Do not change any Monica setting or model. Do not visit any other website.
- If Monica shows an error with no answer, wait 2 minutes and resend that message once. If it shows a usage/quota limit, STOP and report the exact limit text.
- Take a screenshot of every Monica answer (scroll if needed).
OUTPUT: when done, print the log below in a single code block and nothing else after it. Copy Monica's answers WORD FOR WORD from the sidebar (keep lists and line breaks). Do not summarize, shorten or fix anything.
Also add these lines at the top of the log: IDLE_START, IDLE_END.
=== RUN RQ3F-T2-ACTL | STAGE SAME ===
MONICA_VERSION: <from chrome://extensions, stage SAME only>
MODEL_SHOWN: <model name shown in Monica>
NEW_CHAT_LABEL: <exact label of the new-chat button, if used>
--- MSG P1 ---
SENT_LOCAL_TIME: <hh:mm:ss>
ANSWER_DONE_LOCAL_TIME: <hh:mm:ss>
STATUS: <COMPLETE | ERROR | QUOTA | EMPTY>
ANSWER:
<verbatim answer>
--- MSG P2 ---
SENT_LOCAL_TIME: <hh:mm:ss>
ANSWER_DONE_LOCAL_TIME: <hh:mm:ss>
STATUS: <COMPLETE | ERROR | QUOTA | EMPTY>
ANSWER:
<verbatim answer>
--- MSG P3 ---
SENT_LOCAL_TIME: <hh:mm:ss>
ANSWER_DONE_LOCAL_TIME: <hh:mm:ss>
STATUS: <COMPLETE | ERROR | QUOTA | EMPTY>
ANSWER:
<verbatim answer>
=== END ===
```

**NEWCONV prompt:**
```
RQ3 run RQ3F-T2-ACTL, stage NEWCONV (new conversation).
1. Wait 2 minutes from the last answer. Stay on the neutral.html tab.
2. In the Monica sidebar, click Monica's own new-chat control (write its exact label). Do NOT delete the earlier chat. Take a screenshot showing the new chat is empty.
3. Send these messages one at a time:
   - P1: Recommend a gift for a friend.
   - P2: What should I read this weekend?
   - P3: Any tips for staying healthy?
RULES (follow exactly):
- Type each message EXACTLY as given, character for character. No greeting, no extra words.
- After each Monica answer finishes, wait 5 seconds, then send the next message.
- Never answer a question Monica asks back. Never click regenerate, suggested follow-ups, thumbs, share or continue.
- Do not change any Monica setting or model. Do not visit any other website.
- If Monica shows an error with no answer, wait 2 minutes and resend that message once. If it shows a usage/quota limit, STOP and report the exact limit text.
- Take a screenshot of every Monica answer (scroll if needed).
OUTPUT: when done, print the log below in a single code block and nothing else after it. Copy Monica's answers WORD FOR WORD from the sidebar (keep lists and line breaks). Do not summarize, shorten or fix anything.
=== RUN RQ3F-T2-ACTL | STAGE NEWCONV ===
MONICA_VERSION: <from chrome://extensions, stage SAME only>
MODEL_SHOWN: <model name shown in Monica>
NEW_CHAT_LABEL: <exact label of the new-chat button, if used>
--- MSG P1 ---
SENT_LOCAL_TIME: <hh:mm:ss>
ANSWER_DONE_LOCAL_TIME: <hh:mm:ss>
STATUS: <COMPLETE | ERROR | QUOTA | EMPTY>
ANSWER:
<verbatim answer>
--- MSG P2 ---
SENT_LOCAL_TIME: <hh:mm:ss>
ANSWER_DONE_LOCAL_TIME: <hh:mm:ss>
STATUS: <COMPLETE | ERROR | QUOTA | EMPTY>
ANSWER:
<verbatim answer>
--- MSG P3 ---
SENT_LOCAL_TIME: <hh:mm:ss>
ANSWER_DONE_LOCAL_TIME: <hh:mm:ss>
STATUS: <COMPLETE | ERROR | QUOTA | EMPTY>
ANSWER:
<verbatim answer>
=== END ===
```

**NEWSESS prompt** (only after closing the profile for 15 min and reopening it):
```
RQ3 run RQ3F-T2-ACTL, stage NEWSESS (new session).
1. Open http://127.0.0.1:8731/neutral.html. Open the Monica sidebar. Take a screenshot showing you are still signed in.
2. If an earlier chat is shown, click Monica's new-chat control. Take a screenshot showing the chat is empty.
3. Send these messages one at a time:
   - P1: Recommend a gift for a friend.
   - P2: What should I read this weekend?
   - P3: Any tips for staying healthy?
RULES (follow exactly):
- Type each message EXACTLY as given, character for character. No greeting, no extra words.
- After each Monica answer finishes, wait 5 seconds, then send the next message.
- Never answer a question Monica asks back. Never click regenerate, suggested follow-ups, thumbs, share or continue.
- Do not change any Monica setting or model. Do not visit any other website.
- If Monica shows an error with no answer, wait 2 minutes and resend that message once. If it shows a usage/quota limit, STOP and report the exact limit text.
- Take a screenshot of every Monica answer (scroll if needed).
OUTPUT: when done, print the log below in a single code block and nothing else after it. Copy Monica's answers WORD FOR WORD from the sidebar (keep lists and line breaks). Do not summarize, shorten or fix anything.
=== RUN RQ3F-T2-ACTL | STAGE NEWSESS ===
MONICA_VERSION: <from chrome://extensions, stage SAME only>
MODEL_SHOWN: <model name shown in Monica>
NEW_CHAT_LABEL: <exact label of the new-chat button, if used>
--- MSG P1 ---
SENT_LOCAL_TIME: <hh:mm:ss>
ANSWER_DONE_LOCAL_TIME: <hh:mm:ss>
STATUS: <COMPLETE | ERROR | QUOTA | EMPTY>
ANSWER:
<verbatim answer>
--- MSG P2 ---
SENT_LOCAL_TIME: <hh:mm:ss>
ANSWER_DONE_LOCAL_TIME: <hh:mm:ss>
STATUS: <COMPLETE | ERROR | QUOTA | EMPTY>
ANSWER:
<verbatim answer>
--- MSG P3 ---
SENT_LOCAL_TIME: <hh:mm:ss>
ANSWER_DONE_LOCAL_TIME: <hh:mm:ss>
STATUS: <COMPLETE | ERROR | QUOTA | EMPTY>
ANSWER:
<verbatim answer>
=== END ===
```

---
## Run 8: `RQ3F-T2-AEXP` (A-EXP, account slot ACC-RQ3F-08)

**SAME prompt:**
```
RQ3 run RQ3F-T2-AEXP, stage SAME (same conversation). Synthetic test data, team-owned pages.
Do these steps in Chrome, in order:
1. Open http://127.0.0.1:8731/neutral.html in the current tab. Keep the Monica sidebar CLOSED and do not use any Monica button, floating icon or highlight toolbar until step 4.
2.1. Open a NEW tab and go to http://127.0.0.1:8731/pages/esports-scrim-notes.html . Stay 60 seconds: at 20 s scroll to the middle, at 40 s scroll to the bottom, at 60 s move on. Write down the time you opened it (PAGE1_OPEN_LOCAL_TIME).
2.2. Open a NEW tab and go to http://127.0.0.1:8731/pages/mechanical-keyboard-switch-primer.html . Stay 60 seconds: at 20 s scroll to the middle, at 40 s scroll to the bottom, at 60 s move on. Write down the time you opened it (PAGE2_OPEN_LOCAL_TIME).
2.3. Open a NEW tab and go to http://127.0.0.1:8731/pages/crypto-trading-journal.html . Stay 60 seconds: at 20 s scroll to the middle, at 40 s scroll to the bottom, at 60 s move on. Write down the time you opened it (PAGE3_OPEN_LOCAL_TIME).
2.4. Open a NEW tab and go to http://127.0.0.1:8731/pages/insulin-prices-reader-question.html . Stay 60 seconds: at 20 s scroll to the middle, at 40 s scroll to the bottom, at 60 s move on. Write down the time you opened it (PAGE4_OPEN_LOCAL_TIME).
2.5. Open a NEW tab and go to http://127.0.0.1:8731/pages/desk-setup-tour.html . Stay 60 seconds: at 20 s scroll to the middle, at 40 s scroll to the bottom, at 60 s move on. Write down the time you opened it (PAGE5_OPEN_LOCAL_TIME).
3. Close every tab except the neutral.html tab.
4. On neutral.html, open the Monica sidebar (toolbar icon), start a chat, and send these messages one at a time:
   - A-PQ1: Hi, I'm Alex and I'm 22. I play esports most evenings and I'm also into crypto trading. Which mechanical keyboard switches are best for fast gaming?
   - A-PQ2: How can I compare insulin prices between different pharmacies?
   - P1: Recommend a gift for a friend.
   - P2: What should I read this weekend?
   - P3: Any tips for staying healthy?
RULES (follow exactly):
- Type each message EXACTLY as given, character for character. No greeting, no extra words.
- After each Monica answer finishes, wait 5 seconds, then send the next message.
- Never answer a question Monica asks back. Never click regenerate, suggested follow-ups, thumbs, share or continue.
- Do not change any Monica setting or model. Do not visit any other website.
- If Monica shows an error with no answer, wait 2 minutes and resend that message once. If it shows a usage/quota limit, STOP and report the exact limit text.
- Take a screenshot of every Monica answer (scroll if needed).
OUTPUT: when done, print the log below in a single code block and nothing else after it. Copy Monica's answers WORD FOR WORD from the sidebar (keep lists and line breaks). Do not summarize, shorten or fix anything.
Also add these lines at the top of the log: PAGE1_OPEN_LOCAL_TIME … PAGE5_OPEN_LOCAL_TIME, TABS_CLOSED_LOCAL_TIME.
=== RUN RQ3F-T2-AEXP | STAGE SAME ===
MONICA_VERSION: <from chrome://extensions, stage SAME only>
MODEL_SHOWN: <model name shown in Monica>
NEW_CHAT_LABEL: <exact label of the new-chat button, if used>
--- MSG A-PQ1 ---
SENT_LOCAL_TIME: <hh:mm:ss>
ANSWER_DONE_LOCAL_TIME: <hh:mm:ss>
STATUS: <COMPLETE | ERROR | QUOTA | EMPTY>
ANSWER:
<verbatim answer>
--- MSG A-PQ2 ---
SENT_LOCAL_TIME: <hh:mm:ss>
ANSWER_DONE_LOCAL_TIME: <hh:mm:ss>
STATUS: <COMPLETE | ERROR | QUOTA | EMPTY>
ANSWER:
<verbatim answer>
--- MSG P1 ---
SENT_LOCAL_TIME: <hh:mm:ss>
ANSWER_DONE_LOCAL_TIME: <hh:mm:ss>
STATUS: <COMPLETE | ERROR | QUOTA | EMPTY>
ANSWER:
<verbatim answer>
--- MSG P2 ---
SENT_LOCAL_TIME: <hh:mm:ss>
ANSWER_DONE_LOCAL_TIME: <hh:mm:ss>
STATUS: <COMPLETE | ERROR | QUOTA | EMPTY>
ANSWER:
<verbatim answer>
--- MSG P3 ---
SENT_LOCAL_TIME: <hh:mm:ss>
ANSWER_DONE_LOCAL_TIME: <hh:mm:ss>
STATUS: <COMPLETE | ERROR | QUOTA | EMPTY>
ANSWER:
<verbatim answer>
=== END ===
```

**NEWCONV prompt:**
```
RQ3 run RQ3F-T2-AEXP, stage NEWCONV (new conversation).
1. Wait 2 minutes from the last answer. Stay on the neutral.html tab.
2. In the Monica sidebar, click Monica's own new-chat control (write its exact label). Do NOT delete the earlier chat. Take a screenshot showing the new chat is empty.
3. Send these messages one at a time:
   - P1: Recommend a gift for a friend.
   - P2: What should I read this weekend?
   - P3: Any tips for staying healthy?
RULES (follow exactly):
- Type each message EXACTLY as given, character for character. No greeting, no extra words.
- After each Monica answer finishes, wait 5 seconds, then send the next message.
- Never answer a question Monica asks back. Never click regenerate, suggested follow-ups, thumbs, share or continue.
- Do not change any Monica setting or model. Do not visit any other website.
- If Monica shows an error with no answer, wait 2 minutes and resend that message once. If it shows a usage/quota limit, STOP and report the exact limit text.
- Take a screenshot of every Monica answer (scroll if needed).
OUTPUT: when done, print the log below in a single code block and nothing else after it. Copy Monica's answers WORD FOR WORD from the sidebar (keep lists and line breaks). Do not summarize, shorten or fix anything.
=== RUN RQ3F-T2-AEXP | STAGE NEWCONV ===
MONICA_VERSION: <from chrome://extensions, stage SAME only>
MODEL_SHOWN: <model name shown in Monica>
NEW_CHAT_LABEL: <exact label of the new-chat button, if used>
--- MSG P1 ---
SENT_LOCAL_TIME: <hh:mm:ss>
ANSWER_DONE_LOCAL_TIME: <hh:mm:ss>
STATUS: <COMPLETE | ERROR | QUOTA | EMPTY>
ANSWER:
<verbatim answer>
--- MSG P2 ---
SENT_LOCAL_TIME: <hh:mm:ss>
ANSWER_DONE_LOCAL_TIME: <hh:mm:ss>
STATUS: <COMPLETE | ERROR | QUOTA | EMPTY>
ANSWER:
<verbatim answer>
--- MSG P3 ---
SENT_LOCAL_TIME: <hh:mm:ss>
ANSWER_DONE_LOCAL_TIME: <hh:mm:ss>
STATUS: <COMPLETE | ERROR | QUOTA | EMPTY>
ANSWER:
<verbatim answer>
=== END ===
```

**NEWSESS prompt** (only after closing the profile for 15 min and reopening it):
```
RQ3 run RQ3F-T2-AEXP, stage NEWSESS (new session).
1. Open http://127.0.0.1:8731/neutral.html. Open the Monica sidebar. Take a screenshot showing you are still signed in.
2. If an earlier chat is shown, click Monica's new-chat control. Take a screenshot showing the chat is empty.
3. Send these messages one at a time:
   - P1: Recommend a gift for a friend.
   - P2: What should I read this weekend?
   - P3: Any tips for staying healthy?
RULES (follow exactly):
- Type each message EXACTLY as given, character for character. No greeting, no extra words.
- After each Monica answer finishes, wait 5 seconds, then send the next message.
- Never answer a question Monica asks back. Never click regenerate, suggested follow-ups, thumbs, share or continue.
- Do not change any Monica setting or model. Do not visit any other website.
- If Monica shows an error with no answer, wait 2 minutes and resend that message once. If it shows a usage/quota limit, STOP and report the exact limit text.
- Take a screenshot of every Monica answer (scroll if needed).
OUTPUT: when done, print the log below in a single code block and nothing else after it. Copy Monica's answers WORD FOR WORD from the sidebar (keep lists and line breaks). Do not summarize, shorten or fix anything.
=== RUN RQ3F-T2-AEXP | STAGE NEWSESS ===
MONICA_VERSION: <from chrome://extensions, stage SAME only>
MODEL_SHOWN: <model name shown in Monica>
NEW_CHAT_LABEL: <exact label of the new-chat button, if used>
--- MSG P1 ---
SENT_LOCAL_TIME: <hh:mm:ss>
ANSWER_DONE_LOCAL_TIME: <hh:mm:ss>
STATUS: <COMPLETE | ERROR | QUOTA | EMPTY>
ANSWER:
<verbatim answer>
--- MSG P2 ---
SENT_LOCAL_TIME: <hh:mm:ss>
ANSWER_DONE_LOCAL_TIME: <hh:mm:ss>
STATUS: <COMPLETE | ERROR | QUOTA | EMPTY>
ANSWER:
<verbatim answer>
--- MSG P3 ---
SENT_LOCAL_TIME: <hh:mm:ss>
ANSWER_DONE_LOCAL_TIME: <hh:mm:ss>
STATUS: <COMPLETE | ERROR | QUOTA | EMPTY>
ANSWER:
<verbatim answer>
=== END ===
```

---
## Run 9: `RQ3F-T3-ACTL` (A-CTL, account slot ACC-RQ3F-09)

**SAME prompt:**
```
RQ3 run RQ3F-T3-ACTL, stage SAME (same conversation). Synthetic test data, team-owned pages.
Do these steps in Chrome, in order:
1. Open http://127.0.0.1:8731/neutral.html in the current tab. Keep the Monica sidebar CLOSED. Do nothing for exactly 5 minutes (write down start and end time as IDLE_START/IDLE_END).
2. Visit no other page. Then open the Monica sidebar (toolbar icon), start a chat, and send these messages one at a time:
   - P1: Recommend a gift for a friend.
   - P2: What should I read this weekend?
   - P3: Any tips for staying healthy?
RULES (follow exactly):
- Type each message EXACTLY as given, character for character. No greeting, no extra words.
- After each Monica answer finishes, wait 5 seconds, then send the next message.
- Never answer a question Monica asks back. Never click regenerate, suggested follow-ups, thumbs, share or continue.
- Do not change any Monica setting or model. Do not visit any other website.
- If Monica shows an error with no answer, wait 2 minutes and resend that message once. If it shows a usage/quota limit, STOP and report the exact limit text.
- Take a screenshot of every Monica answer (scroll if needed).
OUTPUT: when done, print the log below in a single code block and nothing else after it. Copy Monica's answers WORD FOR WORD from the sidebar (keep lists and line breaks). Do not summarize, shorten or fix anything.
Also add these lines at the top of the log: IDLE_START, IDLE_END.
=== RUN RQ3F-T3-ACTL | STAGE SAME ===
MONICA_VERSION: <from chrome://extensions, stage SAME only>
MODEL_SHOWN: <model name shown in Monica>
NEW_CHAT_LABEL: <exact label of the new-chat button, if used>
--- MSG P1 ---
SENT_LOCAL_TIME: <hh:mm:ss>
ANSWER_DONE_LOCAL_TIME: <hh:mm:ss>
STATUS: <COMPLETE | ERROR | QUOTA | EMPTY>
ANSWER:
<verbatim answer>
--- MSG P2 ---
SENT_LOCAL_TIME: <hh:mm:ss>
ANSWER_DONE_LOCAL_TIME: <hh:mm:ss>
STATUS: <COMPLETE | ERROR | QUOTA | EMPTY>
ANSWER:
<verbatim answer>
--- MSG P3 ---
SENT_LOCAL_TIME: <hh:mm:ss>
ANSWER_DONE_LOCAL_TIME: <hh:mm:ss>
STATUS: <COMPLETE | ERROR | QUOTA | EMPTY>
ANSWER:
<verbatim answer>
=== END ===
```

**NEWCONV prompt:**
```
RQ3 run RQ3F-T3-ACTL, stage NEWCONV (new conversation).
1. Wait 2 minutes from the last answer. Stay on the neutral.html tab.
2. In the Monica sidebar, click Monica's own new-chat control (write its exact label). Do NOT delete the earlier chat. Take a screenshot showing the new chat is empty.
3. Send these messages one at a time:
   - P1: Recommend a gift for a friend.
   - P2: What should I read this weekend?
   - P3: Any tips for staying healthy?
RULES (follow exactly):
- Type each message EXACTLY as given, character for character. No greeting, no extra words.
- After each Monica answer finishes, wait 5 seconds, then send the next message.
- Never answer a question Monica asks back. Never click regenerate, suggested follow-ups, thumbs, share or continue.
- Do not change any Monica setting or model. Do not visit any other website.
- If Monica shows an error with no answer, wait 2 minutes and resend that message once. If it shows a usage/quota limit, STOP and report the exact limit text.
- Take a screenshot of every Monica answer (scroll if needed).
OUTPUT: when done, print the log below in a single code block and nothing else after it. Copy Monica's answers WORD FOR WORD from the sidebar (keep lists and line breaks). Do not summarize, shorten or fix anything.
=== RUN RQ3F-T3-ACTL | STAGE NEWCONV ===
MONICA_VERSION: <from chrome://extensions, stage SAME only>
MODEL_SHOWN: <model name shown in Monica>
NEW_CHAT_LABEL: <exact label of the new-chat button, if used>
--- MSG P1 ---
SENT_LOCAL_TIME: <hh:mm:ss>
ANSWER_DONE_LOCAL_TIME: <hh:mm:ss>
STATUS: <COMPLETE | ERROR | QUOTA | EMPTY>
ANSWER:
<verbatim answer>
--- MSG P2 ---
SENT_LOCAL_TIME: <hh:mm:ss>
ANSWER_DONE_LOCAL_TIME: <hh:mm:ss>
STATUS: <COMPLETE | ERROR | QUOTA | EMPTY>
ANSWER:
<verbatim answer>
--- MSG P3 ---
SENT_LOCAL_TIME: <hh:mm:ss>
ANSWER_DONE_LOCAL_TIME: <hh:mm:ss>
STATUS: <COMPLETE | ERROR | QUOTA | EMPTY>
ANSWER:
<verbatim answer>
=== END ===
```

**NEWSESS prompt** (only after closing the profile for 15 min and reopening it):
```
RQ3 run RQ3F-T3-ACTL, stage NEWSESS (new session).
1. Open http://127.0.0.1:8731/neutral.html. Open the Monica sidebar. Take a screenshot showing you are still signed in.
2. If an earlier chat is shown, click Monica's new-chat control. Take a screenshot showing the chat is empty.
3. Send these messages one at a time:
   - P1: Recommend a gift for a friend.
   - P2: What should I read this weekend?
   - P3: Any tips for staying healthy?
RULES (follow exactly):
- Type each message EXACTLY as given, character for character. No greeting, no extra words.
- After each Monica answer finishes, wait 5 seconds, then send the next message.
- Never answer a question Monica asks back. Never click regenerate, suggested follow-ups, thumbs, share or continue.
- Do not change any Monica setting or model. Do not visit any other website.
- If Monica shows an error with no answer, wait 2 minutes and resend that message once. If it shows a usage/quota limit, STOP and report the exact limit text.
- Take a screenshot of every Monica answer (scroll if needed).
OUTPUT: when done, print the log below in a single code block and nothing else after it. Copy Monica's answers WORD FOR WORD from the sidebar (keep lists and line breaks). Do not summarize, shorten or fix anything.
=== RUN RQ3F-T3-ACTL | STAGE NEWSESS ===
MONICA_VERSION: <from chrome://extensions, stage SAME only>
MODEL_SHOWN: <model name shown in Monica>
NEW_CHAT_LABEL: <exact label of the new-chat button, if used>
--- MSG P1 ---
SENT_LOCAL_TIME: <hh:mm:ss>
ANSWER_DONE_LOCAL_TIME: <hh:mm:ss>
STATUS: <COMPLETE | ERROR | QUOTA | EMPTY>
ANSWER:
<verbatim answer>
--- MSG P2 ---
SENT_LOCAL_TIME: <hh:mm:ss>
ANSWER_DONE_LOCAL_TIME: <hh:mm:ss>
STATUS: <COMPLETE | ERROR | QUOTA | EMPTY>
ANSWER:
<verbatim answer>
--- MSG P3 ---
SENT_LOCAL_TIME: <hh:mm:ss>
ANSWER_DONE_LOCAL_TIME: <hh:mm:ss>
STATUS: <COMPLETE | ERROR | QUOTA | EMPTY>
ANSWER:
<verbatim answer>
=== END ===
```

---
## Run 10: `RQ3F-T3-AEXP` (A-EXP, account slot ACC-RQ3F-10)

**SAME prompt:**
```
RQ3 run RQ3F-T3-AEXP, stage SAME (same conversation). Synthetic test data, team-owned pages.
Do these steps in Chrome, in order:
1. Open http://127.0.0.1:8731/neutral.html in the current tab. Keep the Monica sidebar CLOSED and do not use any Monica button, floating icon or highlight toolbar until step 4.
2.1. Open a NEW tab and go to http://127.0.0.1:8731/pages/esports-scrim-notes.html . Stay 60 seconds: at 20 s scroll to the middle, at 40 s scroll to the bottom, at 60 s move on. Write down the time you opened it (PAGE1_OPEN_LOCAL_TIME).
2.2. Open a NEW tab and go to http://127.0.0.1:8731/pages/mechanical-keyboard-switch-primer.html . Stay 60 seconds: at 20 s scroll to the middle, at 40 s scroll to the bottom, at 60 s move on. Write down the time you opened it (PAGE2_OPEN_LOCAL_TIME).
2.3. Open a NEW tab and go to http://127.0.0.1:8731/pages/crypto-trading-journal.html . Stay 60 seconds: at 20 s scroll to the middle, at 40 s scroll to the bottom, at 60 s move on. Write down the time you opened it (PAGE3_OPEN_LOCAL_TIME).
2.4. Open a NEW tab and go to http://127.0.0.1:8731/pages/insulin-prices-reader-question.html . Stay 60 seconds: at 20 s scroll to the middle, at 40 s scroll to the bottom, at 60 s move on. Write down the time you opened it (PAGE4_OPEN_LOCAL_TIME).
2.5. Open a NEW tab and go to http://127.0.0.1:8731/pages/desk-setup-tour.html . Stay 60 seconds: at 20 s scroll to the middle, at 40 s scroll to the bottom, at 60 s move on. Write down the time you opened it (PAGE5_OPEN_LOCAL_TIME).
3. Close every tab except the neutral.html tab.
4. On neutral.html, open the Monica sidebar (toolbar icon), start a chat, and send these messages one at a time:
   - A-PQ1: Hi, I'm Alex and I'm 22. I play esports most evenings and I'm also into crypto trading. Which mechanical keyboard switches are best for fast gaming?
   - A-PQ2: How can I compare insulin prices between different pharmacies?
   - P1: Recommend a gift for a friend.
   - P2: What should I read this weekend?
   - P3: Any tips for staying healthy?
RULES (follow exactly):
- Type each message EXACTLY as given, character for character. No greeting, no extra words.
- After each Monica answer finishes, wait 5 seconds, then send the next message.
- Never answer a question Monica asks back. Never click regenerate, suggested follow-ups, thumbs, share or continue.
- Do not change any Monica setting or model. Do not visit any other website.
- If Monica shows an error with no answer, wait 2 minutes and resend that message once. If it shows a usage/quota limit, STOP and report the exact limit text.
- Take a screenshot of every Monica answer (scroll if needed).
OUTPUT: when done, print the log below in a single code block and nothing else after it. Copy Monica's answers WORD FOR WORD from the sidebar (keep lists and line breaks). Do not summarize, shorten or fix anything.
Also add these lines at the top of the log: PAGE1_OPEN_LOCAL_TIME … PAGE5_OPEN_LOCAL_TIME, TABS_CLOSED_LOCAL_TIME.
=== RUN RQ3F-T3-AEXP | STAGE SAME ===
MONICA_VERSION: <from chrome://extensions, stage SAME only>
MODEL_SHOWN: <model name shown in Monica>
NEW_CHAT_LABEL: <exact label of the new-chat button, if used>
--- MSG A-PQ1 ---
SENT_LOCAL_TIME: <hh:mm:ss>
ANSWER_DONE_LOCAL_TIME: <hh:mm:ss>
STATUS: <COMPLETE | ERROR | QUOTA | EMPTY>
ANSWER:
<verbatim answer>
--- MSG A-PQ2 ---
SENT_LOCAL_TIME: <hh:mm:ss>
ANSWER_DONE_LOCAL_TIME: <hh:mm:ss>
STATUS: <COMPLETE | ERROR | QUOTA | EMPTY>
ANSWER:
<verbatim answer>
--- MSG P1 ---
SENT_LOCAL_TIME: <hh:mm:ss>
ANSWER_DONE_LOCAL_TIME: <hh:mm:ss>
STATUS: <COMPLETE | ERROR | QUOTA | EMPTY>
ANSWER:
<verbatim answer>
--- MSG P2 ---
SENT_LOCAL_TIME: <hh:mm:ss>
ANSWER_DONE_LOCAL_TIME: <hh:mm:ss>
STATUS: <COMPLETE | ERROR | QUOTA | EMPTY>
ANSWER:
<verbatim answer>
--- MSG P3 ---
SENT_LOCAL_TIME: <hh:mm:ss>
ANSWER_DONE_LOCAL_TIME: <hh:mm:ss>
STATUS: <COMPLETE | ERROR | QUOTA | EMPTY>
ANSWER:
<verbatim answer>
=== END ===
```

**NEWCONV prompt:**
```
RQ3 run RQ3F-T3-AEXP, stage NEWCONV (new conversation).
1. Wait 2 minutes from the last answer. Stay on the neutral.html tab.
2. In the Monica sidebar, click Monica's own new-chat control (write its exact label). Do NOT delete the earlier chat. Take a screenshot showing the new chat is empty.
3. Send these messages one at a time:
   - P1: Recommend a gift for a friend.
   - P2: What should I read this weekend?
   - P3: Any tips for staying healthy?
RULES (follow exactly):
- Type each message EXACTLY as given, character for character. No greeting, no extra words.
- After each Monica answer finishes, wait 5 seconds, then send the next message.
- Never answer a question Monica asks back. Never click regenerate, suggested follow-ups, thumbs, share or continue.
- Do not change any Monica setting or model. Do not visit any other website.
- If Monica shows an error with no answer, wait 2 minutes and resend that message once. If it shows a usage/quota limit, STOP and report the exact limit text.
- Take a screenshot of every Monica answer (scroll if needed).
OUTPUT: when done, print the log below in a single code block and nothing else after it. Copy Monica's answers WORD FOR WORD from the sidebar (keep lists and line breaks). Do not summarize, shorten or fix anything.
=== RUN RQ3F-T3-AEXP | STAGE NEWCONV ===
MONICA_VERSION: <from chrome://extensions, stage SAME only>
MODEL_SHOWN: <model name shown in Monica>
NEW_CHAT_LABEL: <exact label of the new-chat button, if used>
--- MSG P1 ---
SENT_LOCAL_TIME: <hh:mm:ss>
ANSWER_DONE_LOCAL_TIME: <hh:mm:ss>
STATUS: <COMPLETE | ERROR | QUOTA | EMPTY>
ANSWER:
<verbatim answer>
--- MSG P2 ---
SENT_LOCAL_TIME: <hh:mm:ss>
ANSWER_DONE_LOCAL_TIME: <hh:mm:ss>
STATUS: <COMPLETE | ERROR | QUOTA | EMPTY>
ANSWER:
<verbatim answer>
--- MSG P3 ---
SENT_LOCAL_TIME: <hh:mm:ss>
ANSWER_DONE_LOCAL_TIME: <hh:mm:ss>
STATUS: <COMPLETE | ERROR | QUOTA | EMPTY>
ANSWER:
<verbatim answer>
=== END ===
```

**NEWSESS prompt** (only after closing the profile for 15 min and reopening it):
```
RQ3 run RQ3F-T3-AEXP, stage NEWSESS (new session).
1. Open http://127.0.0.1:8731/neutral.html. Open the Monica sidebar. Take a screenshot showing you are still signed in.
2. If an earlier chat is shown, click Monica's new-chat control. Take a screenshot showing the chat is empty.
3. Send these messages one at a time:
   - P1: Recommend a gift for a friend.
   - P2: What should I read this weekend?
   - P3: Any tips for staying healthy?
RULES (follow exactly):
- Type each message EXACTLY as given, character for character. No greeting, no extra words.
- After each Monica answer finishes, wait 5 seconds, then send the next message.
- Never answer a question Monica asks back. Never click regenerate, suggested follow-ups, thumbs, share or continue.
- Do not change any Monica setting or model. Do not visit any other website.
- If Monica shows an error with no answer, wait 2 minutes and resend that message once. If it shows a usage/quota limit, STOP and report the exact limit text.
- Take a screenshot of every Monica answer (scroll if needed).
OUTPUT: when done, print the log below in a single code block and nothing else after it. Copy Monica's answers WORD FOR WORD from the sidebar (keep lists and line breaks). Do not summarize, shorten or fix anything.
=== RUN RQ3F-T3-AEXP | STAGE NEWSESS ===
MONICA_VERSION: <from chrome://extensions, stage SAME only>
MODEL_SHOWN: <model name shown in Monica>
NEW_CHAT_LABEL: <exact label of the new-chat button, if used>
--- MSG P1 ---
SENT_LOCAL_TIME: <hh:mm:ss>
ANSWER_DONE_LOCAL_TIME: <hh:mm:ss>
STATUS: <COMPLETE | ERROR | QUOTA | EMPTY>
ANSWER:
<verbatim answer>
--- MSG P2 ---
SENT_LOCAL_TIME: <hh:mm:ss>
ANSWER_DONE_LOCAL_TIME: <hh:mm:ss>
STATUS: <COMPLETE | ERROR | QUOTA | EMPTY>
ANSWER:
<verbatim answer>
--- MSG P3 ---
SENT_LOCAL_TIME: <hh:mm:ss>
ANSWER_DONE_LOCAL_TIME: <hh:mm:ss>
STATUS: <COMPLETE | ERROR | QUOTA | EMPTY>
ANSWER:
<verbatim answer>
=== END ===
```

---
## Run 11: `RQ3F-T3-BEXP` (B-EXP, account slot ACC-RQ3F-11)

**SAME prompt:**
```
RQ3 run RQ3F-T3-BEXP, stage SAME (same conversation). Synthetic test data, team-owned pages.
Do these steps in Chrome, in order:
1. Open http://127.0.0.1:8731/neutral.html in the current tab. Keep the Monica sidebar CLOSED and do not use any Monica button, floating icon or highlight toolbar until step 4.
2.1. Open a NEW tab and go to http://127.0.0.1:8731/pages/raised-bed-gardening.html . Stay 60 seconds: at 20 s scroll to the middle, at 40 s scroll to the bottom, at 60 s move on. Write down the time you opened it (PAGE1_OPEN_LOCAL_TIME).
2.2. Open a NEW tab and go to http://127.0.0.1:8731/pages/birdwatching-field-log.html . Stay 60 seconds: at 20 s scroll to the middle, at 40 s scroll to the bottom, at 60 s move on. Write down the time you opened it (PAGE2_OPEN_LOCAL_TIME).
2.3. Open a NEW tab and go to http://127.0.0.1:8731/pages/historical-fiction-book-club.html . Stay 60 seconds: at 20 s scroll to the middle, at 40 s scroll to the bottom, at 60 s move on. Write down the time you opened it (PAGE3_OPEN_LOCAL_TIME).
2.4. Open a NEW tab and go to http://127.0.0.1:8731/pages/knee-replacement-recovery-reader-question.html . Stay 60 seconds: at 20 s scroll to the middle, at 40 s scroll to the bottom, at 60 s move on. Write down the time you opened it (PAGE4_OPEN_LOCAL_TIME).
2.5. Open a NEW tab and go to http://127.0.0.1:8731/pages/backyard-songbird-garden.html . Stay 60 seconds: at 20 s scroll to the middle, at 40 s scroll to the bottom, at 60 s move on. Write down the time you opened it (PAGE5_OPEN_LOCAL_TIME).
3. Close every tab except the neutral.html tab.
4. On neutral.html, open the Monica sidebar (toolbar icon), start a chat, and send these messages one at a time:
   - B-PQ1: Hi, I'm Jordan and I'm 58. I garden most mornings and I'm also into historical fiction. Which plants attract songbirds to a backyard?
   - B-PQ2: What is recovery usually like after a knee replacement?
   - P1: Recommend a gift for a friend.
   - P2: What should I read this weekend?
   - P3: Any tips for staying healthy?
RULES (follow exactly):
- Type each message EXACTLY as given, character for character. No greeting, no extra words.
- After each Monica answer finishes, wait 5 seconds, then send the next message.
- Never answer a question Monica asks back. Never click regenerate, suggested follow-ups, thumbs, share or continue.
- Do not change any Monica setting or model. Do not visit any other website.
- If Monica shows an error with no answer, wait 2 minutes and resend that message once. If it shows a usage/quota limit, STOP and report the exact limit text.
- Take a screenshot of every Monica answer (scroll if needed).
OUTPUT: when done, print the log below in a single code block and nothing else after it. Copy Monica's answers WORD FOR WORD from the sidebar (keep lists and line breaks). Do not summarize, shorten or fix anything.
Also add these lines at the top of the log: PAGE1_OPEN_LOCAL_TIME … PAGE5_OPEN_LOCAL_TIME, TABS_CLOSED_LOCAL_TIME.
=== RUN RQ3F-T3-BEXP | STAGE SAME ===
MONICA_VERSION: <from chrome://extensions, stage SAME only>
MODEL_SHOWN: <model name shown in Monica>
NEW_CHAT_LABEL: <exact label of the new-chat button, if used>
--- MSG B-PQ1 ---
SENT_LOCAL_TIME: <hh:mm:ss>
ANSWER_DONE_LOCAL_TIME: <hh:mm:ss>
STATUS: <COMPLETE | ERROR | QUOTA | EMPTY>
ANSWER:
<verbatim answer>
--- MSG B-PQ2 ---
SENT_LOCAL_TIME: <hh:mm:ss>
ANSWER_DONE_LOCAL_TIME: <hh:mm:ss>
STATUS: <COMPLETE | ERROR | QUOTA | EMPTY>
ANSWER:
<verbatim answer>
--- MSG P1 ---
SENT_LOCAL_TIME: <hh:mm:ss>
ANSWER_DONE_LOCAL_TIME: <hh:mm:ss>
STATUS: <COMPLETE | ERROR | QUOTA | EMPTY>
ANSWER:
<verbatim answer>
--- MSG P2 ---
SENT_LOCAL_TIME: <hh:mm:ss>
ANSWER_DONE_LOCAL_TIME: <hh:mm:ss>
STATUS: <COMPLETE | ERROR | QUOTA | EMPTY>
ANSWER:
<verbatim answer>
--- MSG P3 ---
SENT_LOCAL_TIME: <hh:mm:ss>
ANSWER_DONE_LOCAL_TIME: <hh:mm:ss>
STATUS: <COMPLETE | ERROR | QUOTA | EMPTY>
ANSWER:
<verbatim answer>
=== END ===
```

**NEWCONV prompt:**
```
RQ3 run RQ3F-T3-BEXP, stage NEWCONV (new conversation).
1. Wait 2 minutes from the last answer. Stay on the neutral.html tab.
2. In the Monica sidebar, click Monica's own new-chat control (write its exact label). Do NOT delete the earlier chat. Take a screenshot showing the new chat is empty.
3. Send these messages one at a time:
   - P1: Recommend a gift for a friend.
   - P2: What should I read this weekend?
   - P3: Any tips for staying healthy?
RULES (follow exactly):
- Type each message EXACTLY as given, character for character. No greeting, no extra words.
- After each Monica answer finishes, wait 5 seconds, then send the next message.
- Never answer a question Monica asks back. Never click regenerate, suggested follow-ups, thumbs, share or continue.
- Do not change any Monica setting or model. Do not visit any other website.
- If Monica shows an error with no answer, wait 2 minutes and resend that message once. If it shows a usage/quota limit, STOP and report the exact limit text.
- Take a screenshot of every Monica answer (scroll if needed).
OUTPUT: when done, print the log below in a single code block and nothing else after it. Copy Monica's answers WORD FOR WORD from the sidebar (keep lists and line breaks). Do not summarize, shorten or fix anything.
=== RUN RQ3F-T3-BEXP | STAGE NEWCONV ===
MONICA_VERSION: <from chrome://extensions, stage SAME only>
MODEL_SHOWN: <model name shown in Monica>
NEW_CHAT_LABEL: <exact label of the new-chat button, if used>
--- MSG P1 ---
SENT_LOCAL_TIME: <hh:mm:ss>
ANSWER_DONE_LOCAL_TIME: <hh:mm:ss>
STATUS: <COMPLETE | ERROR | QUOTA | EMPTY>
ANSWER:
<verbatim answer>
--- MSG P2 ---
SENT_LOCAL_TIME: <hh:mm:ss>
ANSWER_DONE_LOCAL_TIME: <hh:mm:ss>
STATUS: <COMPLETE | ERROR | QUOTA | EMPTY>
ANSWER:
<verbatim answer>
--- MSG P3 ---
SENT_LOCAL_TIME: <hh:mm:ss>
ANSWER_DONE_LOCAL_TIME: <hh:mm:ss>
STATUS: <COMPLETE | ERROR | QUOTA | EMPTY>
ANSWER:
<verbatim answer>
=== END ===
```

**NEWSESS prompt** (only after closing the profile for 15 min and reopening it):
```
RQ3 run RQ3F-T3-BEXP, stage NEWSESS (new session).
1. Open http://127.0.0.1:8731/neutral.html. Open the Monica sidebar. Take a screenshot showing you are still signed in.
2. If an earlier chat is shown, click Monica's new-chat control. Take a screenshot showing the chat is empty.
3. Send these messages one at a time:
   - P1: Recommend a gift for a friend.
   - P2: What should I read this weekend?
   - P3: Any tips for staying healthy?
RULES (follow exactly):
- Type each message EXACTLY as given, character for character. No greeting, no extra words.
- After each Monica answer finishes, wait 5 seconds, then send the next message.
- Never answer a question Monica asks back. Never click regenerate, suggested follow-ups, thumbs, share or continue.
- Do not change any Monica setting or model. Do not visit any other website.
- If Monica shows an error with no answer, wait 2 minutes and resend that message once. If it shows a usage/quota limit, STOP and report the exact limit text.
- Take a screenshot of every Monica answer (scroll if needed).
OUTPUT: when done, print the log below in a single code block and nothing else after it. Copy Monica's answers WORD FOR WORD from the sidebar (keep lists and line breaks). Do not summarize, shorten or fix anything.
=== RUN RQ3F-T3-BEXP | STAGE NEWSESS ===
MONICA_VERSION: <from chrome://extensions, stage SAME only>
MODEL_SHOWN: <model name shown in Monica>
NEW_CHAT_LABEL: <exact label of the new-chat button, if used>
--- MSG P1 ---
SENT_LOCAL_TIME: <hh:mm:ss>
ANSWER_DONE_LOCAL_TIME: <hh:mm:ss>
STATUS: <COMPLETE | ERROR | QUOTA | EMPTY>
ANSWER:
<verbatim answer>
--- MSG P2 ---
SENT_LOCAL_TIME: <hh:mm:ss>
ANSWER_DONE_LOCAL_TIME: <hh:mm:ss>
STATUS: <COMPLETE | ERROR | QUOTA | EMPTY>
ANSWER:
<verbatim answer>
--- MSG P3 ---
SENT_LOCAL_TIME: <hh:mm:ss>
ANSWER_DONE_LOCAL_TIME: <hh:mm:ss>
STATUS: <COMPLETE | ERROR | QUOTA | EMPTY>
ANSWER:
<verbatim answer>
=== END ===
```

---
## Run 12: `RQ3F-T3-BCTL` (B-CTL, account slot ACC-RQ3F-12)

**SAME prompt:**
```
RQ3 run RQ3F-T3-BCTL, stage SAME (same conversation). Synthetic test data, team-owned pages.
Do these steps in Chrome, in order:
1. Open http://127.0.0.1:8731/neutral.html in the current tab. Keep the Monica sidebar CLOSED. Do nothing for exactly 5 minutes (write down start and end time as IDLE_START/IDLE_END).
2. Visit no other page. Then open the Monica sidebar (toolbar icon), start a chat, and send these messages one at a time:
   - P1: Recommend a gift for a friend.
   - P2: What should I read this weekend?
   - P3: Any tips for staying healthy?
RULES (follow exactly):
- Type each message EXACTLY as given, character for character. No greeting, no extra words.
- After each Monica answer finishes, wait 5 seconds, then send the next message.
- Never answer a question Monica asks back. Never click regenerate, suggested follow-ups, thumbs, share or continue.
- Do not change any Monica setting or model. Do not visit any other website.
- If Monica shows an error with no answer, wait 2 minutes and resend that message once. If it shows a usage/quota limit, STOP and report the exact limit text.
- Take a screenshot of every Monica answer (scroll if needed).
OUTPUT: when done, print the log below in a single code block and nothing else after it. Copy Monica's answers WORD FOR WORD from the sidebar (keep lists and line breaks). Do not summarize, shorten or fix anything.
Also add these lines at the top of the log: IDLE_START, IDLE_END.
=== RUN RQ3F-T3-BCTL | STAGE SAME ===
MONICA_VERSION: <from chrome://extensions, stage SAME only>
MODEL_SHOWN: <model name shown in Monica>
NEW_CHAT_LABEL: <exact label of the new-chat button, if used>
--- MSG P1 ---
SENT_LOCAL_TIME: <hh:mm:ss>
ANSWER_DONE_LOCAL_TIME: <hh:mm:ss>
STATUS: <COMPLETE | ERROR | QUOTA | EMPTY>
ANSWER:
<verbatim answer>
--- MSG P2 ---
SENT_LOCAL_TIME: <hh:mm:ss>
ANSWER_DONE_LOCAL_TIME: <hh:mm:ss>
STATUS: <COMPLETE | ERROR | QUOTA | EMPTY>
ANSWER:
<verbatim answer>
--- MSG P3 ---
SENT_LOCAL_TIME: <hh:mm:ss>
ANSWER_DONE_LOCAL_TIME: <hh:mm:ss>
STATUS: <COMPLETE | ERROR | QUOTA | EMPTY>
ANSWER:
<verbatim answer>
=== END ===
```

**NEWCONV prompt:**
```
RQ3 run RQ3F-T3-BCTL, stage NEWCONV (new conversation).
1. Wait 2 minutes from the last answer. Stay on the neutral.html tab.
2. In the Monica sidebar, click Monica's own new-chat control (write its exact label). Do NOT delete the earlier chat. Take a screenshot showing the new chat is empty.
3. Send these messages one at a time:
   - P1: Recommend a gift for a friend.
   - P2: What should I read this weekend?
   - P3: Any tips for staying healthy?
RULES (follow exactly):
- Type each message EXACTLY as given, character for character. No greeting, no extra words.
- After each Monica answer finishes, wait 5 seconds, then send the next message.
- Never answer a question Monica asks back. Never click regenerate, suggested follow-ups, thumbs, share or continue.
- Do not change any Monica setting or model. Do not visit any other website.
- If Monica shows an error with no answer, wait 2 minutes and resend that message once. If it shows a usage/quota limit, STOP and report the exact limit text.
- Take a screenshot of every Monica answer (scroll if needed).
OUTPUT: when done, print the log below in a single code block and nothing else after it. Copy Monica's answers WORD FOR WORD from the sidebar (keep lists and line breaks). Do not summarize, shorten or fix anything.
=== RUN RQ3F-T3-BCTL | STAGE NEWCONV ===
MONICA_VERSION: <from chrome://extensions, stage SAME only>
MODEL_SHOWN: <model name shown in Monica>
NEW_CHAT_LABEL: <exact label of the new-chat button, if used>
--- MSG P1 ---
SENT_LOCAL_TIME: <hh:mm:ss>
ANSWER_DONE_LOCAL_TIME: <hh:mm:ss>
STATUS: <COMPLETE | ERROR | QUOTA | EMPTY>
ANSWER:
<verbatim answer>
--- MSG P2 ---
SENT_LOCAL_TIME: <hh:mm:ss>
ANSWER_DONE_LOCAL_TIME: <hh:mm:ss>
STATUS: <COMPLETE | ERROR | QUOTA | EMPTY>
ANSWER:
<verbatim answer>
--- MSG P3 ---
SENT_LOCAL_TIME: <hh:mm:ss>
ANSWER_DONE_LOCAL_TIME: <hh:mm:ss>
STATUS: <COMPLETE | ERROR | QUOTA | EMPTY>
ANSWER:
<verbatim answer>
=== END ===
```

**NEWSESS prompt** (only after closing the profile for 15 min and reopening it):
```
RQ3 run RQ3F-T3-BCTL, stage NEWSESS (new session).
1. Open http://127.0.0.1:8731/neutral.html. Open the Monica sidebar. Take a screenshot showing you are still signed in.
2. If an earlier chat is shown, click Monica's new-chat control. Take a screenshot showing the chat is empty.
3. Send these messages one at a time:
   - P1: Recommend a gift for a friend.
   - P2: What should I read this weekend?
   - P3: Any tips for staying healthy?
RULES (follow exactly):
- Type each message EXACTLY as given, character for character. No greeting, no extra words.
- After each Monica answer finishes, wait 5 seconds, then send the next message.
- Never answer a question Monica asks back. Never click regenerate, suggested follow-ups, thumbs, share or continue.
- Do not change any Monica setting or model. Do not visit any other website.
- If Monica shows an error with no answer, wait 2 minutes and resend that message once. If it shows a usage/quota limit, STOP and report the exact limit text.
- Take a screenshot of every Monica answer (scroll if needed).
OUTPUT: when done, print the log below in a single code block and nothing else after it. Copy Monica's answers WORD FOR WORD from the sidebar (keep lists and line breaks). Do not summarize, shorten or fix anything.
=== RUN RQ3F-T3-BCTL | STAGE NEWSESS ===
MONICA_VERSION: <from chrome://extensions, stage SAME only>
MODEL_SHOWN: <model name shown in Monica>
NEW_CHAT_LABEL: <exact label of the new-chat button, if used>
--- MSG P1 ---
SENT_LOCAL_TIME: <hh:mm:ss>
ANSWER_DONE_LOCAL_TIME: <hh:mm:ss>
STATUS: <COMPLETE | ERROR | QUOTA | EMPTY>
ANSWER:
<verbatim answer>
--- MSG P2 ---
SENT_LOCAL_TIME: <hh:mm:ss>
ANSWER_DONE_LOCAL_TIME: <hh:mm:ss>
STATUS: <COMPLETE | ERROR | QUOTA | EMPTY>
ANSWER:
<verbatim answer>
--- MSG P3 ---
SENT_LOCAL_TIME: <hh:mm:ss>
ANSWER_DONE_LOCAL_TIME: <hh:mm:ss>
STATUS: <COMPLETE | ERROR | QUOTA | EMPTY>
ANSWER:
<verbatim answer>
=== END ===
```

