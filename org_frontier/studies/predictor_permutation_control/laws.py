"""Permutation controls for predictor v2 (`disagreement_predictor_v2`) on a fresh random set. No PyPhi call in this file.

Predictor v2 and its coefficients are FROZEN (imported from the v2 study, not refitted). Rule R from PR #1132 is the positive control.
Scoring population: random networks where PyPhi's walk stopped, the reported cut exists and the reported score is below -1e-9 (so floating-point noise around 0 is excluded).
"""
import numpy as np

from org_frontier.studies.disagreement_predictor_v2 import laws as v2

RANDOM_SEED = 20261204
RANDOM_COUNTS = {3: 500, 4: 500, 5: 150}
SCORE_EPS = 1e-9
PERM_SEED, N_PERM = 11, 10000            # label permutations of the test set (per test)
REFIT_SEEDS = range(5000, 6000)          # 1000 refits of the 4-feature model on training labels permuted with these numpy seeds
IMPORTANCE_SEED, N_IMPORTANCE = 13, 200  # column permutations per feature
PLACEBO_SEED, N_PLACEBO = 17, 200        # placebo copies of the test labels (permuted), each tested at p <= 0.05
features, v2_predict, rule_r, n_min = v2.features, v2.v2_predict, v2.rule_r, v2.n_min


def random_cases():
    rng = np.random.default_rng(RANDOM_SEED)
    cases = []
    for n, count in RANDOM_COUNTS.items():
        for i in range(count):
            tpm = rng.uniform(0.02, 0.98, size=(2 ** n, n))
            state = tuple(int(v) for v in rng.integers(0, 2, size=n))
            cases.append(dict(family="random", n=n, i=i, tpm=tpm.round(6).tolist(), state=state))
    return cases
