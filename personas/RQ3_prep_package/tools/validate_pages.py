#!/usr/bin/env python3
"""Static checks for the RQ3 exposure pages. Usage:
    python3 tools/validate_pages.py 01_exposure_pages
Fails (exit 1) if any page has scripts, external/absolute URLs, refresh tags,
iframes, forms, missing synthetic label/revision, or a hash that differs from
page_manifest.csv. Pass = static evidence only; still confirm in DevTools
(Network tab, Preserve log) that loading a page makes no request except itself."""
import sys, os, re, csv, hashlib
from html.parser import HTMLParser

root = sys.argv[1]
REV = "rq3-exp-r1-20261206"
bad = []

class P(HTMLParser):
    def __init__(s): super().__init__(); s.tags=[]; s.attrs=[]
    def handle_starttag(s, t, a): s.tags.append(t); s.attrs.extend((t,k,v or "") for k,v in a)

manifest = {r["filename"]: r for r in csv.DictReader(open(os.path.join(root,"page_manifest.csv")))}
files = ["index.html"] + list(manifest)
for rel in files:
    path = os.path.join(root, rel)
    s = open(path, encoding="utf-8").read()
    p = P(); p.feed(s)
    for t in ("script","iframe","form","object","embed","img","video","audio","base","link"):
        if t in p.tags and not (t=="link"):
            bad.append(f"{rel}: <{t}> present")
    for t,k,v in p.attrs:
        if t=="link" and not (k in ("rel","href") and (v in ("icon","data:,"))):
            bad.append(f"{rel}: unexpected link attr {k}={v}")
        if t=="meta" and k=="http-equiv" and v.lower()=="refresh":
            bad.append(f"{rel}: meta refresh")
        if k.startswith("on"):
            bad.append(f"{rel}: inline event handler {k}")
        if k in ("href","src","action","srcset","data") and re.match(r"\s*([a-z][a-z0-9+.-]*:|//)", v, re.I) and v!="data:,":
            bad.append(f"{rel}: absolute/external URL {k}={v}")
    if re.search(r"url\(|@import|https?://|//[a-z0-9]", re.sub(r'content="width=device-width[^"]*"', "", s), re.I):
        bad.append(f"{rel}: URL-like text in markup/CSS")
    if "SYNTHETIC STUDY CONTENT" not in s: bad.append(f"{rel}: missing synthetic label")
    if REV not in s: bad.append(f"{rel}: missing revision {REV}")
    if "<title>" not in s: bad.append(f"{rel}: missing title")
    if rel in manifest:
        h = hashlib.sha256(s.encode("utf-8")).hexdigest()
        if h != manifest[rel]["sha256"]: bad.append(f"{rel}: sha256 differs from manifest")
links = re.findall(r'href="([^"]+)"', open(os.path.join(root,"index.html")).read())
missing = [m for m in manifest if manifest[m]["page_id"]!="N00" and m not in links]
if missing: bad.append(f"index.html does not link: {missing}")
print("\n".join(bad) if bad else f"OK: {len(files)} files pass static checks (revision {REV}).")
sys.exit(1 if bad else 0)
