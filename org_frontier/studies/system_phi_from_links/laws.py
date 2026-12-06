"""System phi and the reported cut of a threshold hub, predicted from the link values alone (no PyPhi).

Node 0 = hub, nodes 1..m = people, all-ones state. A system cut is one of PyPhi's set partitions:
split the n = m+1 nodes into two or more parts; each part is cut in one of three ways
  'in'   : every link from outside into the part is cut,
  'out'  : every link from the part to outside is cut,
  'both' : both.
Real links are only hub->j and j->hub; the cut matrix counts every cut cell (people-to-people cells too).
Rule (written from the rules, before any run):
  phi(cut)  = min(cause value, effect value), values from cause_effect_link_cuts.laws.value for the real links cut.
  score(cut) = phi / N, N = number of cut cells.
  reported cut = smallest score; ties go to the larger phi. system phi = that cut's phi.
"""
from itertools import product

from org_frontier.studies.cause_effect_link_cuts.laws import value

PS, QS = (0.07, 0.20), (0.10, 0.35)
RULES = [(3, 1), (3, 2), (3, 3), (4, 2), (4, 3), (4, 4)]
TIE = 1e-9


def set_partitions(items):
    items = list(items)
    if not items:
        yield []
        return
    first, rest = items[0], items[1:]
    for sp in set_partitions(rest):
        yield [[first]] + sp
        for i in range(len(sp)):
            yield sp[:i] + [[first] + sp[i]] + sp[i + 1:]


def cut_matrices(n):
    """Every distinct cut matrix of the set-partition scheme, as a tuple of n*n bits."""
    seen = {}
    for sp in set_partitions(range(n)):
        if len(sp) < 2:
            continue
        for dirs in product(("in", "out", "both"), repeat=len(sp)):
            c = [[0] * n for _ in range(n)]
            for part, d in zip(sp, dirs):
                rest = [x for x in range(n) if x not in part]
                if d in ("in", "both"):
                    for a in rest:
                        for b in part:
                            c[a][b] = 1
                if d in ("out", "both"):
                    for a in part:
                        for b in rest:
                            c[a][b] = 1
            seen.setdefault(tuple(v for row in c for v in row), None)
    return list(seen)


def cut_phi(m, k, p, q, bits):
    n = m + 1
    Eh = tuple(j for j in range(1, n) if bits[j])            # hub->j  (row 0, column j)
    S = tuple(j for j in range(1, n) if bits[j * n])         # j->hub  (row j, column 0)
    if not Eh and not S:
        return 0.0, 0.0, 0.0
    cv, ev = value(m, k, p, q, Eh, S, "cause"), value(m, k, p, q, Eh, S, "effect")
    return min(cv, ev), cv, ev


def predict(m, k, p, q, mats=None):
    n = m + 1
    mats = mats or cut_matrices(n)
    rows = []
    for bits in mats:
        phi, cv, ev = cut_phi(m, k, p, q, bits)
        N = sum(bits)
        rows.append((phi / N, -phi, bits, phi, N))
    rows.sort(key=lambda r: (r[0], r[1]))
    best = rows[0]
    tied = [r for r in rows if abs(r[0] - best[0]) <= TIE and abs(r[3] - best[3]) <= TIE]
    return dict(phi=best[3], score=best[0], N=best[4], tied=[r[2] for r in tied], n_cuts=len(rows))


def cells():
    return [(m, k, p, q) for (m, k) in RULES for p in PS for q in QS]
