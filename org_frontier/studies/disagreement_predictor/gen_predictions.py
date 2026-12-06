"""Writes predictions.json from laws.py (no PyPhi call). Run from the repo root."""
import hashlib
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
from org_frontier.studies.disagreement_predictor.laws import RANDOM_COUNTS, RANDOM_SEED, RING_Q, RING_SIZES, n_min, random_cases, ring_cases  # noqa: E402

rc, gc = random_cases(), ring_cases()
digest = hashlib.sha256(json.dumps([[c["family"], c["n"], c["i"], c["tpm"], list(c["state"])] for c in rc + gc], separators=(",", ":")).encode()).hexdigest()
out = dict(
    random_seed=RANDOM_SEED, random_counts={str(k): v for k, v in RANDOM_COUNTS.items()}, ring_sizes=list(RING_SIZES), ring_q=list(RING_Q),
    n_cases=dict(random=len(rc), ring=len(gc)), cases_sha256=digest,
    rule_r="predict disagreement iff N(reported cut) >= 2 * n_min(n), n_min(n) = n - 1",
    n_min={str(n): n_min(n) for n in (3, 4, 5)},
    training=dict(source="full_search_cut part B, 300 networks, 221 stopped", predicted_disagree=43, of_which_disagreed=43, called_agree_but_disagreed=60, called_agree_and_agreed=118, accuracy=161 / 221, disagree_share=103 / 221,
                  null_E_expected=191.1, observed=103),
    bars=dict(H1_precision_random_3_4=0.95, H2_accuracy_random_3_4=0.65, H3_null_overshoot=0.20, H4_precision_random_5=0.90, H5_precision_ring=0.90, H6_share_window=[0.35, 0.60], min_predicted_positive_for_H4_H5=10),
)
(Path(__file__).parent / "predictions.json").write_text(json.dumps(out, indent=1))
print(len(rc), len(gc), digest[:12])
