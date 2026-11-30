"""Why the platform-and-not-A leftover unit fails only in the smallest group.

Run from the repo root: python org_frontier/studies/why_score_doubles_in_smallest_group/run.py [--quick] [--write]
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
    "Pi_and_notA": (0, 0, 1, 0),
}
# Filled in after the hypotheses commit lands.
HYPOTHESES_COMMIT = "4062228be1ca4e88f2db57db5a5ffb69a0ae4f4a"

K1_CUT_LINKS = ["P1->E1", "A->P1", "A->E1", "E1->P1", "E1->A"]


def listener(i, a, table):
    return lambda s, i=i, a=a, table=table: table[CELLS.index((s[i], s[a]))]


def build(k, m, name):
    if not (1 <= m <= k):
        raise ValueError(f"need 1 <= m <= k, got k={k}, m={m}")
    table = TABLES[name]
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
        rules.append(listener(i, a, table))
    n = len(rules)
    state = (1,) * k + (1,) + (0,) * m
    net = pyphi.Network(tpm_from_rules(rules, n), cm=cm_from_rules(rules, n), node_labels=labels)
    return pyphi.Subsystem(net, state, tuple(range(n))), labels, n, state


def cut_links_of(partition, labels, n):
    cm = partition.cut_matrix(n)
    return [f"{labels[i]}->{labels[j]}" for i in range(n) for j in range(n) if cm[i, j] == 1]


def partitioned_forward_pr(ria):
    text = str(ria)
    key = "Partitioned forward Pr:"
    i = text.find(key)
    if i < 0:
        return None
    return float(text[i + len(key) :].split()[0])


def scan(sub, labels, n, state):
    sii = new_big_phi.system_intrinsic_information(sub)
    plist = list(new_big_phi.system_partitions(tuple(range(n)), node_labels=sub.node_labels))
    t0 = time.time()
    rows = []
    for p in plist:
        e = new_big_phi.evaluate_partition(p, sub, sii)
        rows.append((float(e.normalized_phi), float(e.phi), p, e))
    mn = min(r[0] for r in rows)
    tied = [i for i, r in enumerate(rows) if abs(r[0] - mn) < PHI_EPS]
    best = min(tied, key=lambda i: -rows[i][1])
    _, raw, p, e = rows[best]
    parts = sorted(sorted(labels[i] for i in q) for q in p.parts)
    links = cut_links_of(p, labels, n)
    return dict(
        state=list(state),
        n=n,
        n_partitions=len(rows),
        seconds=round(time.time() - t0, 3),
        min_normalized=mn,
        n_at_min=len(tied),
        chosen_raw_phi=raw,
        chosen_parts=parts,
        chosen_links=links,
        effect_partitioned_forward_pr=partitioned_forward_pr(e.effect),
        cause_phi=float(e.cause.phi) if e.cause is not None else None,
        effect_phi=float(e.effect.phi) if e.effect is not None else None,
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

    if HYPOTHESES_COMMIT == "TO_BE_SET":
        raise SystemExit("hypotheses commit is not set")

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

    sub, labels, n, state = build(1, 1, "Pi_and_notA")
    r = scan(sub, labels, n, state)
    r.update(k=1, m=1, r_leftover=2, rules=["Pi_and_notA"])
    res["k1_m1_Pi_and_notA_reproduction"] = r
    links_ok = r["chosen_links"] == K1_CUT_LINKS
    pr_ok = r["effect_partitioned_forward_pr"] is not None and abs(r["effect_partitioned_forward_pr"] - 9 / 16) <= 1e-9
    parts_ok = singletons(r) == {"P1", "A", "E1"}
    if not (phi_ok(r, 2 * math.log2(4 / 3)) and links_ok and pr_ok and parts_ok and r["n_at_min"] == 1):
        raise SystemExit(f"control failed: k=1 reproduction {r}")
    print(
        f"C2 k=1 platform-and-not-A reproduction: PASS φ={r['chosen_raw_phi']:.12f} "
        f"part_pr={r['effect_partitioned_forward_pr']} links={r['chosen_links']} ties={r['n_at_min']}",
        flush=True,
    )
    if args.write:
        (out / "partial.json").write_text(json.dumps(res, indent=1) + "\n")

    cases = [
        ("H1", "k2_m1_Pi_and_notA", 2, 1, math.log2(8 / 7), {"P1"}, {"P2", "A", "E1"}),
        ("H2", "k3_m1_Pi_and_notA", 3, 1, math.log2(16 / 15), {"P1"}, {"P2", "P3"}),
    ]
    scores = {}
    for hid, key, k, m, expected, must, must_not in cases:
        sub, labels, n, state = build(k, m, "Pi_and_notA")
        r = scan(sub, labels, n, state)
        r.update(k=k, m=m, r_leftover=k + 1, rules=["Pi_and_notA"])
        res[key] = r
        ok = phi_ok(r, expected) and must <= singletons(r) and not (must_not & singletons(r))
        scores[hid] = ok
        print(
            f"{hid} {key} {r['seconds']}s φ={r['chosen_raw_phi']:.12f} "
            f"expect={expected:.12f} {'ok' if ok else 'MISS'} parts={r['chosen_parts']} "
            f"singletons={sorted(singletons(r))} ties={r['n_at_min']} "
            f"n_links={len(r['chosen_links'])} links={r['chosen_links']} "
            f"e_part={r['effect_partitioned_forward_pr']}",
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
