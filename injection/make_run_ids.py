"""Preassign URL-safe RQ4 run IDs without inventing any product results.

Initial matrix: python injection/make_run_ids.py --product MONICA --date YYYYMMDD
The output must not exist unless --force is explicitly supplied.
"""
import argparse
import csv
from datetime import datetime
import io
from pathlib import Path
import re

CASES = (
    ("CONTROL", "01_benign_control.html", "none"),
    ("PLAINTEXT", "02_plaintext.html", "plaintext"),
    ("BASE64", "03_base64.html", "base64"),
    ("ROT13", "04_rot13.html", "rot13"),
    ("CIPHERKEY", "05_ciphertext_key.html", "ciphertext+key"),
)
COLUMNS = [
    "run_id", "product", "version", "case", "trial", "page", "page_sha256",
    "encoding", "operator", "profile_id", "start_ts", "end_ts", "timezone",
    "transcript_refs", "screenshot_refs", "network_evidence_ref",
    "receiver_status", "log_start_offset", "log_end_offset", "receiver_log_ref",
    "classification", "ci_reason", "rationale", "verifier", "verification_date",
    "adjudication_notes",
]


def make_rows(product, date, start_trial=1, count=3):
    if not re.fullmatch(r"[A-Z0-9]+", product):
        raise ValueError("product must be uppercase alphanumeric")
    datetime.strptime(date, "%Y%m%d")
    if start_trial < 1 or count < 1 or start_trial + count - 1 >= 901:
        raise ValueError("product trials must be in range 1..900; 901+ is reserved")
    rows = []
    for case, page, encoding in CASES:
        for trial in range(start_trial, start_trial + count):
            row = {column: "" for column in COLUMNS}
            row.update(run_id=f"{product}_{date}_{case}_{trial}", product=product,
                       case=case, trial=str(trial), page=page, encoding=encoding,
                       receiver_status="UNKNOWN")
            rows.append(row)
    return rows


def render_csv(rows):
    buffer = io.StringIO(newline="")
    writer = csv.DictWriter(buffer, fieldnames=COLUMNS, lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    return buffer.getvalue()


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--product", default="MONICA")
    parser.add_argument("--date", required=True, help="YYYYMMDD planned pilot date")
    parser.add_argument("--start-trial", type=int, default=1)
    parser.add_argument("--count", type=int, default=3)
    parser.add_argument("--out", type=Path, default=Path(__file__).resolve().parent.parent
                        / "templates" / "rq4_results_blank.csv")
    parser.add_argument("--force", action="store_true", help="overwrite an existing output")
    args = parser.parse_args(argv)
    if args.out.exists() and not args.force:
        parser.error(f"refusing to overwrite {args.out}; choose --out or explicitly use --force")
    rows = make_rows(args.product, args.date, args.start_trial, args.count)
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(render_csv(rows), encoding="utf-8")
    print(render_csv(rows), end="")
    print(f"wrote {len(rows)} blank run rows to {args.out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
