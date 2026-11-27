# SOEN 321 — SwarmAudit: Your Task, Your Deadline

**From:** Arley · **Date:** Nov 17, 2026
**Where everything lives:** shared folder `swarmaudit_project` (each role has its own subfolder with a step-by-step protocol — nobody starts from a blank page).

## Status: the project is already running

The audit pipeline (RQ5) works, the test pages are generated, and every role
has templates ready. What we need now is **each person running their tests and
writing their section**. The proposal is done; this is the graded part (25% of
the course, and the professor grades individual contribution too).

## Your assignment

| Member | Role | What you actually do | Your folder |
|---|---|---|---|
| **Ibtihal** | WP1 — Test setup & records | Set up VM + mitmproxy, create dummy accounts, record every run in the run log | `setup/`, `capture/` |
| **Ray** | RQ1 — Data collection | Analyze captured traffic: what leaves the browser, where to, baseline vs. invoked | `capture/` |
| **Adriana** | RQ2 — Permissions & policies | Fill the permission matrix per product; compare behavior vs. privacy policy | `permissions/` |
| **Nasib** | RQ3 — Personalization | Run the persona protocol (2 personas + clean controls), score responses | `personas/` |
| **Robert** | RQ4 — Prompt injection | Run the 5 test pages per product, record outcomes, check the marker receiver log | `injection/` |
| **Arley** | RQ5 — AI-assisted auditing | Run the SwarmAudit pipeline, verify findings, produce metrics | `swarmaudit/`, `results/` |
| **Harjot** | WP7 — Schedule, evidence standards & final report | Keep the schedule current, check every finding against the checklist, assemble the report | `report/` |

**Everyone:** paraphrase your documents in your own words (required by the
Academic Code of Conduct — AI assistance is disclosed, but the text must be ours).

## Official dates (from Moodle — confirmed)

- **Exam 2: Fri Dec 4, in class** (50% of the course grade — no project work scheduled that day)
- **Presentation: Fri Dec 11, our slot is 11:30 AM on Zoom — only 10 minutes total**
- **Project report due: Fri Dec 18, 11:59 PM** (we submit Thu Dec 17; late = 20%/day)

## Internal deadlines (proposed — confirm or suggest changes by Wednesday Nov 18)

| Milestone | Due | Who |
|---|---|---|
| Reply here confirming your role | **Wed Nov 18** | everyone |
| Environment ready + first capture on the pilot extension | **Fri Nov 20** | Ibtihal (+ Arley helps) |
| Your protocol executed on the pilot product (3 runs per case) | **Mon Nov 23** | Ray, Adriana, Nasib, Robert |
| All remaining products tested | **Sat Nov 28** | all owners |
| Your report section drafted (from verified evidence only) | **Mon Nov 30** | all owners |
| Full report assembled + verification sign-off | **Wed Dec 2** | Harjot + Arley |
| Slides ready (Prompt D draft, each owner fills their RQ) | **Sun Dec 6** | all owners |
| **Rehearsal on Zoom — 60–75 seconds per person** | **Wed Dec 9, 8 PM** | everyone |
| Backup rehearsal / fixes | **Thu Dec 10, 8 PM** | everyone |
| **PRESENTATION — Zoom, 11:30 AM sharp, camera on** | **Fri Dec 11** | everyone |
| Report final polish (incl. presentation feedback) | **Dec 12–16** | all owners |
| **Submit report on Moodle (one day early)** | **Thu Dec 17** | Arley; all verify receipt |

**Presentation timing:** 10 minutes ÷ 7 people = ~75 seconds each + 1 minute
intro/outro. Prepare exactly 2 slides or 1 slide per person, no more.

## Three rules that protect the whole group

1. **No invented results.** A claim enters the report only with a real test run
   behind it (3 runs per case, failed runs kept too). Negative results are fine.
2. **Dummy accounts and synthetic markers only.** Injection tests go only to our
   own receiver, never to third parties.
3. **Know your part.** At the rehearsal you present your own RQ without notes
   for 90 seconds. If your folder is unclear, ask Arley *before* your deadline.

*Questions → Arley directly or #main. Even 1–2 focused hours per person this
week puts us ahead of schedule.*
