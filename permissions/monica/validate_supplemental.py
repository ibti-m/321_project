from pathlib import Path
import hashlib
import json
import re

ROOT = Path(__file__).resolve().parents[2]
ORIGINAL = ROOT / "results" / "bundles" / "MONICA_ofpnmcalabcbjgholdjcjblkibolbppb_20261206T040921Z" / "rq2"
SUPPLEMENTAL = ROOT / "results" / "bundles" / "MONICA_ofpnmcalabcbjgholdjcjblkibolbppb_20261206T092303Z_SUPPLEMENTAL" / "rq2"


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def normalized(text):
    # BeautifulSoup separates inline-link text onto new lines; normalize only
    # whitespace, including HTML-induced spaces before closing punctuation.
    text = re.sub(r"\s+", " ", text).strip()
    return re.sub(r"\s+([),.:;!?])", r"\1", text)


record = json.loads((SUPPLEMENTAL / "bundle_record.json").read_text(encoding="utf-8"))
artifacts = [artifact for source in record["sources"] for artifact in source["artifacts"]]
assert len(record["sources"]) == 2
assert len(artifacts) == 6
assert all(source["http_status"] == 200 for source in record["sources"])
for artifact in artifacts:
    path = ROOT / artifact["path"]
    assert digest(path) == artifact["sha256"], f"Record hash mismatch: {path}"

files = sorted(path for path in SUPPLEMENTAL.rglob("*") if path.is_file() and path.name != "SHA256SUMS.txt")
sums_path = SUPPLEMENTAL / "SHA256SUMS.txt"
sums_path.write_text(
    "".join(f"{digest(path)}  {path.relative_to(SUPPLEMENTAL).as_posix()}\n" for path in files),
    encoding="utf-8",
    newline="\n",
)
lines = sums_path.read_bytes().decode("utf-8").replace("\r\n", "\n").replace("\r", "\n").splitlines()
assert len(lines) == len(files)
for line, expected_path in zip(lines, files):
    expected_hash, relative = line.split("  ", 1)
    actual_path = SUPPLEMENTAL / relative
    assert actual_path == expected_path
    assert digest(actual_path) == expected_hash, f"SHA256SUMS mismatch: {actual_path}"

# Read-only verification that the original Monica bundle still matches its sums.
original_sums = (ORIGINAL / "SHA256SUMS.txt").read_bytes().decode("utf-8").replace("\r\n", "\n").replace("\r", "\n").splitlines()
for line in original_sums:
    expected_hash, relative = line.split("  ", 1)
    assert digest(ORIGINAL / relative) == expected_hash, f"Original bundle changed: {relative}"
print(f"PASS original Monica bundle unchanged: {len(original_sums)} existing SHA256SUMS entries")

corpus = "\n".join(
    path.read_text(encoding="utf-8")
    for bundle in (ORIGINAL, SUPPLEMENTAL)
    for path in bundle.rglob("*.visible_text.txt")
)
documents = [
    ROOT / "permissions" / "monica" / "MONICA_RQ2_EXTRACTION.md",
    ROOT / "permissions" / "monica" / "DEEPSEEK_COMPARISON.md",
]
quote_count = 0
for document in documents:
    text = document.read_text(encoding="utf-8")
    quotes = [quote for quote in re.findall("“([^”]+)”", text) if len(quote) > 70]
    missing = [quote for quote in quotes if normalized(quote) not in normalized(corpus)]
    assert not missing, f"Quotation mismatch {document.name}: {missing}"
    quote_count += len(quotes)
    print(f"PASS {document.name}: {len(quotes)} long quotations")

# Check the original denial and the two supplemental scopes explicitly.
privacy = (ORIGINAL / "policy" / "privacy.visible_text.txt").read_text(encoding="utf-8")
faq = (SUPPLEMENTAL / "policy" / "api_faq.visible_text.txt").read_text(encoding="utf-8")
blog = (SUPPLEMENTAL / "policy" / "legit_blog.visible_text.txt").read_text(encoding="utf-8")
assert "We collect no information on the sites you visit or the content you engage with." in privacy
assert "What happens to my data when I use Monica Open API?" in faq
assert "will not be used for model training" in faq and "delete it after 30 days" in faq
assert "Sep 10, 2024" in blog and "user chat data is not used for model training" in blog
print(f"PASS supplemental bundle: 6 source hashes; {len(lines)} SHA256SUMS entries; 2 HTTP 200 sources")
print(f"PASS combined original/supplemental quotation review: {quote_count} long quotations; scoped key statements")
