"""Writes predictions.json from models.json (fit_models.py) and the bars below; no PyPhi call. Run from the repo root after fit_models.py."""
import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
from org_frontier.studies.three_node_recall import gen_data, laws  # noqa: E402

HERE = Path(__file__).parent
models = json.loads((HERE / "models.json").read_text())
cases = gen_data.make_cases(laws.TEST_SEED, laws.TEST_COUNT)
digest = hashlib.sha256(json.dumps([[c["i"], c["tpm"], list(c["state"])] for c in cases], separators=(",", ":")).encode()).hexdigest()
out = dict(
    train=dict(seed=laws.TRAIN_SEED, count=laws.TRAIN_COUNT, **models["train"]), test=dict(seed=laws.TEST_SEED, count=laws.TEST_COUNT, cases_sha256=digest),
    thresh=laws.THRESH, score_eps=laws.SCORE_EPS, models=dict(M1=models["M1"], M2=models["M2"]), cv=models["cv"],
    m0="predictor v2 unchanged (disagreement_predictor_v2/laws.py)",
    permutation=dict(perm_seed=laws.PERM_SEED, n_perm=laws.N_PERM, placebo_seed=laws.PLACEBO_SEED, n_placebo=laws.N_PLACEBO),
    bars=dict(H1_recall=0.75, H1_precision=0.70, H2_recall_margin_points=8.0, H3_accuracy_cost_max_points=2.0, H4_m2_vs_m1_accuracy_max_points=1.5, H5_m0_recall_max=0.70,
              H6_max_perms_at_least=10, C2_m0_max_perms_at_least=10, C3_placebo_rejections_min=2, C3_placebo_rejections_max=20),
)
(HERE / "predictions.json").write_text(json.dumps(out, indent=1))
print(len(cases), digest[:12])
