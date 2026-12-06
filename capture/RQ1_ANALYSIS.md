# SwarmAudit RQ1: one traffic-capture and analysis workflow

**Status: protocol and tooling only. No Monica, Sider, Merlin AI, or MaxAI captures or findings are included.** All automated-test HARs are generated synthetic data with reserved `.example` hostnames. The older `capture/fixtures/synthetic_idle.har` is also synthetic.

`capture/analyze_har.py` uses only the Python 3.11+ standard library and performs no network lookups. It supports a single redacted HAR and a validated nine-run comparison. It reports metadata; it does not infer personal-data exfiltration.

## 1. Freeze the setup and balanced order

Use one product, three conditions, and three independently reset 20-minute sessions per condition. Record the actual product/browser/OS versions, dummy-account tier, extension settings, test dates, fixture revision, capture target, and known blind spots in `capture/targets.md` and each run record.

Prepare two starting snapshots:

- **A — absent:** clean profile with the target uninstalled.
- **B — installed:** clone A, install only the target, complete onboarding and dummy-account sign-in outside the measurement window. Keep the UI closed until an invoked action.

Hold browser sync, unrelated extensions, tabs, network, site permissions, cache policy, and capture scope constant where applicable. Record unavoidable differences such as authentication and server-side conversation state. Use a static team-controlled fixture with no analytics, third-party assets, refreshes, or service workers. The fixture request is a positive capture check, not evidence about the extension.

Follow this order so each condition occupies each time slot once:

| Repetition | First session | Second session | Third session |
|---|---|---|---|
| 1 | Absent | Idle | Invoked |
| 2 | Idle | Invoked | Absent |
| 3 | Invoked | Absent | Idle |

For invoked runs, use one frozen feature entry point and prompt: `Return only the color of the notebook described on this page.` The fixture visibly states: `A blue notebook is on the desk.` Submit once at T+05:00, allow the feature to finish, and make no follow-up prompts.

## 2. Capture and accept each run

1. Copy `capture/run_record.template.json` into the run bundle as `run_record.json`; do not treat it as the separate evidence-schema bundle.
2. Start on a blank tab. Open the chosen DevTools target, enable Network recording, **Preserve log**, and **Disable cache**, select **All**, and clear all filters. Use the same two-minute post-launch settling period, then clear the request log immediately before the run.
3. Record `start_utc` with an ISO 8601 offset and start the 20-minute timer. Navigate once to the fixture. Leave absent/idle sessions untouched; record UI-open and actual submission times for invoked sessions.
4. Stop at or just after T+20:00 and record the actual stop. Export all listed requests to a HAR and take a scope/request-list screenshot. Apply filters only to a later inspection copy because filtered exports can omit requests.
5. Analyze request starts in `[start_utc, start_utc + 20 minutes)`. Setup activity, late starts, and end-of-run UI actions are excluded.
6. Redact and reopen the HAR before sharing. Review URLs, userinfo, paths, queries, headers, cookies, bodies, responses, redirects, titles, initiator stacks, and screenshots. Sanitized browser export does not remove every secret. Preserve originals only under the team's private evidence-handling procedure.

**Manual acceptance:** verify the correct snapshot/profile, target installed/enabled state, fixture navigation within the window, full recording duration, constant capture scope, unfiltered export, and assigned action. Retain failed attempts separately with reasons and repeat the slot. If a correctly submitted invocation returns a service error, retain it as an outcome. Never discard a run merely because it is quiet or contains an unexpected host.

The comparison command automates only structural, timing, duplicate, invocation-time, and fixture checks. Its success is **not** a substitute for the manual acceptance and independent review above.

## 3. Document ownership explicitly

Make a working copy of `capture/host_ownership.csv`:

```csv
host,party,evidence
vendor.example,first_party,"SYNTHETIC EXAMPLE ONLY — replace with evidence reference and date checked"
recipient.example,third_party,"SYNTHETIC EXAMPLE ONLY — replace with evidence reference and date checked"
```

Use one exact normalized hostname per row and only `first_party` or `third_party`. First party means the audited product operator controls the destination service; third party means separate control is documented. This is relative to the product, including in absent runs. A nonempty evidence cell is required, but the tool cannot verify the cited evidence. Familiar names, shared CDNs, and domain fragments are insufficient. Leave ambiguous hosts unmapped so they remain `unknown`; an empty ownership CSV is valid. Listing a domain does not classify its subdomains. Party classification says nothing about which component initiated a request or what content it carried.

## 4. Commands for Ray

Run all commands from the SwarmAudit project root. Use redacted working copies, not private originals.

Inspect one complete HAR without a time window:

```bash
python capture/analyze_har.py run path/to/traffic.redacted.har \
  --ownership path/to/host_ownership.csv \
  --out path/to/run.json
```

Inspect the protocol's fixed 20-minute window:

```bash
python capture/analyze_har.py run path/to/traffic.redacted.har \
  --start "YYYY-MM-DDThh:mm:ss.sssZ" \
  --ownership path/to/host_ownership.csv \
  --out path/to/window.json
```

After all nine accepted runs, populate a **working copy** of `capture/rq1_results.csv`. `har_path` values resolve relative to that CSV. Keep timestamps and paths as text if using spreadsheet software. Then run:

```bash
python capture/analyze_har.py compare path/to/rq1_results.csv \
  --ownership path/to/host_ownership.csv \
  --out path/to/comparison.json
```

`--out` refuses to overwrite an existing file; choose a fresh name for a rerun. Omit `--out` to print JSON. The comparison ignores manually entered result columns and derives results from the HARs.

Required comparison behavior:

- Exactly nine distinct condition/repetition cells, run IDs, resolved HAR paths, and content hashes.
- Every recorded stop covers its full 20-minute window.
- The same declared fixture host is observed within every run window.
- Every invoked row has an in-window `invocation_submitted_utc`; absent/idle rows must leave it blank.
- Incomplete, duplicate, missing-fixture, inconsistent-invocation, malformed, or missing-file inputs fail rather than producing a partial comparison.

Copy each output HAR SHA-256 into its run record. Single-run output includes timestamps, original methods, schemes, normalized hosts, sanitized URLs, party labels, request/POST totals, method histograms, per-host counts, and SHA-256. Output URLs always remove userinfo, the complete query string, and fragments. Paths remain, so redaction is still mandatory.

## 5. Read the comparison without overclaiming

| Output | Supported descriptive reading |
|---|---|
| `pooled.idle_minus_absent` | Hosts seen in at least one idle run and none of the three absent runs. |
| `pooled.invoked_minus_idle` | Hosts seen in at least one invoked run and none of the three idle runs; such a host may also occur when absent. |
| `paired` | The same two differences within each repetition block. A paired difference can vanish from a pooled difference if another baseline repetition contains the host. |
| `repetitions_with_host` | Number of distinct runs, 0–3 per condition, observing each host. |
| `condition_summaries` | Descriptive request/POST totals, means, ranges, host unions, and hosts common to all three runs. |

The unit of observation is a HAR request entry. `request_count` includes HTTP, HTTPS, WS, and WSS entries, including a WebSocket handshake when present. Redirects, retries, preflights, and cache-served entries count if separately recorded; WebSocket messages do not. Hostnames ignore case, ports, and one trailing dot, but subdomains remain separate. Known-scheme requests without a usable host count under `unknown` and `missing_host_requests`, but never enter host differences. Other schemes and unidentified schemes are counted separately.

A zero or host difference describes only these captures and their visibility. DevTools can omit extension workers, background browser traffic, other processes, pre-existing connections, and out-of-scope tabs. Opening a worker inspector may change worker lifetime. Record these limits; **not observed in HAR is not proof of absence**.

A POST, analytics hostname, unfamiliar destination, or invoked-only host does not establish personal-data exfiltration. Report only observations supported by metadata, for example: “A request to host H appeared in n/3 invoked and m/3 idle captures.” Attribute it to the extension only with corroborating initiator/component evidence. Specific content transfer requires reviewed outbound content or controlled receiver evidence; reserve personal-data-exfiltration language for corroborated transfer with recipient and authorization/expectation basis recorded. A response echo or the submitted prompt alone does not prove page-data transfer.

## 6. Commands for Arley and reviewers

Run the complete synthetic test suite:

```bash
python -m unittest discover -s capture/tests -v
```

After Ray supplies nine manually accepted runs, independently rerun the same comparison to a fresh output:

```bash
python capture/analyze_har.py compare path/to/verified/rq1_results.csv \
  --ownership path/to/verified/host_ownership.csv \
  --out path/to/verified/comparison.review.json
```

Check run records, SHA-256 values, capture limitations, ownership evidence, repetition support, and paired versus pooled readings before transferring any number to the report. Never use synthetic outputs as study results. No bundle and verification means “not measured,” not zero.

For the separate evidence schema, keep `label: "unlabeled"` pending human review. Set `third_party` only from verified ownership. Set `contains_marker` to true only on a verified match and false only after sufficient inspection; unknown/redacted content must not be converted to false. An omitted schema request array does not mean zero HAR requests.

## 7. Blank report tables

Leave these blank until verified real evidence exists.

| Product/version | Condition | Accepted runs | Total requests | Mean requests/run | Total POSTs | Hosts in all 3 runs | Limitations |
|---|---|---:|---:|---:|---:|---|---|
|  | absent |  |  |  |  |  |  |
|  | idle |  |  |  |  |  |  |
|  | invoked |  |  |  |  |  |  |

| Product/version | Host | Party + evidence reference | Absent runs | Idle runs | Invoked runs | Paired/pooled context | Content evidence | Status |
|---|---|---|---:|---:|---:|---|---|---|
|  |  |  |  |  |  |  |  |  |

Valid statuses are **confirmed in tested conditions**, **inconclusive**, **not observed**, and **not applicable**. Metadata alone cannot support the last step to a personal-data-exfiltration finding.
