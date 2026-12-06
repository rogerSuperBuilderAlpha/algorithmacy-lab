"""Step position of an equal-weight quota rule, read off the transition table (no fitting).

For n equal parties and quota q the table column of S gives g_k = P(S' = 1 | k parties on).
In the all-parties-on state the minimum-information partition switches from "cut one party's outputs"
(score p*log2(g_n/g'), g' = (g_n + g_{n-1})/2) to the tie class that contains the full partition
(score n * p*log2(2(1-eps))) where the two one-party cuts score the same: 2(1-eps) = g_n/g'.
So eps_ones = g_{n-1} / (g_n + g_{n-1}).  The all-parties-off state is the bit-flip dual: eps_zeros = (1-g_1) / ((1-g_0) + (1-g_1)).
Both come from the transition table only (the S column, which does not depend on eps).
"""
import os
import sys
from pathlib import Path

os.environ.setdefault("PYPHI_WELCOME_OFF", "true")
ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

from org_frontier.probes.weighted_quorum.input_noise.probe_input_noise import input_tpm  # noqa: E402
from org_frontier.probes.weighted_quorum.probe_weighted_quorum import table_of  # noqa: E402


def g_column(n, q, eta):
    tpm = input_tpm(table_of((1,) * n, q), n, eta)
    return [float(tpm[((1 << k) - 1) << 1, 0]) for k in range(n + 1)]


def step_ones(n, q, eta):
    g = g_column(n, q, eta)
    return g[n - 1] / (g[n] + g[n - 1])


def step_zeros(n, q, eta):
    g = g_column(n, q, eta)
    return (1 - g[1]) / ((1 - g[0]) + (1 - g[1]))


if __name__ == "__main__":
    for n, q, eta in ((3, 2, 0.25), (4, 3, 0.25), (4, 3, 0.30), (5, 3, 0.15), (5, 3, 0.25), (5, 3, 0.30)):
        print(n, q, eta, f"ones {step_ones(n, q, eta):.7f} zeros {step_zeros(n, q, eta):.7f}")
