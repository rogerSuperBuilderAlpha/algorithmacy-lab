"""Enumerate weighted threshold rules (n = 3, 4; weights 1-3) and the 'core AND any light' predicate. No PyPhi."""

from itertools import combinations, permutations, product


def table(w, q):
    return tuple(int(sum(a * b for a, b in zip(w, x)) >= q) for x in product((0, 1), repeat=len(w)))


def depends_on_all(t, n):
    xs = list(product((0, 1), repeat=n))
    idx = {x: i for i, x in enumerate(xs)}
    for i in range(n):
        if all(t[idx[x]] == t[idx[x[:i] + (1 - x[i],) + x[i + 1:]]] for x in xs):
            return False
    return True


def canon(t, n):
    xs = list(product((0, 1), repeat=n))
    idx = {x: i for i, x in enumerate(xs)}
    best = None
    for p in permutations(range(n)):
        tt = tuple(t[idx[tuple(x[p[j]] for j in range(n))]] for x in xs)
        best = tt if best is None or tt < best else best
    return best


def core_and_any(t, n):
    """True if t = AND(core) AND OR(L) for a nonempty core and |L| >= 2 (core, L partition the parties)."""
    xs = list(product((0, 1), repeat=n))
    for r in range(1, n - 1):
        for core in combinations(range(n), r):
            L = [i for i in range(n) if i not in core]
            if all(t[j] == int(all(x[i] for i in core) and any(x[i] for i in L)) for j, x in enumerate(xs)):
                return True
    return False


def rules():
    seen, out = set(), []
    for n in (3, 4):
        for w in product((1, 2, 3), repeat=n):
            if list(w) != sorted(w, reverse=True):
                continue
            for q in range(1, sum(w) + 1):
                t = table(w, q)
                if not depends_on_all(t, n):
                    continue
                c = (n, canon(t, n))
                if c in seen:
                    continue
                seen.add(c)
                out.append((w, q, core_and_any(t, n)))
    return out


if __name__ == "__main__":
    for w, q, f in rules():
        print(w, q, "core-AND-any" if f else "-")
