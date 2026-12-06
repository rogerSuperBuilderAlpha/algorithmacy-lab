"""Closed-form predictions for an exact tie of the two cut families when the group has r >= 2 people. No PyPhi call here.

Setting (as in `triad_in_context` and `system_phi_closed_form`): all-on present state, hub of m = r + b people, k = m
(the hub fires iff every person was on), commit noise p, people noise q (each person copies the hub). The system is the
hub plus r of the people; the other b people are held on as background.

The two families are hub->people (value r * Lh * w) and people->hub (value Ls * w), with w and the logs as in
`triad_in_context.laws.law`. System phi away from a tie is the smaller family (the undoubled law). For a pair (r = 1),
`pair_in_context` found that at an exact tie PyPhi reports the both-families cut and doubles phi, because that cut has
the same normalised phi (phi / number of cut cells) and a larger raw phi, and PyPhi's tie rule is: smallest normalised
phi, then largest raw phi.

Why r >= 2 should not double (derivation, no PyPhi). Count the cells of the cut matrix on the r + 1 system nodes that
each family removes, including the people-to-people cells (there are no such links, but the cut still covers them; this
is the same counting `system_phi_closed_form` uses). Each single family removes r directional cells plus r(r-1)
people-to-people cells: N_one = r^2. The both-families cut removes both directional bundles plus the people-to-people
cells once: N_both = r + r + r(r-1) = r(r+1). At a value-tie each family has raw phi = Φ; if the both-families cut
adds the two directional values (people-to-people contribute 0), its raw phi is 2Φ. Normalised: Φ/r^2 versus
2Φ/(r(r+1)). These are equal iff 2r = r + 1 iff r = 1. For r >= 2, 2r > r + 1, so the both-families cut has a strictly
worse (larger) normalised phi and is not reported. Phi stays the undoubled law; the reported cut is one family.

q* is the people-noise at which the two family values are equal, for fixed (r, b, p). For b = 0 it has the closed form
of `system_phi_closed_form.laws.q_star`. For b > 0 the cause and effect logs differ, so q* is the unique root in
(0, 1/2) of (hub-family minus people-family), found by bisection (pure arithmetic; no PyPhi).
"""
import math

from org_frontier.studies.pair_in_context import laws as pair_laws
from org_frontier.studies.system_phi_closed_form import laws as closed

SYSTEMS = ((2, 0), (2, 1), (2, 2), (3, 0), (3, 1))  # (r people in the system, b background)
PS = (0.07, 0.14, 0.21, 0.29, 0.37)  # fresh; not the exploratory p values
PAIR_PS = (0.07, 0.14, 0.21, 0.29, 0.37)  # stand-alone pair; tie at q = p
PAIR_CTX_PS = (0.07, 0.21)  # pair inside a triad, at its b = 1 tie
DELTA = 0.001
Q_LO, Q_HI = 1e-12, 0.499


def family_vals(r, b, p, q):
    """Raw phi of each family and the undoubled law (smaller family). Matches triad_in_context.laws.law."""
    A = 1 + (2 ** r - 2) * p
    w = A / (A + (2 ** b - 1) * 2 ** r * p)
    c = p + (1 - 2 * p) * w
    a = (1 - q) ** r
    D = (c + (2 ** r - 1) * p) * (a + q ** r)
    Lh = math.log2(2 * (1 - q))
    Ls_c = math.log2(c / (p + 2.0 ** -r * (c - p)))
    Ls_e = math.log2((1 - p) / (p + 2.0 ** -r * (1 - 2 * p)))
    Pc, Pe = c * a, (1 - p) * a
    hub = min(Pc / D, Pe) * r * Lh
    ppl = min((Pc / D) * Ls_c, Pe * Ls_e)
    return dict(
        hub=hub,
        people=ppl,
        gap=hub - ppl,
        phi=min(hub, ppl),
        doubled=2 * min(hub, ppl),
        family="hub->people" if hub < ppl else "people->hub",
        binding="cause" if (Pc / D) < Pe else "effect",
        D=D,
        c=c,
    )


def q_star(r, b, p):
    """People-noise at which the two family values tie, for this (r, b, p). Bisection; unique root in (0, 1/2). For b = 0 this matches system_phi_closed_form.laws.q_star."""

    def gap(q):
        return family_vals(r, b, p, q)["gap"]

    lo, hi = Q_LO, Q_HI
    flo, fhi = gap(lo), gap(hi)
    if flo * fhi > 0:
        raise ValueError(f"no family-tie root in ({Q_LO}, {Q_HI}) for r={r} b={b} p={p} (ends {flo}, {fhi})")
    for _ in range(80):
        mid = 0.5 * (lo + hi)
        fm = gap(mid)
        if flo * fm <= 0:
            hi, fhi = mid, fm
        else:
            lo, flo = mid, fm
    return 0.5 * (lo + hi)


def family_cut(r, kind):
    """Bit-string of the cut matrix on (hub + r people), row-major. kind: 'hub->people', 'people->hub', or 'both'."""
    n = r + 1
    mat = [[0] * n for _ in range(n)]
    if kind in ("hub->people", "both"):
        for j in range(1, n):
            mat[0][j] = 1
    if kind in ("people->hub", "both"):
        for i in range(1, n):
            mat[i][0] = 1
    for i in range(1, n):
        for j in range(1, n):
            if i != j:
                mat[i][j] = 1
    return "".join(str(v) for row in mat for v in row)


CUTS = {r: {k: family_cut(r, k) for k in ("hub->people", "people->hub", "both")} for r in (2, 3)}


def group_cells():
    """Fresh designed cells for r >= 2: the exact tie and a step of DELTA on each side, for each (r, b, p)."""
    out = []
    for r, b in SYSTEMS:
        for p in PS:
            qs = q_star(r, b, p)
            out.append(dict(kind="group", r=r, b=b, p=p, q=qs, tag="tie"))
            out.append(dict(kind="group", r=r, b=b, p=p, q=qs - DELTA, tag="tie-delta"))
            out.append(dict(kind="group", r=r, b=b, p=p, q=qs + DELTA, tag="tie+delta"))
    return out


def pair_cells():
    """Controls: stand-alone pair at its known tie q = p, and a pair inside a triad at its b = 1 tie."""
    out = [dict(kind="pair", r=1, b=0, p=p, q=p, tag="pair-tie") for p in PAIR_PS]
    for p in PAIR_CTX_PS:
        out.append(dict(kind="pair", r=1, b=1, p=p, q=pair_laws.tie_q(p, 1), tag="pair-ctx-tie"))
    return out


def cells():
    return group_cells() + pair_cells()


def predicted(cell):
    if cell["kind"] == "pair":
        ref = pair_laws.pair(cell["p"], cell["q"], cell["b"])
        return dict(phi=ref["phi"], cut=ref["cut"], family="both" if ref["tie"] else None, doubled=True, law=ref)
    v = family_vals(cell["r"], cell["b"], cell["p"], cell["q"])
    # At a formula tie the two values agree to float noise; the reported family is whichever is microscopically smaller.
    # The cut is predicted to be that single family, never both.
    return dict(
        phi=v["phi"],
        doubled_phi=v["doubled"],
        family=v["family"],
        cut=CUTS[cell["r"]][v["family"]],
        both_cut=CUTS[cell["r"]]["both"],
        hub_cut=CUTS[cell["r"]]["hub->people"],
        people_cut=CUTS[cell["r"]]["people->hub"],
        binding=v["binding"],
        gap=v["gap"],
        doubled=False,
    )


def predictions():
    # b = 0 roots must match the stand-alone closed form (independent check of the bisection).
    for r, b in SYSTEMS:
        if b != 0:
            continue
        for p in PS:
            qs = q_star(r, b, p)
            ref = closed.q_star(r, p)
            if abs(qs - ref) > 1e-12:
                raise ValueError(f"b=0 q* mismatch r={r} p={p}: {qs} vs {ref}")
    out = []
    for c in cells():
        rec = dict(c)
        rec.update(predicted(c))
        # store q as a JSON-friendly float (full precision string too, for the designed ties)
        rec["q_full"] = repr(c["q"])
        out.append(rec)
    return out
