"""Enumerate weighted threshold rules on 5 parties (weights 1-3) and the light-voter predicate. No PyPhi."""

from itertools import combinations, permutations, product


def table(w, q):
    return tuple(int(sum(a * b for a, b in zip(w, x)) >= q) for x in product((0, 1), repeat=len(w)))


def swings(t, n):
    xs = list(product((0, 1), repeat=n))
    idx = {x: i for i, x in enumerate(xs)}
    out = []
    for i in range(n):
        out.append(sum(1 for x in xs if x[i] == 0 and t[idx[x[:i] + (1,) + x[i + 1:]]] != t[idx[x]]))
    return out


def canon(t, n):
    xs = list(product((0, 1), repeat=n))
    idx = {x: i for i, x in enumerate(xs)}
    best = None
    for p in permutations(range(n)):
        tt = tuple(t[idx[tuple(x[p[j]] for j in range(n))]] for x in xs)
        best = tt if best is None or tt < best else best
    return best


def minimal_winning(t, n):
    xs = list(product((0, 1), repeat=n))
    win = [frozenset(i for i in range(n) if x[i]) for j, x in enumerate(xs) if t[j]]
    return [c for c in win if not any(o < c for o in win)]


def light_set(t, n):
    s = swings(t, n)
    m = min(s)
    return [i for i in range(n) if s[i] == m]


def predicate(t, n):
    """Light voters = parties with the fewest swings. True if there are at least two, some minimal winning
    coalition contains one, and no minimal winning coalition contains two or more of them."""
    L = set(light_set(t, n))
    if len(L) < 2 or len(L) == n:
        return False
    mw = minimal_winning(t, n)
    counts = [len(c & L) for c in mw]
    return max(counts) == 1


def rules(n):
    seen, out = set(), []
    for w in product((1, 2, 3), repeat=n):
        if list(w) != sorted(w, reverse=True):
            continue
        for q in range(1, sum(w) + 1):
            t = table(w, q)
            s = swings(t, n)
            if min(s) == 0:
                continue
            c = canon(t, n)
            if c in seen:
                continue
            seen.add(c)
            out.append((w, q, predicate(t, n), light_set(t, n)))
    return out


if __name__ == "__main__":
    import sys
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 5
    rs = rules(n)
    for w, q, f, L in rs:
        print(w, q, "PRED" if f else "-", "lights=" + ",".join(f"P{i + 1}" for i in L))
    print(len(rs), "rules;", sum(1 for r in rs if r[2]), "predicted failures")
