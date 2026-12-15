"""System-partition list, cut normalization and cut-by-cut effect/cause phi, derived with no PyPhi call.

Partition scheme (the same one PyPhi calls SET_UNI/BI, written here from its definition):
  every non-trivial set partition of the N nodes into >= 2 parts; each part gets one direction:
  'in' (sever every connection from outside the part into it), 'out' (from it to the outside) or 'both';
  the cut matrix is the union of the severed connections (cut[i][j] = 1 means i -> j is severed);
  duplicate matrices are kept once.
Normalization factor of a cut: 1 / (number of severed connections), counted from the cut matrix.
  (That IIT 4.0 normalizes by this count is a definition, not something derived here.)

Network at eps = 0 (as in #1502; this study adds the per-voter noise in derive.py): node 0 = S, nodes 1..n = voters; S' = [sum(w y) >= q] with each voter read through an
independent flip of probability eta; voter' = S.  Cut effects: a severed voter_i -> S input is replaced by the uniform
average over voter_i in {0,1}; a severed S -> voter_j input makes voter_j' a fair coin.
"""

import math
from itertools import product


def set_partitions(n):
    """All set partitions of range(n) with >= 2 parts (restricted growth strings)."""
    def rec(i, blocks):
        if i == n:
            if len(blocks) >= 2:
                yield [tuple(b) for b in blocks]
            return
        for b in blocks:
            b.append(i)
            yield from rec(i + 1, blocks)
            b.pop()
        blocks.append([i])
        yield from rec(i + 1, blocks)
        blocks.pop()
    yield from rec(0, [])


def enumerate_cuts(N):
    """Return {cut matrix (tuple of tuples): number of severed connections}, in a deterministic order."""
    out = {}
    for part in set_partitions(N):
        for dirs in product(("in", "out", "both"), repeat=len(part)):
            m = [[0] * N for _ in range(N)]
            for p, d in zip(part, dirs):
                rest = [x for x in range(N) if x not in p]
                for a in rest:
                    for b in p:
                        if d in ("in", "both"):
                            m[a][b] = 1
                        if d in ("out", "both"):
                            m[b][a] = 1
            key = tuple(tuple(r) for r in m)
            if key not in out:
                out[key] = sum(sum(r) for r in m)
    return out


def _ordered_set_partitions(collection):
    """Same order as PyPhi's combinatorics._set_partitions (the ordering rule is taken from its source)."""
    collection = list(collection)
    if len(collection) == 1:
        yield [collection]
        return
    first = collection[0]
    for smaller in _ordered_set_partitions(collection[1:]):
        for k, subset in enumerate(smaller):
            yield smaller[:k] + [[first] + subset] + smaller[k + 1:]
        yield [[first]] + smaller


def ordered_cuts(N):
    """Cut matrices in PyPhi's SET_UNI/BI list order: partitions in the order above (dropping the one-part partition),
    directions per part in the order in, out, both, first occurrence of each matrix kept."""
    seen, out = set(), []
    for k, part in enumerate(_ordered_set_partitions(range(N))):
        if k == 0:
            continue
        for dirs in product(("in", "out", "both"), repeat=len(part)):
            m = [[0] * N for _ in range(N)]
            for p, d in zip(part, dirs):
                rest = [x for x in range(N) if x not in p]
                for a in rest:
                    for b in p:
                        if d in ("in", "both"):
                            m[a][b] = 1
                        if d in ("out", "both"):
                            m[b][a] = 1
            key = tuple(tuple(r) for r in m)
            if key not in seen:
                seen.add(key)
                out.append(key)
    return out


def norm_factor(cut_matrix):
    return 1.0 / sum(sum(r) for r in cut_matrix)


class Num:
    """Float hub at one eta. Probabilities use the definitions of derive.py."""

    def __init__(self, w, q, eta):
        self.w, self.q, self.eta = tuple(w), q, eta
        self.n = len(w)
        self.N = self.n + 1
        n = self.n
        f = {y: int(sum(a * b for a, b in zip(w, y)) >= q) for y in product((0, 1), repeat=n)}
        self.f = sum(f.values()) / 2 ** n
        xs = list(product((0, 1), repeat=n))
        self.pS1 = {}
        for x in xs:
            t = 0.0
            for y, o in f.items():
                if o:
                    p = 1.0
                    for a, b in zip(x, y):
                        p *= eta if a != b else 1 - eta
                    t += p
            self.pS1[x] = t
        self._avg = {}

    def p_s1(self, x, mask):
        """P(S'=1 | voters x) with the voters in bitmask 'mask' averaged over {0,1}."""
        key = (x, mask)
        v = self._avg.get(key)
        if v is None:
            idx = [i for i in range(self.n) if (mask >> i) & 1]
            tot = 0.0
            for vals in product((0, 1), repeat=len(idx)):
                xx = list(x)
                for i, b in zip(idx, vals):
                    xx[i] = b
                tot += self.pS1[tuple(xx)]
            v = tot / (2 ** len(idx))
            self._avg[key] = v
        return v

    def fwd(self, nxt, prev, mask=0, sev=0):
        """P(next state = nxt | previous state = prev); mask = voters whose input to S is severed, sev = voters whose
        input from S is severed."""
        p1 = self.p_s1(tuple(prev[1:]), mask)
        p = p1 if nxt[0] == 1 else 1 - p1
        for j in range(self.n):
            if (sev >> j) & 1:
                p *= 0.5
            elif prev[0] != nxt[j + 1]:
                return 0.0
        return p

    def states(self):
        return [tuple(s) for s in product((0, 1), repeat=self.N)]

    def specify(self, s):
        S = self.states()
        pc = {c: self.fwd(s, c) for c in S}
        Z = sum(pc.values())
        unc = Z / len(S)
        best_c, bi = None, -math.inf
        for c in S:
            v = pc[c]
            if v > 0:
                ii = v / Z * math.log2(v / unc)
                if ii > bi + 1e-15:
                    best_c, bi = c, ii
        best_e, be, pe_best = None, -math.inf, 0.0
        for x in S:
            v = self.fwd(x, s)
            if v > 0:
                u = sum(self.fwd(x, y) for y in S) / len(S)
                ii = v * math.log2(v / u)
                if ii > be + 1e-15:
                    best_e, be, pe_best = x, ii, v
        return dict(c=best_c, Z=Z, p_c=pc[best_c], eff=best_e, p_e=pe_best, ii_e=be, ii_c=bi)

    def whole(self, s, cuts):
        """cuts: {matrix: nsev}. Returns weakest cut by (normalized phi, -phi), its phi, and the tie count."""
        spec = self.specify(s)
        cache = {}
        rows = []
        for cm, nsev in cuts.items():
            mask = sum(1 << (i - 1) for i in range(1, self.N) if cm[i][0])
            sev = sum(1 << (j - 1) for j in range(1, self.N) if cm[0][j])
            r = cache.get((mask, sev))
            if r is None:
                pcc = self.fwd(s, spec["c"], mask, sev)
                pec = self.fwd(spec["eff"], s, mask, sev)
                phc = spec["p_c"] / spec["Z"] * math.log2(spec["p_c"] / pcc) if pcc > 0 else math.inf
                phe = spec["p_e"] * math.log2(spec["p_e"] / pec) if pec > 0 else math.inf
                r = cache[(mask, sev)] = (phc, phe)
            ph = min(r)
            rows.append((ph / nsev, -ph, cm, ph, r))
        rows.sort(key=lambda t: (t[0], t[1]))
        ties = [t for t in rows if t[0] - rows[0][0] <= 1e-12]  # equal normalized phi up to rounding
        best = max(ties, key=lambda t: t[3])  # PyPhi's key (normalized phi, -phi): the largest phi among ties
        return dict(phi=best[3], norm_phi=best[0], cut=best[2], phi_c=best[4][0], phi_e=best[4][1], n_ties=len(ties),
                    tied_cuts=[t[2] for t in ties], rows=rows,
                    second=rows[1][0] if len(rows) > 1 else None, spec=spec, n_cuts=len(rows))
