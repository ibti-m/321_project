from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import shutil
import sys
from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parents[1]
CONFIG = {
    "sider": {
        "target": "Sider", "id": "difoiogjjojoaoomphldepapgpbgkhkb", "stamp": "20261206T053358Z",
        "name": "Sider: AI Sidebar with Chat & Browser Agent - ChatGPT, Claude, Gemini", "developer": "Vidline Inc.", "version": "5.35.11", "updated": "December 2, 2026",
        "store_final": "https://chromewebstore.google.com/detail/sider-ai-sidebar-with-cha/difoiogjjojoaoomphldepapgpbgkhkb",
        "policy_request": "https://sider.ai/privacy.html", "policy_final": "https://sider.ai/policies/privacy", "policy_file": "privacy-browser.html", "policy_headers": "privacy-browser.headers.txt",
        "home_request": "https://sider.ai", "home_final": "https://sider.ai/", "home_file": "home-browser.html", "home_headers": "home-browser.headers.txt",
        "failures": [
            "Initial curl requests without browser headers returned HTTP 403 for https://sider.ai/privacy.html and https://sider.ai/. Browser-header retries returned HTTP 200 and are the evidence used.",
            "FetchURL rendered https://sider.ai/privacy.html with older-looking text before the raw current capture; only the HTTP 200 raw capture redirected to https://sider.ai/policies/privacy is used for extraction."
        ]
    },
    "merlin": {
        "target": "Merlin AI", "id": "camppjleccjaphfdbohjdohecfnoikec", "stamp": "20261206T053358Z",
        "name": "Merlin AI", "developer": "Foyer Tech", "version": "8.4.6", "updated": "November 19, 2026",
        "store_final": "https://chromewebstore.google.com/detail/merlin-ai/camppjleccjaphfdbohjdohecfnoikec",
        "policy_request": "https://merlin.foyer.work/privacy-policy/", "policy_final": "https://www.getmerlin.in/privacy-policy", "policy_file": "privacy-browser.html", "policy_headers": "privacy-browser.headers.txt",
        "home_request": "https://getmerlin.in", "home_final": "https://www.getmerlin.in/", "home_file": "home-browser.html", "home_headers": "home-browser.headers.txt",
        "failures": [
            "Initial curl requests without browser headers returned HTTP 403 for the policy and homepage. Browser-header retries returned HTTP 200 and are the evidence used.",
            "FetchURL rendered a Chinese policy variant before the raw current English capture; only the HTTP 200 English capture at https://www.getmerlin.in/privacy-policy is used for extraction."
        ]
    },
    "maxai": {
        "target": "MaxAI", "id": "mhnlakgilnojmhinhkckjpncpbhabphi", "stamp": "20261206T053358Z",
        "name": "MaxAI: Ask AI anything as you browse (GPT, Gemini, Claude, Grok, etc.)", "developer": "maxai.co", "version": "8.37.5", "updated": "December 2, 2026",
        "store_final": "https://chromewebstore.google.com/detail/maxai-ask-ai-anything-as/mhnlakgilnojmhinhkckjpncpbhabphi",
        "policy_request": "https://www.maxai.co/privacy/", "policy_final": "https://www.maxai.co/privacy/", "policy_file": "privacy.html", "policy_headers": "privacy.headers.txt",
        "home_request": "https://maxai.co", "home_final": "https://www.maxai.co/", "home_file": "home.html", "home_headers": "home.headers.txt",
        "failures": ["No policy/home retrieval failure in the final capture. Rendered-browser permission and expanded-privacy UI were not captured."]
    }
}

def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def iso_mtime(path):
    return datetime.fromtimestamp(path.stat().st_mtime, timezone.utc).isoformat()

def text_derivative(src, dst):
    soup = BeautifulSoup(src.read_text(encoding="utf-8"), "html.parser")
    for tag in soup(["script", "style", "noscript"]):
        tag.decompose()
    text = "\n".join(line.strip() for line in soup.get_text("\n").splitlines() if line.strip()) + "\n"
    dst.write_text(text, encoding="utf-8")

def main(target_key):
    cfg = CONFIG[target_key]
    retrieval = ROOT / "permissions" / target_key / "retrieval"
    bundle = ROOT / "results" / "bundles" / f"{cfg['target'].upper().replace(' ', '_')}_{cfg['id']}_{cfg['stamp']}" / "rq2"
    bundle.mkdir(parents=True, exist_ok=False)
    prefix = target_key.upper()
    source_specs = [
        (f"{prefix}-CWS-20261206", "Chrome Web Store listing", f"https://chromewebstore.google.com/detail/{cfg['id']}", cfg["store_final"], "listing.html", "listing.headers.txt", "listing"),
        (f"{prefix}-PRIVACY-20261206", "Official privacy policy linked by store", cfg["policy_request"], cfg["policy_final"], cfg["policy_file"], cfg["policy_headers"], "policy"),
        (f"{prefix}-HOME-20261206", "Official homepage linked by store", cfg["home_request"], cfg["home_final"], cfg["home_file"], cfg["home_headers"], "features")
    ]
    records = []
    for evidence_id, title, requested, final, filename, headers, folder in source_specs:
        src = retrieval / filename
        dst_dir = bundle / folder
        dst_dir.mkdir(parents=True, exist_ok=True)
        canonical_name = "privacy.html" if folder == "policy" else ("home.html" if folder == "features" else "listing.html")
        dst = dst_dir / canonical_name
        shutil.copy2(src, dst)
        header_dst = dst_dir / (Path(canonical_name).stem + ".headers.txt")
        shutil.copy2(retrieval / headers, header_dst)
        text_path = dst_dir / (Path(canonical_name).stem + ".visible_text.txt")
        text_derivative(dst, text_path)
        records.append({
            "evidence_id": evidence_id, "title": title, "requested_url": requested, "final_url": final,
            "retrieved_utc": iso_mtime(src), "capture_method": "curl -L --compressed; browser User-Agent and Accept-Language used where documented; raw HTML plus visible-text derivative",
            "http_status": 200,
            "artifacts": [
                {"path": str(dst.relative_to(ROOT)), "sha256": sha256(dst), "bytes": dst.stat().st_size, "kind": "raw_html"},
                {"path": str(header_dst.relative_to(ROOT)), "sha256": sha256(header_dst), "bytes": header_dst.stat().st_size, "kind": "http_headers"},
                {"path": str(text_path.relative_to(ROOT)), "sha256": sha256(text_path), "bytes": text_path.stat().st_size, "kind": "derived_visible_text"}
            ]
        })
    record = {
        "target": cfg["target"], "bundle_created_utc": datetime.now(timezone.utc).isoformat(),
        "capture_scope": "Public web primary-source retrieval only; not a controlled installation or browser-UI capture.",
        "store_listing_identity": {"display_name": cfg["name"], "extension_id": cfg["id"], "developer_or_publisher_display": cfg["developer"], "displayed_version": cfg["version"], "displayed_updated": cfg["updated"], "evidence_id": f"{prefix}-CWS-20261206", "status": "FACT — store-displayed values only"},
        "installed_version": "UNKNOWN", "installed_manifest": "UNKNOWN — no installed manifest supplied or captured", "manifest_version": "UNKNOWN", "manifest_sha256": "UNKNOWN",
        "install_dialog": "UNKNOWN — not captured", "store_permissions_display": "UNKNOWN — no dedicated permissions display captured",
        "browser_environment": "UNKNOWN — public web retrieval only", "account_tier_and_settings": "UNKNOWN", "observed_collection": "UNKNOWN — no behavioral test performed",
        "capturer": "Kimi Work agent, public web retrieval", "sources": records,
        "retrieval_failures_and_limits": cfg["failures"] + ["No rendered-browser screenshots or install prompts were captured.", "All disclosure inferences require independent human review."],
        "independent_review": "PENDING"
    }
    (bundle / "bundle_record.json").write_text(json.dumps(record, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    review = bundle / "review"
    review.mkdir(exist_ok=True)
    (review / "permission_matrix.csv").write_text(
        "product,version,permission,what_it_enables,required_by_advertised_feature(yes/no),observed_in_use(yes/no/not_tested),policy_discloses_related_collection(yes/no/unclear),evidence_ref,notes\n"
        f"{cfg['target']},UNKNOWN,UNKNOWN,UNKNOWN,,not_tested,unclear,,\"No installed manifest or store permission display captured; no observed-use claim.\"\n", encoding="utf-8")
    print(bundle)
    for r in records:
        for a in r["artifacts"]:
            print(a["sha256"], a["path"])

if __name__ == "__main__":
    main(sys.argv[1])
