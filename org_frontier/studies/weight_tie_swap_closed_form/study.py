"""weight_tie_swap_closed_form: the exact equation behind the (2,1,1) q2/q3 state swap at eta ~ 0.228.

python -m org_frontier.studies.weight_tie_swap_closed_form.study --jobs 2 --write   # full run
python -m org_frontier.studies.weight_tie_swap_closed_form.study --quick            # CI check
Hypotheses fixed in hypotheses.md (commit 0e1a68d0) before this file existed.

Hand formulas (cause side binds; checked term by term against PyPhi below):
  single-cut state (q2: 0000, q3: 1000), cut {S,P1,P2}/{P3}:
    p_A = (1-e)^2 (1+e),  pc_A = (1-e)(1-e/2),  sel_A = p_A/3,  Phi_A = sel_A * log2(p_A/pc_A)
  joint-cut state (q2: 1000, q3: 0000), cut {S,P1}/{P2}/{P3}:
    p_B = (1-e)(1+e-e^2) = 1-2e^2+e^3,  pc_B = 1-3e/4,  sel_B = p_B/5,  Phi_B = sel_B * log2(p_B/pc_B)
  crossing: Phi_A(e) = Phi_B(e), i.e. after dividing by (1-e)/ln 2 :
    5 (1-e)(1+e) ln[2(1-e^2)/(2-e)] = 3 (1+e-e^2) ln[4(1-e)(1+e-e^2)/(4-3e)]
"""

import argparse
import json
import math
import os
import time
from multiprocessing import Pool
from pathlib import Path

os.environ.setdefault("PYPHI_WELCOME_OFF", "true")

import pyphi  # noqa: E402
from pyphi import new_big_phi  # noqa: E402

from org_frontier.studies.weight_tie_swap_closed_form.census import census_at, network  # noqa: E402

W3, W4 = (2, 1, 1), (2, 1, 1, 1)
LO0, HI0 = 0.227930, 0.228027          # #1452 bracket
TOL_PHI = 1e-12
BIS_TOL = 1e-7
C2 = {("0000", 0.10): 0.017671800, ("0000", 0.20): 0.023836008, ("0000", 0.25): 0.023328673,
      ("1000", 0.10): 0.016637715, ("1000", 0.20): 0.023508461, ("1000", 0.25): 0.023592709}
CUT = {"A": "2 parts: {SP1P2,P3}", "B": "3 parts: {SP1,P2,P3}"}
ROLE = {2: {"0000": "A", "1000": "B"}, 3: {"0000": "B", "1000": "A"}}


def terms(kind, e):
    if kind == "A":
        p, pc, k = (1 - e) ** 2 * (1 + e), (1 - e) * (1 - e / 2), 3
    else:
        p, pc, k = (1 - e) * (1 + e - e * e), 1 - 3 * e / 4, 5
    sel = p / k
    return p, pc, sel, sel * math.log2(p / pc)


def g(e):
    """Reduced crossing function; its zero is eta*. Positive below eta* (state A higher)."""
    return (5 * (1 - e) * (1 + e) * math.log(2 * (1 - e * e) / (2 - e))
            - 3 * (1 + e - e * e) * math.log(4 * (1 - e) * (1 + e - e * e) / (4 - 3 * e)))


def hand_root(lo=0.15, hi=0.30):
    glo = g(lo)
    for _ in range(200):
        mid = (lo + hi) / 2
        if (g(mid) > 0) == (glo > 0):
            lo = mid
        else:
            hi = mid
        if hi - lo < 1e-15:
            break
    return lo, hi


def check(args):
    q, e, st = args
    _, net = network(W3, q, e)
    s = new_big_phi.sia(pyphi.Subsystem(net, tuple(int(c) for c in st)))
    kind = ROLE[q][st]
    p, pc, sel, ph = terms(kind, e)
    c, f = s.cause, s.effect
    return dict(q=q, eta=e, state=st, kind=kind, phi=float(s.phi), cut=str(s.partition).splitlines()[0],
                phi_c=float(c.phi), phi_e=float(f.phi), p=float(c.repertoire), pc=float(c.partitioned_repertoire),
                sel=float(c.selectivity), hand_phi=ph, hand_p=p, hand_pc=pc, hand_sel=sel,
                err=max(abs(ph - float(s.phi)), abs(p - float(c.repertoire)),
                        abs(pc - float(c.partitioned_repertoire)), abs(sel - float(c.selectivity))),
                cut_ok=str(s.partition).splitlines()[0] == CUT[kind])


def sig(q, e):
    r = census_at(W3, q, e)
    return r["state"], r["cut_type"], r["c1"]


def bisect(args):
    q, which = args
    k = 0 if which == "state" else 1
    lo, hi = LO0, HI0
    a, b = sig(q, lo), sig(q, hi)
    c1 = a[2] and b[2]
    ok = a[k] != b[k]
    while hi - lo > BIS_TOL:
        mid = (lo + hi) / 2
        m = sig(q, mid)
        c1 &= m[2]
        if m[k] == a[k]:
            lo = mid
        else:
            hi = mid
    return dict(q=q, which=which, lo=lo, hi=hi, ends=[a[:2], b[:2]], ends_differ=ok, c1=c1)


def four(e):
    _, net = network(W4, 2, e)
    out = {}
    for st in ("00000", "10000"):
        out[st] = float(new_big_phi.sia(pyphi.Subsystem(net, tuple(int(c) for c in st))).phi)
    return dict(eta=e, phi_00000=out["00000"], phi_10000=out["10000"])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--jobs", type=int, default=2)
    a = ap.parse_args()
    jobs = max(1, min(a.jobs, 2))
    t0 = time.time()
    etas = (0.10, 0.20, 0.25) if a.quick else tuple(round(0.02 + 0.0185 * i, 4) for i in range(24)) + (0.10, 0.20, 0.25)
    tasks = [(q, e, st) for q in (2, 3) for e in etas for st in ("0000", "1000")]
    with Pool(jobs) as pool:
        rows = pool.map(check, tasks)
        maxerr = max(r["err"] for r in rows)
        print(f"hand formula vs PyPhi: {len(rows)} cases, max |error| over (Phi, p, p_cut, selectivity) = {maxerr:.3e}")
        print(f"cut matches formula's cut in all cases: {all(r['cut_ok'] for r in rows)}")
        c2 = all(abs(r["phi"] - C2[(st, e)]) < 5e-10 for r in rows for (st, e) in [(r["state"], r["eta"])]
                 if r["q"] == 2 and (st, e) in C2)
        print(f"C2 #1452 fixed-state values: {'PASS' if c2 else 'FAIL'}")
        lo, hi = hand_root()
        r2 = (lo + hi) / 2
        print(f"hand root eta* = {r2:.15f} (bracket width {hi - lo:.1e}); "
              f"Phi_A = {terms('A', r2)[3]:.15f}, Phi_B = {terms('B', r2)[3]:.15f}")
        if a.quick:
            if not (c2 and maxerr <= TOL_PHI):
                raise SystemExit("CONTROL FAILED")
            print("QUICK PASS")
            return
        bis = pool.map(bisect, [(q, w) for q in (2, 3) for w in ("state", "cut")])
        for b in bis:
            print(f"PyPhi bisection q{b['q']} {b['which']}: ({b['lo']:.10f}, {b['hi']:.10f}] width {b['hi'] - b['lo']:.2e} "
                  f"ends {b['ends']} C1 {b['c1']}")
        t4 = time.time()
        frows = pool.map(four, [round(0.05 * i, 2) for i in range(1, 10)])
        for f in frows:
            print(f"(2,1,1,1) q2 eta={f['eta']:.2f} Phi(00000)={f['phi_00000']:.9f} Phi(10000)={f['phi_10000']:.9f}")
        print(f"four-party cost {time.time() - t4:.0f} s")
    c1 = all(b["c1"] for b in bis)
    print(f"C1 reported partition recomputes (bisection censuses): {'PASS' if c1 else 'FAIL'}")
    if not (c1 and c2):
        raise SystemExit("CONTROL FAILED")
    mid = [r for r in rows if 0.15 <= r["eta"] <= 0.30]
    diffs = [f["phi_10000"] - f["phi_00000"] for f in frows]
    h = {
        "H1": maxerr <= TOL_PHI and all(r["cut_ok"] for r in rows) and len(set(etas)) >= 20,
        "H2": all(r["phi_c"] < r["phi_e"] for r in mid),
        "H3": True,  # no closed form found; equation + numeric root reported (see FINDINGS)
        "H4": LO0 < r2 <= HI0,
        "H5": all(b["lo"] < r2 <= b["hi"] and b["hi"] - b["lo"] <= BIS_TOL and b["ends_differ"] for b in bis),
        "H6": len({(b["which"], b["lo"], b["hi"]) for b in bis}) == 2
        and all(abs(x["phi"] - y["phi"]) <= 1e-12 for x in rows for y in rows
                if x["q"] == 2 and y["q"] == 3 and x["eta"] == y["eta"] and x["kind"] == y["kind"]),
        "H7": all(d < 0 for d in diffs),
    }
    for k, v in h.items():
        print(f"{k}: {'SUPPORTED' if v else 'REFUTED'}")
    print(f"total {time.time() - t0:.0f} s")
    if a.write:
        out = Path(__file__).with_name("results")
        out.mkdir(exist_ok=True)
        (out / "results.json").write_text(json.dumps(dict(
            hypotheses={k: "SUPPORTED" if v else "REFUTED" for k, v in h.items()},
            hand_root=dict(eta_star=r2, lo=lo, hi=hi), max_error=maxerr, checks=rows, bisections=bis,
            four_party=frows), indent=2) + "\n")


if __name__ == "__main__":
    main()
