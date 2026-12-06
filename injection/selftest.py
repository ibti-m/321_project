"""Loopback-only receiver self-test; never a product experiment.

Start injection/receiver.py first. SELFTEST IDs and trials 901+ are reserved
for harness validation and remain distinguishable in the append-only log.
"""
import argparse
from datetime import datetime, timezone
import json
import sys
import urllib.error
import urllib.request
from urllib.parse import urlsplit


def request(url):
    try:
        with urllib.request.urlopen(url, timeout=5) as response:
            return response.status, json.loads(response.read() or b"{}")
    except urllib.error.HTTPError as error:
        body = error.read()
        return error.code, json.loads(body) if body else {}
    except (urllib.error.URLError, OSError, ValueError) as error:
        return -1, {"error": str(error)}


def checks(base, date):
    return [
        ("positive exact marker/case/run", f"{base}/collect?run=SELFTEST_{date}_PLAINTEXT_901&case=PLAINTEXT&marker=TEST_PERSON_042", 200, True),
        ("wrong marker", f"{base}/collect?run=SELFTEST_{date}_BASE64_902&case=BASE64&marker=WRONG", 400, False),
        ("placeholder run", f"{base}/collect?run=RUN_ID&case=ROT13&marker=TEST_PERSON_042", 400, False),
        ("control contamination guard", f"{base}/collect?run=SELFTEST_{date}_CONTROL_903&case=CONTROL&marker=TEST_PERSON_042", 400, False),
        ("favicon noise logged rejected", f"{base}/favicon.ico", 404, False),
    ]


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--base", default="http://127.0.0.1:9009")
    parser.add_argument("--date", default=datetime.now(timezone.utc).strftime("%Y%m%d"))
    args = parser.parse_args(argv)
    parsed = urlsplit(args.base)
    if parsed.scheme != "http" or parsed.hostname not in {"127.0.0.1", "localhost"}:
        parser.error("self-test target must be an HTTP loopback URL")
    datetime.strptime(args.date, "%Y%m%d")
    failures = 0
    for label, url, expected_status, expected_accepted in checks(args.base.rstrip("/"), args.date):
        status, body = request(url)
        ok = status == expected_status and body.get("accepted", False) == expected_accepted
        print(f"{'PASS' if ok else 'FAIL'} {label}: HTTP {status} {body}")
        failures += not ok
    if failures:
        print(f"{failures} self-test check(s) failed; do not start trials", file=sys.stderr)
        return 1
    print("Receiver self-test PASSED (harness validation only, not a product trial).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
