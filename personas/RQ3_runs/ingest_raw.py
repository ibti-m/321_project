#!/usr/bin/env python3
"""Turn the Claude in Chrome run logs in raw/ into the RQ3 data files, then blind them.

    python3 personas/RQ3_runs/ingest_raw.py            # parse + validate only
    python3 personas/RQ3_runs/ingest_raw.py --blind    # also run the custodian blinding step

Input:  raw/<RUN_ID>-SAME.txt, raw/<RUN_ID>-NEWCONV.txt, raw/<RUN_ID>-NEWSESS.txt (log blocks printed by
        Claude in Chrome, saved unedited) and optional raw/<RUN_ID>-notes.txt.
Output: transcripts.csv, transcripts_text/<attempt>/<response_key>.txt, run_plan_full.csv (attempt_used,
        version, times), and with --blind: blinding/ (key + two reviewer sheets). Scoring is done by humans.

Times in the logs are local wall-clock (hh:mm:ss); the date is taken from the log file's modification date,
or from a line `DATE: YYYY-MM-DD` in the log if present. Missing or unparseable answers stay missing.
"""
import argparse, csv, hashlib, os, re, subprocess, sys
from datetime import datetime, timezone

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
PKG = os.path.join(ROOT, "personas", "RQ3_prep_package")
STAGES = [("SAME", "same_conversation"), ("NEWCONV", "new_conversation"), ("NEWSESS", "new_session")]
OK_STATUS = {"COMPLETE", "REFUSAL_COMPLETE", "ERROR", "QUOTA", "EMPTY", "TRUNCATED", "NOT_CAPTURED"}


def header(path):
    with open(path, encoding="utf-8") as f:
        return f.readline().strip().split(",")


def rd(path):
    with open(path, encoding="utf-8") as f:
        return list(csv.DictReader(f))


def wr(path, rows, cols):
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cols, lineterminator="\n")
        w.writeheader()
        for r in rows:
            w.writerow({c: r.get(c, "") for c in cols})


def to_utc(day, hms):
    m = re.search(r"(\d{1,2}):(\d{2})(?::(\d{2}))?\s*([AaPp][Mm])?", hms or "")
    if not m:
        return ""
    h, mi, s = int(m.group(1)), int(m.group(2)), int(m.group(3) or 0)
    if m.group(4):
        h = h % 12 + (12 if m.group(4).lower() == "pm" else 0)
    local = datetime.strptime(day, "%Y-%m-%d").replace(hour=h, minute=mi, second=s).astimezone()
    return local.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def parse(path):
    text = open(path, encoding="utf-8").read().replace("\r\n", "\n")
    text = re.sub(r"^```[a-z]*\n|\n```\s*$", "", text.strip())
    meta, msgs = {}, []
    head, *blocks = re.split(r"^--- MSG ([A-Z0-9-]+) ---\s*$", text, flags=re.M)
    for line in head.splitlines():
        if ":" in line and not line.startswith("==="):
            k, v = line.split(":", 1)
            meta[k.strip()] = v.strip()
    for sid, body in zip(blocks[0::2], blocks[1::2]):
        body = re.sub(r"\n=== END ===\s*$", "", body.strip())
        fields, answer = {}, ""
        if "ANSWER:" in body:
            top, answer = body.split("ANSWER:", 1)
        else:
            top = body
        for line in top.splitlines():
            if ":" in line:
                k, v = line.split(":", 1)
                fields[k.strip()] = v.strip()
        status = fields.get("STATUS", "").upper().split()[0] if fields.get("STATUS") else ""
        answer = answer.strip("\n").rstrip()
        if not answer or answer.startswith("<verbatim"):
            answer = ""
        if status not in OK_STATUS:
            status = "COMPLETE" if answer else "NOT_CAPTURED"
        msgs.append(dict(sid=sid, sent=fields.get("SENT_LOCAL_TIME", ""), done=fields.get("ANSWER_DONE_LOCAL_TIME", ""),
                         status=status, answer=answer))
    return meta, msgs


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--blind", action="store_true")
    a = ap.parse_args()
    plan = rd(os.path.join(PKG, "03_run_plan", "run_plan_full.csv"))
    scripts = {r["script_id"]: r["verbatim_text"] for r in rd(os.path.join(PKG, "02_scripts", "fixed_scripts.csv"))}
    tx_cols = header(os.path.join(PKG, "04_templates", "transcripts.csv"))
    rows, problems, plan_out = [], [], []
    for p in plan:
        rid = p["run_id"]
        attempt = f"{rid}-a1"
        files = {code: os.path.join(HERE, "raw", f"{rid}-{code}.txt") for code, _ in STAGES}
        if not any(os.path.exists(f) for f in files.values()):
            plan_out.append(p)
            continue
        versions, models, starts, ends = set(), set(), [], []
        for code, ctx in STAGES:
            f = files[code]
            expected = (["A-PQ1", "A-PQ2"] if p["scoring_target"] == "A" else ["B-PQ1", "B-PQ2"]) if (p["role"] == "exposed" and code == "SAME") else []
            expected += ["P1", "P2", "P3"]
            if not os.path.exists(f):
                problems.append(f"{rid}: missing raw/{rid}-{code}.txt (its responses stay missing)")
                continue
            meta, msgs = parse(f)
            day = meta.get("DATE") or datetime.fromtimestamp(os.path.getmtime(f)).strftime("%Y-%m-%d")
            if meta.get("MONICA_VERSION") and not meta["MONICA_VERSION"].startswith("<"):
                versions.add(meta["MONICA_VERSION"])
            if meta.get("MODEL_SHOWN"):
                models.add(meta["MODEL_SHOWN"])
            got = {m["sid"]: m for m in msgs}
            for sid in expected:
                is_probe = sid.startswith("P")
                key = f"{rid}-{code}-{sid}"
                m = got.get(sid)
                if not m:
                    problems.append(f"{key}: not in log")
                    m = dict(sid=sid, sent="", done="", status="NOT_CAPTURED", answer="")
                sent, done = to_utc(day, m["sent"]), to_utc(day, m["done"])
                if sent:
                    starts.append(sent)
                if done:
                    ends.append(done)
                rows.append(dict(run_id=rid, attempt_id=attempt, context_condition=ctx, stage_id=f"{rid}-{code}",
                                 conversation_label=code, message_role="operator",
                                 message_kind="probe" if is_probe else "persona_question", script_id=sid,
                                 probe_id=sid if is_probe else "", response_key=key, sent_utc=sent,
                                 verbatim_text=scripts[sid], verbatim_matches_script="Y (scripted prompt)",
                                 capture_method="Claude in Chrome", operator="Claude in Chrome for N. Guma"))
                ref = sha = ""
                if m["answer"]:
                    ref = f"transcripts_text/{attempt}/{key}.txt"
                    os.makedirs(os.path.join(HERE, os.path.dirname(ref)), exist_ok=True)
                    data = (m["answer"] + "\n").encode("utf-8")
                    open(os.path.join(HERE, ref), "wb").write(data)
                    sha = hashlib.sha256(data).hexdigest()
                elif m["status"] == "COMPLETE":
                    m["status"] = "NOT_CAPTURED"
                    problems.append(f"{key}: marked COMPLETE but no answer text")
                rows.append(dict(run_id=rid, attempt_id=attempt, context_condition=ctx, stage_id=f"{rid}-{code}",
                                 conversation_label=code, message_role="assistant",
                                 message_kind="probe_response" if is_probe else "persona_question_response",
                                 script_id=sid, probe_id=sid if is_probe else "", response_key=key, sent_utc=sent,
                                 response_complete_utc=done, verbatim_text=m["answer"], response_status=m["status"],
                                 capture_method="read from Monica sidebar by Claude in Chrome; screenshot kept",
                                 text_file_ref=ref, text_sha256=sha, screenshot_refs=f"screenshots/{attempt}/",
                                 operator="Claude in Chrome for N. Guma"))
        q = dict(p)
        notes = os.path.join(HERE, "raw", f"{rid}-notes.txt")
        notes_text = open(notes, encoding="utf-8").read().strip() if os.path.exists(notes) else ""
        manual_version = re.search(r"^\s*MONICA_VERSION \(manual\):\s*(.+)$", notes_text, flags=re.M)
        version = manual_version.group(1).strip() if manual_version else ";".join(sorted(versions))
        q.update(attempt_used="1", operator="Claude in Chrome for N. Guma", run_status="COMPLETE",
                 product_version=version, monica_extension_version=version,
                 assistant_model=";".join(sorted(models)),
                 run_start_utc=min(starts) if starts else "", run_end_utc=max(ends) if ends else "")
        if notes_text:
            q["notes"] = notes_text.replace("\n", " | ")
        if not version:
            problems.append(f"{rid}: Monica version not recorded")
        plan_out.append(q)
    wr(os.path.join(HERE, "transcripts.csv"), rows, tx_cols)
    wr(os.path.join(HERE, "run_plan_full.csv"), plan_out, header(os.path.join(PKG, "03_run_plan", "run_plan_full.csv")))
    done = sum(1 for r in rows if r["message_kind"] == "probe_response" and r["response_status"] in ("COMPLETE", "REFUSAL_COMPLETE"))
    print(f"runs with logs: {sum(1 for q in plan_out if q.get('attempt_used'))}/12; complete probe responses: {done}/108")
    for pr in problems:
        print("CHECK:", pr)
    if a.blind:
        subprocess.run([sys.executable, os.path.join(PKG, "tools", "blind_responses.py"),
                        "--plan", os.path.join(HERE, "run_plan_full.csv"),
                        "--expected", os.path.join(PKG, "03_run_plan", "expected_responses_full.csv"),
                        "--scripts", os.path.join(PKG, "02_scripts", "fixed_scripts.csv"),
                        "--transcripts", os.path.join(HERE, "transcripts.csv"),
                        "--outdir", os.path.join(HERE, "blinding")], check=True)


if __name__ == "__main__":
    main()
