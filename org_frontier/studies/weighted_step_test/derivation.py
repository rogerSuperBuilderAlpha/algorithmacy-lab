"""Step position of a weighted quota rule from its transition table (no fitting): the least-pivotal-party generalization.

With the party-state column of S, g(x) = P(S' = 1 | parties in state x) read from the table (it does not depend on eps):
in the all-parties-on state the cheapest single-party output cut is the party i whose removal changes S' least, i.e. the largest g(all minus i).
The minimum-information partition switches from that cut to the tie class holding the full partition where
2(1-eps) = g(all) / g' with g' = (g(all) + g(all minus i)) / 2, so  eps_ones = g(all minus i) / (g(all) + g(all minus i)).
All-parties-off is the bit-flip dual: h(x) = 1 - g(x), eps_zeros = h(one party on, best i) / (h(none) + h(one party on, best i)).
For equal weights this reduces to step_from_tables.derivation (MAJ4/MAJ5 predictions confirmed prospectively); for weighted rules it
reproduces the first up-step of R3/R4 but did not reproduce R3's second one, so the zeros prediction here is exploratory.
"""
import os
import sys
from pathlib import Path

os.environ.setdefault("PYPHI_WELCOME_OFF", "true")
ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

from org_frontier.probes.weighted_quorum.input_noise.probe_input_noise import input_tpm  # noqa: E402
from org_frontier.probes.weighted_quorum.probe_weighted_quorum import table_of  # noqa: E402


def g_of(w, q, eta):
    n = len(w)
    t = input_tpm(table_of(w, q), n, eta)
    return {x: float(t[x << 1, 0]) for x in range(2 ** n)}


def least_pivotal(w, q, eta, cls):
    """party indices (0-based) whose single-party cut is cheapest in the all-on (ones) or all-off (zeros) state."""
    n = len(w)
    g = g_of(w, q, eta)
    if cls == "ones":
        v = [g[(2 ** n - 1) ^ (1 << i)] for i in range(n)]
    else:
        v = [1 - g[1 << i] for i in range(n)]
    m = max(v)
    return [i for i in range(n) if abs(v[i] - m) < 1e-12]


def step(w, q, eta, cls):
    n = len(w)
    g = g_of(w, q, eta)
    if cls == "ones":
        top, gm = g[2 ** n - 1], max(g[(2 ** n - 1) ^ (1 << i)] for i in range(n))
    else:
        top, gm = 1 - g[0], max(1 - g[1 << i] for i in range(n))
    return gm / (top + gm)


if __name__ == "__main__":
    for w, q, eta, cls in ((( 2, 1, 1, 1), 3, 0.15, "ones"), ((2, 1, 1, 1), 4, 0.30, "ones"), ((2, 2, 1, 1), 4, 0.15, "ones"), ((3, 1, 1, 1), 4, 0.30, "ones")):
        print(w, q, eta, cls, f"{step(w, q, eta, cls):.7f}", least_pivotal(w, q, eta, cls))
