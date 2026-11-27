"""Build evidence bundles from .flows captures (one bundle per run).

Usage:  python3 capture/make_bundles.py captures/RUN_ID.flows [...]
Writes capture/bundles/RUN_ID.json. Fields that need a human (label, version)
are left for the operator; only what is in the capture is filled in.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from flows_summary import summarize  # noqa: E402

FIRST_PARTY = {
    "EXTA": ("monica.im", "monica-cdn.im"),
    "EXTB": ("pagegrok.org",),
    "EXTC": ("summate.io", "tecyang.com"),
    "BRWA": ("brave.com", "brave.software"),
}
PRODUCT = {
    "EXTA": "Monica",
    "EXTB": "PageGrok",
    "EXTC": "Summate",
    "BRWA": "Brave Leo",
}
BASELINES = {"BASE_A", "BASE_B"}
SCENARIOS = ("BASE_A", "BASE_B", "SUMMARY", "ASK", "FORM", "SENSITIVE")


def parse_run_id(run_id):
    code = run_id.split("_2026")[0].replace("_", "")
    scenario = next(s for s in SCENARIOS if f"_{s}_" in run_id)
    date = run_id.split("_")[2] if code != run_id.split("_")[0] else run_id.split("_")[1]
    return code, scenario, f"{date[:4]}-{date[4:6]}-{date[6:]}"


def is_first_party(host, domains):
    return any(host == d or host.endswith("." + d) for d in domains)


def build(path, split):
    run_id = Path(path).stem
    code, scenario, date = parse_run_id(run_id)
    summary = summarize(path)
    requests = [
        {"dest": host,
         "third_party": not is_first_party(host, FIRST_PARTY[code]),
         "contains_marker": info["contains_marker"],
         "run_baseline": scenario in BASELINES}
        for host, info in summary["hosts"].items()
    ]
    return {
        "id": run_id,
        "split": split,
        "label": "unlabeled",
        "category": "tracking",
        "evidence": {"traffic": {"requests": requests}},
        "meta": {"product": PRODUCT[code], "version": "", "account_tier": "free",
                 "operator": "Ibtihal", "date": date, "runs": 1},
    }


if __name__ == "__main__":
    out_dir = Path(__file__).parent / "bundles"
    out_dir.mkdir(exist_ok=True)
    for name in sys.argv[1:]:
        bundle = build(name, "dev")
        target = out_dir / f"{bundle['id']}.json"
        target.write_text(json.dumps(bundle, indent=2) + "\n", encoding="utf-8")
        print(target)
