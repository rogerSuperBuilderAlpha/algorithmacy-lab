"""Switch reachability: full-group phi in all 32 states for the 48 gate-census forms, both switch drivers.

Run from the repo root: python org_frontier/studies/switch_reachability/run.py [--quick] [--write]
Hypotheses are fixed in hypotheses.md.
"""
import argparse
import json
import os
import sys
from importlib.metadata import version
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
os.environ.setdefault("PYPHI_WELCOME_OFF", "true")

import pyphi  # noqa: E402
from pyphi import new_big_phi  # noqa: E402

from foundations.proxy_audit.exact_phi import reachable_states  # noqa: E402
from org_frontier.classifier.classifier import PHI_EPS, cm_from_rules, tpm_from_rules  # noqa: E402

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False

L5G = ("P", "R1", "R2", "C1", "G")


def take(j):
    return lambda s: s[j]


def AND(s):
    return s[1] & s[2]


def OR(s):
    return s[1] | s[2]


def XOR(s):
    return s[1] ^ s[2]


def gate(code):
    """Truth table code: output for (P, G) is bit 2*P + G of code."""
    return lambda s: (code >> (2 * s[0] + s[4])) & 1


PLATFORMS = {"AND": AND, "OR": OR, "XOR": XOR}
DRIVER = {"from_P": 0, "from_R1": 1}


def build(pname, code, driver):
    return L5G, [PLATFORMS[pname], take(0), take(3), gate(code), take(DRIVER[driver])]


def full_phi_reachable(labels, rules):
    """Exact full-group phi in every reachable state (a state with at least one predecessor)."""
    n = len(rules)
    tpm = tpm_from_rules(rules, n)
    net = pyphi.Network(tpm, cm=cm_from_rules(rules, n), node_labels=labels)
    full = tuple(range(n))
    out = {}
    for index in reachable_states(tpm, n):
        state = tuple((index >> i) & 1 for i in range(n))
        out["".join(map(str, state))] = float(new_big_phi.sia(pyphi.Subsystem(net, state, full)).phi)
    return out


FORMS = [(p, c) for p in PLATFORMS for c in range(16)]
QUICK = [("AND", 4), ("XOR", 8)]


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()
    rows = {}
    for p, c in (QUICK if args.quick else FORMS):
        f = f"{p}_g{c:02d}"
        for d in DRIVER:
            rows[(f, d)] = full_phi_reachable(*build(p, c, d))
        sp, sr = rows[(f, "from_P")], rows[(f, "from_R1")]
        shared = sorted(set(sp) & set(sr))
        print(f"{f} |S_P|={len(sp)} |S_R|={len(sr)} shared={len(shared)} max_P={max(sp.values()):.6f} "
              f"max_R1={max(sr.values()):.6f} max_R1_on_shared={max((sr[s] for s in shared), default=0):.6f}")
    if args.quick:
        return
    pub = {}
    for d, study in (("from_P", "gate_census"), ("from_R1", "gate_census_r1")):
        ref = json.loads((ROOT / f"org_frontier/studies/{study}/results/results.json").read_text())
        for r in ref["rows"]:
            pub[(r["form"], d)] = r["whole_phi"]
    bad = [(k, max(rows[k].values()), pub[k]) for k in pub if abs(max(rows[k].values()) - pub[k]) >= 1e-6]
    print("control (per-form maxima reproduce the 96 published whole Φ values):", "PASS" if not bad else "FAIL")
    if bad:
        raise SystemExit(f"control failed: {bad[:5]}")
    forms = [f"{p}_g{c:02d}" for p, c in FORMS]
    D = [f for f in forms if abs(pub[(f, "from_P")] - pub[(f, "from_R1")]) >= 1e-6]
    shared = {f: sorted(set(rows[(f, "from_P")]) & set(rows[(f, "from_R1")])) for f in forms}
    mx = lambda f, d, ss: max((rows[(f, d)][s] for s in ss), default=0.0)
    h1_hits = [f for f in D if abs(mx(f, "from_R1", shared[f]) - pub[(f, "from_P")]) < 1e-6]
    h2_miss = {f: [s for s in shared[f] if abs(rows[(f, "from_P")][s] - rows[(f, "from_R1")][s]) >= 1e-6]
               for f in forms}
    h2_miss = {f: v for f, v in h2_miss.items() if v}
    top_r1 = {f: [s for s, v in rows[(f, "from_R1")].items() if max(rows[(f, "from_R1")].values()) - v <= 1e-9] for f in D}
    h3_miss = [f for f in D if any(s in rows[(f, "from_P")] for s in top_r1[f])]
    h4_miss = [f for f in forms if not set(rows[(f, "from_P")]) <= set(rows[(f, "from_R1")])]
    scores = {"H1": len(h1_hits) >= 14, "H2": not h2_miss, "H3": not h3_miss, "H4": not h4_miss}
    print(f"|D| = {len(D)}; H1 hits {len(h1_hits)}/{len(D)}; H2 forms with a differing shared state {len(h2_miss)}/48; "
          f"H3 misses {len(h3_miss)}/{len(D)}; H4 misses {len(h4_miss)}/48")
    for h, ok in scores.items():
        print(f"{h}: {'SUPPORTED' if ok else 'REFUTED'}")
    if args.write:
        out = Path(__file__).with_name("results")
        out.mkdir(exist_ok=True)
        (out / "results.json").write_text(json.dumps(dict(
            pyphi_version=version("pyphi"), phi_eps=PHI_EPS, control="PASS",
            hypotheses={h: "SUPPORTED" if ok else "REFUTED" for h, ok in scores.items()},
            D=D, h1_hits=h1_hits, h2_forms_with_difference=h2_miss, h3_miss=h3_miss, h4_miss=h4_miss,
            forms={f: dict(n_from_P=len(rows[(f, "from_P")]), n_from_R1=len(rows[(f, "from_R1")]),
                           n_shared=len(shared[f]),
                           max_from_P=max(rows[(f, "from_P")].values()), max_from_R1=max(rows[(f, "from_R1")].values()),
                           max_from_R1_on_shared=mx(f, "from_R1", shared[f]),
                           max_from_P_on_shared=mx(f, "from_P", shared[f]),
                           phi_from_P=rows[(f, "from_P")], phi_from_R1=rows[(f, "from_R1")]) for f in forms}),
            indent=1) + "\n")


if __name__ == "__main__":
    main()
