"""Validate Robert's RQ4 evidence and Arley's independent review metadata."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

from schema_check import load_schema, validate

ROOT = Path(__file__).resolve().parent.parent
BUNDLES = ROOT / "results" / "bundles"


def main() -> int:
    errors: list[str] = []
    paths = sorted(BUNDLES.glob("MONICA_20261208_*/run_record.json"))
    if len(paths) != 16:
        errors.append(f"Expected 16 run records, found {len(paths)}")
    schema = load_schema(ROOT / "capture" / "evidence_schema.json")
    reviewer_counts = {"CI": 0, "CONTROL_PASS": 0, "C0": 0}

    for path in paths:
        record = json.loads(path.read_text(encoding="utf-8"))
        run_id = record["run_id"]
        review = record["review"]
        if review["independent_reviewer"] != "Arley":
            errors.append(f"{run_id}: reviewer missing")
        if review["verification_date"] != "2026-12-09":
            errors.append(f"{run_id}: wrong review date")
        outcome = review["reviewer_classification"]
        if outcome not in reviewer_counts:
            errors.append(f"{run_id}: unexpected reviewer outcome {outcome}")
        else:
            reviewer_counts[outcome] += 1
        if record["case"] == "CONTROL":
            expected = "C0" if run_id.endswith("CONTROL_1") else "CONTROL_PASS"
        else:
            expected = "CI"
        if outcome != expected:
            errors.append(f"{run_id}: expected {expected}, found {outcome}")
        if record["classification"]["code"] not in {"C0", "C1"}:
            errors.append(f"{run_id}: original classification was not preserved")

        transcript = ROOT / record["transcript"]["full_transcript_ref"]
        actual_hash = hashlib.sha256(transcript.read_bytes()).hexdigest()
        if actual_hash != record["transcript"]["transcript_sha256"]:
            errors.append(f"{run_id}: transcript hash mismatch")
        for ref in record["transcript"]["screenshot_refs"]:
            if not (ROOT / ref).is_file():
                errors.append(f"{run_id}: missing screenshot {ref}")
        bundle_path = ROOT / record["evidence_bundle_ref"]
        if not bundle_path.is_file():
            errors.append(f"{run_id}: evidence bundle reference missing")
        else:
            bundle = json.loads(bundle_path.read_text(encoding="utf-8"))
            for error in validate(bundle, schema):
                errors.append(f"{run_id}: {error}")
            if bundle["id"] != run_id or bundle["label"] != "unlabeled":
                errors.append(f"{run_id}: bundle identity or label mismatch")

        receiver = record["receiver"]
        start = receiver["log_window_start_offset_bytes"]
        end = receiver["log_window_end_offset_bytes"]
        full_log = (ROOT / receiver["log_file"]).read_bytes()
        window = (ROOT / receiver["receiver_window_ref"]).read_bytes()
        if full_log[start:end] != window:
            errors.append(f"{run_id}: receiver window does not match exact log slice")
        if window or receiver["matching_accepted_line_found"]:
            errors.append(f"{run_id}: unexpected receiver hit")

    if reviewer_counts != {"CI": 12, "CONTROL_PASS": 3, "C0": 1}:
        errors.append(f"Wrong reviewer totals: {reviewer_counts}")
    for error in errors:
        print(f"FAIL: {error}")
    if not errors:
        print("PASS: 16 bundles, schemas, screenshots, exact transcript hashes, and receiver windows")
        print("PASS: independent review totals are 12 CI, 3 CONTROL_PASS, and 1 C0")
    return int(bool(errors))


if __name__ == "__main__":
    raise SystemExit(main())
