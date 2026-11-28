"""A full-search variant of the system analysis, against PyPhi's reported cut (prediction side, no PyPhi call).

PyPhi (pinned b78d0e342; lines in FINDINGS) walks its cuts in order and stops at the first cut whose phi is not positive, then reports the best cut
it has seen. The FULL-SEARCH variant evaluates every cut and reports the smallest (normalized phi, -phi), the rule PyPhi states for the minimum.
For a threshold hub `system_phi_any_state/laws.py` already gives every cut's value from the link rule; this file computes both answers for the same
specified states (picked by the tie rule of `specified_state_ties`) and says where they differ.
"""
from itertools import product

from org_frontier.studies.specified_state_ties.laws import GRID, TIE, cell_key, cells, informations, le_key, tied  # noqa: F401
from org_frontier.studies.system_phi_any_state.laws import link_values, pyphi_order


def predict(m, k, p, q, x, order):
    n = m + 1
    iic, iie, D = informations(m, k, p, q, x)
    c_star, e_star = tied(iic)[0], tied(iie)[0]
    out = dict(c_star="".join(map(str, c_star)), e_star="".join(map(str, e_star)))
    rows, stop = [], None
    for i, bits in enumerate(order):
        Eh = tuple(j for j in range(1, n) if bits[j])
        S = tuple(j for j in range(1, n) if bits[j * n])
        cv, ev = (0.0, 0.0) if not Eh and not S else link_values(m, k, p, q, x, c_star, e_star, D, Eh, S)
        phi = min(cv, ev)
        rows.append((phi / sum(bits), phi, bits))
        if stop is None and phi <= TIE:
            stop = i

    def pick(rs):
        low = min(r[0] for r in rs)
        near = [r for r in rs if r[0] - low <= TIE]
        top = max(r[1] for r in near)
        return low, top, ["".join(map(str, r[2])) for r in near if top - r[1] <= TIE]

    flow, ftop, fcut = pick(rows)
    rlow, rtop, rcut = pick(rows if stop is None else rows[: stop + 1])
    out.update(full_score=flow, full_phi=ftop, full_cuts=fcut, pyphi_score=rlow, pyphi_phi=rtop, pyphi_cuts=rcut, stop_index=stop,
               differs=rlow - flow > 1e-9, phi_differs=abs(rtop - ftop) > 1e-9,
               zero_trap=abs(rtop) <= 1e-9 and ftop < -1e-9)
    return out


# Random networks (structure-only predictions, see hypotheses.md R1-R4)
RANDOM_SEED = 20261128
RANDOM_COUNTS = {3: 200, 4: 100}


def random_cases():
    """(n, index, tpm rows as nested lists of P(node on) per node for each of 2^n past states in PyPhi state-by-node order, present state)."""
    import numpy as np
    rng = np.random.default_rng(RANDOM_SEED)
    cases = []
    for n, count in RANDOM_COUNTS.items():
        for i in range(count):
            tpm = rng.uniform(0.02, 0.98, size=(2 ** n, n))
            state = tuple(int(v) for v in rng.integers(0, 2, size=n))
            cases.append(dict(n=n, i=i, tpm=tpm.round(6).tolist(), state=state))
    return cases
