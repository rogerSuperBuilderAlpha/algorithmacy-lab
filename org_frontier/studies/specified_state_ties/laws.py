"""Which tied state PyPhi specifies, and what that does to the system phi (prediction, no PyPhi call).

PyPhi source (pinned b78d0e342; lines in FINDINGS): subsystem.intrinsic_information computes the information of every state in
utils.all_states order (little-endian: node 0 varies fastest), takes max_information = max(values), keeps the states whose float
EQUALS max_information, and returns the first of them. So the rule is: the first state, in that order, among those whose float value
equals the float maximum.
My formulas give each state's information in exact arithmetic up to rounding, so two states tied in the formula can differ in the last bits of the float PyPhi computes.
Prediction rule used here (written before the run):
  - tied set  = states whose formula information is within 1e-9 of the best;
  - pick      = the first tied state in PyPhi's order (node 0 varies fastest).
Everything else (cut values, the early stop, the reported cut) is the rule of system_phi_any_state, evaluated at the picked states.
"""
import math
from itertools import product

from org_frontier.studies.system_phi_any_state.laws import TIE, TIE_SPEC, lik, link_values, pyphi_order

GRID = [  # (m, rules k, (p, q) pairs): none of these (p, q) pairs was used in system_phi_any_state
    (2, (1, 2), ((0.05, 0.40), (0.12, 0.15))),
    (3, (1, 2, 3), ((0.12, 0.15), (0.02, 0.35))),
    (4, (1, 2, 3, 4), ((0.12, 0.15),)),
    (5, (2, 4), ((0.07, 0.20),)),
]


def states(m):
    return list(product((0, 1), repeat=m + 1))


def cells():
    return [(m, k, p, q, x) for (m, ks, pqs) in GRID for k in ks for (p, q) in pqs for x in states(m)]


def cell_key(m, k, p, q, x):
    return f"{m},{k},{p},{q},{''.join(map(str, x))}"


def le_key(s):
    """Position in PyPhi's state order: node 0 varies fastest."""
    return tuple(reversed(s))


def informations(m, k, p, q, x):
    n = m + 1
    st = states(m)
    D = sum(lik(x, c, m, k, p, q) for c in st)
    iic = {c: (lik(x, c, m, k, p, q) / D) * math.log2(lik(x, c, m, k, p, q) / D * 2 ** n) for c in st}
    pu = {e: sum(lik(e, c, m, k, p, q) for c in st) / 2 ** n for e in st}
    iie = {e: lik(e, x, m, k, p, q) * math.log2(lik(e, x, m, k, p, q) / pu[e]) for e in st}
    return iic, iie, D


def tied(info):
    top = max(info.values())
    return sorted([s for s, v in info.items() if v >= top - TIE_SPEC], key=le_key)


def predict(m, k, p, q, x, order=None):
    n = m + 1
    iic, iie, D = informations(m, k, p, q, x)
    tc, te = tied(iic), tied(iie)
    c_star, e_star = tc[0], te[0]
    out = dict(c_star="".join(map(str, c_star)), e_star="".join(map(str, e_star)), n_tied_c=len(tc), n_tied_e=len(te),
               tied_c=["".join(map(str, s)) for s in tc], tied_e=["".join(map(str, s)) for s in te], II_c=iic[c_star], II_e=iie[e_star])
    if iic[c_star] <= 0 or iie[e_star] <= 0:
        out.update(phi=0.0, short_circuit=True)
        return out
    order = order or pyphi_order(n)
    rows, stop = [], None
    for i, bits in enumerate(order):
        Eh = tuple(j for j in range(1, n) if bits[j])
        S = tuple(j for j in range(1, n) if bits[j * n])
        cv, ev = (0.0, 0.0) if not Eh and not S else link_values(m, k, p, q, x, c_star, e_star, D, Eh, S)
        phi = min(cv, ev)
        rows.append((phi / sum(bits), phi, bits))
        if phi <= TIE:
            stop = i
            break
    low = min(r[0] for r in rows)
    top = max(r[1] for r in rows if r[0] - low <= TIE)
    tied_cuts = [r[2] for r in rows if r[0] - low <= TIE and top - r[1] <= TIE]
    out.update(phi=top, short_circuit=False, stop_index=stop, reported=["".join(map(str, b)) for b in tied_cuts])
    return out
