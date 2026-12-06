"""Why the walk never stops at position 1: a closed form for the value of the cut that severs only the people-to-hub links.

Model: node 0 is the hub, nodes 1..m are people. Hub next = [at least k people on] flipped with probability p; person next = hub now flipped
with probability q; 0 < p, q < 1/2 and 1 <= k <= m. Position 1 in PyPhi's list of cuts (n = m + 1 >= 3) cuts every people-to-hub link and nothing else.
Derivation (details in hypotheses.md):
  * The cause state c* maximises P(x | c). The people enter the hub factor only through t(c) = [at least k people on], and 1-p > p, so t(c*) = x0.
    The hub bit c*_0 sits only in the people's factors, so c*_0 is the majority value among the people's bits in x (tied if the people split evenly).
  * The effect state e* is (t(x), x0, ..., x0): every person copies x0, and the hub bit is t(x), because p < 1-p and the hub term log2(P/P_unconstrained) is >= 0 for t(x) and < 0 for the other value.
  * With all people-to-hub links cut, the hub factor is replaced by its average over fair people bits. So the cause side of cut 1 is
    r * log2((1-p) / (p + (1-2p) f(x0))) and the effect side Pe * log2((1-p) / (p + (1-2p) f(t(x)))), with f(b) = P(at least k of m fair bits on is b),
    r = P(x | c*) / D, Pe = (1-p)(1-q)^m. Both logs are > 0 whenever 0 < f < 1, so the cut has positive phi and cannot stop the walk.
"""
from itertools import product
from math import comb, log2

ZERO = 1e-9


def f_on(m, k):
    """P(at least k of m fair bits are on)."""
    return sum(comb(m, i) for i in range(k, m + 1)) / 2 ** m


def f_of(m, k, bit):
    return f_on(m, k) if bit else 1 - f_on(m, k)


def predict(m, k, p, q, x):
    x0, ppl = x[0], x[1:]
    a1 = sum(ppl)
    a0 = m - a1
    t_x = int(a1 >= k)
    maj = max(a1, a0)
    n_on = sum(comb(m, i) for i in range(k, m + 1))
    n_x0 = n_on if x0 else 2 ** m - n_on  # number of people settings whose threshold bit equals x0
    D = ((1 - q) ** a1 * q ** a0 + (1 - q) ** a0 * q ** a1) * (n_x0 * (1 - p) + (2 ** m - n_x0) * p)
    P_c = (1 - p) * (1 - q) ** maj * q ** (m - maj)
    r = P_c / D
    Hc = log2((1 - p) / (p + (1 - 2 * p) * f_of(m, k, x0)))
    He = log2((1 - p) / (p + (1 - 2 * p) * f_of(m, k, t_x)))
    Pe = (1 - p) * (1 - q) ** m
    cv, ev = r * Hc, Pe * He
    majority = sorted({1, 0} if a1 == a0 else {int(a1 > a0)})
    return dict(e_star="".join(map(str, (t_x,) + (x0,) * m)), c0_majority=majority, cause_value=cv, effect_value=ev, phi1=min(cv, ev), positive=min(cv, ev) > ZERO)


# Hold-out grid (noise settings chosen to include values close to 1/2 and close to 0)
HOLD_OUT = [(2, (1, 2), ((0.01, 0.05), (0.25, 0.20), (0.40, 0.35), (0.49, 0.49))),
            (3, (1, 2, 3), ((0.01, 0.05), (0.25, 0.20), (0.40, 0.35), (0.49, 0.49))),
            (4, (1, 2, 3, 4), ((0.01, 0.05), (0.49, 0.49))),
            (5, (2, 4), ((0.25, 0.20),))]
# Control: p = 1/2 removes the hub's dependence on the people, so the proof's first step has nothing to work with
CONTROL = [(2, (1, 2), ((0.5, 0.20),)), (3, (1, 2, 3), ((0.5, 0.20),))]


def _cells(spec):
    return [(m, k, p, q, x) for m, ks, pqs in spec for k in ks for p, q in pqs for x in product((0, 1), repeat=m + 1)]


def cells():
    return _cells(HOLD_OUT)


def control_cells():
    return _cells(CONTROL)


def cell_key(m, k, p, q, x):
    return f"{m},{k},{p},{q},{''.join(map(str, x))}"
