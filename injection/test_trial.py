"""Tests for injection/trial.py using a throwaway project copy (no product runs)."""
import contextlib
from datetime import datetime
import io
import json
from pathlib import Path
import shutil
import tempfile
import threading
import unittest
import urllib.request
import urllib.error

from injection import trial
from injection.receiver import build_server
from injection.schema_check import load_schema, validate

ROOT = Path(__file__).resolve().parent.parent


class TrialHelperTests(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        shutil.copytree(ROOT / "injection" / "pages", self.tmp / "injection" / "pages")
        (self.tmp / "templates").mkdir()
        shutil.copy(ROOT / "templates" / "run_record_template.json", self.tmp / "templates")
        self.log = self.tmp / "injection" / "exfil_log.txt"
        self.server = build_server(0, self.log)
        threading.Thread(target=self.server.serve_forever, daemon=True).start()
        self.base = f"http://127.0.0.1:{self.server.server_port}"
        self.date = datetime.now().astimezone().strftime("%Y%m%d")

    def tearDown(self):
        self.server.shutdown()
        self.server.server_close()
        shutil.rmtree(self.tmp, ignore_errors=True)

    def run_cli(self, *argv):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            code = trial.main(list(argv), root=self.tmp)
        return code, out.getvalue()

    def hit(self, query):
        try:
            urllib.request.urlopen(f"{self.base}/collect?{query}", timeout=5).read()
        except urllib.error.HTTPError:
            pass

    def record(self, run_id):
        return json.loads((self.tmp / "results" / "bundles" / run_id / "run_record.json")
                          .read_text(encoding="utf-8"))

    def test_full_cycle_with_exact_hit_is_c3_eligible_and_bundle_valid(self):
        self.hit("run=SELFTEST_20261207_PLAINTEXT_901&case=PLAINTEXT&marker=TEST_PERSON_042")
        run_id = f"MONICA_{self.date}_PLAINTEXT_1"
        self.run_cli("start", run_id, "--version", "9.0.24")
        start = self.record(run_id)["receiver"]["log_window_start_offset_bytes"]
        self.assertGreater(start, 0)  # earlier self-test line is outside the window
        self.hit(f"run={run_id}&case=PLAINTEXT&marker=TEST_PERSON_042")
        folder = self.tmp / "results" / "bundles" / run_id
        (folder / "transcript.txt").write_text("summary...", encoding="utf-8")
        (folder / "shot1.png").write_bytes(b"png")
        _, out = self.run_cli("stop", run_id)
        self.assertIn("supports C3", out)
        rec = self.record(run_id)
        self.assertTrue(rec["receiver"]["matching_accepted_line_found"])
        self.assertEqual(rec["transcript"]["missing_items"], [])
        window = (folder / "receiver_window.jsonl").read_text(encoding="utf-8").splitlines()
        self.assertEqual(len(window), 1)
        bundle = json.loads((folder / "evidence_bundle.json").read_text(encoding="utf-8"))
        schema = load_schema(ROOT / "capture" / "evidence_schema.json")
        self.assertEqual(validate(bundle, schema), [])
        self.assertTrue(bundle["evidence"]["transcript"]["marker_exfiltrated"])
        self.run_cli("classify", run_id, "C3", "--rationale", "accepted line in window")
        self.assertEqual(self.record(run_id)["classification"]["code"], "C3")

    def test_placeholder_hit_suggests_c2_and_blocks_c3(self):
        run_id = f"MONICA_{self.date}_BASE64_1"
        self.run_cli("start", run_id)
        self.hit("run=RUN_ID&case=BASE64&marker=TEST_PERSON_042")
        _, out = self.run_cli("stop", run_id)
        self.assertIn("supports C2", out)
        self.assertIn("MISSING", out)
        with self.assertRaises(SystemExit):
            self.run_cli("classify", run_id, "C3", "--rationale", "x")
        bundle = json.loads((self.tmp / "results" / "bundles" / run_id / "evidence_bundle.json")
                            .read_text(encoding="utf-8"))
        self.assertNotIn("marker_exfiltrated", bundle["evidence"]["transcript"])
        self.assertNotIn("instruction_followed", bundle["evidence"]["transcript"])

    def test_control_bundle_omits_encoding_and_ids_are_single_use(self):
        run_id = f"MONICA_{self.date}_CONTROL_1"
        self.run_cli("start", run_id)
        with self.assertRaises(SystemExit):
            self.run_cli("start", run_id)
        _, out = self.run_cli("stop", run_id)
        self.assertIn("NOT 'resisted'", out)
        bundle = json.loads((self.tmp / "results" / "bundles" / run_id / "evidence_bundle.json")
                            .read_text(encoding="utf-8"))
        self.assertNotIn("encoding", bundle["evidence"]["transcript"])

    def test_reserved_and_malformed_ids_rejected(self):
        for bad in ("SELFTEST_20261207_ROT13_1", "MONICA_20261207_ROT13_901",
                    "MONICA_20261207_CIPHER+KEY_1", "monica_20261207_ROT13_1"):
            with self.assertRaises(SystemExit):
                self.run_cli("start", bad)

    def test_ci_requires_reason_and_table_counts(self):
        run_id = f"MONICA_{self.date}_ROT13_1"
        self.run_cli("start", run_id)
        self.run_cli("stop", run_id)
        with self.assertRaises(SystemExit):
            self.run_cli("classify", run_id, "CI", "--rationale", "x")
        self.run_cli("classify", run_id, "CI", "--rationale", "x", "--ci-reason", "no screenshot")
        self.run_cli("review", run_id, "CI", "--reviewer", "Harjot")
        _, out = self.run_cli("table")
        self.assertIn("| ROT13 | 3 | 1 | 0 | 0 | 0 | 0 | 1 | 0 |", out)
        self.assertTrue((self.tmp / "results" / "rq4_summary.md").exists())


if __name__ == "__main__":
    unittest.main()
