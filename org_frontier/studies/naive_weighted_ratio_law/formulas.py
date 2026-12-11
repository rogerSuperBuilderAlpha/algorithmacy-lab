"""Plain-Python predictions for the weighted ratio-law conjecture (no PyPhi). Fixed with hypotheses.md."""

from itertools import product
from math import log2


def p_stay(w, q, eta, x):
    t = 0.0
    for o in product((0, 1), repeat=len(w)):
        p = 1.0
        for xi, oi in zip(x, o):
            p *= (1 - eta) if xi == oi else eta
        if sum(a * b for a, b in zip(w, o)) < q:
            t += p
    return t


def per_voter(w, q, eta):
    """A0 * log2(2 A0 / (A0 + A1_i)) / N for each voter i; N = number of input patterns short of q."""
    n = len(w)
    a0 = p_stay(w, q, eta, (0,) * n)
    N = sum(1 for x in product((0, 1), repeat=n) if sum(a * b for a, b in zip(w, x)) < q)
    out = []
    for i in range(n):
        x = [0] * n
        x[i] = 1
        a1 = p_stay(w, q, eta, tuple(x))
        out.append(a0 * log2(2 * a0 / (a0 + a1)) / N)
    return N, out


def predicted(w, q, eta):
    return min(per_voter(w, q, eta)[1])


CASES = tuple((w, q, e) for w, q in (((2, 1, 1), 2), ((2, 1, 1), 3), ((2, 1, 1, 1), 2), ((2, 1, 1, 1), 3),
                                    ((3, 1, 1, 1), 3)) for e in (0.1, 0.2))

if __name__ == "__main__":
    for w, q, e in CASES:
        N, v = per_voter(w, q, e)
        print(w, q, e, N, f"{min(v):.9f}")
