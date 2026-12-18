"""The fresh rules (non-threshold monotone rules) and the fresh pairs, and the exact crossover of a pair. No PyPhi call."""

from functools import lru_cache

from org_frontier.studies.crossover_tol_sweep import lib
from org_frontier.studies.crossover_tol_sweep import rules as R
from org_frontier.studies.crossover_tol_sweep import nhl
from org_frontier.studies.crossover_tol_sweep.lib import kappa_closed_G, lone_x


def G_exact(w, q, d, s0, eta, xd=0):
    """G for the lone dissenter d with value xd against the other voters at 1 - xd; None if the specified effect state a is not 1."""
    x = lone_x(len(w), d, xd)
    if nhl.a_of(w, q, eta, s0, x, d) != 1:
        return None
    return kappa_closed_G(w, q, eta, s0, x, d, 1)


def is_threshold_lp(n, m):
    """LP: do weights w >= 0 and a quota q exist with w.y >= q + 1 at true points and w.y <= q - 1... (strict margins 1) at false points?"""
    from scipy.optimize import linprog
    pts = range(1 << n)
    A, b = [], []
    for p in pts:
        y = [(p >> (n - 1 - i)) & 1 for i in range(n)]
        if (m >> p) & 1:  # w.y - q >= 1  ->  -w.y + q <= -1
            A.append([-v for v in y] + [1]); b.append(-1)
        else:  # w.y - q <= -1  (strict: w.y <= q - 1)
            A.append(y + [-1]); b.append(-1)
    res = linprog([0] * (n + 1), A_ub=A, b_ub=b, bounds=[(0, None)] * n + [(None, None)], method="highs")
    return res.status == 0


@lru_cache(maxsize=None)
def universe(n):
    """Canonical masks of the monotone rules on n voters with f > 1/2 and no dummy voter: (mask, threshold?)."""
    seen = {}
    for m in R.monotone_masks(n):
        if R.has_dummy_mask(n, m) or R.true_fraction(n, m) <= 0.5:
            continue
        seen[R.canon_mask(n, m)] = None
    return {c: is_threshold_lp(n, c) for c in sorted(seen)}


def is_monotone(n, m):
    return all(((m >> p) & 1) <= ((m >> (p | (1 << i))) & 1) for p in range(1 << n) for i in range(n))


def name_of(n, m):
    """Monotone rules are named by their minimal true points, the others by their truth table (hex), so two different rules never share a name."""
    if is_monotone(n, m):
        return f"n{n}[{R.minimal_terms(n, m)}]"
    return f"n{n}x{m:x}"


def register(n, m):
    nm = name_of(n, m)
    lib.RULES[nm] = R.mask_to_rule(n, m)
    return nm


def pairs_for(n):
    """Every fresh pair with B on n voters: B a non-threshold rule of the universe, A = B with voter j fixed at 0 (one j per symmetry class of B), A with f > 1/2 and no dummy,
    d one voter of A per symmetry class of A. A pair is (A name, B name, j, ia, ib, nB)."""
    out = []
    for m, thr in universe(n).items():
        if thr:
            continue
        nb = register(n, m)
        for j in R.swap_classes(n, m):
            ma = R.restrict0(n, m, j)
            if R.has_dummy_mask(n - 1, ma) or R.true_fraction(n - 1, ma) <= 0.5:
                continue
            na = register(n - 1, ma)
            for ia in R.swap_classes(n - 1, ma):
                ib = ia if ia < j else ia + 1
                out.append((na, nb, j, ia, ib))
    return out


def G_pair_at(pr, s0, eta, xd=0):
    na, nb, j, ia, ib = pr
    (wa, qa), (wb, qb) = lib.RULES[na], lib.RULES[nb]
    ga, gb = G_exact(wa, qa, ia, s0, eta, xd), G_exact(wb, qb, ib, s0, eta, xd)
    return None if ga is None or gb is None else (ga, gb)


def exact_crossover(pr, s0, xd=0):
    """First sign change of G_B - G_A as eta decreases from 0.495 to 0.20 (a = 1 at both members), by bisection; None if none. Also returns the number of sign changes on the 60-point grid."""
    prev, found, nch = None, None, 0
    for k in range(60):
        eta = 0.495 - 0.005 * k
        p = G_pair_at(pr, s0, eta, xd)
        if p is None:
            prev = None
            continue
        v = p[1] - p[0]
        if prev is not None and prev[1] * v < 0:
            nch += 1
            if found is None:
                lo, hi, vl = eta, prev[0], v
                for _ in range(50):
                    m = (lo + hi) / 2
                    pm = G_pair_at(pr, s0, m, xd)
                    if pm is None:
                        break
                    vm = pm[1] - pm[0]
                    if vl * vm <= 0:
                        hi = m
                    else:
                        lo, vl = m, vm
                else:
                    found = (lo + hi) / 2
        prev = (eta, v)
    return found, nch


def mask_of(nm):
    w, q = lib.RULES[nm]
    n = len(w)
    return n, sum(1 << p for p in range(1 << n) if p in q.true)


def register_first(nm, d):
    """The same rule with voter d moved to position 1 (the other voters keep their order); returns the new name. PyPhi nodes are built with the dissenter as voter 1."""
    n, m = mask_of(nm)
    perm = [0] * n  # old voter i takes the value of new voter perm[i]
    perm[d] = 0
    nxt = 1
    for i in range(n):
        if i != d:
            perm[i] = nxt
            nxt += 1
    m2 = R.permute_mask(n, m, perm)
    nm2 = f"{nm}@{d + 1}"
    lib.RULES[nm2] = R.mask_to_rule(n, m2)
    return nm2


def nested(nA, mA, nB, mB):
    """True if A is B with some voter fixed at 0, up to renaming voters."""
    ca = R.canon_mask(nA, mA)
    return any(R.canon_mask(nA, R.restrict0(nB, mB, j)) == ca for j in range(nB))


def unnested_pairs(nA, nB):
    """Set U: (A name, B name, d_A, d_B) for A in the universe on nA voters, B in the universe on nB, no voter j with B|{y_j = 0} = A, d one voter per symmetry class of each."""
    out = []
    UA = {m: register(nA, m) for m in universe(nA)}
    UB = {m: register(nB, m) for m in universe(nB)}
    for ma, na in UA.items():
        cls_a = R.swap_classes(nA, ma)
        for mb, nb in UB.items():
            if nested(nA, ma, nB, mb):
                continue
            for ia in cls_a:
                for ib in R.swap_classes(nB, mb):
                    out.append((na, nb, ia, ib))
    return sorted(out)


def pivot_of(nm, d):
    from org_frontier.studies.crossover_tol_sweep import expand as X
    w, q = lib.RULES[nm]
    return X.pivots(w, q)[d]


@lru_cache(maxsize=None)
def universe_nonmono(n):
    """Canonical masks of the NON-monotone rules on n voters with f > 1/2 and no dummy voter."""
    mono = set(R.monotone_masks(n))
    seen = set()
    for m in range(1 << (1 << n)):
        if m in mono or R.true_fraction(n, m) <= 0.5 or R.has_dummy_mask(n, m):
            continue
        seen.add(R.canon_mask(n, m))
    return sorted(seen)


def nested_from(n, masks):
    """Pairs (A name, B name, j, ia, ib) with B in masks (n voters), A = B with voter j fixed at 0 (one j per symmetry class of B), f_A > 1/2, no dummy, d one voter per symmetry class of A."""
    out = []
    for m in masks:
        nb = register(n, m)
        for j in R.swap_classes(n, m):
            ma = R.restrict0(n, m, j)
            if R.has_dummy_mask(n - 1, ma) or R.true_fraction(n - 1, ma) <= 0.5:
                continue
            na = register(n - 1, ma)
            for ia in R.swap_classes(n - 1, ma):
                out.append((na, nb, j, ia, ia if ia < j else ia + 1))
    return out
