from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import shutil

ROOT = Path(__file__).resolve().parents[2]
STAGING = ROOT / "permissions" / "monica" / "retrieval_supplemental"
BUNDLE = ROOT / "results" / "bundles" / "MONICA_ofpnmcalabcbjgholdjcjblkibolbppb_20261206T092303Z_SUPPLEMENTAL" / "rq2"


def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def iso_mtime(path):
    return datetime.fromtimestamp(path.stat().st_mtime, timezone.utc).isoformat()


def main():
    BUNDLE.mkdir(parents=True, exist_ok=False)
    specs = [
        ("MONICA-API-FAQ-20261206", "Monica API Platform FAQ", "https://platform.monica.im/docs/en/faq", "api_faq", "policy"),
        ("MONICA-LEGIT-BLOG-20261206", "Is Monica Legit? Understanding Our AI Assistant Platform", "https://monica.im/blog/is-monica-legit-understanding-our-ai-assistant-platform/", "legit_blog", "policy"),
    ]
    records = []
    for evidence_id, title, url, stem, folder in specs:
        destination = BUNDLE / folder
        destination.mkdir(parents=True, exist_ok=True)
        artifacts = []
        for suffix, kind in (("html", "raw_html"), ("headers.txt", "http_headers"), ("visible_text.txt", "derived_visible_text")):
            source = STAGING / f"{stem}.{suffix}"
            target = destination / source.name
            shutil.copy2(source, target)
            artifacts.append({
                "path": target.relative_to(ROOT).as_posix(),
                "sha256": sha256(target),
                "bytes": target.stat().st_size,
                "kind": kind,
            })
        records.append({
            "evidence_id": evidence_id,
            "title": title,
            "requested_url": url,
            "final_url": url,
            "retrieved_utc": iso_mtime(STAGING / f"{stem}.html"),
            "capture_method": "curl -L --compressed with browser User-Agent and Accept-Language; raw HTML preserved; BeautifulSoup visible-text derivative",
            "http_status": 200,
            "displayed_date": "No effective/update date displayed" if stem == "api_faq" else "Sep 10, 2024 (article date)",
            "artifacts": artifacts,
        })
    record = {
        "target": "Monica",
        "bundle_type": "Supplemental official-source capture for DeepSeek comparison",
        "bundle_created_utc": datetime.now(timezone.utc).isoformat(),
        "related_original_bundle": "results/bundles/MONICA_ofpnmcalabcbjgholdjcjblkibolbppb_20261206T040921Z/rq2/",
        "extension_id": "ofpnmcalabcbjgholdjcjblkibolbppb",
        "capture_scope": "Public web primary-source retrieval only; no controlled installation or behavioral testing. Existing Monica raw evidence was not modified.",
        "installed_version": "UNKNOWN",
        "installed_manifest": "UNKNOWN",
        "browser_environment": "UNKNOWN — public web retrieval only",
        "account_tier_and_settings": "UNKNOWN",
        "observed_collection": "UNKNOWN — no behavioral test performed",
        "capturer": "Kimi Work agent, public web retrieval",
        "sources": records,
        "scope_limits": [
            "FAQ answers expressly concern Monica Open API and must not be generalized to extension-originated prompts, webpage content, or extension retention.",
            "The blog is an official developer article, not a formal policy clause. Its chat-training statement is expressly framed in terms of LLM providers' API protocols.",
            "No rendered-browser screenshots were captured; dynamic UI not represented in the HTML remains uncaptured.",
        ],
        "independent_review": "PENDING",
    }
    (BUNDLE / "bundle_record.json").write_text(json.dumps(record, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    review = BUNDLE / "review"
    review.mkdir(exist_ok=True)
    (review / "source_scope.md").write_text(
        "# Supplemental source scope\n\n"
        "Both official pages returned HTTP 200 and yielded complete readable text. "
        "The FAQ's data-handling answer is under the question ‘What happens to my data when I use Monica Open API?’ "
        "The blog displays ‘Sep 10, 2024’ and is not a formal policy. No claim about installed permissions or observed behavior is made.\n",
        encoding="utf-8",
    )
    print(BUNDLE)
    for source in records:
        for artifact in source["artifacts"]:
            print(artifact["sha256"], artifact["path"])


if __name__ == "__main__":
    main()
