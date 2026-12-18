"""crossover_tol_high: the cutoff of the cancel rule (1e-3, 3e-3, 1e-2, 3e-2, 1e-1) for the Pade [4/4] and [5/5] predictions of the crossover, scored on pairs with new (hub, eta_c) values.

python -m org_frontier.studies.crossover_tol_high.study --jobs 2 --write   # full run
python -m org_frontier.studies.crossover_tol_high.study --quick            # CI check
Hypotheses fixed in hypotheses.md (commit 48717e99) before any code ran on these pairs. expand.py and pairs.py make no PyPhi call; PyPhi (lib.py, nhl.py copied from crossover_resum) is used for the TPM check,
Subsystem, intrinsic information, evaluate_partition (every partition) and sia, with no patch.
"""

import argparse
import collections
import json
import math
from multiprocessing import Pool
from pathlib import Path

import numpy as np

from org_frontier.studies.crossover_tol_high import expand as X
from org_frontier.studies.crossover_tol_high import lib, nhl
from org_frontier.studies.crossover_tol_high import pairs as P
from org_frontier.studies.crossover_tol_high import rules as R
from org_frontier.studies.crossover_tol_high.cuts import Num, ordered_cuts
from org_frontier.studies.crossover_tol_high.derive import TOL, cond, specs
from org_frontier.studies.crossover_tol_high.lib import DL, OTHER, cutpt, eps_inf, fam_ev, fam_g, has_dummy, kappa_closed_G, lone_x, pyphi_order, roots_t

RULES = lib.RULES
HERE = Path(__file__).parent
TOL_E = 0.002
POLE = 0.03
HI = 0.62
CANCEL = 1e-4
ORDER = 11


def eta_of(de):
    return None if de is None else (1 - de) / 2


def form_root(plA, nA, plB, nB, form, hi=HI):
    f = lambda de: X.G_form(plB, nB, de, form) - X.G_form(plA, nA, de, form)
    pd, pv = 0.0005, f(0.0005)
    k = 2
    while 0.0005 * k <= hi:
        de = 0.0005 * k
        v = f(de)
        if pv * v < 0:
            lo, h = pd, de
            for _ in range(60):
                m = (lo + h) / 2
                if f(lo) * f(m) <= 0:
                    h = m
                else:
                    lo = m
            return (lo + h) / 2
        pd, pv = de, v
        k += 1
    return None


def zeros_poles(a, L, M):
    """Real roots in (0, 0.8] of the numerator and of the denominator of the Pade [L/M] of a."""
    p, b = X.pade(a, L, M)
    rr = lambda c: sorted(float(z.real) for z in np.roots(c[::-1]) if abs(z.imag) < 1e-9 and 0 < z.real <= 0.8)
    return rr(p), rr(b)


TAUS = (0.0, 1e-3, 3e-3, 1e-2, 3e-2, 1e-1)


def tc_of(zeros, poles, tau):
    """The smallest real numerator root in (0.002, 0.7] that is not within tau of a real denominator root (delta); eta = (1 - delta) / 2. tau = 0 is the plain prediction."""
    zs = [z for z in zeros if 0.002 < z <= 0.7 and not any(abs(z - p) <= tau for p in poles)]
    return eta_of(zs[0]) if zs else None


def gap_of(zeros, poles):
    g = [abs(z - p) for z in zeros for p in poles if abs(z - p) <= TAUS[-1]]
    return min(g) if g else None


def pad(a, L, M):
    try:
        zs, ps = zeros_poles(a, L, M)
    except np.linalg.LinAlgError:
        return [], [], None, True
    return zs, ps, gap_of(zs, ps), False


def scan(task):
    """One (pair, hub): the exact grid, the exact crossover and, if there is one, every prediction."""
    na, nb, ia, ib, s0 = task
    (wa, qa), (wb, qb) = RULES[na], RULES[nb]
    nA, nB = len(wa), len(wb)
    pr = (na, nb, 0, ia, ib)
    xa, xb = lone_x(nA, ia, 0), lone_x(nB, ib, 0)
    plA, plB = X.polys(wa, qa, s0, xa, ia, 1), X.polys(wb, qb, s0, xb, ib, 1)
    rec = dict(na=na, nb=nb, ia=ia, ib=ib, s0=s0, ec=None, nch=0)
    prev, found, vmax = None, None, 0.0
    for k in range(60):
        eta = 0.495 - 0.005 * k
        p = P.G_pair_at(pr, s0, eta)
        if p is None:
            prev = None
            continue
        v = p[1] - p[0]
        vmax = max(vmax, abs(v))
        if prev is not None and prev[1] * v < 0:
            rec["nch"] += 1
            if found is None:
                lo, hi, vl = eta, prev[0], v
                for _ in range(50):
                    m = (lo + hi) / 2
                    pm = P.G_pair_at(pr, s0, m)
                    if pm is None:
                        break
                    vm = pm[1] - pm[0]
                    if vl * vm <= 0:
                        hi = m
                    else:
                        lo, vl = m, vm
                else:
                    found = (lo + hi) / 2
        prev = (eta, v)
    if vmax <= 1e-10 and prev is not None:  # G_B = G_A to rounding error: no crossover
        rec.update(ident=True, nch=0)
        return rec
    if found is None:
        return rec
    ec = found
    de_c = 1 - 2 * ec
    ga, gb = X.series(wa, qa, s0, xa, ia, 1, ORDER), X.series(wb, qb, s0, xb, ib, 1, ORDER)
    a = [gb[k] - ga[k] for k in range(1, ORDER + 1)]
    ca = P.G_pair_at(pr, s0, ec)
    c3 = ca is not None and abs(X.G_form(plA, nA, de_c, "exact") / ca[0] - 1) <= 1e-9 and abs(X.G_form(plB, nB, de_c, "exact") / ca[1] - 1) <= 1e-9
    z4, p4, g4, s4 = pad(a, 4, 4)
    z5, p5, g5, s5 = pad(a, 5, 5)
    rec.update(ec=ec, c3=c3, gap44=g4, gap55=g5, r22=eta_of(form_root(plA, nA, plB, nB, "p22")))
    for i, tau in enumerate(TAUS):
        rec[f"t44_{i}"] = tc_of(z4, p4, tau)
        rec[f"t55_{i}"] = tc_of(z5, p5, tau)
    return rec


def err(r, k):
    return math.inf if r.get(k) is None else abs(r[k] - r["ec"])


def pairsU():
    out = P.unnested_pairs(4, 5) + P.unnested_pairs(3, 5) + P.unnested_pairs(4, 4)
    return sorted(out)


def build_sets(quick):
    full = pairsU()
    seen = {tuple(x) for x in json.loads(HERE.joinpath("seen_prior.json").read_text())}
    return full, (full[::25] if quick else full), seen


def build_family(new, quick):
    key = lambda r: (r["na"], r["nb"], r["ia"], r["ib"], r["s0"])
    ok = lambda r: r["r22"] is not None and 0.22 <= r["ec"] < 0.30
    return sorted([r for r in new if ok(r)], key=key)[:1 if quick else 2]


def pyphi_block(fam_pairs, jobs):
    fam, byp = [], []
    for r in fam_pairs:
        c = round(r["r22"], 2)
        got = {}
        for eta in (round(c - 0.01, 4), round(c + 0.01, 4)):
            for role, nm, d in (("A", r["na"], r["ia"]), ("B", r["nb"], r["ib"])):
                nm2 = P.register_first(nm, d)
                wr, q = RULES[nm2]
                x = lone_x(len(wr), 0, 0)
                if nhl.a_of(wr, q, eta, r["s0"], x, 0) != 1:
                    print(f"  root family {nm2} eta {eta} hub {r['s0']}: a != 1, not scored", flush=True)
                    continue
                rs = roots_t(fam_g(nm2, eta, r["s0"], x))
                if len(rs) == 1:
                    got[(role, eta)] = len(fam)
                    fam.append((nm2, r["s0"], x, rs[0], eta, wr, q))
                else:
                    print(f"  root family {nm2} eta {eta} hub {r['s0']}: {len(rs)} roots, not scored", flush=True)
        byp.append((r, got))
    c1 = all(lib.control1(f[0]) for f in fam)
    print(f"C1 (PyPhi rules) TPM builder equals input_tpm at eps = 0 for the {len(set(f[0] for f in fam))} PyPhi rules: {'PASS' if c1 else 'FAIL'}", flush=True)
    if not c1:
        raise SystemExit("CONTROL FAILED")
    ct = []
    for fi, (nm, s0, x, es, eta, wr, q) in enumerate(fam):
        for dl in DL:
            ct.append((nm, s0, x, eta, fam_ev(len(x), 0, es + dl), "root", f"{fi}:{dl}"))
    print(f"PyPhi roots (dissenter = voter 1, others {OTHER}): {len(fam)}; cut points {len(ct)}", flush=True)
    with Pool(jobs) as pool:
        crr = pool.map(cutpt, ct, chunksize=1)
    print(f"every partition evaluated by PyPhi: {sum(r['n_cuts'] for r in crr)} partitions", flush=True)
    h = len(fam) >= 4
    for fi, (nm, s0, x, es, eta, wr, q) in enumerate(fam):
        rr = {r["tag"].split(":")[1]: r for r in crr if r["tag"].split(":")[0] == str(fi)}
        lo, mid, hi = rr[str(-1e-6)], rr["0.0"], rr[str(1e-6)]
        bside = hi if hi["win"] == "B" else lo
        ms = cond(specs(wr, q, eta, bside["ev"], s0, x), bside["c0"])["msets"]
        eg = eps_inf(kappa_closed_G(wr, q, eta, s0, x, 0, 1))
        good = (lo["win"] in ("A", "B") and hi["win"] in ("A", "B") and lo["win"] != hi["win"] and lo["ok"] and hi["ok"] and mid["ok"] and mid["classes"] == ["A", "B"]
                and ms == [(0,)] and all(r["h1"] for r in (lo, mid, hi)) and abs(es - eg) <= 1e-4)
        h &= good
        print(f"  root {nm} eta {eta} hub {s0} e*={es:.9f}: {lo['win']} below, {hi['win']} above, PyPhi at e* {mid['classes']}, B cut severs voters {[m + 1 for m in ms[0]]}; eps_inf from G {eg:.6f}: {good}", flush=True)
    nflip = 0
    for r, got in byp:
        c = round(r["r22"], 2)
        signs = []
        for eta in (round(c - 0.01, 4), round(c + 0.01, 4)):
            if ("A", eta) in got and ("B", eta) in got:
                eA, eB = fam[got[("A", eta)]][3], fam[got[("B", eta)]][3]
                p = P.G_pair_at((r["na"], r["nb"], 0, r["ia"], r["ib"]), r["s0"], eta)
                sg = 1 if eB > eA else -1
                okp = p is not None and sg == (-1 if p[1] > p[0] else 1)
                h &= okp
                signs.append(sg)
                print(f"  pair {r['na']} -> {r['nb']} d={r['ia'] + 1},{r['ib'] + 1} hub {r['s0']} eta {eta}: e* {eA:.6f} (A) -> {eB:.6f} (B), G {p[0]:.5f} -> {p[1]:.5f}: {okp}", flush=True)
        if len(signs) == 2:
            h &= signs[0] != signs[1]
            nflip += signs[0] != signs[1]
    h &= nflip > 0
    return fam, byp, crr, h, nflip


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--jobs", type=int, default=2)
    a_ = ap.parse_args()
    jobs = max(1, min(a_.jobs, 2))
    quick = a_.quick
    full, L, seen = build_sets(quick)
    tasks = [(*p, s0) for p in L for s0 in (0, 1)]
    used = {}
    for nm in {t[0] for t in tasks} | {t[1] for t in tasks}:
        n, m = P.mask_of(nm)
        used[nm] = (n, m)
    c1 = all(R.true_fraction(n, m) > 0.5 and not R.has_dummy_mask(n, m) and P.is_monotone(n, m) and Num(*RULES[nm], 0.25).f > 0.5 and not has_dummy(*RULES[nm])
             for nm, (n, m) in used.items())
    c2 = all(ordered_cuts(k) == pyphi_order(k) for k in (4, 5, 6))
    sizes = [len(P.unnested_pairs(4, 5)), len(P.unnested_pairs(3, 5)), len(P.unnested_pairs(4, 4))]
    c4 = sizes == [4579, 765, 324] and len(full) == 5668 and len(seen) == 1734
    print(f"C1 f > 1/2, no dummy voter and monotone for all {len(used)} rules of the sets: {'PASS' if c1 else 'FAIL'}", flush=True)
    print(f"C2 derived ordered partition list equals PyPhi's as a sequence (N = 4, 5, 6): {'PASS' if c2 else 'FAIL'}", flush=True)
    print(f"C4 the unnested pair lists (4 vs 5, 3 vs 5, 4 vs 4 voters) hold {sizes[0]}, {sizes[1]}, {sizes[2]} pairs ({len(full)} in all); seen_prior holds {len(seen)} values: {'PASS' if c4 else 'FAIL'}", flush=True)
    if not (c1 and c2 and c4):
        raise SystemExit("CONTROL FAILED")
    print(f"scanning {len(L)} pairs, both hubs", flush=True)
    with Pool(jobs) as pool:
        recs = pool.map(scan, tasks, chunksize=8)
    cr = [r for r in recs if r["ec"] is not None]
    c3 = all(r["c3"] for r in cr)
    print(f"C3 the exact polynomial form equals the closed-form G within 1e-9 at all {len(cr)} exact crossovers (A and B): {'PASS' if c3 else 'FAIL'}", flush=True)
    c5b = all(r[f"{pk}_{i}"] == r[f"{pk}_0"] for pk, gk in (("t44", "gap44"), ("t55", "gap55")) for i in range(1, len(TAUS)) for r in cr if r[gk] is None or r[gk] > TAUS[i])
    print(f"C5 for every tau and both Pades the tau-prediction equals the plain prediction at every crossover with no zero-pole pair within tau: {'PASS' if c5b else 'FAIL'}", flush=True)
    if not (c3 and c5b):
        raise SystemExit("CONTROL FAILED")
    new = [r for r in cr if (r["s0"], round(r["ec"], 4)) not in seen]
    print(f"sets: {len(L)} pairs, {len(cr)} crossovers ({sum(r['ec'] < 0.25 for r in cr)} below 0.25); {sum(bool(r.get('ident')) for r in recs)} (pair, hub) rows with G_B = G_A to rounding error (no crossover scored); "
          f"new (hub, eta_c) values: {len(new)} crossovers, {len({(r['s0'], round(r['ec'], 4)) for r in new})} distinct, {sum(r['ec'] < 0.25 for r in new)} below 0.25; seen values: {len(cr) - len(new)} crossovers", flush=True)
    hit = lambda rs, k: sum(err(r, k) <= TOL_E for r in rs)
    harm = lambda rs, pk, i: sum(err(r, f"{pk}_0") <= TOL_E and err(r, f"{pk}_{i}") > TOL_E for r in rs)
    rep = lambda rs, pk, i: sum(err(r, f"{pk}_0") > TOL_E and err(r, f"{pk}_{i}") <= TOL_E for r in rs)
    g44 = [r for r in new if r["gap44"] is not None]
    g55 = [r for r in new if r["gap55"] is not None]
    g44a = [r for r in new if r["gap44"] is not None and r["gap44"] <= 1e-3]
    g55a = [r for r in new if r["gap55"] is not None and r["gap55"] <= 1e-3]
    IX = (1, 2, 3, 4, 5)
    H = {pk: [harm(new, pk, i) for i in IX] for pk in ("t44", "t55")}
    HT = {pk: [hit(new, f"{pk}_{i}") for i in range(len(TAUS))] for pk in ("t44", "t55")}
    out = {}
    out["H1"] = None if not (g44a or g55a) else (H["t44"][0] == 0 and H["t55"][0] == 0)
    print(f"H1 harm at tau 1e-3 on N: [4/4] {H['t44'][0]}, [5/5] {H['t55'][0]} ({len(g44a)} and {len(g55a)} new crossovers have a zero-pole pair within 1e-3): " + ("not scored" if out["H1"] is None else str(out["H1"])), flush=True)
    anyg = bool(g44 or g55)
    out["H2"] = None if not anyg else (max(H["t44"] + H["t55"]) >= 1)
    print(f"H2 harm on N at tau 1e-3, 3e-3, 1e-2, 3e-2, 1e-1: [4/4] {H['t44']}, [5/5] {H['t55']}: " + ("not scored" if not anyg else str(out["H2"])), flush=True)
    out["H3"] = None if not g55 else H["t55"][2] >= 1
    print(f"H3 [5/5] harm at tau 1e-2 is {H['t55'][2]}: " + ("not scored" if not g55 else str(out["H3"])), flush=True)
    mono = lambda v: all(v[k] <= v[k + 1] for k in range(len(v) - 1))
    out["H4"] = None if not anyg else (mono(H["t44"]) and mono(H["t55"]))
    print(f"H4 harm non-decreasing in tau: [4/4] {mono(H['t44'])}, [5/5] {mono(H['t55'])}: " + ("not scored" if not anyg else str(out["H4"])), flush=True)
    out["H5"] = None if not g55 else H["t55"][4] >= 0.02 * len(new)
    print(f"H5 [5/5] harm at tau 1e-1 is {H['t55'][4]} of {len(new)} ({100 * H['t55'][4] / max(1, len(new)):.2f}%); the bar is 2%: " + ("not scored" if not g55 else str(out["H5"])), flush=True)
    best = max(HT["t55"][1:4])
    out["H6"] = len(new) > 0 and HT["t55"][5] < best and HT["t55"][4] < best
    print(f"H6 [5/5] hits at tau 1e-3, 3e-3, 1e-2, 3e-2, 1e-1: {HT['t55'][1:]} (plain {HT['t55'][0]}); the hits at 3e-2 and 1e-1 are both below the best of the first three ({best}): {out['H6']}", flush=True)
    shown = 0
    for r in new:
        for pk in ("t44", "t55"):
            for i in IX:
                if err(r, f"{pk}_0") <= TOL_E and err(r, f"{pk}_{i}") > TOL_E and shown < 60:
                    shown += 1
                    gp = r["gap" + pk[1:]]
                    print(f"  harm {pk[1:]} tau {TAUS[i]}: {r['na']} -> {r['nb']} d={r['ia'] + 1},{r['ib'] + 1} hub {r['s0']}: eta_c {r['ec']:.4f}, zero-pole gap {gp:.2e}, prediction {r[f'{pk}_{i}']}", flush=True)
    mx = max(err(r, "r22") for r in new) if new else 0
    out["H7"] = len(new) > 0 and mx <= TOL_E
    print(f"H7 log-[2/2] eta_c within 0.002 of the exact eta_c at {hit(new, 'r22')} of {len(new)} new crossovers (largest error {mx:.6f}): {out['H7']}", flush=True)
    fam, byp, crr, h8, nflip = pyphi_block(build_family(new, quick), jobs)
    out["H8"] = h8
    print(f"H8 PyPhi's weakest cut switches from branch A to out({{voter 1}}) at {len(fam)} roots with both at e* (per-partition phi as derived, max abs error {max(r['err'] for r in crr):.1e}), "
          f"e* equals eps_inf(G) within 1e-4, sign(e*_B - e*_A) = -sign(G_B - G_A) and it flips across the predicted crossover at {nflip} of {len(byp)} pairs: {h8}", flush=True)
    gaps = [r["sia_gap"] for r in crr]
    out["H9"] = all(r["h7"] for r in crr)
    print(f"H9 PyPhi's sia equals the list-order scan that stops at the first non-positive partition at {sum(r['h7'] for r in crr)} of {len(crr)} points; sia equals the true minimum at "
          f"{sum(abs(gg) <= TOL for gg in gaps)} of {len(crr)} points; sia - true minimum ranges over [{min(gaps):+.6f}, {max(gaps):+.6f}]: {out['H9']}", flush=True)
    show = lambda v: "N" if v is None else ("S" if v else "R")
    print("tally: " + ", ".join(f"{k} {show(out[k])}" for k in ["H1", "H2", "H3", "H4", "H5", "H6", "H7", "H8", "H9"]), flush=True)
    # ---- descriptive
    bins = ((0, 1e-3), (1e-3, 3e-3), (3e-3, 1e-2), (1e-2, 3e-2), (3e-2, 1e-1))
    for pk, gk in (("t44", "gap44"), ("t55", "gap55")):
        c = [sum(r[gk] is not None and lo < r[gk] <= hi for r in cr) for lo, hi in bins]
        cn = [sum(r[gk] is not None and lo < r[gk] <= hi for r in new) for lo, hi in bins]
        print(f"D1 (descriptive) {pk[1:]} zero-pole gaps in (0, 1e-3], (1e-3, 3e-3], (3e-3, 1e-2], (1e-2, 3e-2], (3e-2, 1e-1]: all {len(cr)} crossovers {c}, new {cn}", flush=True)
    for nm_, rs in (("all", cr), ("new", new)):
        for pk in ("t44", "t55"):
            print(f"D2 (descriptive) {nm_} ({len(rs)} crossovers) {pk[1:]}: hits plain {hit(rs, pk + '_0')}; tau 1e-3 / 3e-3 / 1e-2 / 3e-2 / 1e-1: hits "
                  + " / ".join(str(hit(rs, f"{pk}_{i}")) for i in IX) + ", harm " + " / ".join(str(harm(rs, pk, i)) for i in IX) + ", repair " + " / ".join(str(rep(rs, pk, i)) for i in IX), flush=True)
    kinds = collections.Counter((len(RULES[r["na"]][0]), len(RULES[r["nb"]][0])) for r in new)
    print("D3 (descriptive) new crossovers by (A voters, B voters): " + ", ".join(f"{k[0]} vs {k[1]}: {v}" for k, v in sorted(kinds.items())), flush=True)
    if quick:
        done = len(new) > 0 and len(fam) >= 4
        print("QUICK RUN COMPLETE: controls pass, N non-empty, PyPhi roots found; the verdicts are the tally line" if done else "QUICK RUN INCOMPLETE", flush=True)
    if a_.write:
        rd = lambda r: {k: (round(v, 7) if isinstance(v, float) else v) for k, v in r.items()}
        res = dict(scores=out, n_pairs=len(L), n_crossovers=len(cr), n_new=len(new),
                   hits=dict(new={pk: HT[pk] for pk in HT}, harm_new=H),
                   harm_rows=[rd(r) for r in cr if any(err(r, f"{pk}_0") <= TOL_E and err(r, f"{pk}_{i}") > TOL_E for pk in ("t44", "t55") for i in IX)],
                   roots=[dict(rule=nm, s0=s0, x="".join(map(str, x)), e_star=es_, eta=eta) for nm, s0, x, es_, eta, wr, q in fam],
                   sia_gap=dict(min=min(gaps), max=max(gaps), equal=sum(abs(gg) <= TOL for gg in gaps), points=len(crr)))
        HERE.joinpath("results").mkdir(exist_ok=True)
        HERE.joinpath("results", "results.json").write_text(json.dumps(res, separators=(",", ":"), default=str) + "\n")
        cols = ["na", "nb", "ia", "ib", "s0", "ec", "gap44", "gap55"] + [f"t44_{i}" for i in range(len(TAUS))] + [f"t55_{i}" for i in range(len(TAUS))]
        lines = [",".join(cols)] + [",".join("" if r.get(c) is None else (f"{r[c]:.6g}" if isinstance(r[c], float) else str(r[c])) for c in cols) for r in new]
        HERE.joinpath("results", "new_crossovers.csv").write_text("\n".join(lines) + "\n")


if __name__ == "__main__":
    main()
