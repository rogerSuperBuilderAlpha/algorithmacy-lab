"""The outgoing cut's backward-looking score is also the number of platforms.

Run from the repo root: python org_frontier/studies/outgoing_cause_is_platform_count/run.py [--quick] [--write]
Hypotheses are fixed in hypotheses.md. Builds on cause_scale_with_platforms.
"""
import argparse
import json
import os
import sys
import time
from importlib.metadata import version
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
os.environ.setdefault("PYPHI_WELCOME_OFF", "true")

import pyphi  # noqa: E402
from pyphi import new_big_phi  # noqa: E402
from pyphi.models.cuts import GeneralSetPartition  # noqa: E402

from org_frontier.classifier.classifier import PHI_EPS, cm_from_rules, tpm_from_rules  # noqa: E402
from org_frontier.studies.listeners_matching_four import run as lm4  # noqa: E402

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False

CELLS = ((0, 0), (0, 1), (1, 0), (1, 1))
TABLES = {
    "NOR": (1, 0, 0, 0),
    "A_and_notPi": (0, 1, 0, 0),
    "notPi": (1, 1, 0, 0),
    "XOR": (0, 1, 1, 0),
    "NAND": (1, 1, 1, 0),
    "notA": (1, 0, 1, 0),
    "Pi_and_notA": (0, 0, 1, 0),
}
HYPOTHESES_COMMIT = "2d9a1b88a9abc5056327d4fdfea255b90c0510ef"


def state_for(k):
    return (1,) * k + (1,) + (0,) * k


def build(k, names):
    if len(names) != k:
        raise ValueError(f"expected {k} listener rules, got {len(names)}")
    labels = tuple(f"P{i + 1}" for i in range(k)) + ("A",) + tuple(f"E{i + 1}" for i in range(k))
    a = k
    rules = []
    for i in range(k):
        reads = [a] + [j for j in range(k) if j != i] + [k + 1 + i]
        rules.append((lambda r: lambda s: int(all(s[x] for x in r)))(reads))
    rules.append(lambda s, k=k: int(all(s[x] for x in range(k))))
    for i, name in enumerate(names):
        t = TABLES[name]
        rules.append((lambda i=i, t=t, a=a: lambda s: t[CELLS.index((s[i], s[a]))])())
    n = len(rules)
    state = state_for(k)
    net = pyphi.Network(tpm_from_rules(rules, n), cm=cm_from_rules(rules, n), node_labels=labels)
    return pyphi.Subsystem(net, state, tuple(range(n))), labels, n, state


def pair_indices(k, place=0):
    return (place, k + 1 + place)


def make_directed(n, pair, kind, node_labels):
    S = list(pair)
    C = [i for i in range(n) if i not in S]
    M = np.zeros((n, n), dtype=int)
    if kind in ("incoming", "both"):
        for i in C:
            for j in S:
                M[i, j] = 1
    if kind in ("outgoing", "both"):
        for i in S:
            for j in C:
                M[i, j] = 1
    part_C = tuple(sorted(C))
    part_S = tuple(sorted(S))
    return GeneralSetPartition(
        tuple(range(n)),
        M,
        set_partition=(part_C, part_S),
        node_labels=node_labels,
    )


def directed_of(k, names, place=0):
    sub, labels, n, state = build(k, names)
    sii = new_big_phi.system_intrinsic_information(sub)
    pair = pair_indices(k, place)
    rows = []
    t0 = time.time()
    for kind in ("incoming", "outgoing", "both"):
        p = make_directed(n, pair, kind, sub.node_labels)
        e = new_big_phi.evaluate_partition(p, sub, sii)
        rows.append(
            dict(
                direction=kind,
                raw_phi=float(e.phi),
                normalized=float(e.normalized_phi),
                cause_phi=float(e.cause.phi) if e.cause is not None else None,
                effect_phi=float(e.effect.phi) if e.effect is not None else None,
            )
        )
    by = {r["direction"]: r for r in rows}
    return dict(
        k=k,
        rules=list(names),
        state=list(state),
        n=n,
        seconds=round(time.time() - t0, 3),
        directed=rows,
        incoming=by["incoming"],
        outgoing=by["outgoing"],
        both=by["both"],
    )


def close(a, b):
    return a is not None and abs(a - b) <= 1e-9


def outgoing_both_ok(r, k):
    o, b = r["outgoing"], r["both"]
    return close(o["cause_phi"], k) and close(b["cause_phi"], 2 * k)


def incoming_s3_ok(r):
    inc = r["incoming"]
    return close(inc["cause_phi"], 3.0) and close(inc["raw_phi"], 0.0) and close(inc["effect_phi"], 0.0)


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

    s3 = directed_of(3, ["XOR", "XOR", "NOR"], place=2)
    res["k3_S3_reproduction"] = s3
    if not incoming_s3_ok(s3):
        raise SystemExit(f"control failed: S3 incoming {s3['incoming']}")
    print(
        f"C2 S3 (XOR, XOR, NOR) incoming-only cause φ is 3, raw φ is 0, effect φ is 0: "
        f"PASS cause={s3['incoming']['cause_phi']}",
        flush=True,
    )
    if args.write:
        (out / "partial.json").write_text(json.dumps(res, indent=1) + "\n")

    cases = [
        ("H1", "k5_NOR_XOR", 5, ["NOR", "XOR", "XOR", "XOR", "XOR"], 5),
        ("H1", "k5_notPi_XOR", 5, ["notPi", "XOR", "XOR", "XOR", "XOR"], 5),
        ("H1", "k5_A_and_notPi_XOR", 5, ["A_and_notPi", "XOR", "XOR", "XOR", "XOR"], 5),
        ("H2", "k3_NOR_Pi_and_notA_XOR", 3, ["NOR", "Pi_and_notA", "XOR"], 3),
        ("H3", "k2_NOR_NAND", 2, ["NOR", "NAND"], 2),
        ("H3", "k2_NOR_notA", 2, ["NOR", "notA"], 2),
    ]
    scores = {"H1": True, "H2": True, "H3": True}
    for hid, key, k, names, expect_k in cases:
        r = directed_of(k, names)
        res[key] = r
        ok = outgoing_both_ok(r, expect_k)
        scores[hid] = scores[hid] and ok
        print(
            f"{hid} {key} {r['seconds']}s "
            f"out_cause={r['outgoing']['cause_phi']} expect={expect_k} "
            f"both_cause={r['both']['cause_phi']} expect={2 * expect_k} "
            f"{'ok' if ok else 'MISS'} "
            f"inc_cause={r['incoming']['cause_phi']} "
            f"out_eff={r['outgoing']['effect_phi']} both_eff={r['both']['effect_phi']}",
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
