from pathlib import Path
import hashlib
import json
import re

ROOT = Path(__file__).resolve().parents[1]
BUNDLES = {
    "sider": "SIDER_difoiogjjojoaoomphldepapgpbgkhkb_20261206T053358Z",
    "merlin": "MERLIN_AI_camppjleccjaphfdbohjdohecfnoikec_20261206T053358Z",
    "maxai": "MAXAI_mhnlakgilnojmhinhkckjpncpbhabphi_20261206T053358Z",
}

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def normalized(text):
    return re.sub(r"\s+", " ", text).strip()

for target, bundle_name in BUNDLES.items():
    bundle = ROOT / "results" / "bundles" / bundle_name / "rq2"
    record = json.loads((bundle / "bundle_record.json").read_text(encoding="utf-8"))
    artifacts = [a for source in record["sources"] for a in source["artifacts"]]
    assert len(artifacts) == 9
    for artifact in artifacts:
        path = ROOT / artifact["path"]
        assert digest(path) == artifact["sha256"], f"Record hash mismatch: {path}"

    listing = (bundle / "listing" / "listing.visible_text.txt").read_text(encoding="utf-8")
    identity = record["store_listing_identity"]
    for key in ("display_name", "developer_or_publisher_display", "displayed_version", "displayed_updated"):
        assert identity[key] in listing, f"Identity mismatch {target}: {key}"

    files = sorted(p for p in bundle.rglob("*") if p.is_file() and p.name != "SHA256SUMS.txt")
    sums_path = bundle / "SHA256SUMS.txt"
    sums_path.write_text("".join(f"{digest(p)}  {p.relative_to(bundle).as_posix()}\n" for p in files), encoding="utf-8", newline="\n")

    # Verify by digesting raw file bytes, while normalizing only the manifest's line endings.
    lines = sums_path.read_bytes().decode("utf-8").replace("\r\n", "\n").replace("\r", "\n").splitlines()
    assert len(lines) == len(files)
    for line, expected_path in zip(lines, files):
        expected_hash, relative = line.split("  ", 1)
        actual_path = bundle / relative
        assert actual_path == expected_path
        assert digest(actual_path) == expected_hash, f"SHA256SUMS mismatch: {actual_path}"

    draft = ROOT / "permissions" / target / f"{target.upper()}_RQ2_EXTRACTION.md"
    report = draft.read_text(encoding="utf-8")
    corpus = "\n".join(p.read_text(encoding="utf-8") for p in bundle.rglob("*.visible_text.txt"))
    quotes = [q for q in re.findall("“([^”]+)”", report) if len(q) > 70]
    missing = [q for q in quotes if normalized(q) not in normalized(corpus)]
    assert not missing, f"Quotation mismatch {target}: {missing}"
    print(f"PASS {record['target']}: 9 source hashes; {len(lines)} SHA256SUMS entries; {len(quotes)} long quotations; identity/version strings")
