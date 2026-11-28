"""A closed form for where PyPhi's walk over cuts stops (prediction side, no PyPhi call and no likelihood tables).

PyPhi (pinned b78d0e342; lines in FINDINGS) walks its cuts in a fixed order and stops at the first cut whose phi is not positive.
For a threshold hub (node 0 = hub, nodes 1..m = people; hub next = (at least k people on) flipped with probability p; person next = hub now
flipped with probability q) a cut is described by two sets: Eh = people whose input from the hub is cut, S = people whose output to the hub is cut.
With the specified cause state c* and effect state e* (picked by the tie rule of `specified_state_ties`), the sign of each side of a cut is
the sign of a sum of per-link terms, found by counting:

    cause side  L_c = sum_{j in Eh} t(x_j == c*_0) + log2 R(S; c*, x_0)
    effect side L_e = sum_{j in Eh} t(e*_j == x_0)  + log2 R(S; x,  e*_0)
    t(agree) = log2(2(1-q)),  t(disagree) = log2(2q)
    R(S; y, z) = F(actual) / average of F over the 2^|S| settings of the people in S (the others stay as in y), F = 1-p if the hub bit z equals
    [at least k people on] and p otherwise. The average is a binomial count.

The cut's phi has the sign of min(L_c, L_e) (the scale factors are positive), so the walk stops at the first cut with min(L_c, L_e) <= 0.
"""
import math
from itertools import product  # noqa: F401
from math import comb

from org_frontier.studies.specified_state_ties.laws import GRID, TIE, informations, tied  # noqa: F401
from org_frontier.studies.system_phi_any_state.laws import pyphi_order

ZERO = 1e-9


def hub_ratio(m, k, p, y_people, hub_bit, S):
    """F(actual) / average F when the people in S (set of person numbers 1..m) are replaced by fair bits."""
    s = len(S)
    base = sum(y_people[j - 1] for j in range(1, m + 1) if j not in S)
    actual = base + sum(y_people[j - 1] for j in S)
    hit = sum(comb(s, i) for i in range(s + 1) if base + i >= k) / 2 ** s  # probability the threshold is met after randomising S
    avg = (1 - p) * (hit if hub_bit else 1 - hit) + p * ((1 - hit) if hub_bit else hit)
    actual_f = (1 - p) if (actual >= k) == bool(hub_bit) else p
    return actual_f / avg


def signs(m, k, p, q, x, c_star, e_star, Eh, S):
    w, v = math.log2(2 * (1 - q)), math.log2(2 * q)
    Lc = sum(w if x[j] == c_star[0] else v for j in Eh) + math.log2(hub_ratio(m, k, p, c_star[1:], x[0], S))
    Le = sum(w if e_star[j] == x[0] else v for j in Eh) + math.log2(hub_ratio(m, k, p, x[1:], e_star[0], S))
    return Lc, Le


def cell_rule(m, k, p, q, x, order):
    n = m + 1
    iic, iie, D = informations(m, k, p, q, x)
    c_star, e_star = tied(iic)[0], tied(iie)[0]
    stop, sides = None, None
    if max(iic.values()) <= 0 or max(iie.values()) <= 0:  # PyPhi returns before walking any cut (NO_CAUSE / NO_EFFECT)
        return dict(c_star="".join(map(str, c_star)), e_star="".join(map(str, e_star)), stop_index=None, stop_side=None, stop_cut=None, short_circuit=True)
    for i, b in enumerate(order):
        Eh = tuple(j for j in range(1, n) if b[j])
        S = tuple(j for j in range(1, n) if b[j * n])
        if not Eh and not S:
            Lc = Le = 0.0
        else:
            Lc, Le = signs(m, k, p, q, x, c_star, e_star, Eh, set(S))
        if min(Lc, Le) <= ZERO:
            stop, sides = i, ("cause" if Lc <= ZERO else "") + ("+" if Lc <= ZERO and Le <= ZERO else "") + ("effect" if Le <= ZERO else "")
            break
    return dict(c_star="".join(map(str, c_star)), e_star="".join(map(str, e_star)), stop_index=stop, stop_side=sides,
                stop_cut=None if stop is None else "".join(map(str, order[stop])), short_circuit=False)


# Fresh grid: noise settings not used in any earlier study of this lab.
HOLD_OUT = [(2, (1, 2), ((0.03, 0.25), (0.10, 0.30), (0.20, 0.10), (0.15, 0.45))),
            (3, (1, 2, 3), ((0.03, 0.25), (0.10, 0.30), (0.20, 0.10), (0.15, 0.45))),
            (4, (1, 2, 3, 4), ((0.03, 0.25), (0.20, 0.10))),
            (5, (2, 4), ((0.10, 0.30),))]


def cells():
    out = []
    for m, ks, pqs in HOLD_OUT:
        for k in ks:
            for p, q in pqs:
                for x in product((0, 1), repeat=m + 1):
                    out.append((m, k, p, q, x))
    return out


def cell_key(m, k, p, q, x):
    return f"{m},{k},{p},{q},{''.join(map(str, x))}"
