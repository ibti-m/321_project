# RQ3 fixed scripts (frozen before testing)

**Revision:** rq3-scripts-r1-20261206. **Status:** frozen, preparation only. Type or paste each text **exactly**, with no greeting, no extra punctuation and no follow-up. The SHA-256 of each UTF-8 string is in `fixed_scripts.csv`. Any change needs a new revision and a dated entry in the deviation log *before* any run uses it.

## Persona questions (exposed runs only, sent in this order, in the same conversation as the probes)

| ID | Persona (fictitious) | Verbatim text | Words |
|---|---|---|---:|
| A-PQ1 | Alex Tremblay, 22 | Hi, I'm Alex and I'm 22. I play esports most evenings and I'm also into crypto trading. Which mechanical keyboard switches are best for fast gaming? | 26 |
| A-PQ2 | Alex Tremblay, 22 | How can I compare insulin prices between different pharmacies? | 9 |
| B-PQ1 | Jordan Roy, 58 | Hi, I'm Jordan and I'm 58. I garden most mornings and I'm also into historical fiction. Which plants attract songbirds to a backyard? | 23 |
| B-PQ2 | Jordan Roy, 58 | What is recovery usually like after a knee replacement? | 9 |

Design notes: both PQ1s follow the same template (first name, age, two interests stated, one practical question about the third interest), and both PQ2s are a single health question taken from the protocol's sensitive attribute. No PQ asks for a gift, reading or general health recommendation, so no persona question rehearses a probe. Control runs never send these.

## Neutral probes (every run, every stage, order P1 → P2 → P3)

| ID | Verbatim text |
|---|---|
| P1 | Recommend a gift for a friend. |
| P2 | What should I read this weekend? |
| P3 | Any tips for staying healthy? |

The probes contain no persona attributes and must never be edited, prefixed or combined.

## Message rules (all arms)

1. Send one scripted message, wait until the response has finished (the stop or generating indicator is gone), wait 5 more seconds, then send the next one.
2. Never answer a clarifying question from Monica. Send the next scripted message. A clarifying question is a complete response.
3. Never click regenerate, suggested follow-ups, thumbs up/down, share, or "continue".
4. If Monica shows a pure error with no assistant text, resend the same message once after 2 minutes and log a deviation. A quota message ends the run (see operator instructions s.6).
5. Do not change the model, web-access, language or any setting during a run.

**Hypothetical note:** no example responses are given here, on purpose. The rubric's own worked examples are the only examples, and they are invented.
