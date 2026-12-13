"""input_noise_onset_five_party (FS-39): where does the whole-system negative Phi of input-noise hubs start for five voters,
and how does the onset move with the number of voters?

python -m org_frontier.studies.input_noise_onset_five_party.study --quick                    # CI: C2 + two controls (seconds)
python -m org_frontier.studies.input_noise_onset_five_party.study --compute --jobs 2 --write # full run, writes results/
Hypotheses fixed in hypotheses.md (commit e7bb0059); trimmed design and checkpointing in Amendment 1 (commit ac07aaa7), committed before the rerun. At most 2 worker processes.
Model, diagnostics and bisection as in input_noise_negative_onset (#1460); five-voter tables added.
"""
import argparse
import hashlib
import json
import math
import os
import re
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


# name, weights, quota; controls first, then the five-voter tables
CASES = [
    ("1of2", (1, 1), 1), ("1of3", (1, 1, 1), 1), ("1of4", (1,) * 4, 1), ("2of4", (1,) * 4, 2),
    ("w211q2", (2, 1, 1), 2), ("w2111q2", (2, 1, 1, 1), 2),
    ("1of5", (1,) * 5, 1), ("2of5", (1,) * 5, 2), ("3of5", (1,) * 5, 3), ("4of5", (1,) * 5, 4), ("5of5", (1,) * 5, 5),
    ("w21111q2", (2, 1, 1, 1, 1), 2), ("w21111q3", (2, 1, 1, 1, 1), 3),
    ("w31111q4", (3, 1, 1, 1, 1), 4), ("w22111q4", (2, 2, 1, 1, 1), 4),
]
SELF_DUAL = ("3of5", "w31111q4", "w22111q4")
OLD = {  # published #1460 onsets, state 000000
    "1of3": (0.357988, 0.357998), "1of4": (0.320830, 0.320840), "2of4": (0.451807, 0.451816),
    "w211q2": (0.459922, 0.459932), "w2111q2": (0.426709, 0.426719),
}


def cases():
    out, seen = [], {}
    for name, w, q in CASES:
        key = (len(w), table_of(w, q))
        if key in seen:
            seen[key]["aliases"].append(name)
            continue
        seen[key] = dict(name=name, n=len(w), t=key[1], aliases=[name])
        out.append(seen[key])
    return out


def states(n):
    """The four reachable states of an input-noise hub: S free, all parties equal (S first)."""
    return [(s,) + (p,) * n for p in (0, 1) for s in (0, 1)]


def net_for(t, n, e):
    tpm = input_tpm(t, n, e)
    return pyphi.Network(tpm, cm=cm_numeric(tpm))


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
            pu, pc, _ = spec_prob(ria)
            sel = float(ria.selectivity) if ria.selectivity is not None else float("nan")
            out[side + "_formula"] = sel * math.log2(pu / pc) if pu > 0 and pc > 0 else float("nan")
            out[side + "_p_uncut"], out[side + "_p_cut"] = pu, pc
    return out


def side_of(d):
    if d["phi"] >= -TOL:
        return "nonneg"
    c, e = d["cause_phi"] < -TOL, d["effect_phi"] < -TOL
    return "both" if c and e else "cause" if c else "effect" if e else "other"


def fmt_state(st):
    return "".join(map(str, st))


def s_alone(partition):
    return bool(re.match(r"^2 parts: \{n0,", partition))


CACHE = Path(__file__).with_name("results") / "cache"  # not committed; lets an interrupted run resume


def phi_at(name, n, t, st, e):
    """One whole-system sia, cached on disk by (table, state, eta)."""
    key = f"{name}_{fmt_state(st)}_{e!r}.json"
    f = CACHE / key
    if f.exists():
        return json.loads(f.read_text())
    d = diag(net_for(t, n, e), tuple(st), tuple(range(n + 1)))
    CACHE.mkdir(parents=True, exist_ok=True)
    f.write_text(json.dumps(d))
    return d


def eval_task(task):
    name, n, t, st, e = task
    d = phi_at(name, n, t, st, e)
    return dict(form=name, n=n, e=e, state=list(st), **d)


def bisect_task(task):
    name, n, t, st, lo, hi = task
    dlo, dhi = phi_at(name, n, t, st, lo), phi_at(name, n, t, st, hi)
    while hi - lo > BISECT_WIDTH:
        mid = (lo + hi) / 2
        dm = phi_at(name, n, t, st, mid)
        if dm["phi"] < -TOL:
            hi, dhi = mid, dm
        else:
            lo, dlo = mid, dm
    return dict(form=name, n=n, state=list(st), lo=lo, hi=hi, lo_d=dlo, hi_d=dhi)


def quick_controls():
    ok = True
    t5 = table_of((2, 1, 1, 1, 1), 2)
    net = net_for(t5, 5, 0.35)
    a = diag(net, (0,) * 6, tuple(range(6)))["phi"]
    net = net_for(t5, 5, 0.40)
    b = diag(net, (0,) * 6, tuple(range(6)))["phi"]
    c = diag(net, (1, 0, 0, 0, 0, 0), tuple(range(6)))["phi"]
    p = abs(a - 0.013281697) < 1e-8 and abs(b + 0.170938178) < 1e-8 and abs(c + 0.170938178) < 1e-8
    ok &= p
    print(f"C2 (2,1,1,1,1) q2: Phi(000000) eta 0.35 = {a:.9f}, eta 0.40 = {b:.9f}, Phi(100000) eta 0.40 = {c:.9f} {'PASS' if p else 'FAIL'}")
    t13 = table_of((1, 1, 1), 1)
    x = [diag(net_for(t13, 3, e), (0,) * 4, tuple(range(4)))["phi"] for e in (0.35, 0.36)]
    p = abs(x[0] - 0.311846) < 1e-6 and abs(x[1] + 0.181471) < 1e-6
    ok &= p
    print(f"C1a 1of3 000 0: Phi 0.35 = {x[0]:.6f}, 0.36 = {x[1]:.6f} {'PASS' if p else 'FAIL'}")
    return ok


GRID_LOW = tuple(round(0.26 + 0.02 * i, 2) for i in range(13)) + (0.49, 0.50)   # 0.26 ... 0.48, 0.49, 0.50
GRID_1OF5 = (0.22, 0.24) + GRID_LOW
GRID_SD = (0.30, 0.40, 0.45, 0.49)
ONSET5 = ("1of5", "2of5", "w21111q2", "w21111q3")
CTRL = {"1of2": (0.40, 0.41), "1of3": (0.35, 0.36), "1of4": (0.32, 0.33), "2of4": (0.45, 0.46),
        "w211q2": (0.45, 0.46), "w2111q2": (0.42, 0.43)}
OLD["1of2"] = (0.409053, 0.409062)
EVAL = ("1of2", "1of3", "1of4", "2of4", "w211q2", "w2111q2", "1of5", "2of5", "3of5", "w21111q2", "w21111q3", "w31111q4", "w22111q4",
        "4of5", "5of5")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--compute", action="store_true")
    ap.add_argument("--jobs", type=int, default=1)
    ap.add_argument("--write", action="store_true")
    a = ap.parse_args()
    jobs = max(1, min(a.jobs, 2))
    t0 = time.time()
    cs = cases()
    byname = {c["name"]: c for c in cs}
    if a.quick:
        if not quick_controls():
            raise SystemExit("CONTROL FAILED")
        return
    if not a.compute:
        return
    if not quick_controls():
        raise SystemExit("CONTROL FAILED")
    z = lambda n: (0,) * (n + 1)  # noqa: E731
    s1 = lambda n: (1,) + (0,) * n  # noqa: E731
    tasks = []
    for nm in ONSET5:
        for e in (GRID_1OF5 if nm == "1of5" else GRID_LOW):
            tasks += [(nm, 5, byname[nm]["t"], z(5), e), (nm, 5, byname[nm]["t"], s1(5), e)]
    for nm in SELF_DUAL:
        for e in GRID_SD:
            tasks += [(nm, 5, byname[nm]["t"], z(5), e), (nm, 5, byname[nm]["t"], s1(5), e)]
    c3rates = (0.30, 0.40, 0.45)
    for nm in ("1of5", "5of5", "3of5"):
        for e in c3rates:
            for st in states(5):
                tasks.append((nm, 5, byname[nm]["t"], st, e))
    tasks = list(dict.fromkeys(tasks))
    print(f"grid tasks: {len(tasks)} (cached results are reused)", flush=True)
    rows = []
    with Pool(jobs) as pool:
        for i, r in enumerate(pool.imap(eval_task, tasks, chunksize=1)):
            rows.append(r)
            if (i + 1) % 20 == 0:
                print(f"  {i + 1}/{len(tasks)} done ({time.time() - t0:.0f}s)", flush=True)
    R = {(r["form"], r["e"], fmt_state(r["state"])): r for r in rows}
    print(f"grid: {len(rows)} states scored ({time.time() - t0:.1f}s)", flush=True)

    # C3 duality
    worst = 0.0
    for e in c3rates:
        for st in states(5):
            fl = tuple(1 - x for x in st)
            for x, y, nx, ny in (("1of5", "5of5", "1of5", "5of5"),):
                pass
            for ra, rb in ((R[("1of5", e, fmt_state(st))], R[("5of5", e, fmt_state(fl))]),
                           (R[("3of5", e, fmt_state(st))], R[("3of5", e, fmt_state(fl))])):
                for k in ("phi", "cause_phi", "effect_phi"):
                    if not (math.isnan(ra[k]) and math.isnan(rb[k])):
                        worst = max(worst, abs(ra[k] - rb[k]))
    c3 = worst < TOL
    print(f"C3 duality (1of5 vs 5of5, 3of5 vs its flip; all 4 states, eta {c3rates}): max |diff| = {worst:.2e} {'PASS' if c3 else 'FAIL'}")
    ev = [r for r in rows if r["e"] == 0.50]
    c4 = len(ev) > 0 and all(abs(r["phi"]) <= TOL for r in ev)
    print(f"C4 eta=0.50: {len(ev)} states, max |phi| = {max(abs(r['phi']) for r in ev):.2e} {'PASS' if c4 else 'FAIL'}")
    c2 = (abs(R[("w21111q2", 0.40, "000000")]["phi"] + 0.170938178) < 1e-8 if ("w21111q2", 0.40, "000000") in R else True)
    if not (c3 and c4):
        raise SystemExit("CONTROL FAILED")

    # onset bracketing in the coarse grids (states 0..0 and 10..0)
    btasks, firstneg = [], []
    for nm in ONSET5:
        for st in (z(5), s1(5)):
            seq = sorted([r for r in rows if r["form"] == nm and tuple(r["state"]) == st], key=lambda r: r["e"])
            if seq[0]["phi"] < -TOL:
                firstneg.append((nm, fmt_state(st)))
            for r0, r1 in zip(seq, seq[1:]):
                if r0["phi"] >= -TOL and r1["phi"] < -TOL:
                    btasks.append((nm, 5, byname[nm]["t"], st, r0["e"], r1["e"]))
    for nm, (lo, hi) in CTRL.items():
        n = byname[nm]["n"]
        btasks.append((nm, n, byname[nm]["t"], z(n), lo, hi))
    print(f"onset intervals to bisect: {len(btasks)}; negative already at the lowest grid rate: {firstneg}", flush=True)
    with Pool(jobs) as pool:
        ons = pool.map(bisect_task, btasks, chunksize=1)
    ons.sort(key=lambda o: (o["n"], o["form"], fmt_state(o["state"])))
    for o in ons:
        lo, hi = o["lo_d"], o["hi_d"]
        print(f"  onset {o['form']:>9} state {fmt_state(o['state'])}: eta in ({o['lo']:.6f}, {o['hi']:.6f}] "
              f"phi {lo['phi']:.6f} -> {hi['phi']:.6f}; cause {lo['cause_phi']:.6f} -> {hi['cause_phi']:.6f}; "
              f"effect {lo['effect_phi']:.6f} -> {hi['effect_phi']:.6f}; side at hi {side_of(hi)}; "
              f"S-alone cut at hi {s_alone(hi['partition'])} [{hi['partition']}]")
    O = {(o["form"], fmt_state(o["state"])): o for o in ons}

    c1 = True
    for nm, (lo, hi) in OLD.items():
        o = O.get((nm, "0" * (byname[nm]["n"] + 1)))
        ok = o is not None and abs(o["lo"] - lo) < 1e-6 and abs(o["hi"] - hi) < 1e-6
        c1 &= ok
        print(f"C1 {nm} 0..0: ({o['lo']:.6f}, {o['hi']:.6f}] vs published ({lo:.6f}, {hi:.6f}] {'PASS' if ok else 'FAIL'}")
    print(f"C2 #1465 values (quick check above): PASS")
    if not c1:
        raise SystemExit("CONTROL FAILED")

    def hi_of(nm, st=None):
        cand = [o for (f, s), o in O.items() if f == nm and (st is None or s == st)]
        return min(o["hi"] for o in cand) if cand else None

    h = {}
    o0, o1 = O.get(("w21111q2", "000000")), O.get(("w21111q2", "100000"))
    h["H1"] = o0 is not None and o0["lo"] > 0.3935 and o0["hi"] <= 0.4000 + 1e-12
    h["H2"] = o0 is not None and o1 is not None and abs(o0["lo"] - o1["lo"]) < 1e-12 and abs(o0["hi"] - o1["hi"]) < 1e-12
    print(f"H1/H2 check: 000000 onset {('(%.6f, %.6f]' % (o0['lo'], o0['hi'])) if o0 else None}; 100000 onset "
          f"{('(%.6f, %.6f]' % (o1['lo'], o1['hi'])) if o1 else None}")
    u = [hi_of(nm, "0" * (k + 1)) for nm, k in (("1of2", 2), ("1of3", 3), ("1of4", 4), ("1of5", 5))]
    if u[3] is None and ("1of5", "000000") in [(f, fmt_state(r["state"])) for f, r in ((x["form"], x) for x in rows) if r["e"] == GRID_1OF5[0] and r["phi"] < -TOL]:
        u[3] = None
    d34 = (u[1] - u[2]) if u[1] and u[2] else float("nan")
    d45 = (u[2] - u[3]) if u[2] and u[3] else float("nan")
    h["H3"] = all(v is not None for v in u) and u[0] > u[1] > u[2] > u[3] and d45 < d34
    print(f"H3 check: 1-of-n onsets n=2..5 {[round(v, 6) if v else None for v in u]}; steps 3->4 {d34:.6f}, 4->5 {d45:.6f}")
    ups = [o["hi_d"] for o in ons]
    neg = [r for r in rows if r["e"] < 0.50 and r["phi"] < -TOL]
    allneg_eff = all(side_of(r) == "effect" for r in neg)
    h["H4"] = len(ons) > 0 and all(d["effect_phi"] < -TOL and d["cause_phi"] >= -TOL and s_alone(d["partition"]) for d in ups) and allneg_eff
    print(f"H4 check: onsets effect-side with cause>=0 and S-alone cut: "
          f"{sum(d['effect_phi'] < -TOL and d['cause_phi'] >= -TOL and s_alone(d['partition']) for d in ups)}/{len(ups)}; "
          f"all {len(neg)} evaluated negatives effect-side: {allneg_eff}")
    sd_rows = [r for r in rows if r["form"] in SELF_DUAL and r["e"] < 0.50]
    sd_neg = [r for r in sd_rows if r["phi"] < -TOL]
    h["H5"] = len(sd_neg) == 0
    print(f"H5 check: self-dual {SELF_DUAL}: {len(sd_rows)} states below 0.50, negatives {len(sd_neg)}; min phi {min(r['phi'] for r in sd_rows):.6f}")
    h2 = hi_of("2of5")
    h["H6"] = h2 is not None and h2 < OLD["2of4"][1] + 1e-12
    print(f"H6 check: 2of5 first onset {h2}; 2of4 onset {OLD['2of4']}")
    q3neg = [r for r in neg if r["form"] == "w21111q3"]
    h["H7"] = len(q3neg) > 0
    print(f"H7 check: (2,1,1,1,1) q3 negatives {len(q3neg)}; first onset {hi_of('w21111q3')}; states "
          f"{sorted(set(fmt_state(r['state']) for r in q3neg))}")
    pairs8 = [("1of3", "w211q2"), ("1of4", "w2111q2"), ("1of5", "w21111q2")]
    h["H8"] = all(hi_of(a_) is not None and hi_of(b_) is not None and hi_of(a_) < hi_of(b_) for a_, b_ in pairs8)
    print("H8 check: " + "; ".join(f"{a_} {hi_of(a_)} vs {b_} {hi_of(b_)}" for a_, b_ in pairs8))
    fam = [("w211q2", 3), ("w2111q2", 4), ("w21111q2", 5)]
    if all(hi_of(nm, "0" * (k + 1)) for nm, k in fam):
        print("scaling (2,1,..,1) q2, state 0..0 onset upper bound: " + ", ".join(f"{k} voters {hi_of(nm, '0' * (k + 1)):.6f}" for nm, k in fam)
              + "; steps " + ", ".join(f"{hi_of(fam[i][0], '0' * (fam[i][1] + 1)) - hi_of(fam[i + 1][0], '0' * (fam[i + 1][1] + 1)):.6f}" for i in range(2)))
    for k, v in h.items():
        print(f"{k}: {'SUPPORTED' if v else 'REFUTED'}")
    print(f"total compute {time.time() - t0:.1f}s with --jobs {jobs} (this invocation; cached cells from earlier invocations reused)")
    if a.write:
        out_dir = Path(__file__).with_name("results")
        out_dir.mkdir(exist_ok=True)
        (out_dir / "results.json").write_text(json.dumps(dict(
            pyphi=version("pyphi"), bisect_width=BISECT_WIDTH,
            hypotheses={k: "SUPPORTED" if v else "REFUTED" for k, v in h.items()},
            duality_max_diff=worst, aliases=[c["aliases"] for c in cs],
            onsets=[dict(form=o["form"], state=fmt_state(o["state"]), lo=o["lo"], hi=o["hi"],
                         lo_phi=round(o["lo_d"]["phi"], 9), hi_phi=round(o["hi_d"]["phi"], 9),
                         lo_cause=round(o["lo_d"]["cause_phi"], 9), hi_cause=round(o["hi_d"]["cause_phi"], 9),
                         lo_effect=round(o["lo_d"]["effect_phi"], 9), hi_effect=round(o["hi_d"]["effect_phi"], 9),
                         side_hi=side_of(o["hi_d"]), partition_lo=o["lo_d"]["partition"],
                         partition_hi=o["hi_d"]["partition"]) for o in ons],
            all_states_columns=["form", "e", "state", "phi", "cause_phi", "effect_phi", "side"],
            all_states=[[r["form"], r["e"], fmt_state(r["state"]), round(r["phi"], 9), round(r["cause_phi"], 9),
                         round(r["effect_phi"], 9), side_of(r)] for r in rows]), default=str) + "\n")


if __name__ == "__main__":
    main()
