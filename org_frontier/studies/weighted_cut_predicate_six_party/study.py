"""weighted_cut_predicate_six_party (FS-35): P_v1 vs P_v2 where they disagree, and the exact formula, on the last 18 five-voter rules.

python -m org_frontier.studies.weighted_cut_predicate_six_party.study --compute --jobs 2   # controls + 36 PyPhi runs (~5 min)
python -m org_frontier.studies.weighted_cut_predicate_six_party.study --quick              # CI: C1 (PyPhi) + C4 + recheck of committed results, no other PyPhi
Hypotheses and the 18-rule set were fixed in hypotheses.md (commit 9d339ee4) before this file existed.
"""
import argparse
import json
import os
import re
import sys
from multiprocessing import Pool
from pathlib import Path

os.environ.setdefault("PYPHI_WELCOME_OFF", "true")

from org_frontier.studies.weighted_cut_predicate_six_party.predicates import (  # noqa: E402
    canon, closed_form, p_v1, p_v2, swings, table)

HERE = Path(__file__).parent
RES = HERE / "results"
TOL_FAIL, TOL_MATCH = 1e-6, 1e-9


def run_one(args):
    w, q, eta = args
    import pyphi
    from pyphi import new_big_phi
    from org_frontier.probes.weighted_quorum.input_noise.probe_input_noise import input_tpm
    from org_frontier.probes.weighted_quorum.probe_weighted_quorum import cm_numeric, labels_for, table_of
    pyphi.config.PROGRESS_BARS = False
    pyphi.config.PARALLEL = False
    n = len(w)
    tpm = input_tpm(table_of(w, q), n, eta)
    net = pyphi.Network(tpm, cm=cm_numeric(tpm), node_labels=labels_for(n))
    s = new_big_phi.sia(pyphi.Subsystem(net, (0,) * (n + 1)))
    return float(s.phi), str(s.partition).splitlines()[0].strip()


def cut_parts(cut):
    m = re.search(r"\{([^}]*)\}", cut)
    return None if not m else sorted(tuple(sorted(re.findall(r"S|P\d+", p))) for p in m.group(1).split(","))


def cut_shape(cut, w):
    """Cut up to relabelling equal-weight voters: sorted parts as weight multisets (S marked)."""
    parts = cut_parts(cut)
    if parts is None:
        return None
    return sorted(tuple(sorted(("S" if x == "S" else str(w[int(x[1:]) - 1])) for x in p)) for p in parts)


def pred_shape(w, I):
    core = ["S"] + [f"P{i + 1}" for i in range(len(w)) if i not in I]
    return cut_shape("{" + ",".join(["".join(core)] + [f"P{i + 1}" for i in I]) + "}", w)


def oos_rules():
    prior = json.loads((RES / "prior_rules.json").read_text())["rules"]
    seen = {canon(table(tuple(r["w"]), r["q"]), 5) for r in prior}
    out = []
    from itertools import product
    for wm in range(5, 10):
        for w in sorted({w for w in product(range(wm, 0, -1), repeat=5) if w[0] == wm and list(w) == sorted(w, reverse=True)}, reverse=True):
            for q in range(1, sum(w) + 1):
                t = table(w, q)
                if min(swings(t, 5)) == 0 or sum(t) in (31, 1):
                    continue
                c = canon(t, 5)
                if c in seen:
                    continue
                seen.add(c)
                out.append((w, q))
    return out


def controls():
    ok = True
    for name, (w, q, eta, phi0, cut0) in {
        "C1": ((2, 1, 1), 3, 0.1, 0.016637715, None),
        "C2": ((2, 2, 1, 1, 1), 3, 0.1, 0.018781457, "{SP1P2P3,P4,P5}"),
        "C3": ((4, 1, 1, 1, 1), 5, 0.2, 0.006136087, "{SP1,P2,P3,P4,P5}"),
    }.items():
        if name != "C1" and QUICK:
            continue
        phi, cut = run_one((w, q, eta))
        good = abs(phi - phi0) < 1e-8 and (cut0 is None or cut0 in cut)
        ok &= good
        print(f"{name} {w} q{q} eta={eta}: Phi={phi:.9f} cut={cut} {'PASS' if good else 'FAIL'}", flush=True)
    old = json.loads((RES / "prior_1455.json").read_text())
    bad = 0
    for r in old:
        phi, I, _ = closed_form(tuple(r["w"]), r["q"], r["eta"])
        bad += abs(phi - r["phi"]) > 1e-8
    print(f"C4 closed form vs {len(old)} committed #1455 rows: {bad} mismatches {'PASS' if bad == 0 else 'FAIL'}", flush=True)
    return ok and bad == 0


DIS = {((5, 2, 2, 2, 1), 6), ((5, 2, 2, 1, 1), 5)}


def prf(rr, p):
    tp = sum(r["fail"] and r[p] for r in rr)
    fp = sum((not r["fail"]) and r[p] for r in rr)
    fn = sum(r["fail"] and not r[p] for r in rr)
    return dict(tp=tp, fp=fp, fn=fn, precision=f"{tp}/{tp + fp}", recall=f"{tp}/{tp + fn}")


def score(rows):
    h = {f"H{i}": True for i in range(1, 7)}
    stats = {}
    for eta in sorted({r["eta"] for r in rows}):
        rr = [r for r in rows if r["eta"] == eta]
        dd = [r for r in rr if (tuple(r["w"]), r["q"]) in DIS]
        cc = [r for r in rr if (tuple(r["w"]), r["q"]) not in DIS]
        by = {(tuple(r["w"]), r["q"]): r for r in rr}
        stats[str(eta)] = dict(failures=sum(r["fail"] for r in rr),
                               disagreement=dict(v1=prf(dd, "v1"), v2=prf(dd, "v2"), formula=prf(dd, "cf_flag")),
                               all18=dict(v1=prf(rr, "v1"), v2=prf(rr, "v2"), formula=prf(rr, "cf_flag")))
        h["H1"] &= all(abs(r["phi"] - r["cf"]) <= 1e-8 for r in rr)
        h["H2"] &= all(r["cf_cut_ok"] for r in rr)
        a, b = by[((5, 2, 2, 1, 1), 5)], by[((5, 2, 2, 2, 1), 6)]
        h["H3"] &= a["fail"] and a["v1"] and not a["v2"] and b["fail"] and b["v2"] and not b["v1"]
        h["H4"] &= a["tie"] and a["fail"]
        h["H5"] &= by[((5, 3, 3, 1, 1), 6)]["cut_ok"] and by[((5, 3, 2, 1, 1), 8)]["cut_ok"] and not b["cut_ok"]
        h["H6"] &= all((r["fail"] == r["v1"] == r["v2"]) and (r["fail"] or r["match"]) for r in cc)
    return {k: "SUPPORTED" if v else "REFUTED" for k, v in h.items()}, stats


def single_ok(cut, w, I):
    """Single-voter cut: the isolated voter has the same weight as the formula's voter."""
    parts = cut_parts(cut)
    if parts is None or len(parts) != 2:
        return False
    lone = [p for p in parts if "S" not in p]
    return len(lone) == 1 and len(lone[0]) == 1 and w[int(lone[0][0][1:]) - 1] == w[I[0]]


def build_row(w, q, eta, phi, cut):
    cf, I, naive = closed_form(w, q, eta)
    f2, tie, I2 = p_v2(w, q)
    parts = cut_parts(cut)
    singles = [p for p in parts if len(p) == 1 and p[0] != "S"] if parts else []
    core = [p for p in parts if "S" in p] if parts else []
    shape_ok = parts is not None and len(core) == 1 and len(singles) == len(parts) - 1
    return dict(eta=eta, w=list(w), q=q, v1=p_v1(w, q), v2=f2, tie=tie, phi=phi, naive=naive, cf=cf,
                ratio=phi / naive, gap=phi - naive, fail=phi - naive > TOL_FAIL, match=abs(phi - naive) <= TOL_MATCH,
                cut=cut, cut_ok=(not f2) or cut_shape(cut, w) == pred_shape(w, I2), shape_ok=shape_ok,
                predicted_I=[f"P{i + 1}" for i in I2], formula_I=[f"P{i + 1}" for i in I], cf_flag=len(I) > 1,
                cf_cut_ok=cut_shape(cut, w) == (pred_shape(w, I) if len(I) > 1 else cut_shape(cut, w) if single_ok(cut, w, I) else None))


def main():
    global QUICK
    ap = argparse.ArgumentParser()
    ap.add_argument("--compute", action="store_true")
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--jobs", type=int, default=1)
    a = ap.parse_args()
    QUICK = a.quick or not a.compute
    if not controls():
        sys.exit("CONTROL FAILED")
    rules = oos_rules()
    print(f"{len(rules)} out-of-sample rules; P_v1 flags {sum(p_v1(w, q) for w, q in rules)}, "
          f"P_v2 flags {sum(p_v2(w, q)[0] for w, q in rules)}, leading-order ties {sum(p_v2(w, q)[1] for w, q in rules)}", flush=True)
    if QUICK:
        res = json.loads((RES / "results.json").read_text())
        rows = [build_row(tuple(r["w"]), r["q"], r["eta"], r["phi"], r["cut"]) for r in res["rows"]]
        same = {(tuple(r["w"]), r["q"]) for r in rows} == {(w, q) for w, q in rules}
        verdicts, stats = score(rows)
        print(f"committed rows {len(rows)}, rule set matches census: {same}")
        print("verdicts recomputed: " + json.dumps(verdicts, sort_keys=True))
        print("stats: " + json.dumps(stats, sort_keys=True))
        if not same or verdicts != res["verdicts"]:
            sys.exit("RECHECK FAILED")
        return
    jobs = [(w, q, eta) for eta in (0.1, 0.2) for w, q in rules]
    with Pool(a.jobs) as pool:
        out = pool.map(run_one, jobs, chunksize=1)
    rows = []
    for (w, q, eta), (phi, cut) in zip(jobs, out):
        r = build_row(w, q, eta, phi, cut)
        rows.append(r)
        print(f"eta={eta} ({','.join(map(str, w))}) q{q} v1={int(r['v1'])} v2={int(r['v2'])}{' tie' if r['tie'] else ''} "
              f"Phi={phi:.9f} naive={r['naive']:.9f} ratio={r['ratio']:.3f} cf_err={abs(phi - r['cf']):.1e} cfI={','.join(r['formula_I'])} "
              f"{'FAIL' if r['fail'] else ('match' if r['match'] else 'OTHER')} cut={cut}", flush=True)
    verdicts, stats = score(rows)
    for k, v in verdicts.items():
        print(f"{k}: {v}")
    print(json.dumps(stats, sort_keys=True))
    (RES / "results.json").write_text(json.dumps(dict(verdicts=verdicts, stats=stats, rows=rows), indent=1) + "\n")


QUICK = True
if __name__ == "__main__":
    main()
