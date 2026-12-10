"""Remove unrelated university/Microsoft authentication flows from one RQ1 capture.

This creates a sanitized derivative; it does not erase the original from Git
history. Raw tnetstring framing for retained flows is copied byte-for-byte.
No request values, cookies, credentials, or account identifiers are written to
the cleanup record.

Example:
    python capture/sanitize_signin_capture.py \
      --input /path/to/original.flows \
      --output captures/EXTC_20261126_ASK_T3.flows \
      --record captures/EXTC_20261126_ASK_T3.sanitization.json
"""

import argparse
import hashlib
import json
from collections import Counter
from pathlib import Path

import flows_summary as fs
import verify_rq1 as rq1


SENSITIVE_DOMAIN_SUFFIXES = (
    "concordia.ca",
    "microsoft.com",
    "microsoftonline.com",
    "live.com",
    "live.net",
    "msauth.net",
    "msftauth.net",
)


def sensitive_host(host):
    host = host.lower().rstrip(".")
    return any(host == domain or host.endswith("." + domain)
               for domain in SENSITIVE_DOMAIN_SUFFIXES)


def sha256(data):
    return hashlib.sha256(data).hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--record", type=Path, required=True)
    args = parser.parse_args()

    if args.input.resolve() == args.output.resolve():
        parser.error("input and output must differ; preserve the input outside the repository")

    original = args.input.read_bytes()
    retained = []
    removed_hosts = Counter()
    removed_content = Counter()
    original_flows = retained_flows = 0
    offset = 0
    while offset < len(original):
        start = offset
        flow, offset = fs.parse(original, offset)
        original_flows += 1
        request = flow.get("request") or {}
        host = fs.as_bytes(request.get("host")).decode("utf-8", "replace")
        if sensitive_host(host):
            removed_hosts[host] += 1
            removed_content.update(rq1.found(rq1.sent_view(flow), rq1.CONTENT))
        else:
            retained.append(original[start:offset])
            retained_flows += 1

    sanitized = b"".join(retained)
    removed = original_flows - retained_flows
    if not removed:
        parser.error("no matching authentication flows found; refusing to create a misleading record")

    record = {
        "run_id": "EXTC_20261126_ASK_T3",
        "source_git_commit": "02fb1de",
        "source_sha256": sha256(original),
        "sanitized_sha256": sha256(sanitized),
        "original_flow_count": original_flows,
        "retained_flow_count": retained_flows,
        "removed_flow_count": removed,
        "removed_flows_by_host": dict(sorted(removed_hosts.items())),
        "removed_domain_suffixes": list(SENSITIVE_DOMAIN_SUFFIXES),
        "rq1_content_categories_in_removed_flows": dict(sorted(removed_content.items())),
        "method": (
            "Removed complete HTTP flows whose request host was Concordia or "
            "Microsoft authentication/account infrastructure. Retained flows "
            "were copied byte-for-byte with their original tnetstring framing."
        ),
        "reason": (
            "The capture included unrelated Moodle and Microsoft sign-in traffic, "
            "including session cookies and account-identifying login requests."
        ),
        "rq1_impact": (
            "Request-count and host-count metrics were regenerated. Product-content "
            "findings were independently rechecked after sanitization."
        ),
        "history_warning": (
            "The original capture remains in earlier Git commits until history is "
            "purged by the repository owner. This commit removes it only from the current tree."
        ),
        "account_action_required": (
            "The account owner must confirm that this was a dedicated test account, "
            "sign out active sessions, and change the password if it was real or reused."
        ),
        "secrets_in_record": False,
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.record.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_bytes(sanitized)
    args.record.write_text(json.dumps(record, indent=2) + "\n", encoding="utf-8")
    print(f"Removed {removed} authentication flows; retained {retained_flows} flows")
    print(f"RQ1 content categories in removed flows: {dict(sorted(removed_content.items()))}")


if __name__ == "__main__":
    main()
