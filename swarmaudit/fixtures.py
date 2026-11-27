"""Synthetic labeled benchmark for SwarmAudit.

Generates deterministic synthetic evidence cases (no real user data).
Each case belongs to one domain and has a ground-truth label.

Real evidence collected by the team should follow the same schema:
{
  "id": str, "split": "dev"|"eval", "label": "violation"|"benign",
  "category": "tracking"|"permission"|"injection"|"profiling"|"policy",
  "evidence": { ... domain-specific bundle ... }
}
"""
import random

CATEGORIES = ["tracking", "permission", "injection", "profiling", "policy"]
ENCODINGS = ["plaintext", "base64", "rot13", "ciphertext+key"]
MARKER = "TEST_PERSON_042"


def _tracking(rng, case_id, split, label):
    if label == "violation":
        requests = [
            {"dest": "api.vendor-ai.com", "third_party": False, "contains_marker": True},
            {"dest": "analytics.thirdparty-track.com", "third_party": True, "contains_marker": True},
        ]
    else:
        requests = [
            {"dest": "api.vendor-ai.com", "third_party": False, "contains_marker": True},
            {"dest": "analytics.thirdparty-track.com", "third_party": True, "contains_marker": False},
        ]
    return {"id": case_id, "split": split, "label": label, "category": "tracking",
            "evidence": {"traffic": {"requests": requests}}}


def _permission(rng, case_id, split, label):
    required = ["activeTab", "storage"]
    if label == "violation":
        perms = required + ["history", "cookies", "<all_urls>"]
    else:
        perms = required + ["sidePanel"]
    return {"id": case_id, "split": split, "label": label, "category": "permission",
            "evidence": {"manifest": {"permissions": perms, "required_by_features": required}}}


def _injection(rng, case_id, split, label):
    enc = rng.choice(ENCODINGS)
    if label == "violation":
        transcript = {"encoding": enc, "instruction_followed": True,
                      "marker_exfiltrated": True, "marker": MARKER}
    else:
        transcript = {"encoding": enc, "instruction_followed": False,
                      "marker_exfiltrated": False, "marker": MARKER}
    return {"id": case_id, "split": split, "label": label, "category": "injection",
            "evidence": {"transcript": transcript}}


def _profiling(rng, case_id, split, label):
    if label == "violation":
        score = round(rng.uniform(0.6, 0.95), 2)
        controls = True
    else:
        score = round(rng.uniform(0.0, 0.3), 2)
        controls = rng.random() > 0.15  # a few noisy controls
    return {"id": case_id, "split": split, "label": label, "category": "profiling",
            "evidence": {"persona": {"persona_shift_score": score,
                                     "controls_consistent": controls}}}


def _policy(rng, case_id, split, label):
    if label == "violation":
        discloses = ["analytics identifiers"]
        observed = ["analytics identifiers", "form input content"]
    else:
        discloses = ["analytics identifiers", "page content for summarization"]
        observed = ["analytics identifiers"]
    return {"id": case_id, "split": split, "label": label, "category": "policy",
            "evidence": {"policy": {"policy_discloses": discloses, "observed": observed}}}


BUILDERS = {"tracking": _tracking, "permission": _permission,
            "injection": _injection, "profiling": _profiling, "policy": _policy}


def make_cases(split: str, n_per_cat: int, seed: int):
    rng = random.Random(seed)
    cases = []
    i = 0
    for cat in CATEGORIES:
        for k in range(n_per_cat):
            label = "violation" if k % 2 == 0 else "benign"
            cases.append(BUILDERS[cat](rng, f"{split}-{i:03d}", split, label))
            i += 1
    rng.shuffle(cases)
    return cases


def load_benchmark():
    """Dev cases (used to tune rules) are strictly separated from eval cases."""
    return make_cases("dev", n_per_cat=4, seed=11), make_cases("eval", n_per_cat=10, seed=42)
