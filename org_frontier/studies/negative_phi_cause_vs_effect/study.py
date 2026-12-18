"""negative_phi_cause_vs_effect (FS-32): does the #1449 negative-Phi law (cause-side, noiselessly unreachable)
hold beyond 3-node triads?

python org_frontier/studies/negative_phi_cause_vs_effect/study.py --quick                    # CI: controls + 3-node hubs (seconds)
python org_frontier/studies/negative_phi_cause_vs_effect/study.py --compute --jobs 2 --write # full run, writes results/
Hypotheses fixed in hypotheses.md (commit d3d0f171) before this file existed. At most 2 worker processes.
"""
import argparse
import json
import math
import os
import sys
import time
from importlib.metadata import version
from collections import Counter
from itertools import product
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
NOISE = (0.05, 0.10, 0.20, 0.30)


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


# ---------------------------------------------------------------- forms (all deterministic rules fs[i](state))
def table_of(w, q):
    n = len(w)
    return tuple(int(sum(wi * ((x >> i) & 1) for i, wi in enumerate(w)) >= q) for x in range(2 ** n))


def dual_table(t, n):
    full = 2 ** n - 1
    return tuple(1 - t[full ^ x] for x in range(2 ** n))


def hub_fs(t, n):
    """Node 0 = hub S reads parties 1..n through table t; every party copies S."""
    s_rule = lambda s: t[sum(s[i + 1] << i for i in range(n))]  # noqa: E731
    return [s_rule] + [(lambda s: s[0]) for _ in range(n)]


def ppf_form(fa, fb, fm):  # #1444: A'=fA(M), M'=fM(A,B), B'=fB(M)
    f1 = lambda code, x: (0, 1, x, 1 - x)[code]  # noqa: E731
    return [lambda s: f1(fa, s[1]), lambda s: (fm >> (s[0] | (s[2] << 1))) & 1, lambda s: f1(fb, s[1])]


def plat3(rule, gate):  # #1448 triad: A'=gate(P,C), P'=rule(A,P), C'=A
    g = (lambda x, y: x & y) if gate == "AND" else (lambda x, y: x ^ y)
    r = {"S+I": lambda s: s[0], "K_AND": lambda s: s[0] & s[1], "K_OR": lambda s: s[0] | s[1],
         "K_XOR": lambda s: s[0] ^ s[1]}[rule]
    cm = [[0, 1, 1], [1, 1 if rule != "S+I" else 0, 0], [1, 0, 0]]
    return [lambda s: g(s[1], s[2]), r, lambda s: s[0]], np.array(cm)


def plat4(ext, comp, gate):  # #1448 four-node: copied from platform_competency_four_node.build
    g = (lambda *xs: int(all(xs))) if gate == "AND" else (lambda *xs: sum(xs) % 2)
    k = comp == "S+I+K"
    wr = (lambda me: (lambda s: s[0] & s[me])) if k else (lambda me: (lambda s: s[0]))
    fs = [lambda s: g(s[1], s[2], s[3]), wr(1), lambda s: s[0], wr(3) if ext == "W2" else (lambda s: s[0])]
    cm = np.zeros((4, 4), dtype=int)
    for j in range(1, 4):
        cm[j, 0] = cm[0, j] = 1
    for j in (([1, 3] if ext == "W2" else [1]) if k else []):
        cm[j, j] = 1
    return fs, cm


def sym4(gate):
    op = {"AND": lambda v: int(all(v)), "OR": lambda v: int(any(v)), "MAJ": lambda v: int(sum(v) >= 2),
          "XOR": lambda v: sum(v) % 2}[gate]
    return [(lambda i: (lambda s: op([s[j] for j in range(4) if j != i])))(i) for i in range(4)]


def ring4(kind):
    if kind == "ring_copy":
        return [(lambda i: (lambda s: s[(i - 1) % 4]))(i) for i in range(4)]
    if kind == "ring_not":
        return [lambda s: 1 - s[3]] + [(lambda i: (lambda s: s[i - 1]))(i) for i in range(1, 4)]
    return [lambda s: s[0]] + [(lambda i: (lambda s: s[i - 1]))(i) for i in range(1, 4)]  # chain


def form_fs(spec):
    """spec -> (fs, cm or None, n)."""
    kind = spec[0]
    if kind == "hub":
        _, t, n = spec
        return hub_fs(t, n), None, n + 1
    if kind == "sym4":
        return sym4(spec[1]), None, 4
    if kind == "ring4":
        return ring4(spec[1]), None, 4
    if kind == "plat4":
        fs, cm = plat4(*spec[1:])
        return fs, cm, 4
    if kind == "plat3":
        fs, cm = plat3(*spec[1:])
        return fs, cm, 3
    if kind == "ppf":
        return ppf_form(*spec[1:]), None, 3
    raise ValueError(spec)


def out_noise_net(fs, cm, n, e):
    tpm = np.array([[1 - e if f(s) else e for f in fs] for s in states(n)])
    return pyphi.Network(tpm, cm=cm if cm is not None else cm_numeric(tpm)), tpm


# ---------------------------------------------------------------- diagnostics (as in #1449 run.py)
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
    out = dict(phi=float(r.phi), cause_phi=float("nan"), effect_phi=float("nan"))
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


def reach_info(fs, n, st):
    imgs = [tuple(f(s) for f in fs) for s in states(n)]
    preds = sum(1 for im in imgs if im == st)
    flips = min(sum(a != b for a, b in zip(im, st)) for im in imgs)
    return preds, flips


def run_form(task):
    """task = (part, name, spec, e). Returns one row per analysable state."""
    part, name, spec, e = task
    fs, cm, n = form_fs(spec)
    if part == "1b":
        t, np_ = spec[1], spec[2]
        tpm = input_tpm(t, np_, e)
        net = pyphi.Network(tpm, cm=cm_numeric(tpm))
    else:
        net, tpm = out_noise_net(fs, cm, n, e)
    rows = []
    for st in states(n):
        d = diag(net, st, tuple(range(n)))
        if d is None:
            continue
        preds, flips = reach_info(fs, n, st)
        row = dict(part=part, form=name, e=e, state=list(st), preds=preds, flips=flips, **d)
        if spec[0] == "hub":
            row["parties_agree"] = len(set(st[1:])) == 1
            row["parties_match_S"] = all(x == st[0] for x in st[1:])
        rows.append(row)
    return rows


# ---------------------------------------------------------------- controls
def controls(quick):
    ok = True
    # C1 (#1444 via #1449)
    neg, vals, sides, unreach = 0, set(), Counter(), 0
    for m in (6, 9):
        for a, b in product((2, 3), (2, 3)):
            fs = ppf_form(a, b, m)
            net = pyphi.Network(np.array([[0.1 + 0.8 * f(s) for f in fs] for s in states(3)]))
            for st in states(3):
                d = diag(net, st, (0, 1, 2))
                if d["phi"] < -TOL:
                    neg += 1
                    vals.add(round(d["phi"], 6))
                    sides[side_of(d) + ("+formula" if formula_ok(d, "cause") else "")] += 1
                    unreach += reach_info(fs, 3, st)[0] == 0
    p = neg == 32 and vals == {-0.331635} and sides == Counter({"cause+formula": 32}) and unreach == 32
    ok &= p
    print(f"C1 e=0.10 negative={neg}/64 values={sorted(vals)} sides={dict(sides)} unreachable={unreach} {'PASS' if p else 'FAIL'}")
    # C2 (#1448 S+I AND triad via #1449)
    fs, cm = plat3("S+I", "AND")
    net, _ = out_noise_net(fs, cm, 3, 0.1)
    d = diag(net, (1, 1, 0), (0, 1, 2))
    mx = max(diag(net, st, (0, 1, 2))["phi"] for st in states(3))
    preds = reach_info(fs, 3, (1, 1, 0))[0]
    p = abs(d["phi"] + 0.552724) < 1e-6 and side_of(d) == "cause" and preds == 0 and abs(mx - 1.155438) < 1e-6
    ok &= p
    print(f"C2 S+I AND (1,1,0) phi={d['phi']:.6f} side={side_of(d)} preds={preds} max={mx:.6f} {'PASS' if p else 'FAIL'}")
    # C3 (#1448 four-node)
    got = {}
    for comp in ("S+I", "S+I+K"):
        fs, cm = plat4("W2", comp, "AND")
        net, _ = out_noise_net(fs, cm, 4, 0.1)
        got[comp] = max(diag(net, st, (0, 1, 2, 3))["phi"] for st in states(4))
    p = abs(got["S+I"] - 1.218911) < 1e-6 and abs(got["S+I+K"] - 1.423688) < 1e-6
    ok &= p
    print(f"C3 W2 AND max S+I={got['S+I']:.6f} S+I+K={got['S+I+K']:.6f} {'PASS' if p else 'FAIL'}")
    # C4 (negative_phi_source): input-noise OR3 eta=0.3, {S,P1}, state 0000
    tpm = input_tpm(table_of((1, 1, 1), 1), 3, 0.3)
    d = diag(pyphi.Network(tpm, cm=cm_numeric(tpm)), (0, 0, 0, 0), (0, 1))
    p = (abs(d["phi"] + 0.131783) < 1e-6 and abs(d["effect_phi"] + 0.131783) < 1e-6
         and abs(d["cause_phi"] - 0.339799) < 1e-6 and side_of(d) == "effect")
    ok &= p
    print(f"C4 input-noise OR3 e=0.30 {{S,P1}} 0000 phi={d['phi']:.6f} cause={d['cause_phi']:.6f} "
          f"effect={d['effect_phi']:.6f} side={side_of(d)} {'PASS' if p else 'FAIL'}")
    return ok


# ---------------------------------------------------------------- design
def hub_tables():
    """Unique output-noise/input-noise hub tables, in pre-registered order, with all names that share a table."""
    order = []
    for n in (2, 3, 4):
        for k in range(1, n + 1):
            order.append((f"{k}of{n}", (1,) * n, k))
    for w in ((2, 1, 1), (2, 1, 1, 1), (3, 2, 1, 1)):
        for q in range(1, sum(w) + 1):
            order.append(("w" + "".join(map(str, w)) + f"q{q}", w, q))
    uniq = {}
    for name, w, q in order:
        key = (len(w), table_of(w, q))
        uniq.setdefault(key, []).append(name)
    return uniq


def design(uniq):
    """Part 1a: n<=3 direct; n=4 one per dual pair (+ both of 1of4/4of4). Returns (direct list, dual fills)."""
    direct, fills, done = [], [], set()
    for (n, t), names in uniq.items():
        if (n, t) in done:
            continue
        dt = dual_table(t, n)
        partner = (n, dt) if (n, dt) in uniq else None
        direct.append((names[0], n, t))
        done.add((n, t))
        if partner and partner != (n, t):
            if n <= 3 or names[0] == "1of4":
                direct.append((uniq[partner][0], n, dt))
            else:
                fills.append((uniq[partner][0], n, dt, names[0]))
            done.add(partner)
    return direct, fills


def flip_rows(rows, name):
    out = []
    for r in rows:
        r2 = dict(r)
        r2["form"], r2["state"], r2["dual_of"] = name, [1 - x for x in r["state"]], r["form"]
        out.append(r2)
    return out


def check_duality(by, uniq):
    worst, pairs = 0.0, 0
    for (n, t), names in uniq.items():
        dt = dual_table(t, n)
        a, b = names[0], uniq.get((n, dt), [None])[0]
        if b is None or a >= b or not all((a, e) in by and (b, e) in by for e in NOISE):
            continue
        if "dual_of" in by[(b, NOISE[0])][0] or "dual_of" in by[(a, NOISE[0])][0]:
            continue
        pairs += 1
        for e in NOISE:
            ra = {tuple(r["state"]): r for r in by[(a, e)]}
            for r in by[(b, e)]:
                q = ra[tuple(1 - x for x in r["state"])]
                for k in ("phi", "cause_phi", "effect_phi"):
                    worst = max(worst, abs(q[k] - r[k]))
    return pairs, worst


def summarize(rows, label):
    neg = [r for r in rows if r["phi"] < -TOL]
    sides = Counter(side_of(r) for r in neg)
    fok = sum(1 for r in neg if side_of(r) == "cause" and formula_ok(r, "cause"))
    reach = sum(1 for r in neg if r["preds"] > 0)
    print(f"[{label}] states={len(rows)} negative={len(neg)} sides={dict(sides)} cause-formula={fok}/{len(neg)} "
          f"noiseless-reachable={reach} unreachable={len(neg) - reach} min={min([r['phi'] for r in neg], default=0):.6f}")
    for e in NOISE:
        ne = [r for r in neg if r["e"] == e]
        print(f"  e={e:.2f} negative={len(ne)} min={min([r['phi'] for r in ne], default=0):.6f}")
    eff = [r for r in neg if side_of(r) != "cause"]
    for r in sorted(eff, key=lambda r: r["phi"])[:6]:
        print(f"  non-cause negative: {r['form']} e={r['e']} state={r['state']} phi={r['phi']:.6f} "
              f"cause={r['cause_phi']:.6f} effect={r['effect_phi']:.6f} preds={r['preds']}")
    return neg


def signature(rows, label):
    print(f"[{label}] signature (sign class: count, preds=0, flips histogram, hub parties agree)")
    for cls, sel in (("negative", lambda r: r["phi"] < -TOL), ("zero", lambda r: abs(r["phi"]) <= TOL),
                     ("positive", lambda r: r["phi"] > TOL)):
        rs = [r for r in rows if sel(r)]
        hub = [r for r in rs if "parties_agree" in r]
        print(f"  {cls:>8}: n={len(rs)} preds=0: {sum(r['preds'] == 0 for r in rs)} "
              f"flips={dict(sorted(Counter(r['flips'] for r in rs).items()))} "
              f"hub parties-agree={sum(r['parties_agree'] for r in hub)}/{len(hub)}")


def clamp(rows, label):
    forms = sorted({r["form"] for r in rows})
    chg_max, chg_state, chg_mean, rank_max, rank_mean = [], [], [], True, True
    for e in NOISE:
        stats = {}
        for f in forms:
            v = [(tuple(r["state"]), r["phi"]) for r in rows if r["form"] == f and r["e"] == e]
            if not v:
                continue
            res = []
            for c in (0, 1):
                vals = [(s, max(p, 0.0) if c else p) for s, p in v]
                mx = max(p for _, p in vals)
                arg = tuple(sorted(s for s, p in vals if p >= mx - TOL)) if mx > TOL else ("none",)
                res.append((mx, arg, float(np.mean([p for _, p in vals]))))
            stats[f] = res
            if abs(res[0][0] - res[1][0]) > TOL:
                chg_max.append((f, e))
            if res[0][1] != res[1][1]:
                chg_state.append((f, e))
            if abs(res[0][2] - res[1][2]) > TOL:
                chg_mean.append((f, e, round(res[0][2], 6), round(res[1][2], 6)))
        order = lambda i, c: [f for f in sorted(stats, key=lambda f: (-round(stats[f][c][i], 6), f))]  # noqa: E731
        rank_max &= order(0, 0) == order(0, 1)
        rank_mean &= order(2, 0) == order(2, 1)
    print(f"[{label}] clamp: max changed={chg_max} max-state changed={chg_state} max-rank same={rank_max} "
          f"mean-rank same={rank_mean} mean changed in {len(chg_mean)} form-noise cells, e.g. {chg_mean[:2]}")
    return dict(chg_max=chg_max, chg_state=chg_state, chg_mean=chg_mean, rank_max=rank_max, rank_mean=rank_mean)


PART2 = ([(g, ("sym4", g)) for g in ("AND", "OR", "MAJ", "XOR")]
         + [(f"{x} {c} {g}", ("plat4", x, c, g)) for x in ("W2", "C2") for c in ("S+I", "S+I+K") for g in ("AND", "XOR")]
         + [(k, ("ring4", k)) for k in ("ring_copy", "ring_not", "chain")])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--compute", action="store_true")
    ap.add_argument("--jobs", type=int, default=1)
    ap.add_argument("--write", action="store_true")
    a = ap.parse_args()
    jobs = max(1, min(a.jobs, 2))  # hard cap: 2 workers
    t0 = time.time()
    if not controls(a.quick):
        raise SystemExit("CONTROL FAILED")
    uniq = hub_tables()
    direct, fills = design(uniq)
    print(f"design: {len(uniq)} unique hub tables; Part 1a direct={len(direct)} dual-filled={len(fills)} "
          f"({', '.join(f[0] + '<-' + f[3] for f in fills)})")
    if a.quick:
        tasks = [("1a", nm, ("hub", t, n), 0.10) for nm, n, t in direct if n == 2]
        rows = [r for t in tasks for r in run_form(t)]
        summarize(rows, "quick 1a n=2 e=0.10")
        return
    if not a.compute:
        return
    tasks = ([("1a", nm, ("hub", t, n), e) for nm, n, t in direct for e in NOISE]
             + [("1b", names[0], ("hub", t, n), e) for (n, t), names in uniq.items() for e in NOISE]
             + [("2", nm, spec, e) for nm, spec in PART2 for e in NOISE])
    tasks.sort(key=lambda t: -(len(form_fs(t[2])[0])))  # big systems first
    with Pool(jobs) as pool:
        out = pool.map(run_form, tasks, chunksize=1)
    by = {(t[1] if t[0] != "1b" else "1b:" + t[1], t[3]): o for t, o in zip(tasks, out)}
    rows = [r for o in out for r in o]
    p1a = [r for r in rows if r["part"] == "1a"]
    for nm, n, t, src in fills:
        for e in NOISE:
            fr = flip_rows(by[(src, e)], nm)
            by[(nm, e)] = fr
            p1a += fr
    pairs, worst = check_duality({k: v for k, v in by.items() if not k[0].startswith("1b:")}, uniq)
    want = sum(1 for nm, n, t in direct if any(d[0] != nm and d[2] == dual_table(t, n) and d[1] == n for d in direct)) // 2
    c5 = pairs == want and pairs > 0 and worst < TOL
    print(f"C5 duality: {pairs}/{want} directly computed dual pairs, max |diff| = {worst:.2e} {'PASS' if c5 else 'FAIL'}")
    if not c5:
        raise SystemExit("CONTROL FAILED")
    p1b = [r for r in rows if r["part"] == "1b"]
    p2 = [r for r in rows if r["part"] == "2"]
    print(f"alias names (same table): {[v for v in uniq.values() if len(v) > 1]}")
    n1a, n1b, n2 = summarize(p1a, "Part 1a hubs, output noise"), summarize(p1b, "Part 1b hubs, input noise"), summarize(p2, "Part 2 four-node")
    for lab, rs in (("1a", p1a), ("2", p2)):
        per = Counter((r["form"], r["e"]) for r in rs if r["phi"] < -TOL)
        fl = sorted({r["form"] for r in rs})
        print(f"  [{lab}] negatives per form (e=0.05/0.10/0.20/0.30): "
              + "; ".join(f"{f} {'/'.join(str(per[(f, e)]) for e in NOISE)}" for f in fl if any(per[(f, e)] for e in NOISE)))
    signature(p1a, "Part 1a")
    signature(p2, "Part 2")
    c1a, c2 = clamp(p1a, "Part 1a"), clamp(p2, "Part 2")
    neg = n1a + n2
    allr = p1a + p2
    per = Counter((r["form"], r["e"]) for r in neg)
    forms = {r["form"] for r in allr}
    h = dict(
        H1=all(side_of(r) == "cause" and r["effect_phi"] >= -TOL for r in neg),
        H2=all(formula_ok(r, "cause") for r in neg),
        H3=all(r["preds"] == 0 for r in neg),
        H4=any(r["preds"] == 0 and r["phi"] > TOL for r in allr),
        H5=len(n1b) == 0,
        H6=all(len({per[(f, e)] for e in NOISE}) == 1 for f in forms),
        H7=all(not c["chg_max"] and not c["chg_state"] and c["rank_max"] for c in (c1a, c2))
        and (len(c1a["chg_mean"]) + len(c2["chg_mean"])) > 0,
    )
    for k, v in h.items():
        print(f"{k}: {'SUPPORTED' if v else 'REFUTED'}")
    print(f"total compute {time.time() - t0:.1f}s with --jobs {jobs}")
    if a.write:
        out_dir = Path(__file__).with_name("results")
        out_dir.mkdir(exist_ok=True)
        (out_dir / "results.json").write_text(json.dumps(dict(
            pyphi=version("pyphi"), noise=NOISE, hypotheses={k: "SUPPORTED" if v else "REFUTED" for k, v in h.items()},
            duality=dict(pairs=pairs, max_diff=worst), dual_filled=[f[0] + " <- " + f[3] for f in fills],
            aliases=[v for v in uniq.values() if len(v) > 1], clamp={"1a": c1a, "2": c2},
            negatives_columns=["part", "form", "e", "state", "phi", "cause_phi", "effect_phi", "cause_p_uncut", "cause_p_cut",
                               "cause_sel", "preds", "flips"],
            negatives=[[r["part"], r["form"], r["e"], "".join(map(str, r["state"]))]
                       + [round(r[k], 9) for k in ("phi", "cause_phi", "effect_phi", "cause_p_uncut", "cause_p_cut", "cause_sel")]
                       + [r["preds"], r["flips"]] for r in n1a + n2],
            all_states_columns=["part", "form", "e", "state", "phi", "cause_phi", "effect_phi", "preds", "flips"],
            all_states=[[r["part"], r["form"], r["e"], "".join(map(str, r["state"])), round(r["phi"], 9),
                         round(r["cause_phi"], 9), round(r["effect_phi"], 9), r["preds"], r["flips"]]
                        for r in p1a + p1b + p2]), default=str) + "\n")


if __name__ == "__main__":
    main()
