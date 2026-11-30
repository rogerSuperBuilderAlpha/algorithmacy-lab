"""A mixed Family B pair that includes platform-and-not-A still uses the leftover unit.

Run from the repo root: python org_frontier/studies/leftover_unit_mixed_pi_and_not_a/run.py [--quick] [--write]
Hypotheses are fixed in hypotheses.md. Builds on leftover_unit_platform_and_not_a.
"""
import argparse
import json
import math
import os
import sys
import time
from importlib.metadata import version
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
os.environ.setdefault("PYPHI_WELCOME_OFF", "true")

import pyphi  # noqa: E402
from pyphi import new_big_phi  # noqa: E402

from org_frontier.classifier.classifier import PHI_EPS, cm_from_rules, tpm_from_rules  # noqa: E402
from org_frontier.studies.listeners_matching_four import run as lm4  # noqa: E402

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False

CELLS = ((0, 0), (0, 1), (1, 0), (1, 1))
TABLES = {
    "XOR": (0, 1, 1, 0),
    "NAND": (1, 1, 1, 0),
    "notA": (1, 0, 1, 0),
    "Pi_and_notA": (0, 0, 1, 0),
}
HYPOTHESES_COMMIT = "89c4cba223e1137ed5d9e318499dbc41c41ae806"


def listener(i, a, table):
    return lambda s, i=i, a=a, table=table: table[CELLS.index((s[i], s[a]))]


def build(k, names):
    m = len(names)
    if not (1 <= m <= k):
        raise ValueError(f"need 1 <= m <= k, got k={k}, m={m}")
    labels = tuple(f"P{i + 1}" for i in range(k)) + ("A",) + tuple(f"E{i + 1}" for i in range(m))
    a = k
    rules = []
    for i in range(k):
        reads = [a] + [j for j in range(k) if j != i]
        if i < m:
            reads.append(k + 1 + i)
        rules.append((lambda r: lambda s: int(all(s[x] for x in r)))(reads))
    rules.append(lambda s, k=k: int(all(s[x] for x in range(k))))
    for i, name in enumerate(names):
        rules.append(listener(i, a, TABLES[name]))
    n = len(rules)
    state = (1,) * k + (1,) + (0,) * m
    net = pyphi.Network(tpm_from_rules(rules, n), cm=cm_from_rules(rules, n), node_labels=labels)
    return pyphi.Subsystem(net, state, tuple(range(n))), labels, n, state


def scan(sub, labels, n, state):
    sii = new_big_phi.system_intrinsic_information(sub)
    plist = list(new_big_phi.system_partitions(tuple(range(n)), node_labels=sub.node_labels))
    t0 = time.time()
    rows = []
    for p in plist:
        e = new_big_phi.evaluate_partition(p, sub, sii)
        rows.append((float(e.normalized_phi), float(e.phi)))
    mn = min(r[0] for r in rows)
    tied = [i for i, r in enumerate(rows) if abs(r[0] - mn) < PHI_EPS]
    best = min(tied, key=lambda i: -rows[i][1])
    parts = sorted(sorted(labels[i] for i in q) for q in plist[best].parts)
    return dict(
        state=list(state),
        n=n,
        n_partitions=len(rows),
        seconds=round(time.time() - t0, 3),
        min_normalized=mn,
        n_at_min=len(tied),
        chosen_raw_phi=rows[best][1],
        chosen_parts=parts,
    )


def singletons(r):
    return {p[0] for p in r["chosen_parts"] if len(p) == 1}


def phi_ok(r, expected):
    return abs(r["chosen_raw_phi"] - expected) <= 1e-9


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()

    c = lm4.whole_phi_all_ones((2, "AND", "P1"))
    if abs(c["whole_phi_all_ones"] - 2.0) > 1e-9:
        raise SystemExit(f"control failed: m=2 AND-rule all-ones whole φ {c['whole_phi_all_ones']}")
    print("C1 m=2 AND-rule listeners, all-ones whole φ is 2.0: PASS", flush=True)
    if args.quick:
        return

    out = Path(__file__).with_name("results")
    if args.write:
        out.mkdir(exist_ok=True)
    res = {}

    sub, labels, n, state = build(3, ["XOR"])
    r = scan(sub, labels, n, state)
    r.update(k=3, m=1, r_leftover=4, rules=["XOR"])
    res["k3_m1_XOR_reproduction"] = r
    if not phi_ok(r, math.log2(16 / 15)) or "P1" not in singletons(r) or ({"P2", "P3"} & singletons(r)):
        raise SystemExit(f"control failed: k=3 one XOR {r}")
    print(
        f"C2 k=3 one XOR listeners-off whole φ is log2(16/15), isolates only P1: "
        f"PASS φ={r['chosen_raw_phi']:.12f} parts={r['chosen_parts']}",
        flush=True,
    )
    if args.write:
        (out / "partial.json").write_text(json.dumps(res, indent=1) + "\n")

    cases = [
        ("H1", "k2_m2_Pi_and_notA_XOR", 2, ["Pi_and_notA", "XOR"], 2 * math.log2(8 / 7), {"P1", "P2"}, set()),
        ("H2", "k3_m2_Pi_and_notA_XOR", 3, ["Pi_and_notA", "XOR"], 2 * math.log2(16 / 15), {"P1", "P2"}, {"P3"}),
        ("H3", "k3_m2_Pi_and_notA_NAND", 3, ["Pi_and_notA", "NAND"], 2 * math.log2(16 / 15), {"P1", "P2"}, {"P3"}),
        ("H4", "k3_m2_Pi_and_notA_notA", 3, ["Pi_and_notA", "notA"], 2 * math.log2(16 / 15), {"P1", "P2"}, {"P3"}),
    ]
    scores = {}
    for hid, key, k, names, expected, must, must_not in cases:
        sub, labels, n, state = build(k, names)
        r = scan(sub, labels, n, state)
        r.update(k=k, m=len(names), r_leftover=k + 1, rules=names)
        res[key] = r
        ok = phi_ok(r, expected) and must <= singletons(r) and not (must_not & singletons(r))
        scores[hid] = ok
        print(
            f"{hid} {key} {r['seconds']}s φ={r['chosen_raw_phi']:.12f} "
            f"expect={expected:.12f} {'ok' if ok else 'MISS'} parts={r['chosen_parts']} "
            f"singletons={sorted(singletons(r))} ties={r['n_at_min']}",
            flush=True,
        )
        if args.write:
            (out / "partial.json").write_text(json.dumps(res, indent=1) + "\n")

    for h, v in scores.items():
        print(f"{h}: {'SUPPORTED' if v else 'REFUTED'}")
    if args.write:
        (out / "results.json").write_text(
            json.dumps(
                dict(
                    pyphi_version=version("pyphi"),
                    phi_eps=PHI_EPS,
                    hypotheses_commit=HYPOTHESES_COMMIT,
                    hypotheses={h: "SUPPORTED" if v else "REFUTED" for h, v in scores.items()},
                    systems=res,
                ),
                indent=1,
            )
            + "\n"
        )


if __name__ == "__main__":
    main()
