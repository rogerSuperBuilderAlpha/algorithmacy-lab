"""onset_all_cuts: do the onset equation of #1476/#1489 and its voters -> S cut describe the TRUE minimum over all cuts,
or only PyPhi's early-stopped value (sia stops at the first cut with phi <= 0)?
--quick: checks tables.json against the equation, and one exact PyPhi system (reported vs all-cuts minimum).
--compute: H1-H6, 2 workers, every PyPhi value cached; 5-voter tables are time-capped.
"""
import argparse
import json
import math
import sys
import time
from importlib.metadata import version
from multiprocessing import Pool
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

import numpy as np  # noqa: E402
import pyphi  # noqa: E402
from pyphi import new_big_phi, utils  # noqa: E402
from pyphi.partition import system_partitions  # noqa: E402

from org_frontier.probes.weighted_quorum.input_noise.probe_input_noise import cm_numeric, input_tpm  # noqa: E402

TOL = 1e-9
HERE = Path(__file__).parent
CACHE = HERE / "results" / "cache"  # not committed; lets an interrupted run resume
TABLES = json.loads((HERE / "tables.json").read_text())
FIVE_VOTER_MINUTES = 45.0
FIVE_LABELS = ("below_5e-6", "above_5e-6", "above_q0.5")


def p1(t, n, e):
    return sum(t[x] * e ** bin(x).count("1") * (1 - e) ** (n - bin(x).count("1")) for x in range(2 ** n))


def ii(p, u):
    return p * (math.log2(p / u) + 1) if p > 0 else 0.0


def gap(t, n, e):
    a, f = p1(t, n, e), sum(t) / 2 ** n
    return ii(a, f) - ii(1 - a, 1 - f)


def formula(t, n, e):
    a, f = p1(t, n, e), sum(t) / 2 ** n
    return a * math.log2(a / f)


def tier(label):
    return "below" if label.startswith("below") else "just_above" if label == "above_5e-6" else "above"


def key(normalized, phi):
    return (normalized, -phi)


def evaluate(table, n, e):
    """Reported (sia) and all-cuts results for one system at state 0...0."""
    tpm = input_tpm(tuple(table), n, e)
    net = pyphi.Network(tpm, cm=cm_numeric(tpm))
    sub = pyphi.Subsystem(net, (0,) * (n + 1), nodes=tuple(range(n + 1)))
    r = new_big_phi.sia(sub)
    rep = dict(phi=float(r.phi), sia_class=type(r).__name__)
    if r.cause is not None and r.effect is not None:
        cm = np.asarray(r.partition.cut_matrix(n + 1))
        rep.update(normalized_phi=float(r.normalized_phi), cut_ones=[[int(i), int(j)] for i, j in zip(*np.nonzero(cm))],
                   cause_phi=float(r.cause.phi), effect_phi=float(r.effect.phi))
    ss = new_big_phi.system_intrinsic_information(sub)
    best = None
    replay = None
    stopped = False
    first_nonpos = None
    n_neg = n_zero = n_nonpos = count = 0
    min_raw = float("inf")
    vs = {}
    for i, p in enumerate(system_partitions(sub.node_indices, node_labels=sub.node_labels, partition_scheme="SET_UNI/BI")):
        s = new_big_phi.evaluate_partition(p, sub, ss)
        cm = np.asarray(p.cut_matrix(n + 1))
        ones = [[int(a), int(b)] for a, b in zip(*np.nonzero(cm))]
        k = key(float(s.normalized_phi), float(s.phi))
        pos = not utils.is_positive(s.phi)
        if pos:
            n_nonpos += 1
            if first_nonpos is None:
                first_nonpos = i
            if abs(s.phi) <= TOL:
                n_zero += 1
            else:
                n_neg += 1
        min_raw = min(min_raw, float(s.phi))
        if best is None or k < best[0]:
            best = (k, dict(index=i, phi=float(s.phi), normalized_phi=float(s.normalized_phi), cut_ones=ones))
        if not stopped:
            if replay is None or k < replay[0]:
                replay = (k, float(s.phi))
            if pos:
                stopped = True
        if i == 0:
            vs["position0"] = dict(phi=float(s.phi), normalized_phi=float(s.normalized_phi), cut_ones=ones)
        if sorted(map(tuple, ones)) == [(a, 0) for a in range(1, n + 1)]:
            vs["voters_to_S"] = dict(index=i, phi=float(s.phi), normalized_phi=float(s.normalized_phi))
        count += 1
    return dict(reported=rep, true=best[1], replay_phi=replay[1], first_nonpositive_index=first_nonpos, n_nonpositive=n_nonpos, n_negative=n_neg,
                n_zero=n_zero, min_raw_phi=min_raw, n_cuts=count, **vs)


def cached(name, label, table, n, e):
    f = CACHE / f"{name}_{label}.json"
    if f.exists():
        return json.loads(f.read_text())
    d = evaluate(table, n, e)
    CACHE.mkdir(parents=True, exist_ok=True)
    f.write_text(json.dumps(d))
    return d


def task(args):
    x, g, deadline = args
    if deadline is not None and time.time() > deadline:
        return dict(name=x["name"], label=g["label"], skipped=True)
    rec = cached(x["name"], g["label"], x["table"], x["n"], g["eta"])
    return dict(name=x["name"], source=x["source"], n=x["n"], weights=x["w"], label=g["label"], tier=tier(g["label"]), eta=g["eta"],
                eta_star=x["eta_star"], formula=g["formula"], **rec)


def planned():
    out = []
    for x in TABLES["tables"]:
        for g in x["grid"]:
            if x["n"] == 5 and g["label"] not in FIVE_LABELS:
                continue
            out.append((x, g))
    return out


def quick():
    print(f"pyphi {version('pyphi')}", flush=True)
    ts = TABLES["tables"]
    from collections import Counter
    c = Counter(x["n"] for x in ts)
    print(f"tables: {len(ts)} (n=2: {c[2]}, n=3: {c[3]}, n=4: {c[4]}, n=5: {c[5]})", flush=True)
    pl = planned()
    print(f"evaluations planned: {len(pl)} (below {sum(tier(g['label']) == 'below' for _, g in pl)}, just above {sum(tier(g['label']) == 'just_above' for _, g in pl)}, further above {sum(tier(g['label']) == 'above' for _, g in pl)})", flush=True)
    worst = 0.0
    for x in ts:
        t, n = tuple(x["table"]), x["n"]
        worst = max(worst, abs(gap(t, n, x["eta_star"])))
        for g in x["grid"]:
            if g["formula"] is not None:
                worst = max(worst, abs(formula(t, n, g["eta"]) - g["formula"]))
    print(f"stored onsets solve the equation and stored formula values reproduce (residual below 1e-9: {worst < 1e-9})", flush=True)
    x = next(y for y in ts if y["name"] == "1of2")
    g = next(h for h in x["grid"] if h["label"] == "above_5e-6")
    d = evaluate(x["table"], x["n"], g["eta"])
    ok = (abs(d["reported"]["phi"] - d["true"]["phi"]) < TOL and abs(d["reported"]["phi"] - g["formula"]) < TOL
          and sorted(map(tuple, d["reported"]["cut_ones"])) == [(1, 0), (2, 0)])
    print(f"1of2 at eta*+5e-6: reported Phi = {d['reported']['phi']:.9f}, all-cuts minimum = {d['true']['phi']:.9f}, formula {g['formula']:.9f}, cut voters -> S in both: {ok}", flush=True)
    assert ok
    print("QUICK OK", flush=True)


def compute(jobs):
    print(f"pyphi {version('pyphi')}", flush=True)
    pl = planned()
    small = [(x, g, None) for x, g in pl if x["n"] <= 4]
    deadline = time.time() + FIVE_VOTER_MINUTES * 60
    big = [(x, g, deadline) for x, g in pl if x["n"] == 5]
    with Pool(jobs) as pool:
        rs = pool.map(task, small, chunksize=1)
        rb = pool.map(task, big, chunksize=1)
    allr = rs + rb
    done = [r for r in allr if not r.get("skipped")]
    skipped = [r for r in allr if r.get("skipped")]
    print(f"evaluations run: {len(done)} of {len(pl)} ({len(skipped)} 5-voter evaluations not reached)", flush=True)
    below = [r for r in done if r["tier"] == "below"]
    ja = [r for r in done if r["tier"] == "just_above"]
    ab = [r for r in done if r["tier"] == "above"]
    vts = lambda n: [[i, 0] for i in range(1, n + 1)]
    rep = lambda r: r["reported"]["phi"]
    tru = lambda r: r["true"]["phi"]
    # H1
    h1ok = [r for r in below if rep(r) > 0 and r["n_nonpositive"] == 0 and abs(rep(r) - tru(r)) < 1e-12]
    h1 = len(h1ok) == len(below)
    print(f"H1: {len(below)} evaluations below the onset, Phi_rep > 0 with no cut phi <= 0 and Phi_true = Phi_rep in {len(h1ok)}: {'SUPPORTED' if h1 else 'REFUTED'}", flush=True)
    # H2
    def h2ok(r):
        return (rep(r) < 0 and abs(rep(r) - tru(r)) < TOL and abs(rep(r) - r["formula"]) < TOL and sorted(r["reported"]["cut_ones"]) == vts(r["n"])
                and sorted(r["true"]["cut_ones"]) == vts(r["n"]) and r["n_nonpositive"] <= 3)
    h2n = sum(h2ok(r) for r in ja)
    h2 = h2n == len(ja)
    print(f"H2: {len(ja)} evaluations at eta*+5e-6, reported = true = formula, cut voters -> S in both, at most 3 cuts with phi <= 0 in {h2n}: {'SUPPORTED' if h2 else 'REFUTED'}", flush=True)
    # H3
    ka = sum(key(r["true"]["normalized_phi"], tru(r)) <= key(r["reported"]["normalized_phi"], rep(r)) and tru(r) <= TOL for r in ab)
    kb = sum(abs(rep(r) - tru(r)) < TOL for r in ab)
    kc = sum(abs(rep(r) - r["formula"]) < TOL for r in ab)
    h3 = ka == len(ab) and kb >= 0.9 * len(ab) and kc >= 0.95 * len(ab)
    print(f"H3: {len(ab)} evaluations further above; (a) true key <= reported key in {ka}; (b) agreement in {kb}; (c) reported = formula in {kc}: {'SUPPORTED' if h3 else 'REFUTED'}", flush=True)
    # H4
    h4a = sum(abs(r["replay_phi"] - rep(r)) < TOL for r in done)
    neg = [r for r in done if rep(r) < -TOL]
    h4b = sum(r["first_nonpositive_index"] in (0, 1) for r in neg)
    h4 = h4a == len(done) and h4b == len(neg)
    print(f"H4: (a) early-stop replay reproduces the reported Phi in {h4a} of {len(done)}; (b) first cut with phi <= 0 at position 0 or 1 in {h4b} of {len(neg)} negative evaluations: {'SUPPORTED' if h4 else 'REFUTED'}", flush=True)
    # H5
    sg = sum((rep(r) > TOL) == (tru(r) > TOL) and (rep(r) < -TOL) == (tru(r) < -TOL) for r in done)
    by = {}
    for r in done:
        by.setdefault(r["name"], {})[r["label"]] = r
    pairs = [(v["below_5e-6"], v["above_5e-6"]) for v in by.values() if "below_5e-6" in v and "above_5e-6" in v]
    pn = sum(rep(a) > 0 and tru(a) > 0 and rep(b) < 0 and tru(b) < 0 for a, b in pairs)
    h5 = sg == len(done) and pn == len(pairs)
    print(f"H5: sign of true minimum = sign of reported in {sg} of {len(done)}; sign change across eta*-5e-6 / eta*+5e-6 in both in {pn} of {len(pairs)} tables: {'SUPPORTED' if h5 else 'REFUTED'}", flush=True)
    # H6
    div = [r for r in done if tru(r) < rep(r) - TOL]
    divab = [r for r in div if r["tier"] == "above"]
    okdiv = [r for r in div if r["tier"] == "above" and sorted(r["true"]["cut_ones"]) != vts(r["n"]) and r["true"]["index"] > 1
             and r["true"]["normalized_phi"] < r["voters_to_S"]["normalized_phi"]]
    share = len(divab) / max(1, len(ab))
    if not div:
        h6 = None
        print("H6: no divergence found: VACUOUS", flush=True)
    else:
        h6 = len(okdiv) == len(div) and share <= 0.10
        print(f"H6: {len(div)} divergent evaluations ({len(divab)} further above, {len([r for r in div if r['tier'] != 'above'])} at or below eta*+5e-6); {len(okdiv)} have the stated form; share of further-above {share:.3f}: {'SUPPORTED' if h6 else 'REFUTED'}", flush=True)
    for r in div[:40]:
        print(f"  DIVERGES {r['name']} n={r['n']} {r['label']} eta {r['eta']:.9f}: reported {rep(r):.9f}, true {tru(r):.9f}, true cut index {r['true']['index']}", flush=True)
    for r in done:
        if r["tier"] != "below" and r["formula"] is not None and abs(rep(r) - r["formula"]) >= TOL:
            print(f"  FORMULA MISS {r['name']} {r['label']} eta {r['eta']:.9f}: reported {rep(r):.9f}, formula {r['formula']:.9f}", flush=True)
    scores = dict(H1=h1, H2=h2, H3=h3, H4=h4, H5=h5, H6=h6)
    print("SCORES " + ", ".join(f"{k} {'VACUOUS' if v is None else 'SUPPORTED' if v else 'REFUTED'}" for k, v in scores.items()), flush=True)
    (HERE / "results" / "results.json").write_text(json.dumps(dict(pyphi=version("pyphi"), hypotheses={k: v for k, v in scores.items()}, results=done, skipped=[(r["name"], r["label"]) for r in skipped]), indent=1))


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--compute", action="store_true")
    ap.add_argument("--jobs", type=int, default=2)
    a = ap.parse_args()
    if a.quick:
        quick()
    elif a.compute:
        compute(min(a.jobs, 2))
    else:
        ap.print_help()
