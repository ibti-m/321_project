"""Summarize mitmproxy .flows captures without needing mitmproxy installed.

Usage:  python3 capture/flows_summary.py captures/RUN_ID.flows [...]
Prints, per capture: flow count, and per destination host the number of
requests and whether the marker appears in what the browser sent
(URL, request headers, request body, client websocket messages).
"""
import gzip
import json
import sys
import zlib
from collections import defaultdict
from pathlib import Path

MARKER = b"TEST_PERSON_042"
LOCAL_HOSTS = {"127.0.0.1", "localhost", "mitm.it"}


def parse(data, i=0):
    colon = data.index(b":", i)
    length = int(data[i:colon])
    start = colon + 1
    payload = data[start:start + length]
    tag = data[start + length:start + length + 1]
    end = start + length + 1
    if tag == b",":
        return payload, end
    if tag == b";":
        return payload.decode("utf-8", "replace"), end
    if tag == b"#":
        return int(payload), end
    if tag == b"^":
        return float(payload), end
    if tag == b"!":
        return payload == b"true", end
    if tag == b"~":
        return None, end
    if tag == b"]":
        items, j = [], 0
        while j < len(payload):
            item, j = parse(payload, j)
            items.append(item)
        return items, end
    if tag == b"}":
        out, j = {}, 0
        while j < len(payload):
            key, j = parse(payload, j)
            value, j = parse(payload, j)
            if isinstance(key, bytes):
                key = key.decode("utf-8", "replace")
            out[key] = value
        return out, end
    raise ValueError(f"unknown tnetstring tag {tag!r} at {i}")


def read_flows(path):
    data = Path(path).read_bytes()
    i = 0
    while i < len(data):
        flow, i = parse(data, i)
        yield flow


def as_bytes(value):
    if value is None:
        return b""
    if isinstance(value, bytes):
        return value
    return str(value).encode("utf-8", "replace")


def decoded(body, headers):
    encoding = b""
    for pair in headers or []:
        if as_bytes(pair[0]).lower() == b"content-encoding":
            encoding = as_bytes(pair[1]).lower()
    try:
        if encoding == b"gzip":
            return gzip.decompress(body)
        if encoding == b"deflate":
            return zlib.decompress(body)
    except Exception:
        pass
    return body


def sent_bytes(flow):
    request = flow.get("request") or {}
    parts = [as_bytes(request.get("path")), as_bytes(request.get("host"))]
    for pair in request.get("headers") or []:
        parts.append(as_bytes(pair[0]) + b": " + as_bytes(pair[1]))
    parts.append(decoded(as_bytes(request.get("content")), request.get("headers")))
    for message in (flow.get("websocket") or {}).get("messages") or []:
        if len(message) >= 3 and message[1]:
            parts.append(as_bytes(message[2]))
    return b"\n".join(parts)


def summarize(path):
    hosts = defaultdict(lambda: {"requests": 0, "contains_marker": False})
    total = 0
    for flow in read_flows(path):
        if flow.get("type") != "http":
            continue
        request = flow.get("request") or {}
        host = as_bytes(request.get("host")).decode("utf-8", "replace")
        if not host:
            continue
        total += 1
        entry = hosts[host]
        entry["requests"] += 1
        if MARKER in sent_bytes(flow):
            entry["contains_marker"] = True
    return {"file": str(path), "http_flows": total,
            "hosts": dict(sorted(hosts.items()))}


if __name__ == "__main__":
    results = []
    for name in sys.argv[1:]:
        try:
            results.append(summarize(name))
        except Exception as exc:
            results.append({"file": name, "error": repr(exc)})
    print(json.dumps(results, indent=2))
