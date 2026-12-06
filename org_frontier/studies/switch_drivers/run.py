"""Switch drivers: whole Φ of the 48 gate-census forms with the switch driven by R2 or C1.

Run from the repo root: python org_frontier/studies/switch_drivers/run.py [--quick] [--write]
Hypotheses are fixed in hypotheses.md.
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

from foundations.proxy_audit.exact_phi import reachable_states  # noqa: E402
from org_frontier.classifier.classifier import PHI_EPS, tpm_from_rules  # noqa: E402
from org_frontier.studies.switch_reachability import run as sr  # noqa: E402

sr.DRIVER.update({"from_R2": 2, "from_C1": 3})
FORMS = sr.FORMS
NEW = ("from_R2", "from_C1")
QUICK = [("AND", 4), ("XOR", 8)]


def whole(job):
    p, c, d = job
    phis = sr.full_phi_reachable(*sr.build(p, c, d))
    return f"{p}_g{c:02d}", d, phis


def twin_stats(p, c, d):
    """Reachable states and how many have R1 != G (indices 1 and 4)."""
    labels, rules = sr.build(p, c, d)
    tpm = tpm_from_rules(rules, 5)
    st = [tuple((i >> k) & 1 for k in range(5)) for i in reachable_states(tpm, 5)]
    return len(st), sum(1 for s in st if s[1] != s[4])


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--procs", type=int, default=2)
    args = ap.parse_args()
    forms = QUICK if args.quick else FORMS
    drivers = ("from_P", "from_R1") + NEW if args.quick else NEW
    jobs = [(p, c, d) for p, c in forms for d in drivers]
    with Pool(args.procs) as pool:
        res = pool.map(whole, jobs, chunksize=1)
    rows = {(f, d): phis for f, d, phis in res}
    if args.quick:
        for p, c in forms:
            f = f"{p}_g{c:02d}"
            print(f + " " + " ".join(f"{d}={max(rows[(f, d)].values()):.6f}" for d in drivers))
        return
    pub = {}
    for d, study in (("from_P", "gate_census"), ("from_R1", "gate_census_r1")):
        ref = json.loads((ROOT / f"org_frontier/studies/{study}/results/results.json").read_text())
        for r in ref["rows"]:
            pub[(r["form"], d)] = r["whole_phi"]
    names = [f"{p}_g{c:02d}" for p, c in forms]
    W = {(f, d): max(rows[(f, d)].values()) for f in names for d in NEW}
    for f in names:
        for d in ("from_P", "from_R1"):
            W[(f, d)] = pub[(f, d)]
    X = [f for f in names if f.startswith("XOR") and abs(pub[(f, "from_P")] - 0.5) < 1e-6]
    S = [f for f in names if abs(pub[(f, "from_P")] - 0.415037) < 1e-5]
    twin = {d: {f"{p}_g{c:02d}": twin_stats(p, c, d) for p, c in forms} for d in ("from_P", "from_R1")}
    h1a = all(v[1] == 0 for v in twin["from_P"].values())
    h1b = sum(1 for v in twin["from_R1"].values() if v[1] > 0)
    hit = lambda d, grp, val: [f for f in grp if abs(W[(f, d)] - val) < 1e-6]
    h2, h3 = hit("from_R2", X, 2.0), hit("from_C1", X, 2.0)
    h4, h5 = hit("from_R2", S, 0.830075), hit("from_C1", S, 0.830075)
    nz = lambda x: x > 1e-6
    h6 = {d: sum(1 for f in names if nz(W[(f, d)]) == nz(W[(f, "from_P")])) for d in NEW}
    scores = {"H1": h1a and h1b >= 40, "H2": len(h2) >= 10, "H3": len(h3) >= 10,
              "H4": len(h4) == len(S), "H5": len(h5) == len(S), "H6": all(v >= 40 for v in h6.values())}
    print(f"|X| = {len(X)}, |S| = {len(S)}")
    print(f"H1: driver P R1==G everywhere {h1a}; driver R1 forms with R1!=G state {h1b}/48")
    print(f"H2: R2 XOR forms at 2.0: {len(h2)}/{len(X)}; H3: C1: {len(h3)}/{len(X)}")
    print(f"H4: R2 single-odd forms at 0.830075: {len(h4)}/{len(S)}; H5: C1: {len(h5)}/{len(S)}")
    print(f"H6: same zero/non-zero pattern as driver P: R2 {h6['from_R2']}/48, C1 {h6['from_C1']}/48")
    for h, ok in scores.items():
        print(f"{h}: {'SUPPORTED' if ok else 'REFUTED'}")
    n_fail = sum(1 for h in ("H2", "H3", "H4", "H5") if not scores[h])
    verdict = "SUPPORTED" if n_fail == 0 else ("REFUTED" if n_fail >= 2 else "MIXED")
    print(f"candidate: {verdict}")
    from collections import Counter
    for d in NEW:
        print(d, sorted(Counter(round(W[(f, d)], 6) for f in names).items()))
    out = Path(__file__).with_name("results")
    out.mkdir(exist_ok=True)
    (out / "results.json").write_text(json.dumps(dict(
        pyphi_version=version("pyphi"), phi_eps=PHI_EPS, X=X, S=S, candidate=verdict,
        hypotheses={h: "SUPPORTED" if ok else "REFUTED" for h, ok in scores.items()},
        h1_driver_R1_forms_with_state_R1_ne_G=h1b, h1_driver_P_all_twin=h1a,
        h2_hits=h2, h3_hits=h3, h4_hits=h4, h5_hits=h5, h6=h6,
        twin_stats={d: v for d, v in twin.items()},
        forms={f: {d: dict(whole_phi=W[(f, d)], n_states=len(rows[(f, d)]) if (f, d) in rows else None,
                           phi_by_state=rows.get((f, d))) for d in ("from_P", "from_R1") + NEW}
               for f in names}), indent=1) + "\n")


if __name__ == "__main__":
    main()
