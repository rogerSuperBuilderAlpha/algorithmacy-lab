"""Predicting which networks have a lower score in the full search than the cut PyPhi reports (prediction side, no PyPhi call).

Background (full_search_cut, early_stop_rule): PyPhi walks its list of cuts and stops at the first cut that does not count (phi <= 0); it reports the best cut among the cuts it read.
The full search reads every cut. Two networks can disagree only if PyPhi stopped (if it read every cut it IS the full search).
The score of a cut is phi / N, with N the number of links the cut severs (checked on all 19,400 non-zero cut values of the 300 training networks: score = phi / N exactly).
So a reported cut that severs many links has a score close to 0 for a given phi, and a later cut with fewer links and a similar phi has a lower score.

Rule R (a FIT on the 221 stopped networks of full_search_cut part B, the 'training' set; not derived): predict disagreement exactly when N of PyPhi's reported cut >= 2 * N_min(n),
where N_min(n) is the fewest links any cut in the list severs. On the training set: 43 networks predicted to disagree, all 43 did (precision 43/43); 60 networks it called agreeing did disagree; accuracy 161/221 = 72.9% over the stopped networks
(the share of stopped networks that disagree is 103/221 = 46.6%).

Null model E (no fit, a derived baseline): if the scores of the cuts were in a random order, the full-search minimum would sit among the cuts PyPhi did not read with probability 1 - (s+1)/L,
with s the position of the stop and L the length of the list. On the training set it expected 191.1 disagreements among the stopped networks and 103 happened.
"""
import numpy as np

RANDOM_SEED = 20261129
RANDOM_COUNTS = {3: 400, 4: 400, 5: 100}
RING_Q = (0.05, 0.15, 0.30)
RING_SIZES = (3, 4, 5)


def random_cases():
    rng = np.random.default_rng(RANDOM_SEED)
    cases = []
    for n, count in RANDOM_COUNTS.items():
        for i in range(count):
            tpm = rng.uniform(0.02, 0.98, size=(2 ** n, n))
            state = tuple(int(v) for v in rng.integers(0, 2, size=n))
            cases.append(dict(family="random", n=n, i=i, tpm=tpm.round(6).tolist(), state=state))
    return cases


def ring_cases():
    """Ring of n nodes: node i copies node i-1 and is flipped with probability q. Every present state. Not a hub network."""
    cases = []
    for n in RING_SIZES:
        for q in RING_Q:
            tpm = []
            for idx in range(2 ** n):
                past = [(idx >> j) & 1 for j in range(n)]
                tpm.append([(1 - q) if past[(i - 1) % n] else q for i in range(n)])
            for sidx in range(2 ** n):
                state = tuple((sidx >> j) & 1 for j in range(n))
                cases.append(dict(family="ring", n=n, q=q, i=sidx, tpm=tpm, state=state))
    return cases


def n_min(n):
    """Fewest links a cut in PyPhi's list severs: n - 1 (2, 3, 4 for 3, 4, 5 nodes; read off the lists, see gen_predictions.py)."""
    return n - 1


def rule_r(n_reported, nmin):
    return n_reported >= 2 * nmin


def exchangeable_expectation(stop, length):
    return 1 - (stop + 1) / length
