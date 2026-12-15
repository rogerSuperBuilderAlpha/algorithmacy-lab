"""crossover_r22_worst: the next term of the (1 - 2 eta) expansion of G_n (with the f_s0 correction), tested on fresh rules and fresh eta near 1/2, and a closed form
for the crossover eta_c at which a fifth voter stops raising and starts lowering the switch point.

python -m org_frontier.studies.crossover_r22_worst.study --jobs 2 --write   # full run
python -m org_frontier.studies.crossover_r22_worst.study --quick            # CI check
Hypotheses fixed in hypotheses.md (commit c4446813) before any code. expand.py makes no PyPhi call; PyPhi (lib.py, copied from fifth_voter_sign) is used for the TPM check,
Subsystem, intrinsic information, evaluate_partition (every partition) and sia, with no patch.
"""

import argparse
import json
import math
from multiprocessing import Pool
from pathlib import Path

from org_frontier.studies.crossover_r22_worst import expand as X
from org_frontier.studies.crossover_r22_worst import lib
from org_frontier.studies.crossover_r22_worst.cuts import Num, ordered_cuts
from org_frontier.studies.crossover_r22_worst.derive import TOL, cond, specs
from org_frontier.studies.crossover_r22_worst.lib import (DL, OTHER, control1, cutpt, eps_inf, fam_ev, fam_g, has_dummy, kappa_closed_G, lone_x, pyphi_order, roots_t)

OLD = dict(lib.RULES)
_FRESH = [((4, 3, 3, 2), 6)] + [(tuple(int(c) for c in s[:5]), int(s[5:])) for s in (
    "444334 444337 444338 443338 443326 443327 443214 443217 442114 442115 433337 433326 433327 433226 433227 433214 433216 433116 "
    "432214 432215 432216 432115 431114 431115 422114 422115 421114 411114").split()]
FRESH = {"w" + "".join(map(str, w)) + "q" + str(q): (w, q) for w, q in _FRESH}
lib.RULES.update(FRESH)
RULES = lib.RULES
LN2 = X.LN2
E1 = (0.49, 0.495, 0.499)
E3 = (0.47,) + E1
PAIR_ETAS = (0.49, 0.495)
ROOTS_QUICK = (("w4332q6", 0.49, 0),)
ROOTS_FULL = (("w4332q6", 0.47, 0), ("w4332q6", 0.49, 0), ("w43111q5", 0.49, 0))


def dvals(w, skip=None):
    """Indices of the first voter of every distinct weight value (voter skip excluded)."""
    seen, out = set(), []
    for i, v in enumerate(w):
        if i != skip and v not in seen:
            seen.add(v)
            out.append(i)
    return out


def a_of(w, q, eta, s0, x, d):
    return specs(w, q, eta, fam_ev(len(w), d, 0.25), s0, x)["a"]


_cache = {}


def parts(w, q, s0, d):
    key = (w, q, s0, d)
    if key not in _cache:
        x = lone_x(len(w), d, 0)
        _cache[key] = (X.terms(w, q, s0, x, d, 1), X.series(w, q, s0, x, d, 1, 6))
    return _cache[key]


def G_exact(w, q, d, s0, eta):
    x = lone_x(len(w), d, 0)
    if a_of(w, q, eta, s0, x, d) != 1:
        return None
    return kappa_closed_G(w, q, eta, s0, x, d, 1)


def rows_for(names, etas):
    out, skipped = [], 0
    for nm in names:
        w, q = RULES[nm]
        for d in dvals(w):
            for s0 in (0, 1):
                for eta in etas:
                    G = G_exact(w, q, d, s0, eta)
                    if G is None:
                        skipped += 1
                        continue
                    tm, g = parts(w, q, s0, d)
                    de = 1 - 2 * eta
                    L0 = X.G_lead(de, tm["Pd"])
                    out.append(dict(nm=nm, d=d, s0=s0, eta=eta, de=de, G=G, L0=L0, L1=L0 * (1 + tm["c1"] * de), Lm=L0 * (1 + (tm["c1"] - tm["c_hub"]) * de), c1=tm["c1"],
                                    ident=abs(tm["c1"] - g[2] / g[1]) <= 1e-9 * abs(tm["c1"])))
    return out, skipped


def err(r, k):
    return abs(r[k] / r["G"] - 1)


def pair_list():
    """(A weights, B weights, quota, removed index j, B index of d, A index of d, B name) for every pair of the pair set."""
    out = []
    for nm, (w, q) in list(FRESH.items()) + [(k, v) for k, v in OLD.items() if len(v[0]) == 5]:
        if len(w) != 5:
            continue
        for j in dvals(w):
            wa = w[:j] + w[j + 1:]
            if not (Num(wa, q, 0.25).f > 0.5 and not has_dummy(wa, q)):
                continue
            for i in dvals(w, skip=j):
                out.append((wa, w, q, j, i, i if i < j else i - 1, nm))
    return out


def G_pair_at(pr, s0, eta):
    wa, wb, q, j, ib, ia, nm = pr
    ga, gb = G_exact(wa, q, ia, s0, eta), G_exact(wb, q, ib, s0, eta)
    return None if ga is None or gb is None else (ga, gb)


def exact_crossover(pr, s0):
    """First sign change of G_B - G_A as eta decreases from 0.495 to 0.30 (a = 1 at both members), by bisection; None if none."""
    prev = None
    for k in range(40):
        eta = 0.495 - 0.005 * k
        p = G_pair_at(pr, s0, eta)
        if p is None:
            prev = None
            continue
        v = p[1] - p[0]
        if prev is not None and prev[1] * v < 0:
            lo, hi, vl = eta, prev[0], v
            for _ in range(50):
                m = (lo + hi) / 2
                pm = G_pair_at(pr, s0, m)
                if pm is None:
                    return None
                vm = pm[1] - pm[0]
                if vl * vm <= 0:
                    hi = m
                else:
                    lo, vl = m, vm
            return (lo + hi) / 2
        prev = (eta, v)
    return None


def series_root(gA, gB):
    """Smallest positive root in (0, 0.4] of sum_{k=1..6} (gB[k] - gA[k]) delta^(k-1)."""
    p = lambda de: sum((gB[k] - gA[k]) * de ** (k - 1) for k in range(1, 7))
    prev_d, prev_v = 0.0005, p(0.0005)
    for k in range(2, 801):
        de = 0.0005 * k
        v = p(de)
        if prev_v * v < 0:
            lo, hi = prev_d, de
            for _ in range(60):
                m = (lo + hi) / 2
                if p(lo) * p(m) <= 0:
                    hi = m
                else:
                    lo = m
            return (lo + hi) / 2
        prev_d, prev_v = de, v
    return None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--jobs", type=int, default=2)
    a_ = ap.parse_args()
    jobs = max(1, min(a_.jobs, 2))
    quick = a_.quick
    roots_set = ROOTS_QUICK if quick else ROOTS_FULL
    fresh_n, old_n = list(FRESH), list(OLD)
    c1 = all(Num(w, q, 0.25).f > 0.5 and not has_dummy(w, q) for w, q in RULES.values())
    with Pool(jobs) as pool:
        c1 &= all(pool.map(control1, sorted({nm for nm, _, _ in roots_set}), chunksize=1))
    c2 = all(ordered_cuts(k) == pyphi_order(k) for k in (5, 6))
    rf, skf = rows_for(fresh_n, E3)
    ro, sko = rows_for(old_n, E3)
    c3 = all(r["ident"] for r in rf + ro)
    print(f"C1 TPM builder equals input_tpm at eps = 0 for the PyPhi rules, and f > 1/2 with no dummy voter for all {len(RULES)} rules: {'PASS' if c1 else 'FAIL'}", flush=True)
    print(f"C2 derived ordered partition list equals PyPhi's as a sequence (N = 5, 6): {'PASS' if c2 else 'FAIL'}", flush=True)
    print(f"C3 the closed-form c_1 equals g_2/g_1 of the order-6 series within 1e-9 at all {len(rf) + len(ro)} rows: {'PASS' if c3 else 'FAIL'}", flush=True)
    if not (c1 and c2 and c3):
        raise SystemExit("CONTROL FAILED")
    sel = lambda rows, es: [r for r in rows if r["eta"] in es]
    # H1, H2
    out = {}
    h1r, h2r = sel(rf, E1), sel(ro, E1)
    for tag, rows, nrule in (("H1", h1r, len(fresh_n)), ("H2", h2r, len(old_n))):
        ok = sum(err(r, "L1") <= 0.05 for r in rows)
        mx = max(err(r, "L1") for r in rows)
        m0 = max(err(r, "L0") for r in rows)
        mh = [max(err(r, "L1") for r in rows if r["s0"] == s) for s in (0, 1)]
        out[tag] = len(rows) > 0 and ok == len(rows)
        word = "fresh" if tag == "H1" else "old"
        print(f"{tag} L1 = L0 (1 + c_1 delta) is within 5% of G at {ok} of {len(rows)} rows ({nrule} {word} rules, eta 0.49, 0.495, 0.499; max error {mx:.4f}, hub 0 {mh[0]:.4f}, hub 1 {mh[1]:.4f}; "
              f"the leading limit L0 up to {m0:.4f}): {out[tag]}", flush=True)
        for r in rows:
            if err(r, "L1") > 0.05:
                print(f"  {tag} miss: {r['nm']} d={r['d']} hub {r['s0']} eta {r['eta']}: error {err(r, 'L1'):.4f}", flush=True)
    clo = sum(err(r, "L1") < err(r, "L0") for r in h1r + h2r)
    out["H2"] = out["H2"] and clo == len(h1r + h2r)
    print(f"H2 (cont.) L1 is closer to G than L0 at {clo} of {len(h1r + h2r)} rows of H1 and H2 (fresh rules skipped for a != 1: {skf}; old rules: {sko}): {clo == len(h1r + h2r)}", flush=True)
    # H3
    allr = sel(rf + ro, E3)
    b3 = sum(err(r, "L1") <= (r["c1"] * r["de"]) ** 2 for r in allr)
    out["H3"] = len(allr) > 0 and b3 == len(allr)
    r47 = [r for r in allr if r["eta"] == 0.47]
    print(f"H3 |L1/G - 1| <= (c_1 delta)^2 at {b3} of {len(allr)} rows (eta 0.47, 0.49, 0.495, 0.499; at eta 0.47 the max error is {max(err(r, 'L1') for r in r47):.4f}, "
          f"{sum(err(r, 'L1') <= 0.05 for r in r47)} of {len(r47)} rows within 5%): {out['H3']}", flush=True)
    for r in allr:
        if err(r, "L1") > (r["c1"] * r["de"]) ** 2:
            print(f"  H3 miss: {r['nm']} d={r['d']} hub {r['s0']} eta {r['eta']}: error {err(r, 'L1'):.5f} > {(r['c1'] * r['de']) ** 2:.5f}", flush=True)
    # H4
    by = {}
    for r in rf + ro:
        by.setdefault((r["nm"], r["d"], r["s0"]), {})[r["eta"]] = r
    rat = []
    for k, v in by.items():
        if err(v[0.495], "L1") > 1e-7:
            rat.append((err(v[0.49], "L1") / err(v[0.495], "L1"), k))
    ok4 = sum(3.0 <= t <= 5.0 for t, _ in rat)
    out["H4"] = len(rat) > 0 and ok4 == len(rat)
    print(f"H4 err(0.49)/err(0.495) lies in [3.0, 5.0] at {ok4} of {len(rat)} rows ({len(by) - len(rat)} rows with an error below 1e-7 at 0.495 skipped; range of the ratio [{min(t for t, _ in rat):.2f}, {max(t for t, _ in rat):.2f}]): {out['H4']}", flush=True)
    for t, k in rat:
        if not 3.0 <= t <= 5.0:
            print(f"  H4 miss: {k}: ratio {t:.3f}", flush=True)
    # H5, H7
    pl = pair_list()
    r5, sk5 = [], 0
    for pr in pl:
        wa, wb, q, j, ib, ia, nm = pr
        for s0 in (0, 1):
            for eta in PAIR_ETAS:
                p = G_pair_at(pr, s0, eta)
                if p is None:
                    sk5 += 1
                    continue
                ta, _ = parts(wa, q, s0, ia)
                tb, _ = parts(wb, q, s0, ib)
                de = 1 - 2 * eta
                l1a, l1b = X.G_next(de, ta["Pd"], ta["c1"]), X.G_next(de, tb["Pd"], tb["c1"])
                r5.append(dict(pair=f"{wa}->{nm}", d=ib, s0=s0, eta=eta, tied=ta["Pd"] == tb["Pd"], ok=(p[1] > p[0]) == (l1b > l1a), okP=(p[1] > p[0]) == (tb["Pd"] > ta["Pd"])))
    ok5 = sum(r["ok"] for r in r5)
    tied = [r for r in r5 if r["tied"]]
    unt = [r for r in r5 if not r["tied"]]
    out["H5"] = len(r5) > 0 and ok5 == len(r5) and len(tied) > 0
    print(f"H5 sign(G_B - G_A) = sign(L1(B) - L1(A)) at {ok5} of {len(r5)} pair rows (eta 0.49, 0.495; {len(pl)} pairs; {len(tied)} rows with P_d(A) = P_d(B), {sum(r['ok'] for r in tied)} of them correct; "
          f"{sk5} rows skipped for a != 1); the leading rule sign(P_d(B) - P_d(A)) is right at {sum(r['okP'] for r in unt)} of {len(unt)} untied rows: {out['H5']}", flush=True)
    for r in r5:
        if not r["ok"]:
            print(f"  H5 miss: {r['pair']} d={r['d']} hub {r['s0']} eta {r['eta']} tied {r['tied']}", flush=True)
    cr = []
    nocr = fcnone = 0
    for pr in pl:
        wa, wb, q, j, ib, ia, nm = pr
        for s0 in (0, 1):
            ta, ga = parts(wa, q, s0, ia)
            tb, gb = parts(wb, q, s0, ib)
            if ta["Pd"] == tb["Pd"]:
                continue
            ec = exact_crossover(pr, s0)
            if ec is None:
                nocr += 1
                continue
            den = ta["Pd"] * ta["c1"] - tb["Pd"] * tb["c1"]
            d1 = (tb["Pd"] - ta["Pd"]) / den if den != 0 else None
            e1 = (1 - d1) / 2 if d1 is not None and 0 < d1 <= 1 else None
            d6 = series_root(ga, gb)
            e6 = (1 - d6) / 2 if d6 is not None else None
            cr.append(dict(pair=f"{wa}->{nm}", d=ib, s0=s0, ec=ec, e1=e1, e6=e6))
    ok7a = sum(r["e1"] is not None and abs(r["e1"] - r["ec"]) <= 0.06 for r in cr)
    ok7b = sum(r["e6"] is not None and abs(r["e6"] - r["ec"]) <= 0.005 for r in cr)
    out["H7a"] = len(cr) > 0 and ok7a == len(cr)
    out["H7b"] = len(cr) > 0 and ok7b == len(cr)
    d1e = [abs(r["e1"] - r["ec"]) for r in cr if r["e1"] is not None]
    d6e = [abs(r["e6"] - r["ec"]) for r in cr if r["e6"] is not None]
    print(f"H7a first-order eta_c within 0.06 of the exact eta_c at {ok7a} of {len(cr)} crossovers in [0.30, 0.495] ({nocr} untied pair rows without a crossover there; largest error {max(d1e):.4f}): {out['H7a']}", flush=True)
    print(f"H7b order-6 eta_c within 0.005 of the exact eta_c at {ok7b} of {len(cr)} crossovers (largest error {max(d6e):.5f}): {out['H7b']}", flush=True)
    for r in cr:
        if not (r["e1"] is not None and abs(r["e1"] - r["ec"]) <= 0.06):
            print(f"  H7a miss: {r['pair']} d={r['d']} hub {r['s0']}: eta_c {r['ec']:.4f}, first-order {r['e1'] if r['e1'] is None else round(r['e1'], 4)}", flush=True)
        if not (r["e6"] is not None and abs(r["e6"] - r["ec"]) <= 0.005):
            print(f"  H7b miss: {r['pair']} d={r['d']} hub {r['s0']}: eta_c {r['ec']:.4f}, order-6 {r['e6'] if r['e6'] is None else round(r['e6'], 4)}", flush=True)
    # H6
    r6 = []
    for r in sel(rf + ro, E1):
        eg = eps_inf(r["G"])
        if eg <= 0.5 - 1e-5:
            r6.append((abs(eps_inf(r["L1"]) - eg), abs(eps_inf(r["L0"]) - eg), r))
    ok6 = sum(a <= 0.002 and a < b for a, b, _ in r6)
    out["H6"] = len(r6) > 0 and ok6 == len(r6)
    print(f"H6 eps_inf(L1) is within 0.002 of eps_inf(G) and closer than eps_inf(L0) at {ok6} of {len(r6)} rows (largest error of L1 {max(a for a, _, _ in r6):.5f}, of L0 {max(b for _, b, _ in r6):.5f}): {out['H6']}", flush=True)
    for a, b, r in r6:
        if not (a <= 0.002 and a < b):
            print(f"  H6 miss: {r['nm']} d={r['d']} hub {r['s0']} eta {r['eta']}: {a:.5f} vs {b:.5f}", flush=True)
    # H9
    hub0 = [r for r in h1r if r["s0"] == 0]
    need = [r for r in hub0 if err(r, "L1") <= 0.05 < err(r, "Lm")]
    out["H9"] = len(need) > 0
    print(f"H9 without the f_s0 term the form is off by more than 5% at {len(need)} of {len(hub0)} hub-0 rows of H1 where L1 is within 5% (largest error without the term {max(err(r, 'Lm') for r in hub0):.4f}, "
          f"with it {max(err(r, 'L1') for r in hub0):.4f}): {out['H9']}", flush=True)
    # PyPhi roots
    fam = []
    for nm, eta, xd in roots_set:
        w, q = RULES[nm]
        for s0 in (0, 1):
            x = lone_x(len(w), 0, 0)
            if a_of(w, q, eta, s0, x, 0) != 1:
                print(f"  root family {nm} eta {eta} hub {s0}: a != 1, not scored", flush=True)
                continue
            rs = roots_t(fam_g(nm, eta, s0, x))
            if len(rs) == 1:
                fam.append((nm, s0, x, rs[0], eta))
            else:
                print(f"  root family {nm} eta {eta} hub {s0}: {len(rs)} roots, not scored", flush=True)
    ct = []
    for fi, (nm, s0, x, es, eta) in enumerate(fam):
        for dl in DL:
            ct.append((nm, s0, x, eta, fam_ev(len(x), 0, es + dl), "root", f"{fi}:{dl}"))
    print(f"PyPhi roots (dissenter = voter 1, others {OTHER}): {len(fam)}; cut points {len(ct)}", flush=True)
    with Pool(jobs) as pool:
        cr_ = pool.map(cutpt, ct, chunksize=1)
    print(f"every partition evaluated by PyPhi: {sum(r['n_cuts'] for r in cr_)} partitions", flush=True)
    h8 = len(fam) >= (2 if quick else 4)
    for fi, (nm, s0, x, es, eta) in enumerate(fam):
        rr = {r["tag"].split(":")[1]: r for r in cr_ if r["tag"].split(":")[0] == str(fi)}
        lo, mid, hi = rr[str(-1e-6)], rr["0.0"], rr[str(1e-6)]
        bside = hi if hi["win"] == "B" else lo
        w, q = RULES[nm]
        ms = cond(specs(w, q, eta, bside["ev"], s0, x), bside["c0"])["msets"]
        tm, _ = parts(w, q, s0, 0)
        de = 1 - 2 * eta
        eg = eps_inf(kappa_closed_G(w, q, eta, s0, x, 0, 1))
        e1_, e0_ = eps_inf(X.G_next(de, tm["Pd"], tm["c1"])), eps_inf(X.G_lead(de, tm["Pd"]))
        good = (lo["win"] in ("A", "B") and hi["win"] in ("A", "B") and lo["win"] != hi["win"] and lo["ok"] and hi["ok"] and mid["ok"] and mid["classes"] == ["A", "B"]
                and ms == [(0,)] and all(r["h1"] for r in (lo, mid, hi)) and abs(es - eg) <= 1e-4 and abs(es - e1_) < abs(es - e0_) and (eta != 0.49 or abs(es - e1_) <= 0.002))
        h8 &= good
        print(f"  root {nm} eta {eta} hub {s0} x={''.join(map(str, x))} e*={es:.9f}: {lo['win']} below, {hi['win']} above, PyPhi at e* {mid['classes']}, B cut severs voters {[m + 1 for m in ms[0]]}; "
              f"eps_inf from G {eg:.6f}, from L1 {e1_:.6f}, from L0 {e0_:.6f}: {good}", flush=True)
    out["H8"] = h8
    print(f"H8 PyPhi's weakest cut switches from branch A to out({{voter 1}}) at {len(fam)} roots with both at e* (per-partition phi as derived, max abs error {max(r['err'] for r in cr_):.1e}), "
          f"e* equals eps_inf(G) within 1e-4 and eps_inf(L1) is closer to e* than eps_inf(L0): {h8}", flush=True)
    h10 = all(r["h7"] for r in cr_)
    gaps = [r["sia_gap"] for r in cr_]
    out["H10"] = h10
    print(f"H10 PyPhi's sia equals the list-order scan that stops at the first non-positive partition at {sum(r['h7'] for r in cr_)} of {len(cr_)} points; sia equals the true minimum at "
          f"{sum(abs(gg) <= TOL for gg in gaps)} of {len(cr_)} points; sia - true minimum ranges over [{min(gaps):+.6f}, {max(gaps):+.6f}]: {h10}", flush=True)
    order = ["H1", "H2", "H3", "H4", "H5", "H6", "H7a", "H7b", "H8", "H9", "H10"]
    sc = {k: out[k] for k in order}
    print("tally: " + ", ".join(f"{k} {'S' if v else 'R'}" for k, v in sc.items()), flush=True)
    if a_.write:
        rd = lambda r: {k: (round(v, 8) if isinstance(v, float) else v) for k, v in r.items()}
        res = dict(scores=sc, fresh_rules=FRESH, rows_fresh=[rd(r) for r in rf], rows_old=[rd(r) for r in ro], pair_rows=r5, crossovers=[rd(r) for r in cr],
                   roots=[dict(rule=nm, s0=s0, x="".join(map(str, x)), e_star=es, eta=eta) for nm, s0, x, es, eta in fam], cut_rows=cr_,
                   sia_gap=dict(min=min(gaps), max=max(gaps), equal=sum(abs(gg) <= TOL for gg in gaps), points=len(cr_)))
        Path(__file__).parent.joinpath("results").mkdir(exist_ok=True)
        Path(__file__).parent.joinpath("results", "results.json").write_text(json.dumps(res, separators=(",", ":"), default=str) + "\n")
    if quick:
        print("QUICK PASS" if all(sc.values()) else "QUICK FAIL", flush=True)


if __name__ == "__main__":
    main()
