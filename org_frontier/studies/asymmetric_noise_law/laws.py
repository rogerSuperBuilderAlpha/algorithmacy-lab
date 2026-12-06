"""Closed form for the system phi of a k=m all-on (and twin k=1 all-off) threshold hub with asymmetric noise.

Commit channel: p10 = chance the hub stays off when it should fire; p01 = chance it fires when it should stay off.
People channel: q10 = chance a person sees the hub as off when it is on; q01 = the reverse. A cut of a link replaces that source with a fair coin, then the receiver's own channel still applies, so a cut hub->person link makes P(person=1) = q_cut = ((1-q10)+q01)/2, not 1/2, unless the two rates are equal.

Derivation (no PyPhi), all-on, k=m, from the link rule of `cause_effect_link_cuts` and `system_phi_closed_form`:
  a = (1-q10)^m, P = (1-p10) a, r = 2^{-m},
  h = r(1-p10)+(1-r)p01, D = 2^m h (a + q01^m),
  Lh = log2((1-q10)/q_cut), Ls = log2((1-p10)/h).
  people->hub family: cause (P/D) Ls, effect P Ls.
  hub->people family: cause (P/D) m Lh, effect P m Lh.
  System phi = P min(1, 1/D) min(m Lh, Ls). Reported family is hub->people iff m Lh < Ls. Cause binds iff D > 1.

When p01=p10=p and q01=q10=q, q_cut=1/2 and Lh=log2(2(1-q)), so this is exactly `system_phi_closed_form`.

The 0/1 swap sends the k=1 all-off network to this same k=m all-on formula with the rates flipped: (p10,p01,q10,q01) -> (p01,p10,q01,q10).

The free-cut rule of `spare_person_cut` does not use the rates: a one-person outgoing cut is free (effect 0, system phi 0) iff all-on and k < m, or all-off and k > 1.
"""
import math
from org_frontier.studies.system_phi_closed_form import laws as closed

MS = (2, 3, 4, 5)
# Fresh official settings; none of these 4-tuples was used in the exploratory probes.
SETTINGS = (
    (0.11, 0.11, 0.13, 0.13),  # symmetric control
    (0.27, 0.27, 0.19, 0.19),  # symmetric control, higher
    (0.07, 0.24, 0.13, 0.13),  # commit asymmetric, people symmetric
    (0.24, 0.07, 0.13, 0.13),  # commit flipped
    (0.11, 0.11, 0.08, 0.25),  # people asymmetric, commit symmetric
    (0.11, 0.11, 0.25, 0.08),  # people flipped
    (0.07, 0.24, 0.08, 0.25),  # both asymmetric
    (0.24, 0.07, 0.25, 0.08),  # both flipped
)


def q_cut(q10, q01):
    return 0.5 * ((1.0 - q10) + q01)


def predict_km_on(m, p10, p01, q10, q01):
    a = (1.0 - q10) ** m
    P = (1.0 - p10) * a
    r = 2.0 ** -m
    h = r * (1.0 - p10) + (1.0 - r) * p01
    D = (2 ** m) * h * (a + (q01 ** m))
    Lh = math.log2((1.0 - q10) / q_cut(q10, q01))
    Ls = math.log2((1.0 - p10) / h)
    w = P * min(1.0, 1.0 / D)
    hub = w * m * Lh
    ppl = w * Ls
    return dict(
        phi=min(hub, ppl),
        family="hub->people" if hub < ppl else "people->hub",
        binding="cause" if D > 1 else "effect",
        D=D, P=P, Lh=Lh, Ls=Ls, hub_family=hub, people_family=ppl, N=m * m,
        score=min(hub, ppl) / (m * m),
    )


def predict_k1_off(m, p10, p01, q10, q01):
    return predict_km_on(m, p01, p10, q01, q10)


def old_symmetric(m, p, q):
    return closed.predict(m, p, q)["phi"]


def cells():
    """Official (m, k, state, p10, p01, q10, q01) rows: twins plus a spare-on zero per setting."""
    out = []
    for p10, p01, q10, q01 in SETTINGS:
        for m in MS:
            out.append((m, m, "on", p10, p01, q10, q01))
            out.append((m, 1, "off", p10, p01, q10, q01))
            out.append((m, m - 1 if m > 1 else 1, "on", p10, p01, q10, q01))
    return out


def is_symmetric(p10, p01, q10, q01):
    return p10 == p01 and q10 == q01


def predictions():
    out = {}
    for p10, p01, q10, q01 in SETTINGS:
        rec = {}
        for m in MS:
            rec[str(m)] = dict(
                km_on=predict_km_on(m, p10, p01, q10, q01)["phi"],
                k1_off=predict_k1_off(m, p10, p01, q10, q01)["phi"],
                family_on=predict_km_on(m, p10, p01, q10, q01)["family"],
                family_off=predict_k1_off(m, p10, p01, q10, q01)["family"],
            )
        out[f"{p10},{p01},{q10},{q01}"] = rec
    return out
