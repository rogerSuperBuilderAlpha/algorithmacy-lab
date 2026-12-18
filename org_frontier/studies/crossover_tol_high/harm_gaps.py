"""crossover_tol_high: for each harmed row of results.json, the true root's own zero-pole distance (delta), not the smallest distance over all pairs.

python -m org_frontier.studies.crossover_tol_high.harm_gaps
For each harmed (pair, hub) and Pade: the numerator root nearest to delta_c = 1 - 2 eta_c, and the distance from that root to the nearest real denominator root in (0, 0.8].
"""

import json
from pathlib import Path

from org_frontier.studies.crossover_tol_high import expand as X
from org_frontier.studies.crossover_tol_high import pairs as P
from org_frontier.studies.crossover_tol_high.lib import RULES, lone_x
from org_frontier.studies.crossover_tol_high.study import ORDER, TAUS, TOL_E, err, pairsU, zeros_poles

HERE = Path(__file__).parent


def main():
    pairsU()  # registers the rules
    rows = json.loads(HERE.joinpath("results", "results.json").read_text())["harm_rows"]
    seen = set()
    for r in rows:
        (wa, qa), (wb, qb) = RULES[r["na"]], RULES[r["nb"]]
        xa, xb = lone_x(len(wa), r["ia"], 0), lone_x(len(wb), r["ib"], 0)
        ga, gb = X.series(wa, qa, r["s0"], xa, r["ia"], 1, ORDER), X.series(wb, qb, r["s0"], xb, r["ib"], 1, ORDER)
        a = [gb[k] - ga[k] for k in range(1, ORDER + 1)]
        dc = 1 - 2 * r["ec"]
        for pk, (L, M) in (("t44", (4, 4)), ("t55", (5, 5))):
            hs = [i for i in range(1, len(TAUS)) if err(r, f"{pk}_0") <= TOL_E and err(r, f"{pk}_{i}") > TOL_E]
            if not hs:
                continue
            zs, ps = zeros_poles(a, L, M)
            z = min(zs, key=lambda v: abs(v - dc))
            d = min(abs(z - p) for p in ps)
            key = (pk, r["s0"], round(r["ec"], 4))
            if key in seen:
                continue
            seen.add(key)
            print(f"{pk[1:]} hub {r['s0']} eta_c {r['ec']:.4f} (delta_c {dc:.4f}): true root {z:.5f}, nearest pole {d:.2e} away; harmed at tau {[TAUS[i] for i in hs]}")


if __name__ == "__main__":
    main()
