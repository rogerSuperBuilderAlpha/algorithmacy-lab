"""Closed-form law for r people plus the hub, taken from inside a bigger all-on hub whose other b people are held on as background. No PyPhi call here.

Setting: hub of m = r + b people, all-on present state, k = m (the hub fires iff every person was on), commit noise p (hub output flipped), people noise q (each person copies the hub, flipped).
Derivation (hypotheses.md): PyPhi's cause table weights each background person's past state by the likelihood of the whole present state. For the system {hub + r people}:
  A = 1 + (2^r - 2) p                          (sum over system people states of the hub's chance of firing, background all on)
  w = A / (A + (2^b - 1) 2^r p)                (weight of "all background people were on"; independent of q)
  c = p + (1 - 2p) w                           (the hub's cause-side chance of firing when all r people were on; c = 1 - p when b = 0)
  a = (1-q)^r,  D = (c + (2^r - 1) p)(a + q^r) (normaliser of the cause repertoire)
  cause side:  P_c = c a;  hub->people family (r links): (P_c/D) r Lh;   people->hub family: (P_c/D) Ls_c,  Ls_c = log2(c/lam_c), lam_c = p + 2^-r (c - p)
  effect side (unchanged by the background): P_e = (1-p) a;  hub->people: P_e r Lh;  people->hub: P_e Ls_e,  Ls_e = log2((1-p)/lam_e), lam_e = p + 2^-r (1 - 2p)
  Lh = log2(2(1-q)).  Each family's phi is the smaller of its cause and effect values; the system's phi is the smaller family; the reported family is that one.
For b = 0 this is `system_phi_closed_form.laws.predict`; for r = 1 it is the pair law of `pair_in_context`.
"""
import math

PS = (0.05, 0.11, 0.20, 0.30, 0.40)
QS = (0.03, 0.08, 0.12, 0.18, 0.25, 0.35, 0.45)
SYSTEMS = ((2, 1), (2, 2), (3, 1), (1, 3))   # (r people in the system, b background people): triad in the four-party hub, triad in the five-party hub, tetrad in the five-party hub, pair in the five-party hub


def cells():
    return [(p, q) for p in PS for q in QS]


def law(r, b, p, q):
    A = 1 + (2 ** r - 2) * p
    w = A / (A + (2 ** b - 1) * 2 ** r * p)
    c = p + (1 - 2 * p) * w
    a = (1 - q) ** r
    D = (c + (2 ** r - 1) * p) * (a + q ** r)
    Lh = math.log2(2 * (1 - q))
    Ls_c = math.log2(c / (p + 2.0 ** -r * (c - p)))
    Ls_e = math.log2((1 - p) / (p + 2.0 ** -r * (1 - 2 * p)))
    Pc, Pe = c * a, (1 - p) * a
    fam = {"hub->people": (Pc / D * r * Lh, Pe * r * Lh), "people->hub": (Pc / D * Ls_c, Pe * Ls_e)}   # (cause, effect)
    val = {k: min(v) for k, v in fam.items()}
    rep = min(val, key=val.get)
    return dict(phi=val[rep], family=rep, cause=fam[rep][0], effect=fam[rep][1], binding="cause" if fam[rep][0] < fam[rep][1] else "effect",
                gap=abs(val["hub->people"] - val["people->hub"]), c=c, D=D)


def predictions():
    out = {}
    for p, q in cells():
        out[f"{p!r},{q!r}"] = {f"{r},{b}": law(r, b, p, q) for r, b in SYSTEMS}
    return out
