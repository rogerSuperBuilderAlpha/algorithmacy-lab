"""The leftover unit is log2(2^r / (2^r − 1)) when the leftover group has r people.

Run from the repo root: python org_frontier/studies/leftover_unit_follows_group_size/run.py [--quick] [--write]
Hypotheses are fixed in hypotheses.md (commit d69aada8). Builds on off_score_is_listener_count.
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
XOR_TABLE = (0, 1, 1, 0)
HYPOTHESES_COMMIT = "d69aada8c747cb5c1d8044e5d5e05e0687f6a243"


def xor_listener(i, a):
    return lambda s, i=i, a=a: XOR_TABLE[CELLS.index((s[i], s[a]))]


def build(k, m):
    """k AND-rule platforms, m XOR listeners on the first m platforms."""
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
    for i in range(m):
        rules.append(xor_listener(i, a))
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

    # C2: published k=2, m=2
    sub, labels, n, state = build(2, 2)
    r = scan(sub, labels, n, state)
    r.update(k=2, m=2, r_leftover=3, rules=["XOR", "XOR"])
    res["k2_m2_XOR_reproduction"] = r
    if not phi_ok(r, 2 * math.log2(8 / 7)) or not ({"P1", "P2"} <= singletons(r)):
        raise SystemExit(f"control failed: k=2 two XOR {r}")
    print(
        f"C2 k=2 two XOR listeners-off whole φ is 2×log2(8/7), isolates P1,P2: "
        f"PASS φ={r['chosen_raw_phi']:.12f} parts={r['chosen_parts']}",
        flush=True,
    )
    if args.write:
        (out / "partial.json").write_text(json.dumps(res, indent=1) + "\n")

    # C3: published k=3, m=1
    sub, labels, n, state = build(3, 1)
    r = scan(sub, labels, n, state)
    r.update(k=3, m=1, r_leftover=4, rules=["XOR"])
    res["k3_m1_XOR_reproduction"] = r
    if not phi_ok(r, math.log2(16 / 15)) or "P1" not in singletons(r) or ({"P2", "P3"} & singletons(r)):
        raise SystemExit(f"control failed: k=3 one XOR {r}")
    print(
        f"C3 k=3 one XOR listeners-off whole φ is log2(16/15), isolates only P1: "
        f"PASS φ={r['chosen_raw_phi']:.12f} parts={r['chosen_parts']}",
        flush=True,
    )
    if args.write:
        (out / "partial.json").write_text(json.dumps(res, indent=1) + "\n")

    # H1: k=1, m=1, r=2
    sub, labels, n, state = build(1, 1)
    r = scan(sub, labels, n, state)
    r.update(k=1, m=1, r_leftover=2, rules=["XOR"])
    res["k1_m1_XOR"] = r
    h1 = phi_ok(r, math.log2(4 / 3)) and "P1" in singletons(r) and not ({"A", "E1"} & singletons(r))
    print(
        f"H1 k1_m1_XOR {r['seconds']}s φ={r['chosen_raw_phi']:.12f} "
        f"expect={math.log2(4 / 3):.12f} {'ok' if h1 else 'MISS'} parts={r['chosen_parts']} "
        f"singletons={sorted(singletons(r))} ties={r['n_at_min']}",
        flush=True,
    )
    if args.write:
        (out / "partial.json").write_text(json.dumps(res, indent=1) + "\n")

    # H2: k=4, m=1, r=5
    sub, labels, n, state = build(4, 1)
    r = scan(sub, labels, n, state)
    r.update(k=4, m=1, r_leftover=5, rules=["XOR"])
    res["k4_m1_XOR"] = r
    h2 = (
        phi_ok(r, math.log2(32 / 31))
        and "P1" in singletons(r)
        and not ({"P2", "P3", "P4"} & singletons(r))
    )
    print(
        f"H2 k4_m1_XOR {r['seconds']}s φ={r['chosen_raw_phi']:.12f} "
        f"expect={math.log2(32 / 31):.12f} {'ok' if h2 else 'MISS'} parts={r['chosen_parts']} "
        f"singletons={sorted(singletons(r))} ties={r['n_at_min']}",
        flush=True,
    )
    if args.write:
        (out / "partial.json").write_text(json.dumps(res, indent=1) + "\n")

    # H3: k=4, m=2, r=5
    sub, labels, n, state = build(4, 2)
    r = scan(sub, labels, n, state)
    r.update(k=4, m=2, r_leftover=5, rules=["XOR", "XOR"])
    res["k4_m2_XOR"] = r
    h3 = (
        phi_ok(r, 2 * math.log2(32 / 31))
        and {"P1", "P2"} <= singletons(r)
        and not ({"P3", "P4"} & singletons(r))
    )
    print(
        f"H3 k4_m2_XOR {r['seconds']}s φ={r['chosen_raw_phi']:.12f} "
        f"expect={2 * math.log2(32 / 31):.12f} {'ok' if h3 else 'MISS'} parts={r['chosen_parts']} "
        f"singletons={sorted(singletons(r))} ties={r['n_at_min']}",
        flush=True,
    )

    scores = {"H1": h1, "H2": h2, "H3": h3}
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
