"""Why PyPhi's walk stops at position 0 or 1 in line networks (prediction side, no PyPhi call).

Line network (n nodes, 0 < q < 1/2): node 0 copies itself, node i >= 1 copies node i - 1, each flipped with probability q. Node 0's next state does not depend on nodes 1..n-1.
Position 1 in PyPhi's list of cuts (n >= 3) is the cut of all links from nodes 1..n-1 into node 0 (see `position_one_proof`; the run checks the cut matrix).
Derivation (details in hypotheses.md):
  D1. Node 0's transition probability ignores nodes 1..n-1, so replacing those inputs by fair coins changes nothing: the cut at position 1 leaves the transition probabilities, and so the cause and effect values, unchanged. phi at position 1 is exactly 0 (to floating point). PyPhi's stop test (phi not positive) fires, so the walk stops at position 0 or 1.
  D2. Position 0 severs the links from node 0 to nodes 1..n-1; only the link 0 -> 1 is read by anything. Severing it replaces node 1's input by a fair coin: node 1's factor P(x1 | c0) becomes 1/2.
      On the cause side the specified cause state c* has a hub bit c*_0 and the factor is (1-q) if c*_0 = x1 and q otherwise. So the cut raises the probability of c* (cause value below 0) exactly when c*_0 != x1 and lowers it otherwise.
      c*_0 is the bit that makes node 0's and node 1's present bits most likely: it is x0 when x0 = x1 (then c*_0 = x1, positive, the walk goes on to position 1). When x0 != x1 the two choices tie exactly in likelihood and PyPhi's pick (first of the ties after floating-point comparison) decides; I do not predict that pick.
  So: stop = 1 when x0 = x1; when x0 != x1, stop = 0 exactly when PyPhi's specified cause state has c*_0 != x1 (c*_0 = x0), otherwise 1.
Generalisation: any network in which node 0's column of the transition matrix depends only on node 0 has phi = 0 at position 1.
"""
import numpy as np

SEED = 20261203
LINE_SIZES = (3, 4, 5, 6, 7)
LINE_Q = (0.08, 0.22, 0.37)
INDEP_COUNTS = {3: 150, 4: 150, 5: 150}   # node 0 depends only on node 0
DEP_COUNTS = {3: 150, 4: 150, 5: 150}      # node 0 depends on every node (control)
HUB_P_HALF = ((2, 1, 0.5, 0.2), (3, 2, 0.5, 0.2), (4, 3, 0.5, 0.2))  # (m, k, p, q): hub ignores its people: control


def _past(idx, n):
    return [(idx >> j) & 1 for j in range(n)]


def line_tpm(n, q):
    return [[(1 - q) if _past(idx, n)[max(i - 1, 0)] else q for i in range(n)] for idx in range(2 ** n)]


def line_cells():
    cells = []
    for n in LINE_SIZES:
        for q in LINE_Q:
            for s in range(2 ** n):
                cells.append(dict(kind="line", n=n, q=q, state=tuple((s >> j) & 1 for j in range(n))))
    return cells


def hub_cells():
    cells = []
    for m, k, p, q in HUB_P_HALF:
        n = m + 1
        for s in range(2 ** n):
            cells.append(dict(kind="hub_half", n=n, m=m, k=k, p=p, q=q, state=tuple((s >> j) & 1 for j in range(n))))
    return cells


def hub_tpm(m, k, p, q):
    n = m + 1
    tpm = []
    for idx in range(2 ** n):
        past = _past(idx, n)
        t = int(sum(past[1:]) >= k)
        tpm.append([(1 - p) if t else p] + [(1 - q) if past[0] else q for _ in range(m)])
    return tpm


def random_cells():
    rng = np.random.default_rng(SEED)
    cells = []
    for kind, counts in (("indep", INDEP_COUNTS), ("dep", DEP_COUNTS)):
        for n, count in counts.items():
            for i in range(count):
                tpm = rng.uniform(0.02, 0.98, size=(2 ** n, n))
                if kind == "indep":  # node 0's column depends on node 0 only
                    a = rng.uniform(0.02, 0.98, size=2)
                    tpm[:, 0] = [a[_past(idx, n)[0]] for idx in range(2 ** n)]
                state = tuple(int(v) for v in rng.integers(0, 2, size=n))
                cells.append(dict(kind=kind, n=n, i=i, tpm=tpm.round(6).tolist(), state=state))
    return cells
