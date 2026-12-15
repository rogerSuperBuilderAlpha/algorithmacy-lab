"""IIT 4.0 system-level quantities for the weighted-hub network, derived from the rule with no PyPhi call.

Network: node 0 = S, nodes 1..n = parties. S' = f(observed x), f(y) = 1 iff sum(w_i y_i) >= q, where each
party value x_i is observed correctly with probability 1-e and flipped with probability e, independently.
Party i' = S (copy). Probabilities are exact polynomials in e with rational coefficients (class Poly).

Definitions used (IIT 4.0, uniform prior over the 2^(n+1) system states):
  forward p(s|c) = prod_j P(node j' = s_j | c)
  cause:  sel_c(c) = p(s|c) / sum_c' p(s|c');  p_unc(s) = mean_c p(s|c);  c* = argmax sel_c(c) log2(p(s|c)/p_unc(s))
  effect: sel_e(e) = p(e|s);                   p_unc(e) = mean_s' p(e|s'); e* = argmax p(e|s) log2(p(e|s)/p_unc(e))
  cut:    a cut connection i -> j is replaced by the uniform average over x_i in {0,1} in node j's mechanism
  phi_c(cut) = sel_c(c*) log2(p(s|c*)/p_cut(s|c*)),  phi_e(cut) = p(e*|s) log2(p(e*|s)/p_cut(e*|s))
  phi(cut) = min(phi_c, phi_e); weakest cut = argmin phi(cut) * norm(cut); Phi = phi(weakest cut)
The cut list and norm(cut) (a constant per partition) are supplied by the caller.
"""

import math
from fractions import Fraction
from itertools import product


class Poly:
    def __init__(self, c):
        c = [Fraction(x) for x in c]
        while len(c) > 1 and c[-1] == 0:
            c.pop()
        self.c = c or [Fraction(0)]

    def __add__(self, o):
        o = o if isinstance(o, Poly) else Poly([o])
        n = max(len(self.c), len(o.c))
        return Poly([(self.c[i] if i < len(self.c) else 0) + (o.c[i] if i < len(o.c) else 0) for i in range(n)])

    __radd__ = __add__

    def __neg__(self):
        return Poly([-x for x in self.c])

    def __sub__(self, o):
        return self + (-(o if isinstance(o, Poly) else Poly([o])))

    def __rsub__(self, o):
        return Poly([o]) - self

    def __mul__(self, o):
        o = o if isinstance(o, Poly) else Poly([o])
        r = [Fraction(0)] * (len(self.c) + len(o.c) - 1)
        for i, a in enumerate(self.c):
            for j, b in enumerate(o.c):
                r[i + j] += a * b
        return Poly(r)

    __rmul__ = __mul__

    def __call__(self, e):
        return float(sum(Fraction(x) * Fraction(e) ** i for i, x in enumerate(self.c)))

    def ev(self, e):
        v = 0.0
        for x in reversed(self.c):
            v = v * e + float(x)
        return v

    def __eq__(self, o):
        return isinstance(o, Poly) and self.c == o.c

    def is_const(self):
        return len(self.c) == 1

    def __str__(self):
        t = []
        for i, x in enumerate(self.c):
            if x == 0:
                continue
            m = "" if i == 0 else ("e" if i == 1 else f"e^{i}")
            t.append(f"{x}{'*' + m if m else ''}")
        return " + ".join(t) if t else "0"


E = Poly([0, 1])
ONE = Poly([1])


class Hub:
    def __init__(self, w, q):
        self.w, self.q, self.n = tuple(w), q, len(w)
        self.N = self.n + 1
        f = {y: int(sum(a * b for a, b in zip(w, y)) >= q) for y in product((0, 1), repeat=self.n)}
        self.f = f
        # P(S'=1 | actual parties x), exact polynomial
        self.pS1 = {}
        for x in product((0, 1), repeat=self.n):
            tot = Poly([0])
            for y, out in f.items():
                if out:
                    term = ONE
                    for xi, yi in zip(x, y):
                        term = term * (E if xi != yi else (ONE - E))
                    tot = tot + term
            self.pS1[x] = tot

    def count_commit(self, v):
        return sum(1 for out in self.f.values() if out == v)

    # node mechanism under a cut (cut[i][j] = 1 means connection i -> j is replaced by its uniform average)
    def node_prob(self, j, v, prev, cut=None):
        if j == 0:
            free = [i for i in range(1, self.N) if cut is not None and cut[i][0]]
            acc, k = Poly([0]), 0
            for vals in product((0, 1), repeat=len(free)):
                x = list(prev[1:])
                for i, b in zip(free, vals):
                    x[i - 1] = b
                p1 = self.pS1[tuple(x)]
                acc = acc + (p1 if v == 1 else ONE - p1)
                k += 1
            return acc * Fraction(1, k)
        if cut is not None and cut[0][j]:
            return Poly([Fraction(1, 2)])
        return ONE if prev[0] == v else Poly([0])

    def fwd(self, s, c, cut=None):
        key = (s, c, id(cut))
        memo = self.__dict__.setdefault("_memo", {})
        if key in memo:
            return memo[key][0]
        p = self._fwd(s, c, cut)
        memo[key] = (p, cut)  # keep cut alive so id() stays unique
        return p

    def _fwd(self, s, c, cut=None):
        p = ONE
        for j in range(self.N):
            p = p * self.node_prob(j, s[j], c, cut)
        return p

    def states(self):
        return [tuple((k >> i) & 1 for i in range(self.N)) for k in range(2 ** self.N)]

    def specify(self, s, e):
        """Exact polynomials and float choice of c*, e* at noise e."""
        S = self.states()
        pc = {c: self.fwd(s, c) for c in S}
        Z = Poly([0])
        for c in S:
            Z = Z + pc[c]
        zf = Z.ev(e)
        unc = zf / len(S)
        best_c, bi = None, -math.inf
        for c in S:
            v = pc[c].ev(e)
            if v > 0:
                ii = v / zf * math.log2(v / unc)
                if ii > bi + 1e-15:
                    best_c, bi = c, ii
        pe = {x: self.fwd(x, s) for x in S}
        best_e, be = None, -math.inf
        for x in S:
            v = pe[x].ev(e)
            if v > 0:
                u = sum(self.fwd(x, y).ev(e) for y in S) / len(S)
                ii = v * math.log2(v / u)
                if ii > be + 1e-15:
                    best_e, be = x, ii
        return dict(c=best_c, Z=Z, p_c=pc[best_c], ii_c=bi, eff=best_e, p_e=pe[best_e], ii_e=be)

    def phi_cut(self, s, spec, cut, e):
        pcc = self.fwd(s, spec["c"], cut)
        pec = self.fwd(spec["eff"], s, cut)
        pc, z, pe = spec["p_c"].ev(e), spec["Z"].ev(e), spec["p_e"].ev(e)
        phc = pc / z * math.log2(pc / pcc.ev(e))
        phe = pe * math.log2(pe / pec.ev(e))
        return phc, phe, pcc, pec

    def big_phi(self, s, e, cuts):
        """cuts: list of (label, cut_matrix, norm). Returns the weakest cut and its quantities."""
        spec = self.specify(s, e)
        best = None
        for lab, cm, nf in cuts:
            phc, phe, pcc, pec = self.phi_cut(s, spec, cm, e)
            ph = min(phc, phe)
            key = ph * nf
            if best is None or key < best["norm"] - 1e-15:
                best = dict(cut=lab, phi=ph, phi_c=phc, phi_e=phe, norm=key, p_c_cut=pcc, p_e_cut=pec)
        best.update(spec=spec)
        return best
