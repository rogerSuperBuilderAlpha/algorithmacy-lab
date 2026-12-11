"""Plain-Python predictions for weighted hubs (no PyPhi). Fixed with hypotheses.md."""

from itertools import product
from math import log2


def stats(w, q, eta):
    n = len(w)

    def pfire(x):
        t = 0.0
        for o in product((0, 1), repeat=n):
            p = 1.0
            for xi, oi in zip(x, o):
                p *= (1 - eta) if xi == oi else eta
            if sum(wi * oi for wi, oi in zip(w, o)) >= q:
                t += p
        return t

    a0 = 1 - pfire((0,) * n)
    abar = sum(1 - pfire(x) for x in product((0, 1), repeat=n)) / 2 ** n
    return a0, abar


def ii_pair(w, q, eta):
    a0, ab = stats(w, q, eta)
    return a0 * log2(2 * a0 / ab), (1 - a0) * log2(2 * (1 - a0) / (1 - ab))


def switch(w, q):
    f = lambda e: ii_pair(w, q, e)[0] - ii_pair(w, q, e)[1]  # noqa: E731
    lo, hi = 0.01, 0.4999
    if f(lo) * f(hi) > 0:
        return None
    for _ in range(200):
        m = (lo + hi) / 2
        if f(lo) * f(m) <= 0:
            hi = m
        else:
            lo = m
    return (lo + hi) / 2


def negative_phi(w, q, eta):
    a0, ab = stats(w, q, eta)
    return (1 - a0) * log2((1 - a0) / (1 - ab))


if __name__ == "__main__":
    for w, q in (((2, 1, 1), 2), ((2, 1, 1, 1), 2), ((2, 2, 1, 1), 3), ((3, 1, 1, 1), 3)):
        print(w, q, f"{switch(w, q):.6f}")
    for w, q in (((2, 1, 1), 3), ((2, 2, 1), 3), ((2, 1, 1, 1), 3), ((3, 1, 1, 1), 4)):
        print(w, q, switch(w, q))
    for w, q, e in (((2, 1, 1), 2, 0.48), ((2, 1, 1, 1), 2, 0.45), ((2, 2, 1, 1), 3, 0.49)):
        print(w, q, e, f"{negative_phi(w, q, e):.9f}")
