"""Fresh holdout for the abstention formula (see hypotheses.md, committed before this script ran).

Run from the repo root:
  python org_frontier/studies/floor_formula_holdout/run.py --quick           # CI: duplicate check + one small case, ~10 s
  python org_frontier/studies/floor_formula_holdout/run.py --phase sweep --write   # all cases, all a (long)
  python org_frontier/studies/floor_formula_holdout/run.py --phase score --write   # scores from results/sweep.json
"""
import argparse
import json
import os
import sys
from importlib.metadata import version
from multiprocessing import Pool
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
os.environ.setdefault("PYPHI_WELCOME_OFF", "true")

import pyphi  # noqa: E402
from pyphi import new_big_phi  # noqa: E402

from foundations.proxy_audit.exact_phi import reachable_states  # noqa: E402
from org_frontier.classifier.classifier import PHI_EPS  # noqa: E402
from org_frontier.probes.weighted_quorum.input_noise.probe_input_noise import input_tpm  # noqa: E402
from org_frontier.probes.weighted_quorum.probe_weighted_quorum import cm_numeric, gate_c1, labels_for, table_of  # noqa: E402
from org_frontier.studies.abstention_factor.run import law  # noqa: E402
from org_frontier.studies.abstention_floor_rule.run import PRIOR, RULES as FLOOR_RULES, canon, no_dummy  # noqa: E402

HERE = Path(__file__).parent
HYPOTHESES_COMMIT = "453b9e1732acb8083af368f9c2e3465106581d58"
TOL = 1e-9
GRID = (0.0, 0.1, 0.2, 0.3, 0.4, 0.5)
X_RULES = {
    "11112q2": ((1, 1, 1, 1, 2), 2), "11122q4": ((1, 1, 1, 2, 2), 4), "11123q5": ((1, 1, 1, 2, 3), 5),
    "11133q3": ((1, 1, 1, 3, 3), 3), "11222q3": ((1, 1, 2, 2, 2), 3), "11223q6": ((1, 1, 2, 2, 3), 6),
    "12223q4": ((1, 2, 2, 2, 3), 4), "12233q8": ((1, 2, 2, 3, 3), 8),
}
Y_RULES = {
    "MAJ3": ((1, 1, 1), 2), "113q3": ((1, 1, 3), 3), "1112q3": ((1, 1, 1, 2), 3), "1122q3": ((1, 1, 2, 2), 3),
    "1123q4": ((1, 1, 2, 3), 4), "1133q4": ((1, 1, 3, 3), 4), "3of4": ((1, 1, 1, 1), 3),
    "1123q3": ((1, 1, 2, 3), 3), "1223q4": ((1, 2, 2, 3), 4),
}
ALL = {**{k: v for k, v in X_RULES.items()}, **Y_RULES}
CASES = [(k, 0.1) for k in X_RULES] + [(k, e) for k in Y_RULES for e in (0.1, 0.3)]


def dedupe_report():
    seen = {canon(*v) for v in PRIOR.values()} | {canon(*v) for v in FLOOR_RULES.values()}
    dup = [k for k, v in X_RULES.items() if canon(*v) in seen]
    dups_self = len({canon(*v) for v in X_RULES.values()}) != len(X_RULES)
    dummy = [k for k, v in X_RULES.items() if not no_dummy(*v)]
    return dict(n_new=len(X_RULES), duplicates_of_earlier=dup, duplicates_among_new=dups_self, with_dummy_party=dummy)


def sweep(case):
    (name, eta), a = case
    w, q = ALL[name]
    n = len(w)
    tpm = input_tpm(table_of(w, q), n, eta)
    tpm[:, 1:] = tpm[:, 1:] * (1 - a)
    net = pyphi.Network(tpm, cm=cm_numeric(tpm), node_labels=labels_for(n))
    states = []
    for index in reachable_states(tpm, n + 1):
        st = tuple((index >> i) & 1 for i in range(n + 1))
        v = float(new_big_phi.sia(pyphi.Subsystem(net, st, tuple(range(n + 1)))).phi)
        states.append(dict(state=list(st), phi=v))
    best = max(s["phi"] for s in states)
    return dict(form=name, weights=list(w), q=q, n=n, eta=eta, a=a, whole_phi=best,
                argmax_states=[s["state"] for s in states if s["phi"] >= best - TOL], states=states)


def phase_sweep(write):
    cases = sorted((((k, e), a) for k, e in CASES for a in GRID), key=lambda c: -len(ALL[c[0][0]][0]))
    with Pool(os.cpu_count() or 1) as pool:
        rows = pool.map(sweep, cases, chunksize=1)
    rows.sort(key=lambda r: (list(ALL).index(r["form"]), r["eta"], r["a"]))
    for r in rows:
        print(f"{r['form']:<8} eta={r['eta']} a={r['a']:<4} whole={r['whole_phi']:.9f} argmax={len(r['argmax_states'])}", flush=True)
    if write:
        (HERE / "results").mkdir(exist_ok=True)
        (HERE / "results" / "sweep.json").write_text(json.dumps(dict(
            pyphi=version("pyphi"), phi_eps=PHI_EPS, hypotheses_commit=HYPOTHESES_COMMIT, detail=rows), indent=1) + "\n")


def phase_score(write):
    rows = json.loads((HERE / "results" / "sweep.json").read_text())["detail"]
    by = {}
    for r in rows:
        by[(r["form"], r["eta"], r["a"])] = r
    sets = {"X": list(X_RULES), "Y": list(Y_RULES)}
    cases = [(k, e) for k, e in CASES]
    out, h = [], {k: [0, 0] for k in ("H1", "H3", "H4", "H5", "H2a", "H2c")}
    h2b_total = h2b_ok = h2b_above = 0
    per_case = []
    for name, eta in cases:
        w, q = ALL[name]
        n = len(w)
        top, floor = [1] * (n + 1), [0] + [1] * n
        R = law(w, q)
        r0 = by[(name, eta, 0.0)]
        st0 = {tuple(s["state"]): s["phi"] for s in r0["states"]}
        am0 = r0["argmax_states"]
        fl_tie = floor in am0
        top_led = top in am0
        cls = "floor-tie" if fl_tie else ("top-led" if top_led else "other")
        prev = st0[tuple(top)]
        for a in GRID[1:]:
            r = by[(name, eta, a)]
            st = {tuple(s["state"]): s["phi"] for s in r["states"]}
            f = st0[tuple(top)] * min(1.0, R * (1 - a) ** n)
            tp = st[tuple(top)]
            hit = abs(tp - f) <= TOL * max(1.0, abs(f))
            fl_same = abs(st[tuple(floor)] - st0[tuple(floor)]) <= TOL
            h["H3"][0] += fl_same; h["H3"][1] += 1
            if a <= 0.4:
                if not fl_tie:
                    h["H1"][0] += hit; h["H1"][1] += 1
                elif a <= 0.3:
                    h["H2a"][0] += hit; h["H2a"][1] += 1
                else:
                    h2b_total += 1; h2b_ok += tp >= f - TOL * max(1.0, abs(f)); h2b_above += tp > f + TOL * max(1.0, abs(f))
                if fl_tie or top_led:
                    p2 = max(f, st[tuple(floor)])
                    ok4 = abs(r["whole_phi"] - p2) <= TOL * max(1.0, abs(p2))
                    if a <= 0.3 or not fl_tie:
                        h["H4"][0] += ok4; h["H4"][1] += 1
                    per_case.append(dict(form=name, eta=eta, a=a, whole=r["whole_phi"], pred=p2, hit=ok4))
            else:
                h["H5"][0] += abs(r["whole_phi"] - st[tuple(floor)]) <= TOL; h["H5"][1] += 1
            h["H2c"][0] += tp <= prev + TOL; h["H2c"][1] += 1
            prev = tp
            out.append(dict(form=name, eta=eta, a=a, cls=cls, R=R, n=n, top=tp, formula=f, top_hit=hit, floor_same=fl_same,
                            whole=r["whole_phi"]))
    xs = [c for c in cases if c[0] in X_RULES]
    xd = {}
    for name, eta in xs:
        w, q = ALL[name]; n = len(w)
        am0 = by[(name, eta, 0.0)]["argmax_states"]
        xd[name] = bool([1] * (n + 1) in am0 or [0] + [1] * n in am0)
    h6 = sum(xd.values())
    classes = {f"{n}@{e}": next(o["cls"] for o in out if o["form"] == n and o["eta"] == e) for n, e in cases}
    scores = {
        "H1": (h["H1"][0] == h["H1"][1], f"{h['H1'][0]}/{h['H1'][1]}"),
        "H2": (h["H2a"][0] == h["H2a"][1] and h2b_ok == h2b_total and h2b_above >= 1 and h["H2c"][0] == h["H2c"][1],
               f"(a) {h['H2a'][0]}/{h['H2a'][1]}, (b) not below {h2b_ok}/{h2b_total}, strictly above {h2b_above}, (c) nonrising {h['H2c'][0]}/{h['H2c'][1]}"),
        "H3": (h["H3"][0] == h["H3"][1], f"{h['H3'][0]}/{h['H3'][1]}"),
        "H4": (h["H4"][0] == h["H4"][1], f"{h['H4'][0]}/{h['H4'][1]}"),
        "H5": (h["H5"][0] == h["H5"][1], f"{h['H5'][0]}/{h['H5'][1]}"),
        "H6": (h6 >= 6, f"{h6}/8"),
    }
    for k, (ok, c) in scores.items():
        print(k, "SUPPORTED" if ok else "REFUTED", c)
    print("classes:", classes)
    for o in out:
        if not o["top_hit"]:
            print(f"top miss {o['form']} eta={o['eta']} a={o['a']} cls={o['cls']} top={o['top']:.9f} formula={o['formula']:.9f}")
    for p in per_case:
        if not p["hit"]:
            print(f"whole miss {p['form']} eta={p['eta']} a={p['a']} whole={p['whole']:.9f} pred={p['pred']:.9f}")
    if write:
        (HERE / "results" / "results.json").write_text(json.dumps(dict(
            pyphi=version("pyphi"), tol=TOL, hypotheses_commit=HYPOTHESES_COMMIT, classes=classes, x_top_or_floor=xd,
            scores={k: ("SUPPORTED" if ok else "REFUTED") for k, (ok, _) in scores.items()},
            counts={k: c for k, (_, c) in scores.items()}, points=out, whole_checks=per_case), indent=1) + "\n")


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--phase", choices=("sweep", "score"))
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()
    if args.quick:
        d = dedupe_report()
        print(f"new rules {d['n_new']}: duplicates of earlier {len(d['duplicates_of_earlier'])}, "
              f"duplicates among new {d['duplicates_among_new']}, with a dummy party {len(d['with_dummy_party'])}")
    if not gate_c1():
        raise SystemExit("C1 controls failed")
    if args.quick:
        x = sweep((("MAJ3", 0.3), 0.0))
        print(f"MAJ3 eta=0.3 a=0 whole={x['whole_phi']:.6f}")
        return
    (phase_sweep if args.phase == "sweep" else phase_score)(args.write)


if __name__ == "__main__":
    main()
