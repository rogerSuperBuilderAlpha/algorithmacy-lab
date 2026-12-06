"""Writes predictions.json from laws.py (no PyPhi call). Run from the repo root."""
import hashlib
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
from org_frontier.studies.predictor_permutation_control import laws  # noqa: E402

rc = laws.random_cases()
digest = hashlib.sha256(json.dumps([[c["n"], c["i"], c["tpm"], list(c["state"])] for c in rc], separators=(",", ":")).encode()).hexdigest()
out = dict(
    random_seed=laws.RANDOM_SEED, random_counts={str(k): v for k, v in laws.RANDOM_COUNTS.items()}, n_cases=len(rc), cases_sha256=digest,
    v2=dict(intercept=laws.v2.INTERCEPT, coef=list(laws.v2.COEF), note="frozen, imported from disagreement_predictor_v2/laws.py; not refitted"),
    score_eps=laws.SCORE_EPS,
    permutation=dict(label_perm_seed=laws.PERM_SEED, n_label_perms=laws.N_PERM, refit_seeds="5000..5999", n_refits=len(laws.REFIT_SEEDS), importance_seed=laws.IMPORTANCE_SEED,
                     n_importance=laws.N_IMPORTANCE, placebo_seed=laws.PLACEBO_SEED, n_placebo=laws.N_PLACEBO),
    bars=dict(H1_accuracy_random_3_4=0.68, H2_max_perms_at_least_v2=10, H3_min_refits_below_v2=975, H4_accuracy_random_5=0.60, H4_min_stopped_5=40,
              H5_mean_drop_points=2.0, H5_min_features=2, H6_recall=0.55, H6_precision=0.70,
              C2_ruleR_max_perms_at_least=10, C3_placebo_rejections_min=2, C3_placebo_rejections_max=20, C4_refit_mean_min=0.45, C4_refit_mean_max=0.55),
)
(Path(__file__).parent / "predictions.json").write_text(json.dumps(out, indent=1))
print(len(rc), digest[:12])
