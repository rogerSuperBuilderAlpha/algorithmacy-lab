"""input_noise_negative_onset (FS-36): where do whole-system negatives first appear in input-noise hubs above
eta = 0.30, and are they cause-side or effect-side?

python org_frontier/studies/input_noise_negative_onset/study.py --quick                    # CI: C1, C2 + 2-party hubs (seconds)
python org_frontier/studies/input_noise_negative_onset/study.py --compute --jobs 2 --write # full run, writes results/
Hypotheses fixed in hypotheses.md (commit e7ab83c9) before this file existed. At most 2 worker processes.
"""
import argparse
import json
import math
import os
import sys
import time
from collections import Counter, defaultdict
from importlib.metadata import version
from multiprocessing import Pool
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
os.environ.setdefault("PYPHI_WELCOME_OFF", "true")
import numpy as np  # noqa: E402
import pyphi  # noqa: E402
from pyphi import new_big_phi  # noqa: E402

from org_frontier.probes.weighted_quorum.input_noise.probe_input_noise import input_tpm  # noqa: E402

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False
TOL = 1e-9
GRID = tuple(round(0.30 + 0.01 * i, 2) for i in range(21))  # 0.30 ... 0.50
BISECT_WIDTH = 1e-5


def states(n):
    return [tuple((k >> i) & 1 for i in range(n)) for k in range(2 ** n)]  # little-endian


def cm_numeric(tpm):
    nn = tpm.shape[1]
    cm = np.zeros((nn, nn), dtype=int)
    for j in range(nn):
        for i in range(nn):
            if any(abs(tpm[s, j] - tpm[s ^ (1 << i), j]) > 1e-12 for s in range(2 ** nn)):
                cm[i, j] = 1
    return cm


def table_of(w, q):
    n = len(w)
    return tuple(int(sum(wi * ((x >> i) & 1) for i, wi in enumerate(w)) >= q) for x in range(2 ** n))


def dual_table(t, n):
    full = 2 ** n - 1
    return tuple(1 - t[full ^ x] for x in range(2 ** n))


def hub_fs(t, n):
    """Noise-free rule: node 0 = hub S reads parties 1..n through table t; every party copies S."""
    s_rule = lambda s: t[sum(s[i + 1] << i for i in range(n))]  # noqa: E731
    return [s_rule] + [(lambda s: s[0]) for _ in range(n)]


def hub_tables():
    """Same 18 unique tables, same order and names as negative_phi_cause_vs_effect (#1456)."""
    order = []
    for n in (2, 3, 4):
        for k in range(1, n + 1):
            order.append((f"{k}of{n}", (1,) * n, k))
    for w in ((2, 1, 1), (2, 1, 1, 1), (3, 2, 1, 1)):
        for q in range(1, sum(w) + 1):
            order.append(("w" + "".join(map(str, w)) + f"q{q}", w, q))
    uniq = {}
    for name, w, q in order:
        uniq.setdefault((len(w), table_of(w, q)), []).append(name)
    return uniq


def unanimous(names):
    for nm in names:
        if "of" in nm and not nm.startswith("w"):
            k, n = map(int, nm.split("of"))
            if k in (1, n):
                return True
    return False


def net_for(t, n, e):
    tpm = input_tpm(t, n, e)
    return pyphi.Network(tpm, cm=cm_numeric(tpm))


# ---------------------------------------------------------------- diagnostics (as in #1456)
def spec_prob(ria):
    st = ria.specified_state
    st = tuple(getattr(st, "state", st))
    if len(st) and isinstance(st[0], (tuple, list, np.ndarray)):
        st = tuple(st[0])
    rep, prep = np.asarray(ria.repertoire), np.asarray(ria.partitioned_repertoire)
    if rep.size == 1 and prep.size == 1:
        return float(rep.ravel()[0]), float(prep.ravel()[0]), st
    if rep.size != 2 ** len(st) or prep.size != 2 ** len(st):
        return float("nan"), float("nan"), st
    return float(rep.reshape([2] * len(st))[st]), float(prep.reshape([2] * len(st))[st]), st


def diag(net, st, nodes):
    try:
        r = new_big_phi.sia(pyphi.Subsystem(net, st, nodes=nodes))
    except pyphi.exceptions.StateUnreachableError:
        return None
    out = dict(phi=float(r.phi), cause_phi=float("nan"), effect_phi=float("nan"), partition="")
    if r.cause is not None and r.effect is not None:
        out.update(cause_phi=float(r.cause.phi), effect_phi=float(r.effect.phi),
                   partition=str(r.partition).replace("\n", " "))
        for side in ("cause", "effect"):
            ria = getattr(r, side)
            pu, pc, ss = spec_prob(ria)
            sel = float(ria.selectivity) if ria.selectivity is not None else float("nan")
            out[side + "_state"] = list(map(int, ss))
            out[side + "_p_uncut"], out[side + "_p_cut"], out[side + "_sel"] = pu, pc, sel
            out[side + "_formula"] = sel * math.log2(pu / pc) if pu > 0 and pc > 0 else float("nan")
    return out


def side_of(d):
    if d["phi"] >= -TOL:
        return "nonneg"
    c, e = d["cause_phi"] < -TOL, d["effect_phi"] < -TOL
    return "both" if c and e else "cause" if c else "effect" if e else "other"


def formula_ok(d, side):
    return (abs(d[side + "_formula"] - d[side + "_phi"]) < TOL and abs(d["phi"] - d[side + "_phi"]) < TOL
            and d[side + "_p_cut"] > d[side + "_p_uncut"])


def preds_of(fs, n, st):
    return sum(1 for s in states(n) if tuple(f(s) for f in fs) == st)


def run_task(task):
    """task = (name, n, t, e). One row per state PyPhi accepts."""
    name, n, t, e = task
    net = net_for(t, n, e)
    fs = hub_fs(t, n)
    rows = []
    for st in states(n + 1):
        d = diag(net, st, tuple(range(n + 1)))
        if d is None:
            continue
        rows.append(dict(form=name, n=n, e=e, state=list(st), preds=preds_of(fs, n + 1, st),
                         parties_agree=len(set(st[1:])) == 1, **d))
    return rows


def bisect_task(task):
    """task = (name, n, t, state, lo, hi) with phi(lo) >= -TOL and phi(hi) < -TOL. Bisect to width <= BISECT_WIDTH."""
    name, n, t, st, lo, hi = task
    st = tuple(st)
    nodes = tuple(range(n + 1))
    dlo, dhi = diag(net_for(t, n, lo), st, nodes), diag(net_for(t, n, hi), st, nodes)
    steps = 0
    while hi - lo > BISECT_WIDTH:
        mid = (lo + hi) / 2
        dm = diag(net_for(t, n, mid), st, nodes)
        steps += 1
        if dm["phi"] < -TOL:
            hi, dhi = mid, dm
        else:
            lo, dlo = mid, dm
    return dict(form=name, n=n, state=list(st), lo=lo, hi=hi, steps=steps, lo_d=dlo, hi_d=dhi)


# ---------------------------------------------------------------- controls
def controls():
    ok = True
    t13 = table_of((1, 1, 1), 1)
    got = {e: diag(net_for(t13, 3, e), (0, 0, 0, 0), (0, 1, 2, 3))["phi"] for e in (0.35, 0.36)}
    a4 = diag(net_for(table_of((1, 1, 1, 1), 1), 4, 0.33), (0, 0, 0, 0, 0), (0, 1, 2, 3, 4))["phi"]
    p = abs(got[0.35] - 0.311846) < 1e-6 and abs(got[0.36] + 0.181471) < 1e-6 and abs(a4 + 0.184887) < 1e-6
    ok &= p
    print(f"C1 OR3 0000 e=0.35 {got[0.35]:.6f} e=0.36 {got[0.36]:.6f}; ANY4 00000 e=0.33 {a4:.6f} {'PASS' if p else 'FAIL'}")
    d = diag(net_for(t13, 3, 0.30), (0, 0, 0, 0), (0, 1))
    p = (abs(d["phi"] + 0.131783) < 1e-6 and abs(d["effect_phi"] + 0.131783) < 1e-6
         and abs(d["cause_phi"] - 0.339799) < 1e-6 and side_of(d) == "effect")
    ok &= p
    print(f"C2 OR3 e=0.30 {{S,P1}} 0000 phi={d['phi']:.6f} cause={d['cause_phi']:.6f} effect={d['effect_phi']:.6f} "
          f"side={side_of(d)} {'PASS' if p else 'FAIL'}")
    return ok


def check_duality(by, uniq):
    worst, pairs = 0.0, 0
    for (n, t), names in uniq.items():
        b = uniq.get((n, dual_table(t, n)))
        if b is None or names[0] >= b[0]:
            continue
        pairs += 1
        for e in GRID:
            ra = {tuple(r["state"]): r for r in by[(names[0], e)]}
            rb = by[(b[0], e)]
            if len(ra) != len(rb):
                worst = float("inf")
            for r in rb:
                q = ra[tuple(1 - x for x in r["state"])]
                for k in ("phi", "cause_phi", "effect_phi"):
                    if not (math.isnan(q[k]) and math.isnan(r[k])):
                        worst = max(worst, abs(q[k] - r[k]))
    return pairs, worst


def fmt_state(st):
    return "".join(map(str, st))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--compute", action="store_true")
    ap.add_argument("--jobs", type=int, default=1)
    ap.add_argument("--write", action="store_true")
    a = ap.parse_args()
    jobs = max(1, min(a.jobs, 2))  # hard cap: 2 workers
    t0 = time.time()
    if not controls():
        raise SystemExit("CONTROL FAILED")
    uniq = hub_tables()
    names = {v[0]: v for v in uniq.values()}
    print(f"design: {len(uniq)} unique hub tables x {len(GRID)} rates ({GRID[0]}..{GRID[-1]})")
    if a.quick:
        rows = [r for (n, t), v in uniq.items() if n == 2 for e in (0.30, 0.40, 0.50) for r in run_task((v[0], n, t, e))]
        neg = [r for r in rows if r["phi"] < -TOL]
        print(f"[quick 2-party hubs e=0.30/0.40/0.50] states={len(rows)} negative={len(neg)} "
              f"sides={dict(Counter(side_of(r) for r in neg))} "
              f"max|phi| at 0.50={max(abs(r['phi']) for r in rows if r['e'] == 0.50):.2e}")
        print(f"quick total {time.time() - t0:.1f}s")
        return
    if not a.compute:
        return
    tasks = [(v[0], n, t, e) for (n, t), v in uniq.items() for e in GRID]
    tasks.sort(key=lambda x: -x[1])  # big systems first
    with Pool(jobs) as pool:
        out = pool.map(run_task, tasks, chunksize=1)
    by = {(tk[0], tk[3]): o for tk, o in zip(tasks, out)}
    rows = [r for o in out for r in o]
    print(f"grid: {len(rows)} states scored ({time.time() - t0:.1f}s)")

    pairs, worst = check_duality(by, uniq)
    c3 = pairs > 0 and worst < TOL
    print(f"C3 duality: {pairs} dual pairs x {len(GRID)} rates, max |diff| = {worst:.2e} {'PASS' if c3 else 'FAIL'}")
    end = [r for r in rows if r["e"] == 0.50]
    c4 = len(end) > 0 and all(abs(r["phi"]) <= TOL for r in end)
    print(f"C4 eta=0.50: {len(end)} states, max |phi| = {max(abs(r['phi']) for r in end):.2e} {'PASS' if c4 else 'FAIL'}")
    if not (c3 and c4):
        raise SystemExit("CONTROL FAILED")

    below = [r for r in rows if r["e"] < 0.50]
    neg = [r for r in below if r["phi"] < -TOL]
    sides = Counter(side_of(r) for r in neg)
    print(f"[grid eta 0.30-0.49] states={len(below)} negative={len(neg)} sides={dict(sides)} "
          f"min={min([r['phi'] for r in neg], default=0):.6f}")
    print(f"  states per table per rate: {sorted(Counter(len(o) for o in out).items())}")
    tbl = defaultdict(list)
    for r in neg:
        tbl[r["form"]].append(r)
    for (n, t), v in uniq.items():
        rs = tbl.get(v[0], [])
        if not rs:
            print(f"  {v[0]:>12} (aliases {v}): no negatives; min phi {min(r['phi'] for r in below if r['form'] == v[0]):.6f}")
            continue
        es = sorted({r["e"] for r in rs})
        stc = Counter(fmt_state(r["state"]) for r in rs)
        print(f"  {v[0]:>12} (aliases {v}): {len(rs)} negatives, rates {es[0]:.2f}-{es[-1]:.2f}, states {dict(stc)}, "
              f"sides {dict(Counter(side_of(r) for r in rs))}, min {min(r['phi'] for r in rs):.6f}")

    # onset bisection
    btasks = []
    seq = defaultdict(list)
    for r in below:
        seq[(r["form"], fmt_state(r["state"]))].append(r)
    first_grid_neg = []
    for key, rs in seq.items():
        rs.sort(key=lambda r: r["e"])
        if rs[0]["phi"] < -TOL:
            first_grid_neg.append(key)
        for r0, r1 in zip(rs, rs[1:]):
            if r0["phi"] >= -TOL and r1["phi"] < -TOL:
                n = r0["n"]
                t = [tt for (nn, tt), v in uniq.items() if v[0] == r0["form"]][0]
                btasks.append((r0["form"], n, t, r0["state"], r0["e"], r1["e"]))
    print(f"onset intervals to bisect: {len(btasks)}; negative already at eta=0.30: {first_grid_neg}")
    with Pool(jobs) as pool:
        ons = pool.map(bisect_task, btasks, chunksize=1)
    for o in sorted(ons, key=lambda o: (o["form"], o["hi"])):
        lo, hi = o["lo_d"], o["hi_d"]
        print(f"  onset {o['form']:>12} state {fmt_state(o['state'])}: eta in ({o['lo']:.6f}, {o['hi']:.6f}] "
              f"phi {lo['phi']:.6f} -> {hi['phi']:.6f}; cause {lo['cause_phi']:.6f} -> {hi['cause_phi']:.6f}; "
              f"effect {lo['effect_phi']:.6f} -> {hi['effect_phi']:.6f}; side at hi {side_of(hi)}; "
              f"partition lo [{lo['partition']}] hi [{hi['partition']}]")

    # examples
    for r in sorted(neg, key=lambda r: r["phi"])[:3]:
        s = side_of(r) if side_of(r) in ("cause", "effect") else "cause"
        print(f"  example {r['form']} e={r['e']:.2f} state {fmt_state(r['state'])}: phi {r['phi']:.6f} side {side_of(r)} "
              f"spec state {r.get(s + '_state')} p_uncut {r.get(s + '_p_uncut', float('nan')):.6f} "
              f"p_cut {r.get(s + '_p_cut', float('nan')):.6f} sel {r.get(s + '_sel', float('nan')):.6f} "
              f"cause {r['cause_phi']:.6f} effect {r['effect_phi']:.6f} preds {r['preds']} [{r['partition']}]")

    # scoring
    first = {}
    for o in ons:
        if o["form"] not in first or o["hi"] < first[o["form"]][0]["hi"] - 1e-12:
            first[o["form"]] = [o]
        elif abs(o["hi"] - first[o["form"]][0]["hi"]) <= 1e-12:
            first[o["form"]].append(o)
    h1_rows = [o["hi_d"] for v in first.values() for o in v]
    h1 = (len(first) > 0 and not first_grid_neg
          and all(d["effect_phi"] < -TOL and d["cause_phi"] >= -TOL for d in h1_rows))
    print("first negative per table: " + "; ".join(
        f"{k} eta<={v[0]['hi']:.6f} states {[fmt_state(o['state']) for o in v]} sides {[side_of(o['hi_d']) for o in v]}"
        for k, v in sorted(first.items())))

    def fok(r):
        s = side_of(r)
        return s in ("cause", "effect") and formula_ok(r, s)

    h2 = all(fok(r) for r in neg) and len(neg) > 0
    print(f"H2 check: formula holds for {sum(fok(r) for r in neg)}/{len(neg)} negatives")
    h3 = all(r["preds"] > 0 for r in neg) and len(neg) > 0
    print(f"H3 check: negatives with a noiseless predecessor {sum(r['preds'] > 0 for r in neg)}/{len(neg)}; "
          f"all scored states with one {sum(r['preds'] > 0 for r in rows)}/{len(rows)}; parties agree in "
          f"{sum(r['parties_agree'] for r in rows)}/{len(rows)}")
    negforms = sorted(tbl)
    h4 = all(unanimous(names[f]) for f in negforms) and len(negforms) > 0
    print(f"H4 check: tables with negatives {negforms}; non-unanimous among them "
          f"{[f for f in negforms if not unanimous(names[f])]}")
    h5 = len(ons) > 0 and all(o["lo_d"]["phi"] >= 0.05 and o["hi_d"]["phi"] <= -0.05 for o in ons)
    print(f"H5 check: jump onsets {sum(o['lo_d']['phi'] >= 0.05 and o['hi_d']['phi'] <= -0.05 for o in ons)}/{len(ons)}; "
          f"smallest lower-end phi {min((o['lo_d']['phi'] for o in ons), default=0):.6f}, "
          f"largest upper-end phi {max((o['hi_d']['phi'] for o in ons), default=0):.6f}")
    back = []
    for key, rs in seq.items():
        seen = False
        for r in rs:
            if r["phi"] < -TOL:
                seen = True
            elif seen:
                back.append((key, r["e"], round(r["phi"], 6)))
    h6 = len(back) == 0 and len(neg) > 0
    print(f"H6 check: returns to >= 0 after a negative: {len(back)} {back[:8]}")
    nomax = []
    for (n, t), v in uniq.items():
        for e in GRID[:-1]:
            mx = max(r["phi"] for r in by[(v[0], e)])
            if mx <= TOL:
                nomax.append((v[0], e, round(mx, 6)))
    h7 = len(nomax) == 0
    print(f"H7 check: (table, rate) cells with no positive state: {len(nomax)} {nomax[:10]}")
    h = dict(H1=h1, H2=h2, H3=h3, H4=h4, H5=h5, H6=h6, H7=h7)
    for k, v in h.items():
        print(f"{k}: {'SUPPORTED' if v else 'REFUTED'}")
    print(f"total compute {time.time() - t0:.1f}s with --jobs {jobs}")
    if a.write:
        out_dir = Path(__file__).with_name("results")
        out_dir.mkdir(exist_ok=True)
        (out_dir / "results.json").write_text(json.dumps(dict(
            pyphi=version("pyphi"), grid=GRID, bisect_width=BISECT_WIDTH,
            hypotheses={k: "SUPPORTED" if v else "REFUTED" for k, v in h.items()},
            duality=dict(pairs=pairs, max_diff=worst), aliases=[v for v in uniq.values() if len(v) > 1],
            onsets=[dict(form=o["form"], state=fmt_state(o["state"]), lo=o["lo"], hi=o["hi"],
                         lo_phi=round(o["lo_d"]["phi"], 9), hi_phi=round(o["hi_d"]["phi"], 9),
                         lo_cause=round(o["lo_d"]["cause_phi"], 9), hi_cause=round(o["hi_d"]["cause_phi"], 9),
                         lo_effect=round(o["lo_d"]["effect_phi"], 9), hi_effect=round(o["hi_d"]["effect_phi"], 9),
                         side_hi=side_of(o["hi_d"]), partition_lo=o["lo_d"]["partition"],
                         partition_hi=o["hi_d"]["partition"]) for o in ons],
            all_states_columns=["form", "e", "state", "phi", "cause_phi", "effect_phi", "preds", "side"],
            all_states=[[r["form"], r["e"], fmt_state(r["state"]), round(r["phi"], 9), round(r["cause_phi"], 9),
                         round(r["effect_phi"], 9), r["preds"], side_of(r)] for r in rows]), default=str) + "\n")


if __name__ == "__main__":
    main()
