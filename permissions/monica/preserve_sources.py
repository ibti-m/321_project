from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import shutil
from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "permissions" / "monica" / "retrieval"
BUNDLE = ROOT / "results" / "bundles" / "MONICA_ofpnmcalabcbjgholdjcjblkibolbppb_20261206T040921Z" / "rq2"
BUNDLE.mkdir(parents=True, exist_ok=False)

sources = [
    ("MONICA-CWS-20261206", "store-short.html", "store-short.headers.txt", "https://chromewebstore.google.com/detail/ofpnmcalabcbjgholdjcjblkibolbppb", "https://chromewebstore.google.com/detail/monica-all-in-one-ai-assi/ofpnmcalabcbjgholdjcjblkibolbppb", "listing", "Chrome Web Store listing"),
    ("MONICA-PRIVACY-20261206", "privacy.html", "privacy.headers.txt", "https://monica.im/privacy", "https://monica.im/privacy", "policy", "Official privacy policy"),
    ("MONICA-TERMS-20261206", "terms.html", "terms.headers.txt", "https://monica.im/terms", "https://monica.im/terms", "policy", "Official Terms of Use, linked from Monica site"),
    ("MONICA-HOME-20261206", "home.html", "home.headers.txt", "https://monica.im/", "https://monica.im/", "features", "Official homepage"),
    ("MONICA-HELP-20261206", "help.html", "help.headers.txt", "https://monica.im/help", "https://monica.im/help", "features", "Official Quick Start help page"),
    ("MONICA-SAFETY-20261206", "safety.html", "safety.headers.txt", "https://monica.im/user-safety-content-policy", "https://monica.im/user-safety-content-policy", "policy", "Official User Safety & Content Policy"),
]

def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def iso_mtime(path):
    return datetime.fromtimestamp(path.stat().st_mtime, timezone.utc).isoformat()

records = []
for evidence_id, filename, header_name, requested_url, final_url, folder, title in sources:
    src = SOURCE / filename
    dst_dir = BUNDLE / folder
    dst_dir.mkdir(parents=True, exist_ok=True)
    dst = dst_dir / filename.replace("store-short", "listing")
    shutil.copy2(src, dst)
    header_dst = dst_dir / header_name.replace("store-short", "listing")
    shutil.copy2(SOURCE / header_name, header_dst)

    soup = BeautifulSoup(src.read_text(encoding="utf-8"), "html.parser")
    for tag in soup(["script", "style", "noscript"]):
        tag.decompose()
    text = "\n".join(line.strip() for line in soup.get_text("\n").splitlines() if line.strip()) + "\n"
    text_path = dst_dir / (dst.stem + ".visible_text.txt")
    text_path.write_text(text, encoding="utf-8")

    records.append({
        "evidence_id": evidence_id,
        "title": title,
        "requested_url": requested_url,
        "final_url": final_url,
        "retrieved_utc": iso_mtime(src),
        "capture_method": "curl -L --compressed; HTML preserved; BeautifulSoup visible-text derivative",
        "http_status": 200,
        "artifacts": [
            {"path": str(dst.relative_to(ROOT)), "sha256": sha256(dst), "bytes": dst.stat().st_size, "kind": "raw_html"},
            {"path": str(header_dst.relative_to(ROOT)), "sha256": sha256(header_dst), "bytes": header_dst.stat().st_size, "kind": "http_headers"},
            {"path": str(text_path.relative_to(ROOT)), "sha256": sha256(text_path), "bytes": text_path.stat().st_size, "kind": "derived_visible_text"}
        ]
    })

bundle_record = {
    "target": "Monica",
    "bundle_created_utc": datetime.now(timezone.utc).isoformat(),
    "capture_scope": "Public web primary-source retrieval only; not a controlled installation or browser-UI capture.",
    "store_listing_identity": {
        "display_name": "Monica: All-In-One AI Assist & Smartest  AI Agent",
        "extension_id": "ofpnmcalabcbjgholdjcjblkibolbppb",
        "developer": "BUTTERFLY EFFECT PTE. LTD.",
        "displayed_version": "9.0.24",
        "displayed_updated": "November 2, 2026",
        "evidence_id": "MONICA-CWS-20261206",
        "status": "FACT — store-displayed values; installed version remains UNKNOWN"
    },
    "installed_version": "UNKNOWN",
    "installed_manifest": "UNKNOWN — no installed manifest supplied or captured",
    "manifest_version": "UNKNOWN",
    "manifest_sha256": "UNKNOWN",
    "install_dialog": "UNKNOWN — not captured",
    "store_permissions_display": "UNKNOWN — no dedicated permissions display captured",
    "browser_environment": "UNKNOWN — public web retrieval only",
    "account_tier_and_settings": "UNKNOWN",
    "observed_collection": "UNKNOWN — no behavioral test performed",
    "capturer": "Kimi Work agent, public web retrieval",
    "sources": records,
    "retrieval_failures_and_limits": [
        "The slug URL https://chromewebstore.google.com/detail/monica-your-ai-copilot/ofpnmcalabcbjgholdjcjblkibolbppb failed via curl with HTTP 000 / TLS close; the extension-ID URL subsequently returned HTTP 200 and redirected to the current slug.",
        "https://monica.im/privacy/policy and https://monica.im/features could not be retrieved through FetchURL; no evidence was taken from them.",
        "https://monica.im/en/help returned 404 through FetchURL; the canonical https://monica.im/help returned HTTP 200.",
        "https://monica.im/help/FAQs/common_question was readable through FetchURL, but a separate curl preservation attempt timed out; it is not used as preserved evidence here.",
        "No rendered-browser screenshots were captured; dynamic UI elements, install prompts, detailed store privacy-practice controls, and permission warnings require human browser capture.",
        "The public policy states that it applies to the mobile application or website developed by Monica; extension-specific coverage is therefore an interpretive limitation, not assumed."
    ],
    "independent_review": "PENDING — a second human reviewer must verify all final facts and gap inferences."
}
record_path = BUNDLE / "bundle_record.json"
record_path.write_text(json.dumps(bundle_record, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
print(BUNDLE)
for record in records:
    for artifact in record["artifacts"]:
        print(artifact["sha256"], artifact["path"])
print(hashlib.sha256(record_path.read_bytes()).hexdigest(), record_path.relative_to(ROOT))
