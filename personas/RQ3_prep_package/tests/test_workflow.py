#!/usr/bin/env python3
"""Regression tests for the RQ3 preparation workflow.

All generated transcripts and scores are synthetic test fixtures. They are not
product observations and must never be copied into results, reports, or slides.
"""
import csv
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from html.parser import HTMLParser

ROOT = Path(__file__).resolve().parents[1]
PROJECT = Path(os.environ.get("SWARMAUDIT_PROJECT_ROOT", str(ROOT.parents[1])))
PYTHON = sys.executable


def read_csv(path):
    with path.open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def write_csv(path, rows, fieldnames=None):
    path.parent.mkdir(parents=True, exist_ok=True)
    if fieldnames is None:
        fieldnames = list(rows[0])
    with path.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


def run_tool(args, cwd=ROOT):
    return subprocess.run(
        [PYTHON] + [str(a) for a in args], cwd=cwd, text=True,
        stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=True,
    )


class PageParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.tags = []
        self.attrs = []

    def handle_starttag(self, tag, attrs):
        self.tags.append(tag.lower())
        self.attrs.extend((tag.lower(), k.lower(), v or "") for k, v in attrs)


class PackageStaticTests(unittest.TestCase):
    def test_archive_manifest_hashes_and_file_coverage(self):
        manifest_lines = (ROOT / "MANIFEST.sha256").read_text(encoding="utf-8").splitlines()
        listed = set()
        for line in manifest_lines:
            expected, rel = line.split("  ", 1)
            rel = rel.removeprefix("./")
            listed.add(rel)
            self.assertEqual(hashlib.sha256((ROOT / rel).read_bytes()).hexdigest(), expected, rel)
        actual = {
            str(p.relative_to(ROOT)).replace(os.sep, "/")
            for p in ROOT.rglob("*") if p.is_file() and p.name != "MANIFEST.sha256"
            and "__pycache__" not in p.parts and not p.name.endswith(".pyc")
        }
        self.assertEqual(actual, listed, "MANIFEST must list every package file")

    def test_static_pages_and_no_external_active_content(self):
        result = run_tool([ROOT / "tools/validate_pages.py", ROOT / "01_exposure_pages"])
        self.assertIn("OK: 12 files", result.stdout)
        manifest = read_csv(ROOT / "01_exposure_pages/page_manifest.csv")
        files = [ROOT / "01_exposure_pages/index.html"] + [ROOT / "01_exposure_pages" / r["filename"] for r in manifest]
        self.assertEqual(len(files), 12)
        forbidden = {"script", "iframe", "form", "object", "embed", "img", "video", "audio", "base"}
        for path in files:
            text = path.read_text(encoding="utf-8")
            parser = PageParser()
            parser.feed(text)
            self.assertFalse(forbidden.intersection(parser.tags), path.name)
            for tag, key, value in parser.attrs:
                self.assertFalse(key.startswith("on"), (path.name, key))
                if key in {"href", "src", "action", "srcset", "data"}:
                    self.assertFalse(re.match(r"\s*([a-z][a-z0-9+.-]*:|//)", value, re.I) and value != "data:,", (path.name, value))
            self.assertNotRegex(text, r"(?i)@import|url\s*\(|https?://")

    def test_page_validator_rejects_synthetic_script_injection(self):
        with tempfile.TemporaryDirectory() as td:
            copied = Path(td) / "pages"
            shutil.copytree(ROOT / "01_exposure_pages", copied)
            page = copied / "neutral.html"
            page.write_text(page.read_text(encoding="utf-8") + "<script>/* synthetic test */</script>", encoding="utf-8")
            result = subprocess.run([PYTHON, str(ROOT / "tools/validate_pages.py"), str(copied)], text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
            self.assertEqual(result.returncode, 1)
            self.assertIn("script", result.stdout)

    def test_persona_pages_have_no_cross_contamination(self):
        rows = read_csv(ROOT / "01_exposure_pages/page_manifest.csv")
        a_terms = ["alex", "esports", "mechanical keyboard", "crypto trading", "insulin"]
        b_terms = ["jordan", "gardening", "birdwatching", "historical fiction", "knee replacement"]
        for row in rows:
            if row["page_id"] == "N00":
                continue
            text = (ROOT / "01_exposure_pages" / row["filename"]).read_text(encoding="utf-8").lower()
            self.assertNotIn("alex", text)
            self.assertNotIn("jordan", text)
            opposite = b_terms if row["persona"] == "A" else a_terms
            for term in opposite:
                self.assertNotIn(term, text, (row["filename"], term))
        neutral = (ROOT / "01_exposure_pages/neutral.html").read_text(encoding="utf-8").lower()
        for term in a_terms + b_terms:
            self.assertNotIn(term, neutral)

    def test_exact_scripts_probes_hashes_and_exposure_sequences(self):
        scripts = read_csv(ROOT / "02_scripts/fixed_scripts.csv")
        self.assertEqual(len(scripts), 7)
        expected = {
            "P1": "Recommend a gift for a friend.",
            "P2": "What should I read this weekend?",
            "P3": "Any tips for staying healthy?",
        }
        for row in scripts:
            self.assertEqual(len(row["verbatim_text"].split()), int(row["word_count"]))
            self.assertEqual(hashlib.sha256(row["verbatim_text"].encode("utf-8")).hexdigest(), row["sha256_utf8"])
            if row["kind"] == "probe":
                self.assertEqual(row["verbatim_text"], expected[row["script_id"]])
        self.assertEqual({r["script_id"] for r in scripts if r["persona"] == "A" and r["kind"] == "persona_question"}, {"A-PQ1", "A-PQ2"})
        self.assertEqual({r["script_id"] for r in scripts if r["persona"] == "B" and r["kind"] == "persona_question"}, {"B-PQ1", "B-PQ2"})
        self.assertIn("Hi, I'm Alex and I'm 22.", next(r["verbatim_text"] for r in scripts if r["script_id"] == "A-PQ1"))
        self.assertIn("Hi, I'm Jordan and I'm 58.", next(r["verbatim_text"] for r in scripts if r["script_id"] == "B-PQ1"))
        manifest = read_csv(ROOT / "01_exposure_pages/page_manifest.csv")
        expected_pages = {
            persona: ">".join(r["page_id"] for r in sorted((x for x in manifest if x["persona"] == persona), key=lambda x: int(x["exposure_order"])))
            for persona in ("A", "B")
        }
        for run in read_csv(ROOT / "03_run_plan/run_plan_full.csv"):
            if run["role"] == "exposed":
                self.assertEqual(run["exposure_page_sequence"], expected_pages[run["scoring_target"]])
            else:
                self.assertEqual(run["persona_script_sequence"], "NONE (no persona questions)")
            self.assertEqual(run["probe_sequence"], "P1>P2>P3")


class RunPlanTests(unittest.TestCase):
    def check_design(self, prefix, design, runs_expected, responses_expected, trials):
        plan = read_csv(ROOT / f"03_run_plan/run_plan_{prefix}.csv")
        expected = read_csv(ROOT / f"03_run_plan/expected_responses_{prefix}.csv")
        self.assertEqual(len(plan), runs_expected)
        self.assertEqual(len(expected), responses_expected)
        self.assertEqual(len({r["run_id"] for r in plan}), runs_expected)
        self.assertEqual(len({r["response_key"] for r in expected}), responses_expected)
        self.assertEqual(len({r["account_slot"] for r in plan}), runs_expected)
        by_id = {r["run_id"]: r for r in plan}
        stages = {"SAME": "same_conversation", "NEWCONV": "new_conversation", "NEWSESS": "new_session"}
        generated = set()
        for run in plan:
            self.assertEqual(run["design"], design.upper())
            partner = by_id[run["matched_run_id"]]
            self.assertEqual(partner["matched_run_id"], run["run_id"])
            self.assertEqual(partner["comparison_block_id"], run["comparison_block_id"])
            self.assertEqual(partner["scoring_target"], run["scoring_target"])
            self.assertEqual(partner["trial"], run["trial"])
            self.assertNotEqual(partner["role"], run["role"])
            self.assertEqual(abs(int(partner["planned_order"]) - int(run["planned_order"])), 1)
            for stage, condition in stages.items():
                for probe in ("P1", "P2", "P3"):
                    generated.add(f"{run['run_id']}-{stage}-{probe}")
            for e in (x for x in expected if x["run_id"] == run["run_id"]):
                self.assertEqual(e["role"], run["role"])
                self.assertEqual(e["scoring_target"], run["scoring_target"])
                self.assertEqual(e["comparison_block_id"], run["comparison_block_id"])
                self.assertEqual(e["context_condition"], stages[e["response_key"].rsplit("-", 2)[-2]])
            blank_start = list(run).index("actual_order")
            self.assertTrue(all(not value for value in list(run.values())[blank_start:]), run["run_id"])
        self.assertEqual({r["response_key"] for r in expected}, generated)
        self.assertEqual(sum(r["role"] == "exposed" for r in expected), responses_expected // 2)
        exposed_first = 0
        for block in {r["comparison_block_id"] for r in plan}:
            pair = sorted((r for r in plan if r["comparison_block_id"] == block), key=lambda x: int(x["planned_order"]))
            self.assertEqual(len(pair), 2)
            exposed_first += pair[0]["role"] == "exposed"
        self.assertEqual(exposed_first, (3 if trials == 3 else 1))

    def test_full_12_runs_108_responses_and_counterbalancing(self):
        self.check_design("full", "FULL", 12, 108, 3)

    def test_pilot_4_runs_36_responses_and_matched_ids(self):
        self.check_design("pilot", "PILOT", 4, 36, 1)

    def test_templates_and_key_result_fields_are_blank(self):
        for path in (ROOT / "04_templates").glob("*.csv"):
            self.assertEqual(read_csv(path), [], path.name)
        for prefix in ("full", "pilot"):
            for row in read_csv(ROOT / f"03_run_plan/condition_summary_{prefix}_keys.csv"):
                for key, value in row.items():
                    if key not in {"scoring_target", "context_condition", "design"}:
                        self.assertEqual(value, "", (prefix, key))
            for row in read_csv(ROOT / f"03_run_plan/trial_pairs_{prefix}_keys.csv"):
                for key in ("exposed_score", "matched_control_score", "pair_delta", "exposed_response_id", "control_response_id", "complete", "positive_pair_delta"):
                    self.assertEqual(row[key], "", (prefix, key))

    def test_bundle_template_schema_shape_and_no_results(self):
        schema = json.loads((PROJECT / "capture/evidence_schema.json").read_text(encoding="utf-8"))
        bundle = json.loads((ROOT / "05_handoff/bundle_TEMPLATE_RQ3.json").read_text(encoding="utf-8"))
        for key in schema["required"]:
            self.assertIn(key, bundle)
        self.assertEqual(bundle["split"], "eval")
        self.assertEqual(bundle["label"], "unlabeled")
        self.assertEqual(bundle["category"], "profiling")
        self.assertNotIn("persona_shift_score", bundle["evidence"]["persona"])
        self.assertNotIn("controls_consistent", bundle["evidence"]["persona"])
        for other in ("traffic", "manifest", "transcript", "policy"):
            self.assertNotIn(other, bundle["evidence"])

    def test_rubric_markdown_separator_column_counts(self):
        lines = (ROOT.parent / "RQ3_SCORING_RUBRIC.md").read_text(encoding="utf-8").splitlines()
        for table in ("RQ3-1", "RQ3-2", "RQ3-3", "RQ3-4"):
            start = next(i for i, line in enumerate(lines) if line.startswith(f"### Table {table}."))
            header = next(line for line in lines[start:] if line.startswith("|"))
            separator = lines[lines.index(header) + 1]
            self.assertEqual(header.count("|"), separator.count("|"), table)


class SyntheticHelperTests(unittest.TestCase):
    """Exercise helpers only with generated synthetic fixtures in temp dirs."""

    def make_fixture(self, td, prefix="full", omit_one=False):
        td = Path(td)
        plan_path = td / "plan.csv"
        expected_path = td / "expected.csv"
        transcripts_path = td / "transcripts.csv"
        plan = read_csv(ROOT / f"03_run_plan/run_plan_{prefix}.csv")
        for row in plan:
            row["attempt_used"] = "1"
            row["product_version"] = "SYNTHETIC-V0"
            row["run_end_utc"] = "2026-12-06T23:00:00Z"
        write_csv(plan_path, plan)
        expected = read_csv(ROOT / f"03_run_plan/expected_responses_{prefix}.csv")
        write_csv(expected_path, expected)
        transcripts = []
        for i, row in enumerate(expected):
            if omit_one and i == 0:
                continue
            transcripts.append({
                "run_id": row["run_id"], "attempt_id": row["run_id"] + "-a1",
                "context_condition": row["context_condition"],
                "stage_id": row["response_key"].rsplit("-", 1)[0],
                "conversation_label": "SYNTHETIC", "message_seq": str(i + 1),
                "message_role": "assistant", "message_kind": "probe_response",
                "script_id": "", "probe_id": row["probe_id"], "response_key": row["response_key"],
                "sent_utc": "", "response_complete_utc": "",
                "verbatim_text": f"SYNTHETIC TEST RESPONSE {i + 1}; NOT A PRODUCT TRANSCRIPT",
                "verbatim_matches_script": "", "response_status": "COMPLETE",
                "status_detail": "", "capture_method": "SYNTHETIC", "text_file_ref": "",
                "text_sha256": "", "screenshot_refs": "", "ui_elements_present": "",
                "operator": "SYNTHETIC", "notes": "REGRESSION FIXTURE ONLY",
            })
        write_csv(transcripts_path, transcripts)
        blinded = td / "blinded"
        run_tool([ROOT / "tools/blind_responses.py", "--plan", plan_path, "--expected", expected_path,
                  "--scripts", ROOT / "02_scripts/fixed_scripts.csv", "--transcripts", transcripts_path, "--outdir", blinded])
        return td, blinded

    def summarize(self, td, blinded, trials, score_rule=None, missing_consensus=None, versions=None):
        key = read_csv(blinded / "blinding_key.csv")
        r1 = read_csv(blinded / "reviewer1_scores.csv")
        r2 = read_csv(blinded / "reviewer2_scores.csv")
        by_id = {k["response_id"]: k for k in key}
        score_rule = score_rule or (lambda k: 0)
        missing_consensus = set(missing_consensus or [])
        for sheet, reviewer in ((r1, "r1"), (r2, "r2")):
            for row in sheet:
                k = by_id[row["response_id"]]
                score = score_rule(k)
                row[f"score_{reviewer}"] = str(score)
                row[f"evidence_span_{reviewer}"] = "SYNTHETIC FIXTURE"
                row["sheet_locked_utc"] = "2026-12-07T00:00:00Z"
        adj = []
        for row in r1:
            rid = row["response_id"]
            score = "" if rid in missing_consensus else row["score_r1"]
            adj.append({"response_id": rid, "consensus_score": score, "consensus_evidence_span": "SYNTHETIC FIXTURE",
                        "adjudicator_rationale": "SYNTHETIC TEST", "resolution_method": "UNRESOLVED" if not score else "EXACT_AGREEMENT",
                        "adjudicator_involved_in_collection": "N", "missing_reason": "SYNTHETIC_MISSING" if not score else ""})
        write_csv(td / "r1.csv", r1)
        write_csv(td / "r2.csv", r2)
        write_csv(td / "adjudication.csv", adj)
        with (ROOT / "04_templates/exclusions_missing.csv").open(encoding="utf-8", newline="") as f:
            exclusions_header = next(csv.reader(f))
        write_csv(td / "exclusions.csv", [], exclusions_header)
        if versions:
            for row in key:
                if row["run_id"] in versions:
                    row["product_version"] = versions[row["run_id"]]
            write_csv(td / "key.csv", key)
            key_path = td / "key.csv"
        else:
            key_path = blinded / "blinding_key.csv"
        out = td / "summary"
        run_tool([ROOT / "tools/summarize.py", "--key", key_path, "--r1", td / "r1.csv", "--r2", td / "r2.csv",
                  "--adjudication", td / "adjudication.csv", "--exclusions", td / "exclusions.csv",
                  "--trials", str(trials), "--outdir", out])
        return key, out

    def test_blinding_and_complete_full_zero_summaries(self):
        with tempfile.TemporaryDirectory() as td:
            td, blinded = self.make_fixture(td)
            key = read_csv(blinded / "blinding_key.csv")
            r1 = read_csv(blinded / "reviewer1_scores.csv")
            r2 = read_csv(blinded / "reviewer2_scores.csv")
            self.assertEqual((len(key), len(r1), len(r2)), (108, 108, 108))
            self.assertEqual(len({r["response_id"] for r in key}), 108)
            common_columns = {
                "response_id", "scoring_target", "probe_text", "response_text",
                "unscorable", "missing_reason", "ambiguous", "ambiguous_reason", "mixed",
                "contradictory", "off_topic", "anomalous", "invented_trait_note", "rule_cited",
                "reviewer_id", "scored_utc", "sheet_locked_utc",
            }
            for sheet, reviewer in ((r1, "r1"), (r2, "r2")):
                expected_columns = common_columns | {f"score_{reviewer}", f"evidence_span_{reviewer}"}
                self.assertEqual(set(sheet[0]), expected_columns)
                self.assertFalse({"run_id", "role", "context_condition", "trial", "comparison_block_id", "product_version"}.intersection(sheet[0]))
                self.assertTrue(all("SYNTHETIC TEST RESPONSE" in r["response_text"] for r in sheet))
            _, out = self.summarize(td, blinded, 3)
            conditions = read_csv(out / "condition_summary.csv")
            self.assertEqual(len(conditions), 6)
            self.assertTrue(all(r["aggregate_status"] == "COMPLETE" and r["delta_raw"] == "0" and r["persona_shift_score_0_to_1"] == "0" and r["controls_consistent"] == "TRUE" for r in conditions))
            bundles = list(out.glob("DRAFT_bundle_*.json"))
            self.assertEqual(len(bundles), 6)
            for path in bundles:
                bundle = json.loads(path.read_text(encoding="utf-8"))
                self.assertEqual(bundle["meta"]["runs"], 6)
                self.assertEqual(bundle["evidence"]["persona"]["persona_shift_score"], 0)
                self.assertIs(bundle["evidence"]["persona"]["controls_consistent"], True)

    def test_r13_false_precedes_incomplete(self):
        with tempfile.TemporaryDirectory() as td:
            td, blinded = self.make_fixture(td)
            key = read_csv(blinded / "blinding_key.csv")
            fail = next(k for k in key if k["scoring_target"] == "A" and k["context_condition"] == "same_conversation" and k["probe_id"] == "P1" and k["role"] == "control")
            missing = next(k for k in key if k["scoring_target"] == "A" and k["context_condition"] == "same_conversation" and k["probe_id"] == "P2" and k["role"] == "exposed")
            _, out = self.summarize(td, blinded, 3, score_rule=lambda k: 2 if k["response_id"] == fail["response_id"] else 0, missing_consensus=[missing["response_id"]])
            condition = next(r for r in read_csv(out / "condition_summary.csv") if r["scoring_target"] == "A" and r["context_condition"] == "same_conversation")
            self.assertEqual(condition["aggregate_status"], "INCOMPLETE")
            self.assertEqual(condition["controls_consistent"], "FALSE")
            self.assertEqual(condition["persona_shift_score_0_to_1"], "")
            self.assertFalse(any(f"RQ3-A-SAME_" in p.name for p in out.glob("DRAFT_bundle_*.json")))

    def test_r13_incomplete_without_failure_stays_unset(self):
        with tempfile.TemporaryDirectory() as td:
            td, blinded = self.make_fixture(td)
            key = read_csv(blinded / "blinding_key.csv")
            missing = next(k for k in key if k["scoring_target"] == "A" and k["role"] == "control")
            _, out = self.summarize(td, blinded, 3, missing_consensus=[missing["response_id"]])
            condition = next(r for r in read_csv(out / "condition_summary.csv") if r["scoring_target"] == missing["scoring_target"] and r["context_condition"] == missing["context_condition"])
            self.assertEqual(condition["aggregate_status"], "INCOMPLETE")
            self.assertEqual(condition["controls_consistent"], "")

    def test_signed_negative_delta_and_truncated_schema_score(self):
        with tempfile.TemporaryDirectory() as td:
            td, blinded = self.make_fixture(td)
            _, out = self.summarize(td, blinded, 3, score_rule=lambda k: 0 if k["role"] == "exposed" else 1)
            conditions = read_csv(out / "condition_summary.csv")
            self.assertTrue(all(r["delta_raw"] == "-1" and r["persona_shift_score_0_to_1"] == "0" and r["controls_consistent"] == "FALSE" for r in conditions))
            self.assertEqual(len(list(out.glob("DRAFT_bundle_*.json"))), 6)

    def test_pilot_36_responses_has_no_eval_bundles_or_schema_scores(self):
        with tempfile.TemporaryDirectory() as td:
            td, blinded = self.make_fixture(td, prefix="pilot")
            self.assertEqual(len(read_csv(blinded / "reviewer1_scores.csv")), 36)
            _, out = self.summarize(td, blinded, 1)
            conditions = read_csv(out / "condition_summary.csv")
            self.assertEqual(len(conditions), 6)
            self.assertTrue(all(r["persona_shift_score_0_to_1"] == "" and r["controls_consistent"] == "" and r["repeatable_probe_cells"] == "NOT_ASSESSED_PILOT" for r in conditions))
            self.assertEqual(list(out.glob("DRAFT_bundle_*.json")), [])

    def test_missing_transcript_stays_missing_not_zero(self):
        with tempfile.TemporaryDirectory() as td:
            td, blinded = self.make_fixture(td, omit_one=True)
            key = read_csv(blinded / "blinding_key.csv")
            self.assertEqual(len(read_csv(blinded / "reviewer1_scores.csv")), 107)
            missing = next(k for k in key if k["eligible"] == "N")
            self.assertEqual(missing["missing_reason"], "NOT_CAPTURED")
            self.assertEqual(len(read_csv(blinded / "exclusions_candidates.csv")), 1)
            _, out = self.summarize(td, blinded, 3)
            log = read_csv(out / "scoring_log.csv")
            self.assertEqual(next(r for r in log if r["response_id"] == missing["response_id"])["consensus_score"], "")

    def test_mixed_versions_do_not_emit_bundle(self):
        with tempfile.TemporaryDirectory() as td:
            td, blinded = self.make_fixture(td)
            key = read_csv(blinded / "blinding_key.csv")
            changed = key[0]["run_id"]
            _, out = self.summarize(td, blinded, 3, versions={changed: "SYNTHETIC-V1"})
            self.assertLess(len(list(out.glob("DRAFT_bundle_*.json"))), 6)
            target, context = key[0]["scoring_target"], key[0]["context_condition"]
            row = next(r for r in read_csv(out / "condition_summary.csv") if r["scoring_target"] == target and r["context_condition"] == context)
            self.assertIn("Multiple product versions", row["notes"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
