from pathlib import Path
from bs4 import BeautifulSoup

BASE = Path(__file__).resolve().parent / "retrieval_supplemental"
for stem in ("api_faq", "legit_blog"):
    source = BASE / f"{stem}.html"
    soup = BeautifulSoup(source.read_text(encoding="utf-8"), "html.parser")
    for tag in soup(["script", "style", "noscript"]):
        tag.decompose()
    text = "\n".join(line.strip() for line in soup.get_text("\n").splitlines() if line.strip()) + "\n"
    target = BASE / f"{stem}.visible_text.txt"
    target.write_text(text, encoding="utf-8")
    print(f"{target}: {len(text.splitlines())} lines, {len(text.encode('utf-8'))} bytes")
