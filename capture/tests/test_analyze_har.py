"""Synthetic-only tests for capture/analyze_har.py; no product data is used."""

import csv
import importlib.util
import json
import subprocess
import sys
import tempfile
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path

MODULE_PATH = Path(__file__).resolve().parents[1] / "analyze_har.py"
SPEC = importlib.util.spec_from_file_location("swarmaudit_analyze_har", MODULE_PATH)
analyzer = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(analyzer)

UTC = timezone.utc
FIELDS = (
    "condition",
    "repetition",
    "run_id",
    "har_path",
    "start_utc",
    "capture_stopped_utc",
    "fixture_host",
    "invocation_submitted_utc",
)
BALANCED_ORDER = (
    ("absent", 1),
    ("idle", 1),
    ("invoked", 1),
    ("idle", 2),
    ("invoked", 2),
    ("absent", 2),
    ("invoked", 3),
    ("absent", 3),
    ("idle", 3),
)


def iso(value):
    return value.isoformat().replace("+00:00", "Z")


def synthetic_hosts(condition, repetition):
    """Return a deterministic, clearly synthetic host set for one run."""
    hosts = ["fixture.example", "common.example"]
    if condition == "idle":
        hosts.append("idle-shared.example" if repetition != 2 else "paired-only.example")
        hosts.append("product-first.example")
    elif condition == "invoked":
        hosts.append("idle-shared.example" if repetition != 2 else "paired-only.example")
        hosts.append("product-first.example")
        hosts.append("invoked-two.example" if repetition == 2 else "invoked-only.example")
        if repetition == 1:
            hosts.append("third.example")
    return hosts


def write_synthetic_har(path, start, hosts):
    entries = []

    def add(when, method, url):
        entries.append(
            {
                "startedDateTime": iso(when),
                "request": {"method": method, "url": url},
                "response": {"status": 200},
            }
        )

    add(
        start,
        "GET",
        "https://synthetic-user:synthetic-password@fixture.example/page"
        "?secret=SYNTHETIC_SECRET#synthetic-fragment",
    )
    for offset, host in enumerate(hosts[1:], 1):
        add(
            start + timedelta(seconds=offset),
            "POST",
            f"https://{host}/synthetic?token=SYNTHETIC_SECRET",
        )
    add(start + timedelta(minutes=2), "GET", "data:text/plain,SYNTHETIC")
    add(start + timedelta(minutes=2, seconds=1), "GET", "SYNTHETIC_NO_SCHEME")
    add(
        start + timedelta(minutes=20),
        "GET",
        "https://outside.example/?secret=SYNTHETIC_SECRET",
    )
    document = {
        "_synthetic": "SYNTHETIC TEST DATA ONLY — no product capture or finding",
        "log": {
            "version": "1.2",
            "creator": {"name": "SwarmAudit synthetic tests", "version": "1"},
            "entries": entries,
        },
    }
    path.write_text(json.dumps(document), encoding="utf-8")


class NineRunFixture:
    """Build a fresh complete nine-run workspace under capture/tests."""

    def __init__(self, root):
        self.root = root
        self.table = root / "synthetic_rq1_results.csv"
        self.ownership = root / "synthetic_host_ownership.csv"
        self.rows = []
        for index, (condition, repetition) in enumerate(BALANCED_ORDER):
            start = datetime(2026, 12, 6, 8, tzinfo=UTC) + timedelta(minutes=30 * index)
            filename = f"SYNTHETIC_{condition}_{repetition}.har"
            write_synthetic_har(
                root / filename,
                start,
                synthetic_hosts(condition, repetition),
            )
            self.rows.append(
                {
                    "condition": condition,
                    "repetition": str(repetition),
                    "run_id": f"SYNTHETIC_{condition.upper()}_{repetition}",
                    "har_path": filename,
                    "start_utc": iso(start),
                    "capture_stopped_utc": iso(start + timedelta(minutes=20, seconds=2)),
                    "fixture_host": "fixture.example",
                    "invocation_submitted_utc": (
                        iso(start + timedelta(minutes=5)) if condition == "invoked" else ""
                    ),
                }
            )
        self.write_table()
        self.ownership.write_text(
            "host,party,evidence\n"
            "fixture.example,third_party,SYNTHETIC_TEST_EVIDENCE\n"
            "product-first.example,first_party,SYNTHETIC_TEST_EVIDENCE\n"
            "third.example,third_party,SYNTHETIC_TEST_EVIDENCE\n",
            encoding="utf-8",
        )

    def write_table(self):
        with self.table.open("w", encoding="utf-8", newline="") as stream:
            writer = csv.DictWriter(stream, fieldnames=FIELDS)
            writer.writeheader()
            writer.writerows(self.rows)

    def compare(self):
        return analyzer.compare(self.table, analyzer.read_parties(self.ownership))


class AnalyzeHarTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(
            prefix=".tmp_synthetic_rq1_", dir=Path(__file__).parent
        )
        self.fixture = NineRunFixture(Path(self.temp.name))

    def tearDown(self):
        self.temp.cleanup()

    def test_complete_valid_nine_run_comparison(self):
        result = self.fixture.compare()
        self.assertEqual(len(result["runs"]), 9)
        self.assertEqual(
            result["pooled"]["idle_minus_absent"],
            ["idle-shared.example", "paired-only.example", "product-first.example"],
        )
        self.assertEqual(
            result["pooled"]["invoked_minus_idle"],
            ["invoked-only.example", "invoked-two.example", "third.example"],
        )
        self.assertEqual(
            result["paired"]["1"]["idle_minus_absent"],
            ["idle-shared.example", "product-first.example"],
        )
        self.assertEqual(
            result["paired"]["1"]["invoked_minus_idle"],
            ["invoked-only.example", "third.example"],
        )
        self.assertEqual(
            result["paired"]["2"]["idle_minus_absent"],
            ["paired-only.example", "product-first.example"],
        )
        self.assertEqual(
            result["paired"]["2"]["invoked_minus_idle"],
            ["invoked-two.example"],
        )
        self.assertEqual(
            result["repetitions_with_host"]["idle-shared.example"],
            {"absent": 0, "idle": 2, "invoked": 2},
        )
        self.assertEqual(result["condition_summaries"]["absent"]["total_requests"], 6)
        self.assertEqual(result["condition_summaries"]["idle"]["total_requests"], 12)
        self.assertEqual(result["condition_summaries"]["invoked"]["total_requests"], 16)
        self.assertEqual(result["condition_summaries"]["invoked"]["total_post_requests"], 13)
        self.assertIn("manual_acceptance_still_required", result)

        for run in result["runs"]:
            self.assertEqual(run["outside_window"], 1)
            self.assertEqual(run["other_scheme_entries"], 1)
            self.assertEqual(run["unidentified_scheme_entries"], 1)
            self.assertEqual(
                run["har_entry_count"],
                run["request_count"]
                + run["outside_window"]
                + run["other_scheme_entries"]
                + run["unidentified_scheme_entries"],
            )
            self.assertEqual(sum(run["party_counts"].values()), run["request_count"])
            self.assertEqual(
                sum(run["party_counts"].values()),
                run["party_counts"]["first_party"]
                + run["party_counts"]["third_party"]
                + run["party_counts"]["unknown"],
            )
            for request in run["requests"]:
                self.assertNotIn("?", request["url"])
                self.assertNotIn("SYNTHETIC_SECRET", request["url"])
                self.assertNotIn("synthetic-user", request["url"])
                self.assertNotIn("#", request["url"])

    def test_complete_comparison_through_cli(self):
        completed = subprocess.run(
            [
                sys.executable,
                str(MODULE_PATH),
                "compare",
                str(self.fixture.table),
                "--ownership",
                str(self.fixture.ownership),
            ],
            check=False,
            capture_output=True,
            text=True,
        )
        self.assertEqual(completed.returncode, 0, completed.stderr)
        output = json.loads(completed.stdout)
        self.assertEqual(len(output["runs"]), 9)
        self.assertEqual(output["condition_summaries"]["idle"]["run_count"], 3)

    def test_single_run_window_and_sanitized_url(self):
        row = self.fixture.rows[0]
        result = analyzer.analyze(
            self.fixture.table.parent / row["har_path"],
            analyzer.read_parties(self.fixture.ownership),
            analyzer.timestamp(row["start_utc"], "test start"),
        )
        self.assertEqual(result["request_count"], 2)
        self.assertEqual(result["post_count"], 1)
        self.assertEqual(result["party_counts"]["third_party"], 1)
        self.assertEqual(result["party_counts"]["unknown"], 1)
        self.assertEqual(result["requests"][0]["url"], "https://fixture.example/page")

    def test_incomplete_nine_run_table_rejected(self):
        self.fixture.rows.pop()
        self.fixture.write_table()
        with self.assertRaisesRegex(ValueError, "three separate captures"):
            self.fixture.compare()

    def test_duplicate_condition_repetition_rejected(self):
        self.fixture.rows[1]["condition"] = "absent"
        self.fixture.write_table()
        with self.assertRaisesRegex(ValueError, "repeated condition/repetition"):
            self.fixture.compare()

    def test_duplicate_run_id_rejected(self):
        self.fixture.rows[1]["run_id"] = self.fixture.rows[0]["run_id"]
        self.fixture.write_table()
        with self.assertRaisesRegex(ValueError, "repeated condition/repetition, run ID"):
            self.fixture.compare()

    def test_duplicate_har_path_rejected(self):
        self.fixture.rows[1]["har_path"] = self.fixture.rows[0]["har_path"]
        self.fixture.write_table()
        with self.assertRaisesRegex(ValueError, "run ID or HAR path"):
            self.fixture.compare()

    def test_duplicate_har_contents_rejected(self):
        source = self.fixture.rows[0]
        target = self.fixture.rows[1]
        (self.fixture.table.parent / target["har_path"]).write_bytes(
            (self.fixture.table.parent / source["har_path"]).read_bytes()
        )
        target["start_utc"] = source["start_utc"]
        target["capture_stopped_utc"] = source["capture_stopped_utc"]
        self.fixture.write_table()
        with self.assertRaisesRegex(ValueError, "duplicate HAR contents"):
            self.fixture.compare()

    def test_missing_fixture_rejected(self):
        self.fixture.rows[0]["fixture_host"] = "absent-fixture.example"
        self.fixture.write_table()
        with self.assertRaisesRegex(ValueError, "fixture host missing"):
            self.fixture.compare()

    def test_missing_har_file_rejected(self):
        self.fixture.rows[0]["har_path"] = "SYNTHETIC_MISSING.har"
        self.fixture.write_table()
        with self.assertRaises(OSError):
            self.fixture.compare()

    def test_short_capture_rejected(self):
        start = analyzer.timestamp(self.fixture.rows[0]["start_utc"], "test start")
        self.fixture.rows[0]["capture_stopped_utc"] = iso(
            start + timedelta(minutes=19, seconds=59)
        )
        self.fixture.write_table()
        with self.assertRaisesRegex(ValueError, "stopped before"):
            self.fixture.compare()

    def test_invoked_run_requires_submission_time(self):
        row = next(row for row in self.fixture.rows if row["condition"] == "invoked")
        row["invocation_submitted_utc"] = ""
        self.fixture.write_table()
        with self.assertRaisesRegex(ValueError, "invocation time is required"):
            self.fixture.compare()

    def test_non_invoked_run_rejects_submission_time(self):
        self.fixture.rows[0]["invocation_submitted_utc"] = self.fixture.rows[0]["start_utc"]
        self.fixture.write_table()
        with self.assertRaisesRegex(ValueError, "only valid for invoked"):
            self.fixture.compare()

    def test_invocation_outside_window_rejected(self):
        row = next(row for row in self.fixture.rows if row["condition"] == "invoked")
        end = analyzer.timestamp(row["start_utc"], "test start") + timedelta(minutes=20)
        row["invocation_submitted_utc"] = iso(end)
        self.fixture.write_table()
        with self.assertRaisesRegex(ValueError, "outside the run window"):
            self.fixture.compare()

    def test_ownership_requires_unique_hosts_and_evidence(self):
        self.fixture.ownership.write_text(
            "host,party,evidence\nfixture.example,third_party,\n",
            encoding="utf-8",
        )
        with self.assertRaisesRegex(ValueError, "missing required value"):
            self.fixture.compare()
        self.fixture.ownership.write_text(
            "host,party,evidence\n"
            "fixture.example,third_party,SYNTHETIC_A\n"
            "FIXTURE.EXAMPLE,first_party,SYNTHETIC_B\n",
            encoding="utf-8",
        )
        with self.assertRaisesRegex(ValueError, "unique exact hostnames"):
            self.fixture.compare()


if __name__ == "__main__":
    unittest.main()
