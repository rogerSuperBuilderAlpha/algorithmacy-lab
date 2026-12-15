"""Rules of the study as truth tables, so that non-threshold monotone rules run through the code of near_half_limit / crossover_resum unchanged.

A rule on n voters is the pair (w, q) with w = (2^(n-1), ..., 2, 1) and q a Tab: every place that evaluates  sum(a * b for a, b in zip(w, y)) >= q  sees the integer
that encodes y (voter 1 is the highest bit) and Tab decides whether that integer is a true point. For weighted threshold rules the pair is (weights, quota) as before.
"""

from itertools import permutations, product


class Tab:
    """A set of true points of a Boolean rule, as the integers that encode the voter vector (voter 1 = highest bit)."""

    def __init__(self, true_points):
        self.true = frozenset(true_points)

    def __le__(self, s):  # reached by  int >= Tab
        return s in self.true

    def __hash__(self):
        return hash(self.true)

    def __eq__(self, other):
        return isinstance(other, Tab) and self.true == other.true

    def __repr__(self):
        return "Tab(" + format(sum(1 << p for p in self.true), "x") + ")"


def weights(n):
    return tuple(1 << (n - 1 - i) for i in range(n))


def mask_to_rule(n, m):
    return weights(n), Tab(p for p in range(1 << n) if (m >> p) & 1)


def monotone_masks(n):
    """Every monotone Boolean function of n variables, as a bitmask over the 2^n encoded points (bit p set = the rule is true at p)."""
    if n == 0:
        return [0, 1]
    half = 1 << (n - 1)
    sub = monotone_masks(n - 1)
    out = []
    for lo in sub:  # voter 1 = 0 (points 0 .. half - 1)
        for hi in sub:  # voter 1 = 1 (points half .. 2 half - 1)
            if lo & ~hi == 0:
                out.append(lo | (hi << half))
    return out


def permute_mask(n, m, perm):
    """The mask of g(y) = f(y with voter i taken from voter perm[i])."""
    out = 0
    for p in range(1 << n):
        if (m >> p) & 1:
            q = 0
            for i in range(n):
                if (p >> (n - 1 - i)) & 1:
                    q |= 1 << (n - 1 - perm[i])
            out |= 1 << q
    return out


def canon_mask(n, m):
    return min(permute_mask(n, m, p) for p in permutations(range(n)))


def has_dummy_mask(n, m):
    for i in range(n):
        b = 1 << (n - 1 - i)
        if all(((m >> p) & 1) == ((m >> (p ^ b)) & 1) for p in range(1 << n)):
            return True
    return False


def true_fraction(n, m):
    return bin(m).count("1") / 2 ** n


def restrict0(n, m, j):
    """The rule on n - 1 voters obtained by fixing voter j (0-based) at 0."""
    out = 0
    for p in range(1 << (n - 1)):
        hi, lo = p >> (n - 1 - j), p & ((1 << (n - 1 - j)) - 1)
        full = (hi << (n - j)) | lo
        if (m >> full) & 1:
            out |= 1 << p
    return out


def swap_classes(n, m):
    """Voter classes under swapping two voters that leaves the rule unchanged (transitive closure); a list of the first member of each class."""
    parent = list(range(n))

    def find(a):
        while parent[a] != a:
            a = parent[a]
        return a
    for i in range(n):
        for j in range(i + 1, n):
            perm = list(range(n))
            perm[i], perm[j] = j, i
            if permute_mask(n, m, perm) == m:
                parent[find(j)] = find(i)
    return sorted({find(i) for i in range(n)})


def minimal_terms(n, m):
    """Minimal true points as 1-based voter sets, e.g. '12+34' for (x1 and x2) or (x3 and x4)."""
    pts = [p for p in range(1 << n) if (m >> p) & 1]
    mins = [p for p in pts if not any(r != p and (r & p) == r for r in pts)]
    return "+".join("".join(str(i + 1) for i in range(n) if (p >> (n - 1 - i)) & 1) for p in sorted(mins, key=lambda p: (bin(p).count("1"), -p)))


def threshold_weights(n, m, maxw=9):
    """(w, q) with the weights non-increasing, or None, if a weighted threshold rule with weights <= maxw realises the mask (small search; the non-threshold claim is re-checked by LP in study.py)."""
    for w in __import__("itertools").combinations_with_replacement(range(maxw, 0, -1), n):
        for q in range(1, sum(w) + 1):
            if all(((m >> p) & 1) == int(sum(w[i] * ((p >> (n - 1 - i)) & 1) for i in range(n)) >= q) for p in range(1 << n)):
                return w, q
    return None
