#!/usr/bin/env python3
"""Offline RQ1 metadata analysis for redacted HARs; Python 3.11+ only.

The tool reports observed traffic metadata. It never infers personal-data
exfiltration from a host, URL, HTTP method, or condition difference.
"""

import argparse
import csv
import hashlib
import ipaddress
import json
import re
import sys
from collections import Counter
from datetime import datetime, timedelta, timezone
from pathlib import Path
from statistics import mean
from urllib.parse import urlsplit, urlunsplit

CONDITIONS = ("absent", "idle", "invoked")
REPS = (1, 2, 3)
WINDOW = timedelta(minutes=20)
NETWORK_SCHEMES = {"http", "https", "ws", "wss"}
PARTIES = ("first_party", "third_party", "unknown")
METHOD = re.compile(r"[A-Za-z0-9!#$%&'*+.^_`|~-]+")
LABEL = re.compile(r"[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?")
SCHEME = re.compile(r"^([a-zA-Z][a-zA-Z0-9+.-]*):")
CAUTION = (
    "Traffic metadata only. A host, URL, POST request, or condition difference "
    "is not evidence of personal-data exfiltration. Verify content and receiver "
    "evidence separately, and record capture blind spots."
)


def timestamp(value, field):
    """Parse an ISO 8601 timestamp with an explicit offset and normalize to UTC."""
    try:
        instant = datetime.fromisoformat(value)
        if instant.tzinfo is None:
            raise ValueError
        return instant.astimezone(timezone.utc)
    except (TypeError, ValueError, OverflowError):
        raise ValueError(
            f"{field} needs an ISO 8601 date and time with a UTC offset"
        ) from None


def utc_text(instant):
    return instant.isoformat().replace("+00:00", "Z")


def host_key(value):
    """Return an exact normalized DNS/IP key or None for an unavailable host."""
    if not value or "%" in value:
        return None
    name = value.removesuffix(".").lower()
    try:
        return ipaddress.ip_address(name).compressed
    except ValueError:
        pass
    try:
        name = name.encode("idna").decode("ascii")
    except UnicodeError:
        return None
    if name in {"redacted", "removed", "invalid"} or name.endswith(".invalid"):
        return None
    if len(name) > 253 or not all(LABEL.fullmatch(part) for part in name.split(".")):
        return None
    return name


def safe_url(raw_url):
    """Remove userinfo, the complete query string, and the fragment from a URL."""
    try:
        parts = urlsplit(raw_url)
        hostname = (parts.hostname or "").lower().removesuffix(".")
        netloc = ""
        if parts.netloc:
            display_host = f"[{hostname}]" if ":" in hostname else hostname
            netloc = display_host
            if parts.port is not None:
                netloc += f":{parts.port}"
        return urlunsplit((parts.scheme, netloc, parts.path, "", ""))
    except (TypeError, ValueError):
        return "[unparsed URL omitted]"


def read_rows(path, fields, nonempty=None):
    """Read selected CSV columns, requiring headings and selected nonempty values."""
    required_values = set(fields if nonempty is None else nonempty)
    with path.open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream, strict=True)
        headings = reader.fieldnames or []
        missing = sorted(set(fields) - set(headings))
        if missing or len(set(headings)) != len(headings):
            raise ValueError(
                f"{path.name}: check CSV headings; required fields: {', '.join(fields)}"
            )
        for line, row in enumerate(reader, 2):
            if None in row:
                raise ValueError(f"{path.name}, row {line}: misplaced comma or extra value")
            cleaned = {key: (row[key] or "").strip() for key in fields}
            if any(not cleaned[key] for key in required_values):
                raise ValueError(f"{path.name}, row {line}: missing required value")
            yield cleaned


def read_parties(path):
    """Read explicit, evidence-referenced ownership; unlisted hosts stay unknown."""
    parties = {}
    if path is None:
        return parties
    for row in read_rows(path, ("host", "party", "evidence")):
        host = host_key(row["host"])
        if host is None or host in parties or row["party"] not in PARTIES[:2]:
            raise ValueError(
                "ownership CSV needs unique exact hostnames and first_party or third_party"
            )
        parties[host] = row["party"]
    return parties


def analyze(path, parties, start):
    """Analyze all entries, or only starts in [start, start + 20 minutes)."""
    raw = path.read_bytes()
    data = json.loads(raw)
    log = data.get("log") if isinstance(data, dict) else None
    entries = log.get("entries") if isinstance(log, dict) else None
    if not isinstance(entries, list):
        raise ValueError("missing HAR log.entries array")
    end = start + WINDOW if start is not None else None
    outside = local_or_other = unknown_scheme = 0
    events = []

    for index, entry in enumerate(entries):
        where = f"HAR entry {index}"
        if not isinstance(entry, dict):
            raise ValueError(f"{where}: expected an object")
        when = timestamp(entry.get("startedDateTime"), f"{where} startedDateTime")
        if start is not None and not start <= when < end:
            outside += 1
            continue
        request = entry.get("request")
        if not isinstance(request, dict):
            raise ValueError(f"{where}: missing request object")
        url = request.get("url")
        match = SCHEME.match(url) if isinstance(url, str) else None
        if match is None:
            unknown_scheme += 1
            continue
        scheme = match[1].lower()
        if scheme not in NETWORK_SCHEMES:
            local_or_other += 1
            continue
        method = request.get("method")
        if not isinstance(method, str) or not METHOD.fullmatch(method):
            raise ValueError(f"{where}: missing or malformed request.method")
        try:
            host = host_key(urlsplit(url).hostname)
        except ValueError:
            host = None
        events.append(
            {
                "har_index": index,
                "started_utc": utc_text(when),
                "method": method,
                "scheme": scheme,
                "host": host,
                "url": safe_url(url),
                "party": parties.get(host, "unknown"),
            }
        )

    hosts = sorted({event["host"] for event in events if event["host"] is not None})
    party_counts = Counter(event["party"] for event in events)
    method_counts = Counter(event["method"] for event in events)
    host_requests = Counter(event["host"] for event in events if event["host"] is not None)
    host_posts = Counter(
        event["host"]
        for event in events
        if event["host"] is not None and event["method"].upper() == "POST"
    )
    timestamps = sorted(event["started_utc"] for event in events)
    return {
        "redacted_har_sha256": hashlib.sha256(raw).hexdigest(),
        "start_utc": utc_text(start) if start is not None else None,
        "end_exclusive_utc": utc_text(end) if end is not None else None,
        "har_entry_count": len(entries),
        "outside_window": outside,
        "other_scheme_entries": local_or_other,
        "unidentified_scheme_entries": unknown_scheme,
        "request_count": len(events),
        "post_count": sum(
            method.upper() == "POST" for method in method_counts.elements()
        ),
        "first_started_at": timestamps[0] if timestamps else None,
        "last_started_at": timestamps[-1] if timestamps else None,
        "unique_host_count": len(hosts),
        "unique_hosts": hosts,
        "party_counts": {party: party_counts[party] for party in PARTIES},
        "missing_host_requests": sum(event["host"] is None for event in events),
        "method_counts": dict(sorted(method_counts.items())),
        "hosts": [
            {
                "host": host,
                "request_count": host_requests[host],
                "post_count": host_posts[host],
                "party": parties.get(host, "unknown"),
            }
            for host in hosts
        ],
        "requests": events,
        "interpretation_caution": CAUTION,
    }


def differences(hosts):
    return {
        "idle_minus_absent": sorted(hosts["idle"] - hosts["absent"]),
        "invoked_minus_idle": sorted(hosts["invoked"] - hosts["idle"]),
    }


def condition_summaries(runs):
    summaries = {}
    for condition in CONDITIONS:
        selected = [run for run in runs if run["condition"] == condition]
        request_counts = [run["request_count"] for run in selected]
        post_counts = [run["post_count"] for run in selected]
        host_sets = [set(run["unique_hosts"]) for run in selected]
        summaries[condition] = {
            "run_count": len(selected),
            "total_requests": sum(request_counts),
            "mean_requests_per_run": round(mean(request_counts), 2),
            "min_requests_per_run": min(request_counts),
            "max_requests_per_run": max(request_counts),
            "total_post_requests": sum(post_counts),
            "mean_post_requests_per_run": round(mean(post_counts), 2),
            "unique_hosts": sorted(set.union(*host_sets)),
            "hosts_observed_in_every_run": sorted(set.intersection(*host_sets)),
        }
    return summaries


def compare(table, parties):
    """Validate and compare a complete nine-run table; manual review is still required."""
    fields = (
        "condition",
        "repetition",
        "run_id",
        "har_path",
        "start_utc",
        "capture_stopped_utc",
        "fixture_host",
        "invocation_submitted_utc",
    )
    required = fields[:-1]
    runs = {}
    ids, files, digests, fixtures = set(), set(), set(), set()

    for row in read_rows(table, fields, nonempty=required):
        condition = row["condition"]
        if condition not in CONDITIONS or row["repetition"] not in ("1", "2", "3"):
            raise ValueError("condition or repetition is outside the nine-run design")
        repetition = int(row["repetition"])
        key = (condition, repetition)
        run_id = row["run_id"]
        if not re.fullmatch(r"[a-zA-Z0-9_-]+", run_id):
            raise ValueError("run_id may contain letters, digits, underscores and hyphens")
        path = (table.parent / row["har_path"]).resolve()
        if key in runs or run_id in ids or path in files:
            raise ValueError(
                f"{condition} {repetition}: repeated condition/repetition, run ID or HAR path"
            )
        start = timestamp(row["start_utc"], "start_utc")
        stop = timestamp(row["capture_stopped_utc"], "capture_stopped_utc")
        end = start + WINDOW
        if stop < end:
            raise ValueError(
                f"{condition} {repetition}: capture stopped before the 20-minute window ended"
            )

        submitted_text = row["invocation_submitted_utc"]
        if condition == "invoked":
            if not submitted_text:
                raise ValueError(f"{condition} {repetition}: invocation time is required")
            submitted = timestamp(submitted_text, "invocation_submitted_utc")
            if not start <= submitted < end:
                raise ValueError(
                    f"{condition} {repetition}: invocation time is outside the run window"
                )
        elif submitted_text:
            raise ValueError(
                f"{condition} {repetition}: invocation time is only valid for invoked runs"
            )

        try:
            result = analyze(path, parties, start)
        except ValueError as exc:
            raise ValueError(f"{condition} {repetition}: {exc}") from None
        fixture = host_key(row["fixture_host"])
        if not fixture or fixture not in result["unique_hosts"]:
            raise ValueError(
                f"{condition} {repetition}: expected fixture host missing from the window"
            )
        if result["redacted_har_sha256"] in digests:
            raise ValueError(f"{condition} {repetition}: duplicate HAR contents")
        result.update(run_id=run_id, condition=condition, repetition=repetition)
        runs[key] = result
        ids.add(run_id)
        files.add(path)
        digests.add(result["redacted_har_sha256"])
        fixtures.add(fixture)

    if len(runs) != len(CONDITIONS) * len(REPS):
        raise ValueError("comparison requires three separate captures for each condition")
    if len(fixtures) != 1:
        raise ValueError("all nine runs must have the same fixture host")

    pooled = {condition: set() for condition in CONDITIONS}
    support = {condition: Counter() for condition in CONDITIONS}
    paired = {}
    for repetition in REPS:
        hosts = {
            condition: set(runs[condition, repetition]["unique_hosts"])
            for condition in CONDITIONS
        }
        paired[str(repetition)] = differences(hosts)
        for condition in CONDITIONS:
            pooled[condition].update(hosts[condition])
            support[condition].update(hosts[condition])

    ordered_runs = [runs[condition, repetition] for repetition in REPS for condition in CONDITIONS]
    return {
        "analysis": "SwarmAudit RQ1 synthetic-or-redacted HAR metadata comparison",
        "interpretation_caution": CAUTION,
        "automated_checks": [
            "nine distinct condition/repetition cells, run IDs, paths, and HAR hashes",
            "recorded capture stop covers each fixed 20-minute analysis window",
            "the same declared fixture host occurs inside every run window",
            "invoked runs have an in-window submission; other conditions have none",
        ],
        "manual_acceptance_still_required": [
            "correct profile, installed/enabled state, settings, and balanced order",
            "capture scope, unfiltered export, fixture navigation, and assigned action",
            "redaction review, outcome/deviation review, and independent verification",
        ],
        "runs": ordered_runs,
        "pooled": differences(pooled),
        "paired": paired,
        "repetitions_with_host": {
            host: {condition: support[condition][host] for condition in CONDITIONS}
            for host in sorted(set.union(*pooled.values()))
        },
        "condition_summaries": condition_summaries(ordered_runs),
    }


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    subcommands = parser.add_subparsers(dest="command", required=True)
    single = subcommands.add_parser("run", help="summarize a single redacted HAR")
    single.add_argument("har", type=Path)
    single.add_argument("--start", help="start of a 20-minute window (ISO 8601 with offset)")
    batch = subcommands.add_parser("compare", help="compare a completed nine-run results CSV")
    batch.add_argument("table", type=Path)
    for command in (single, batch):
        command.add_argument("--ownership", type=Path, help="CSV of documented host ownership")
        command.add_argument("--out", type=Path, help="write a new JSON file (default: stdout)")
    args = parser.parse_args(argv)
    try:
        parties = read_parties(args.ownership)
        if args.command == "run":
            start = timestamp(args.start, "--start") if args.start else None
            result = analyze(args.har, parties, start)
        else:
            result = compare(args.table, parties)
        output = json.dumps(result, indent=2, ensure_ascii=True) + "\n"
        if args.out:
            with args.out.open("x", encoding="utf-8") as stream:
                stream.write(output)
        else:
            sys.stdout.write(output)
    except (OSError, ValueError, csv.Error) as exc:
        parser.exit(2, f"Error: {exc}\n")


if __name__ == "__main__":
    main()
