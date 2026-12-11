"""ergodic_core_components (B4): does the mediator's major-complex membership predict attractor count?

python org_frontier/studies/ergodic_core_components/run.py --jobs 4      # writes results/forms_n{3,4}.csv
python org_frontier/studies/ergodic_core_components/analyze.py           # scores the committed CSVs
python org_frontier/studies/ergodic_core_components/analyze.py --ci      # + recomputes a fixed row sample
Hypotheses fixed in hypotheses.md (commit 3e60ccbf) before any script existed.
"""

from __future__ import annotations

import argparse
import csv
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import forms  # noqa: E402

import numpy as np  # noqa: E402
from scipy.stats import mannwhitneyu  # noqa: E402

from org_frontier.classifier.classifier import classify_rules  # noqa: E402
from org_frontier.ergodicity._boolean_ergo import rules_memoryless, rules_sticky  # noqa: E402
from org_frontier.probes.lib import major_complex  # noqa: E402

RES = os.path.join(os.path.dirname(os.path.abspath(__file__)), "results")
DELTA, N_PERM, SEED = 0.5, 2000, 7


def gate():
    m = classify_rules(rules_memoryless())
    core, _ = major_complex(rules_memoryless(), ("W", "S", "C"))
    s = classify_rules(rules_sticky())
    ok_m = m.structure == "triadic" and abs(m.max_phi - 2.0) < 1e-6 and core is not None and "S" in core
    ok_s = s.structure == "dyadic" and abs(s.max_phi) < 1e-9
    print(f"memoryless: {m.structure} Φ={m.max_phi:.6f} core={''.join(core or ())}  {'PASS' if ok_m else 'FAIL'}")
    print(f"sticky:     {s.structure} Φ={s.max_phi:.6f}  {'PASS' if ok_s else 'FAIL'}")
    if not (ok_m and ok_s):
        raise SystemExit("INSTRUMENT GATE FAILED")


def load(n):
    with open(os.path.join(RES, f"forms_n{n}.csv")) as fh:
        return list(csv.DictReader(fh))


def strat_d(att, lab, k):
    d, wsum = 0.0, 0
    for kk in sorted(set(k)):
        a_in = att[(k == kk) & lab]
        a_out = att[(k == kk) & ~lab]
        if len(a_in) and len(a_out):
            w = len(a_in) + len(a_out)
            d += w * (a_in.mean() - a_out.mean())
            wsum += w
    return d / wsum if wsum else float("nan")


def strat_perm(att, lab, k):
    obs = strat_d(att, lab, k)
    rng = np.random.default_rng(SEED)
    cnt = 0
    for _ in range(N_PERM):
        perm = lab.copy()
        for kk in set(k):
            idx = np.where(k == kk)[0]
            perm[idx] = rng.permutation(lab[idx])
        cnt += strat_d(att, perm, k) >= obs
    return obs, (1 + cnt) / (N_PERM + 1)


def contrast(tag, rows):
    att = np.array([int(r["n_attractors"]) for r in rows])
    lab = np.array([r["s_in_core"] == "1" for r in rows])
    k = np.array([int(r["med_indegree"]) for r in rows])
    ent = np.array([float(r["basin_entropy"]) for r in rows])
    has = np.array([r["has_complex"] == "1" for r in rows])
    print(f"[{tag}] forms={len(rows)} s_in_core={lab.sum()} s_out={(~lab).sum()} no_complex={(~has).sum()}")
    for kk in sorted(set(k)):
        m_in = att[(k == kk) & lab]
        m_out = att[(k == kk) & ~lab]
        fi = f"{m_in.mean():.4f}" if len(m_in) else "NA"
        fo = f"{m_out.mean():.4f}" if len(m_out) else "NA"
        print(f"[{tag}]   indegree={kk}: in n={len(m_in)} mean={fi}  out n={len(m_out)} mean={fo}")
    diff = att[lab].mean() - att[~lab].mean()
    p = float(mannwhitneyu(att[lab], att[~lab], alternative="greater").pvalue)
    print(f"[{tag}] mean attractors in={att[lab].mean():.4f} out={att[~lab].mean():.4f} diff={diff:.4f} "
          f"mw_p={p:.4g}")
    print(f"[{tag}] basin entropy in={ent[lab].mean():.4f} out={ent[~lab].mean():.4f}")
    d, pp = strat_perm(att, lab, k)
    print(f"[{tag}] stratified D={d:.4f} perm_p={pp:.4f}")
    return diff, p, d, pp, (att, lab, has)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--ci", action="store_true")
    a = ap.parse_args()
    gate()
    r3, r4 = load(3), load(4)
    if a.ci:
        s3 = list(forms.n3_specs())[::128]
        s4 = forms.n4_specs()[:3]
        by = {(r["n"], r["spec"]): r for r in r3 + r4}
        bad = 0
        for n, specs in ((3, s3), (4, s4)):
            for s in specs:
                m = forms.measure(n, s)
                bad += any(str(m[f]) != by[(str(n), m["spec"])][f] for f in m)
        print(f"ci recompute: {len(s3) + len(s4) - bad}/{len(s3) + len(s4)} rows match")
        if bad:
            raise SystemExit("CI MISMATCH")
    d1, p1, D2, pp2, (att, lab, has) = contrast("n3", r3)
    d3, p3, D4, pp4, _ = contrast("n4", r4)
    a5, l5 = att[has], lab[has]
    d5 = a5[l5].mean() - a5[~l5].mean()
    p5 = float(mannwhitneyu(a5[l5], a5[~l5], alternative="greater").pvalue)
    print(f"[n3 has-complex] forms={has.sum()} in={l5.sum()} out={(~l5).sum()} diff={d5:.4f} mw_p={p5:.4g}")
    nc = att[~has]
    cso = att[has & ~lab]
    print(f"[n3 post hoc] no complex n={len(nc)} mean={nc.mean():.4f}; complex with S out n={len(cso)} "
          f"mean={cso.mean():.4f}")
    w = lambda b: "SUPPORTED" if b else "REFUTED"  # noqa: E731
    h = [d1 >= DELTA and p1 < 0.05, D2 >= DELTA and pp2 < 0.05, d3 >= DELTA and p3 < 0.05,
         D4 >= DELTA and pp4 < 0.05, d5 >= DELTA and p5 < 0.05]
    names = ["n=3 S-in-core more attractors", "n=3 survives indegree control",
             "n=4 S-in-core more attractors", "n=4 survives indegree control", "n=3 forms with a complex"]
    for i, (ok, nm) in enumerate(zip(h, names), 1):
        print(f"H{i} ({nm}): {w(ok)}")
    if h[0] and h[1]:
        verdict = "CORE_PREDICTS_COMPONENTS" if h[2] and h[3] else "CORE_PREDICTS_COMPONENTS_N3_ONLY"
    else:
        verdict = "NO_CORE_COMPONENT_LINK"
    print(f"verdict: {verdict}")


if __name__ == "__main__":
    main()
