"""The off-state 3 × log2(16/15) is the number of Family B listeners.

Run from the repo root: python org_frontier/studies/off_score_is_listener_count/run.py [--quick] [--write]
Hypotheses are fixed in hypotheses.md (commit c115c10d). Builds on listener_zero_sweep.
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
UNIT = math.log2(16 / 15)
HYPOTHESES_COMMIT = "c115c10d3aa01af382c64d0cee75de43b22d10ff"


def xor_listener(i, a):
    return lambda s, i=i, a=a: XOR_TABLE[CELLS.index((s[i], s[a]))]


def build_k3(m):
    rules, labels = lm4.system(m, "AND", "P1")
    rules = list(rules)
    a = 3
    for i in range(m):
        rules[4 + i] = xor_listener(i, a)
    n = len(rules)
    state = (1, 1, 1, 1) + (0,) * m
    net = pyphi.Network(tpm_from_rules(rules, n), cm=cm_from_rules(rules, n), node_labels=labels)
    return pyphi.Subsystem(net, state, tuple(range(n))), labels, n, state


def build_k2():
    labels = ("P1", "P2", "A", "E1", "E2")
    a = 2
    rules = []
    rules.append(lambda s: int(all(s[x] for x in (2, 1, 3))))  # P1 reads A, P2, E1
    rules.append(lambda s: int(all(s[x] for x in (2, 0, 4))))  # P2 reads A, P1, E2
    rules.append(lambda s: int(all(s[x] for x in (0, 1))))  # A reads P1, P2
    rules.append(xor_listener(0, a))
    rules.append(xor_listener(1, a))
    n = 5
    state = (1, 1, 1, 0, 0)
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

    sub, labels, n, state = build_k3(3)
    s3 = scan(sub, labels, n, state)
    s3["k"] = 3
    s3["m"] = 3
    s3["rules"] = ["XOR", "XOR", "XOR"]
    if not phi_ok(s3, 3 * UNIT) or singletons(s3) < {"P1", "P2", "P3"}:
        raise SystemExit(f"control failed: k=3 three XOR {s3}")
    print(
        f"C2 k=3 three XOR listeners-off whole φ is 3×log2(16/15), "
        f"isolates P1,P2,P3: PASS φ={s3['chosen_raw_phi']:.12f} parts={s3['chosen_parts']}",
        flush=True,
    )

    out = Path(__file__).with_name("results")
    if args.write:
        out.mkdir(exist_ok=True)
    res = {"k3_m3_XOR_reproduction": s3}

    # H1: k=3 m=2
    sub, labels, n, state = build_k3(2)
    r = scan(sub, labels, n, state)
    r.update(k=3, m=2, rules=["XOR", "XOR"])
    res["k3_m2_XOR"] = r
    h1 = phi_ok(r, 2 * UNIT) and {"P1", "P2"} <= singletons(r) and "P3" not in singletons(r)
    print(
        f"H1 k3_m2_XOR {r['seconds']}s φ={r['chosen_raw_phi']:.12f} "
        f"expect={2 * UNIT:.12f} {'ok' if h1 else 'MISS'} parts={r['chosen_parts']} "
        f"singletons={sorted(singletons(r))} ties={r['n_at_min']}",
        flush=True,
    )
    if args.write:
        (out / "partial.json").write_text(json.dumps(res, indent=1) + "\n")

    # H2: k=3 m=1
    sub, labels, n, state = build_k3(1)
    r = scan(sub, labels, n, state)
    r.update(k=3, m=1, rules=["XOR"])
    res["k3_m1_XOR"] = r
    h2 = phi_ok(r, UNIT) and "P1" in singletons(r) and not ({"P2", "P3"} & singletons(r))
    print(
        f"H2 k3_m1_XOR {r['seconds']}s φ={r['chosen_raw_phi']:.12f} "
        f"expect={UNIT:.12f} {'ok' if h2 else 'MISS'} parts={r['chosen_parts']} "
        f"singletons={sorted(singletons(r))} ties={r['n_at_min']}",
        flush=True,
    )
    if args.write:
        (out / "partial.json").write_text(json.dumps(res, indent=1) + "\n")

    # H3: k=2 m=2
    sub, labels, n, state = build_k2()
    r = scan(sub, labels, n, state)
    r.update(k=2, m=2, rules=["XOR", "XOR"])
    res["k2_m2_XOR"] = r
    h3 = phi_ok(r, 2 * UNIT) and {"P1", "P2"} <= singletons(r)
    print(
        f"H3 k2_m2_XOR {r['seconds']}s φ={r['chosen_raw_phi']:.12f} "
        f"expect={2 * UNIT:.12f} {'ok' if h3 else 'MISS'} parts={r['chosen_parts']} "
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
                    unit=UNIT,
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
