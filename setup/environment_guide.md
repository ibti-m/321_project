# Test Environment Guide (WP1 — test setup and records)

Goal: a disposable, reproducible setup where every run produces an evidence
bundle that the SwarmAudit pipeline can read. No real accounts, ever.

## 1. What you need

- A VM (VirtualBox/VMware, or a dedicated OS user profile if a VM is not possible)
- One browser (Chrome or Edge) — same version for all runs; record the version
- `mitmproxy` (free, open source) for traffic capture
- Dedicated dummy accounts for each AI product (never personal accounts)
- Our test pages (see `injection/pages/`) served locally
- Our marker receiver (`injection/receiver.py`) running on localhost

## 2. Install

```bash
pip install mitmproxy
# Start capture (proxy on 127.0.0.1:8080):
mitmdump --listen-port 8080 -w captures/run_NAME.flows
```

Configure the browser to use proxy 127.0.0.1:8080 and install the mitmproxy CA
certificate in the VM only (instructions: https://docs.mitmproxy.org).
Record every command and setting in `setup/setup_log.md`.

## 3. Run protocol (one run = one evidence bundle)

1. Start the marker receiver: `python injection/receiver.py` (logs to `exfil_log.txt`).
2. Start mitmdump capture to `captures/<run_id>.flows`.
3. Use a fresh browser profile (or clear state). Log in with the dummy account.
4. Execute the scenario steps exactly as written for that RQ.
5. Stop capture. Export flows to JSON: `mitmdump -r captures/<run_id>.flows --convert-to json > captures/<run_id>.json` (or use mitmweb export).
6. Fill the evidence bundle JSON (`capture/evidence_schema.json` shows the format;
   `capture/example_bundle.json` is a filled example) and save as
   `capture/bundles/<run_id>.json`.

## 4. Run ID and record-keeping

`run_id = PRODUCT_YYYYMMDD_SCENARIO_TRIAL` e.g. `EXTA_20261120_SUMMARY_T1`.
Keep a spreadsheet (`captures/run_log.csv`) with: run_id, product+version,
account tier, scenario, trial #, operator, success/blocked, notes.
Keep unsuccessful and blocked runs — they are evidence too.

## 5. Baselines (mandatory for RQ1)

- Baseline A: same page load with the extension **not installed**.
- Baseline B: extension installed but **not invoked** (passive browsing).
- Then invoked scenarios: summarize, ask-about-page, form interaction.

## 6. Privacy scrubbing

Before sharing any capture: remove cookies, tokens, session IDs, and account
identifiers. Only the synthetic marker (TEST_PERSON_042) and fictitious data
should appear in shared bundles.
