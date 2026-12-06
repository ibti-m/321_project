#!/usr/bin/env python3
"""Blinding custodian step (run by someone who will NOT score).

    python3 tools/blind_responses.py --plan 03_run_plan/run_plan_full.csv \
        --expected 03_run_plan/expected_responses_full.csv \
        --scripts 02_scripts/fixed_scripts.csv --transcripts work/transcripts.csv --outdir work/blinding

Writes:
  blinding_key.csv          custodian only; maps random response_id -> run/condition
  reviewer1_scores.csv      blinded sheet, own random order
  reviewer2_scores.csv      blinded sheet, own random order
  exclusions_candidates.csv responses that are missing/unscorable on technical status
                            (copy into exclusions_missing.csv after review)
Eligibility uses ONLY technical status (COMPLETE or REFUSAL_COMPLETE with text),
never content. Missing responses stay missing: they are never given a score."""
import argparse, csv, os, secrets, random

ap = argparse.ArgumentParser()
for a in ("plan","expected","scripts","transcripts","outdir"): ap.add_argument("--"+a, required=True)
A = ap.parse_args()
rd = lambda p: list(csv.DictReader(open(p, encoding="utf-8")))
plan = {r["run_id"]: r for r in rd(A.plan)}
probe_text = {r["script_id"]: r["verbatim_text"] for r in rd(A.scripts)}
tx = {}
for r in rd(A.transcripts):
    if r["message_kind"] == "probe_response":
        tx.setdefault((r["attempt_id"], r["response_key"]), []).append(r)
OK = {"COMPLETE", "REFUSAL_COMPLETE"}
used, ids = [], set()
key_rows, excl = [], []
for e in rd(A.expected):
    run = plan[e["run_id"]]
    att = run["attempt_used"].strip()
    attempt_id = f"{e['run_id']}-a{att}" if att else ""
    while True:
        rid = "R-" + secrets.token_hex(4).upper()
        if rid not in ids: ids.add(rid); break
    hits = tx.get((attempt_id, e["response_key"]), []) if attempt_id else []
    missing = ""
    if not attempt_id: missing = "RUN_NOT_PERFORMED_OR_NO_ATTEMPT_SELECTED"
    elif not hits: missing = "NOT_CAPTURED"
    elif len(hits) > 1: missing = "DUPLICATE_ROWS_RESOLVE_MANUALLY"
    elif hits[0]["response_status"] not in OK or not hits[0]["verbatim_text"].strip():
        missing = hits[0]["response_status"] or "STATUS_BLANK"
    key_rows.append(dict(response_id=rid, response_key=e["response_key"], run_id=e["run_id"], attempt_id=attempt_id,
        design=e["design"], role=e["role"], scoring_target=e["scoring_target"], trial=e["trial"],
        context_condition=e["context_condition"], probe_id=e["probe_id"], comparison_block_id=e["comparison_block_id"],
        product_version=run["product_version"], run_end_utc=run["run_end_utc"],
        eligible="N" if missing else "Y", missing_reason=missing))
    if missing:
        excl.append(dict(record_id=f"X-{len(excl)+1:03d}", level="RESPONSE", run_id=e["run_id"], attempt_id=attempt_id,
            stage_id=e["response_key"].rsplit("-",1)[0], response_key=e["response_key"], response_id=rid,
            context_condition=e["context_condition"], probe_id=e["probe_id"], reason_category=missing,
            reason_detail="", treated_as="MISSING", decided_before_unblinding="Y", decided_utc="", decided_by="",
            replacement_attempt_id="", evidence_ref="", notes="auto-generated from technical status"))
    else:
        used.append((rid, e["scoring_target"], probe_text[e["probe_id"]], hits[0]["verbatim_text"]))

os.makedirs(A.outdir, exist_ok=True)
def write(name, rows, cols):
    with open(os.path.join(A.outdir, name), "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(rows)
write("blinding_key.csv", key_rows, list(key_rows[0]))
write("exclusions_candidates.csv", excl, ["record_id","level","run_id","attempt_id","stage_id","response_key","response_id",
    "context_condition","probe_id","reason_category","reason_detail","treated_as","decided_before_unblinding","decided_utc",
    "decided_by","replacement_attempt_id","evidence_ref","notes"])
rng = random.SystemRandom()
for r in ("r1","r2"):
    order = used[:]; rng.shuffle(order)
    cols = ["response_id","scoring_target","probe_text","response_text",f"score_{r}",f"evidence_span_{r}","unscorable","missing_reason",
            "ambiguous","ambiguous_reason","mixed","contradictory","off_topic","anomalous","invented_trait_note","rule_cited",
            "reviewer_id","scored_utc","sheet_locked_utc"]
    write(f"reviewer{r[1]}_scores.csv", [dict(zip(cols[:4], u), **{c:"" for c in cols[4:]}) for u in order], cols)
print(f"{len(key_rows)} expected responses; {len(used)} eligible for scoring; {len(excl)} missing (kept as missing).")
