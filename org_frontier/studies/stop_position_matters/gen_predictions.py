"""Writes predictions.json from models.json and the bars below; no PyPhi call. Run from the repo root after fit_models.py."""
import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
from org_frontier.studies.stop_position_matters import gen, laws  # noqa: E402

HERE = Path(__file__).parent
m = json.loads((HERE / "models.json").read_text())
c3 = gen.make_cases(3, laws.SEEDS["test3"], laws.COUNTS["test3"])
c4 = gen.make_cases(4, laws.SEEDS["test4"], laws.COUNTS["test4"])
dig = lambda cs: hashlib.sha256(json.dumps([[c["n"], c["i"], c["tpm"], list(c["state"])] for c in cs], separators=(",", ":")).encode()).hexdigest()
out = dict(
    test3=dict(seed=laws.SEEDS["test3"], count=laws.COUNTS["test3"], sha256=dig(c3)), test4=dict(seed=laws.SEEDS["test4"], count=laws.COUNTS["test4"], sha256=dig(c4)),
    train=m["train"], cv=m["cv"], models=m["models"], score_eps=laws.SCORE_EPS, perm=dict(seed=laws.PERM_SEED, n=laws.N_PERM),
    bars=dict(H1_acc_gain_3=2.0, H1_acc_gain_4=3.0, H2_logloss_gain=0.02, H3_corr=0.9, H3_single_drop_max=1.5, H3_joint_drop_min=2.0, H3_joint_over_single=1.5,
              H4_k1_share_bin_1_2_max=0.30, H4_k1_share_bin_5_8_min=0.50, H5_oracle_vs_B3_points=1.0, H5_oracle_over_A4_points=2.0, H6_ratio_max=0.70, H7_c3_vs_b3_points=1.5, C2_score_drop_min=3.0),
)
(HERE / "predictions.json").write_text(json.dumps(out, indent=1))
print(len(c3), len(c4), out["test3"]["sha256"][:10], out["test4"]["sha256"][:10])
