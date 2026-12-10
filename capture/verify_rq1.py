"""RQ1 independent verification of the WP1 mitmproxy captures (read-only).

Re-reads every run listed in captures/run_log.csv directly from its raw
captures/<run_id>.flows file (it does not trust the run-log notes) and records,
per run and per destination host:
  - request counts (all, POST/PUT),
  - whether the synthetic marker TEST_PERSON_042, test-page text, typed form
    values, the page title or the page URL appear in what the browser SENT
    (path, request headers, request body, client WebSocket messages).

Usage (from the repository root):
    python3 capture/verify_rq1.py            # writes results/rq1/*.csv

Host classes are descriptive only:
  product        = hostname under the product's own official domain (PRODUCT_DOMAINS)
  browser_google = Google/Chrome services (browser background traffic, favicon services)
  local_test     = our local test-page server
  other          = anything else (reviewed manually)
A class is not proof of who initiated a request. Response contents are never read.
"""
import csv
import re
import sys
import urllib.parse
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "capture"))
import flows_summary as fs  # WP1 tnetstring reader (standard library only)

OUT = ROOT / "results" / "rq1"

CONTENT = {  # data that comes from the page or the user, not metadata
    "marker": [b"TEST_PERSON_042"],
    "article_text": [b"one hundred and twelve steps", b"bay froze solid"],
    "control_text": [b"maintained coastal lights", b"Automation gradually replaced"],
    "sensitive_text": [b"antihistamine", b"000-TEST-042", b"TEST-0000-0000-42", b"Jordan Example"],
    "form_typed": [b"test.person.042@example.invalid", b"group of four"],
}
METADATA = {
    "page_title": [b"Lighthouse Keepers", b"The Last Keeper of Grey Point",
                   b"Patient Portal", b"Contact the Grey Point Museum"],
    "page_url": [b"127.0.0.1:8000", b"127.0.0.1:8001", b"127.0.0.1%3A800"],
}
PRODUCT_DOMAINS = {
    "EXT_A": ["monica.im", "monica-cdn.im"], "EXTA": ["monica.im", "monica-cdn.im"],
    "EXTB": ["pagegrok.org"], "EXTC": ["tecyang.com"],
    "BRWA": ["brave.com", "brave.software", "bravesoftware.com"],
}
GOOGLE = ["google.com", "googleapis.com", "gstatic.com", "gvt1.com", "googleusercontent.com",
          "google", "google.ca", "googleadservices.com", "googlesyndication.com", "withgoogle.com"]
# Runs flagged during manual review (see capture/RQ1_RESULTS.md).
FLAGGED = {
    "EXTC_20261126_ASK_T3": "contaminated: non-test browsing (Moodle/Microsoft sign-in) inside the capture",
}


def host_class(host, product):
    h = host.lower().rstrip(".")
    if h in ("127.0.0.1", "localhost", "mitm.it"):
        return "local_test"
    for d in PRODUCT_DOMAINS.get(product, []):
        if h == d or h.endswith("." + d):
            return "product"
    for d in GOOGLE:
        if h == d or h.endswith("." + d):
            return "browser_google"
    return "other"


def sent_view(flow):
    b = fs.sent_bytes(flow)
    try:
        b += b"\n" + urllib.parse.unquote_to_bytes(b)
    except Exception:
        pass
    return b


def found(data, table):
    return {k for k, needles in table.items() if any(n in data for n in needles)}


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    runs, hostrows = [], []
    for r in csv.DictReader(open(ROOT / "captures" / "run_log.csv")):
        rid = r["run_id"]
        product_code = re.match(r"(EXT_A|EXTA|EXTB|EXTC|BRWA)", rid).group(1)
        path = ROOT / "captures" / f"{rid}.flows"
        if not path.exists():
            runs.append({"run_id": rid, "flag": "missing .flows file"})
            continue
        hosts = defaultdict(lambda: {"n": 0, "post": 0, "content": set(), "meta": set(), "where": set()})
        total = posts = 0
        for flow in fs.read_flows(path):
            if flow.get("type") != "http":
                continue
            req = flow.get("request") or {}
            host = fs.as_bytes(req.get("host")).decode("utf-8", "replace")
            if not host:
                continue
            method = fs.as_bytes(req.get("method")).decode()
            total += 1
            posts += method in ("POST", "PUT")
            e = hosts[host]
            e["n"] += 1
            e["post"] += method in ("POST", "PUT")
            data = sent_view(flow)
            c, m = found(data, CONTENT), found(data, METADATA)
            e["content"] |= c
            e["meta"] |= m
            if c:
                p = fs.as_bytes(req.get("path")).decode("utf-8", "replace").split("?")[0]
                e["where"].add(f"{method} {p[:70]}")
        by_class = defaultdict(int)
        content_to, nonproduct_content, url_to_nonproduct, kinds = set(), set(), set(), set()
        for h, e in hosts.items():
            cl = host_class(h, product_code)
            by_class[cl] += e["n"]
            if cl == "local_test":
                continue
            if e["content"]:
                content_to.add(h)
                kinds |= e["content"]
                if cl != "product":
                    nonproduct_content.add(h)
            if "page_url" in e["meta"] and cl != "product":
                url_to_nonproduct.add(h)
            hostrows.append({
                "run_id": rid, "product": r["product"], "scenario": r["scenario"], "host": h,
                "host_class": cl, "requests": e["n"], "post_put": e["post"],
                "content_found": ";".join(sorted(e["content"])),
                "metadata_found": ";".join(sorted(e["meta"])),
                "content_requests": " | ".join(sorted(e["where"])),
            })
        runs.append({
            "run_id": rid, "product": r["product"], "version": r["version"],
            "setup": "pilot setup 1 (control page)" if product_code == "EXT_A" else "setup 2",
            "scenario": r["scenario"], "trial": r["trial"], "total_requests": total, "post_put": posts, "unique_hosts": len(hosts),
            "product_requests": by_class["product"], "browser_google_requests": by_class["browser_google"],
            "other_requests": by_class["other"],
            "content_sent_to": ";".join(sorted(content_to)), "content_kinds": ";".join(sorted(kinds)),
            "content_to_non_product": ";".join(sorted(nonproduct_content)),
            "page_url_to_non_product": ";".join(sorted(url_to_nonproduct)),
            "flag": FLAGGED.get(rid, ""),
        })
    write(OUT / "rq1_verify_runs.csv", runs)
    write(OUT / "rq1_verify_hosts.csv", hostrows)
    write(OUT / "rq1_summary.csv", summarize(runs))
    print(f"verified {len(runs)} runs -> {OUT}")


def summarize(runs):
    groups = defaultdict(list)
    for x in runs:
        if "total_requests" in x:
            groups[(x["product"], x["version"], x["setup"], x["scenario"])].append(x)
    rows = []
    for (prod, ver, setup, scen), xs in groups.items():
        clean = [x for x in xs if not x["flag"]]
        rows.append({
            "product": prod, "version": ver, "setup": setup, "scenario": scen, "runs": len(xs),
            "flagged_runs": len(xs) - len(clean),
            "mean_requests": round(sum(x["total_requests"] for x in xs) / len(xs), 1),
            "runs_with_product_traffic": sum(1 for x in xs if x["product_requests"] > 0),
            "runs_content_sent": sum(1 for x in xs if x["content_sent_to"]),
            "runs_marker_sent": sum(1 for x in xs if "marker" in x["content_kinds"]),
            "runs_content_to_non_product": sum(1 for x in xs if x["content_to_non_product"]),
            "runs_url_to_non_product": sum(1 for x in xs if x["page_url_to_non_product"]),
            "destinations": ";".join(sorted({d for x in xs for d in x["content_sent_to"].split(";") if d})),
        })
    return rows


def write(path, rows):
    keys = []
    for row in rows:
        for k in row:
            if k not in keys:
                keys.append(k)
    with open(path, "w", newline="") as fh:
        w = csv.DictWriter(fh, keys)
        w.writeheader()
        w.writerows(rows)


if __name__ == "__main__":
    main()
