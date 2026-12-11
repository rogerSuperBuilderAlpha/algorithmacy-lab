"""Predicted effect, cause and system φ for the parity hub with commit noise p and people noise q (all-ones state).

g(x) = (1 - x)(1 + log2(1 - x));  a = (1 - q)^m;  F = m * a * (1 + log2(1 - q));  D = 2^(m-1) * (a + q^m);  m = n - 1.
Cut P value = g(p) * a, Cut H value = (1 - p) * F  (the effect-side repair of two_noises_repair).
Cause = min(Cut P, Cut H) / D (the conjunctive cause law with the parity normaliser); effect = min(Cut P, Cut H); system = min(cause, effect).
"""
import math

PS = (0.04, 0.12, 0.25)
QS = (0.10, 0.25, 0.35, 0.42, 0.47)
NS = (3, 4, 5, 6)


def g(x):
    return (1 - x) * (1 + math.log2(1 - x))


def values(n, p, q):
    m = n - 1
    a = (1 - q) ** m
    f = m * a * (1 + math.log2(1 - q))
    vp, vh = g(p) * a, (1 - p) * f
    d = 2 ** (m - 1) * (a + q ** m)
    eff = min(vp, vh)
    cause = eff / d
    return dict(cut_P=vp, cut_H=vh, D=d, effect=eff, cause=cause, system=min(cause, eff), regime="P" if vp <= vh else "H")


def cells():
    return [(n, p, q) for n in NS for p in PS for q in QS]


if __name__ == "__main__":
    import json
    rows = [dict(n=n, p=p, q=q, **values(n, p, q)) for n, p, q in cells()]
    print(sum(r["regime"] == "H" for r in rows), len(rows), min(r["D"] for r in rows))
    for r in rows:
        if (r["n"], r["p"], r["q"]) in [(3, .04, .10), (4, .12, .35), (5, .25, .47), (6, .04, .47), (6, .12, .25)]:
            print(r["n"], r["p"], r["q"], r["regime"], round(r["cause"], 6), round(r["effect"], 6))
    from collections import Counter
    print(Counter((r["n"], r["regime"]) for r in rows))
