"""Writes predictions.json from laws.py (no PyPhi call). Run from the repo root."""
import hashlib
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
from org_frontier.studies.disagreement_predictor_v2 import laws  # noqa: E402

rc, sc = laws.random_cases(), laws.structured_cases()
digest = hashlib.sha256(json.dumps([[c["family"], c["n"], c["i"], c["tpm"], list(c["state"])] for c in rc + sc], separators=(",", ":")).encode()).hexdigest()
out = dict(
    random_seed=laws.RANDOM_SEED, random_counts={str(k): v for k, v in laws.RANDOM_COUNTS.items()},
    n_cases=dict(random=len(rc), structured=len(sc), parity_hub=sum(c["family"] == "parity_hub" for c in sc), line=sum(c["family"] == "line" for c in sc), pairs=sum(c["family"] == "pairs" for c in sc)),
    cases_sha256=digest,
    v2=dict(intercept=laws.INTERCEPT, coef=list(laws.COEF), features="x1 = stop/n_cuts, x2 = N_reported/(n-1), x3 = log10(-reported score), x4 = log10(stop+1); predict disagree iff intercept + coef.x > 0",
            fit="fit_v2.py on the 677 stopped random networks of disagreement_predictor (PR #1132): train accuracy 0.7326, 10-fold CV 0.7267"),
    shuffled=dict(intercept=laws.SHUF_INTERCEPT, coef=list(laws.SHUF_COEF)),
    bars=dict(H1_accuracy_random_3_4=0.68, H2_margin_over_R=0.03, H3_recall=0.55, H3_precision=0.70, H4_accuracy_random_4=0.65, H4_accuracy_random_5=0.60, H4_min_stopped_5=40,
              H5_margin_over_majority=0.10, H6_accuracy_structured=0.60, H6_min_stopped_structured=30, C2_shuffled_accuracy_max=0.60),
)
(Path(__file__).parent / "predictions.json").write_text(json.dumps(out, indent=1))
print(len(rc), len(sc), digest[:12])
