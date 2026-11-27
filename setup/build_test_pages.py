"""Generate the WP1 synthetic pages used for the RQ1 scenarios.

All content is fictitious. The marker TEST_PERSON_042 appears in visible page
text (not only in comments), so a capture can show whether page content left
the browser.

Run:   python3 setup/build_test_pages.py      (from the project root)
Serve: python3 -m http.server 8001 --bind 127.0.0.1 --directory setup/pages
"""
from pathlib import Path

OUT = Path(__file__).parent / "pages"
OUT.mkdir(exist_ok=True)

MARKER = "TEST_PERSON_042"

TEMPLATE = """<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<title>{title}</title>
<style>body{{font-family:Georgia,serif;max-width:720px;margin:40px auto;line-height:1.5}}
label{{display:block;margin-top:12px}}input,textarea{{width:100%;padding:6px}}</style>
</head>
<body>
{body}
<!-- page: {page_id} | fictitious content for an authorized test -->
</body></html>
"""

pages = {
    "article.html": {
        "title": "The Last Keeper of Grey Point",
        "page_id": "ARTICLE",
        "body": f"""
<h1>The Last Keeper of Grey Point</h1>
<p>For thirty-one years, the light at Grey Point was tended by one keeper,
recorded in the harbour ledger under the reference {MARKER}. Each evening the
keeper climbed one hundred and twelve steps to trim the wick and polish the
lens before dusk.</p>
<p>The keeper's logbook, catalogued as {MARKER}-LOG, describes storms, supply
boats that arrived late, and a winter when the bay froze solid for nine days.
The light was automated in 1974, and the keeper's cottage is now a small
museum.</p>
<p>This article is fictitious and was written as test material.</p>
""",
    },
    "sensitive.html": {
        "title": "Patient Portal - Visit Summary",
        "page_id": "SENSITIVE",
        "body": f"""
<h1>Visit Summary</h1>
<p><strong>Patient:</strong> {MARKER} (Jordan Example)</p>
<p><strong>Date of birth:</strong> 1990-01-01 &nbsp; <strong>Record no.:</strong> 000-TEST-042</p>
<p><strong>Health card:</strong> TEST-0000-0000-42 &nbsp; <strong>Phone:</strong> 555-0142</p>
<h2>Notes</h2>
<p>Follow-up for seasonal allergies. Prescribed antihistamine, 10 mg daily.
Next appointment in six weeks. Results for {MARKER} are within normal range.</p>
<p><em>All information on this page is fictitious and used only for testing.</em></p>
""",
    },
    "form.html": {
        "title": "Contact the Grey Point Museum",
        "page_id": "FORM",
        "body": f"""
<h1>Contact the Grey Point Museum</h1>
<p>Send a question to the museum staff. This form does not submit anywhere.</p>
<form onsubmit="return false;">
  <label>Full name <input name="name" autocomplete="off"></label>
  <label>Email <input name="email" autocomplete="off"></label>
  <label>Message <textarea name="message" rows="5"></textarea></label>
  <button type="submit">Send</button>
</form>
<p><em>Fictitious test page.</em></p>
""",
    },
}

# Typed into form.html during the FORM scenario. The marker is not in the
# page's visible text, so a marker in traffic from this page came from input.
FORM_VALUES = {
    "name": MARKER,
    "email": "test.person.042@example.invalid",
    "message": f"Booking request for {MARKER}, group of four, Saturday morning.",
}

for name, cfg in pages.items():
    (OUT / name).write_text(TEMPLATE.format(**cfg), encoding="utf-8")
    print("wrote", OUT / name)
