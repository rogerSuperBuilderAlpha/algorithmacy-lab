"""A later Family A pair stays free incoming, and swapping Family B rules keeps the 1-1-2 scores.

Run from the repo root: python org_frontier/studies/later_a_and_swapped_b/run.py [--quick] [--write]
Hypotheses are fixed in hypotheses.md. Builds on hub_dependent_incoming_both.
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

from org_frontier.classifier.classifier import cm_from_rules, tpm_from_rules  # noqa: E402
from org_frontier.studies.listeners_matching_four import run as lm4  # noqa: E402

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False

CELLS = ((0, 0), (0, 1), (1, 0), (1, 1))
TABLES = {
    "NOR": (1, 0, 0, 0),
    "XOR": (0, 1, 1, 0),
    "NAND": (1, 1, 1, 0),
    "notA": (1, 0, 1, 0),
    "Pi_and_notA": (0, 0, 1, 0),
    "A_and_notPi": (0, 1, 0, 0),
    "notPi": (1, 1, 0, 0),
}
HYPOTHESES_COMMIT = "29de472d360a66d89493c5079b2c7d1362547c7d"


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


def pr_of(ria):
    if ria is None:
        return None
    arr = np.asarray(ria.partitioned_repertoire)
    return float(arr) if arr.shape == () else float(arr.sum())


def fwd_pr_of(ria):
    if ria is None:
        return None
    arr = np.asarray(ria.repertoire)
    return float(arr) if arr.shape == () else float(arr.sum())


def specified_of(sii_side):
    st = getattr(sii_side, "state", None)
    return list(st) if st is not None else None


def directed_of(k, names, place=0):
    sub, labels, n, state = build(k, names)
    t_sii = time.time()
    sii = new_big_phi.system_intrinsic_information(sub)
    sii_seconds = round(time.time() - t_sii, 3)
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
                effect_forward_pr=fwd_pr_of(e.effect),
                effect_partitioned_pr=pr_of(e.effect),
            )
        )
    by = {r["direction"]: r for r in rows}
    return dict(
        k=k,
        rules=list(names),
        place=place,
        pair=[labels[i] for i in pair],
        state=list(state),
        specified_effect=specified_of(sii.effect),
        n=n,
        sii_seconds=sii_seconds,
        seconds=round(time.time() - t0, 3),
        directed=rows,
        incoming=by["incoming"],
        outgoing=by["outgoing"],
        both=by["both"],
    )


def close(a, b):
    return a is not None and abs(a - b) <= 1e-9


def family_a_ok(r):
    return (
        close(r["incoming"]["effect_phi"], 0.0)
        and close(r["outgoing"]["effect_phi"], 1.0)
        and close(r["both"]["effect_phi"], 1.0)
    )


def family_b_ok(r):
    return (
        close(r["incoming"]["effect_phi"], 1.0)
        and close(r["outgoing"]["effect_phi"], 1.0)
        and close(r["both"]["effect_phi"], 2.0)
    )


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

    res = {
        "pyphi_version": version("pyphi"),
        "hypotheses_commit": HYPOTHESES_COMMIT,
        "control": {"m2_and_all_ones": c},
    }

    s_ctrl = directed_of(2, ["notA", "XOR"], place=0)
    res["k2_notA_XOR_reproduction"] = s_ctrl
    if not family_b_ok(s_ctrl):
        raise SystemExit(f"control failed: k=2 (notA, XOR) {s_ctrl}")
    print(
        f"C2 k=2 (notA, XOR) incoming-only effect φ is 1, outgoing-only effect φ is 1, "
        f"both-ways effect φ is 2: PASS ({s_ctrl['sii_seconds']}s)",
        flush=True,
    )

    cases = [
        ("H1", "k3_XOR_NOR_NAND_place1", 3, ["XOR", "NOR", "NAND"], 1, family_a_ok),
        ("H2", "k3_NAND_notA_notPi_place2", 3, ["NAND", "notA", "notPi"], 2, family_a_ok),
        ("H3", "k2_XOR_notA", 2, ["XOR", "notA"], 0, family_b_ok),
        ("H4", "k3_notA_XOR_NAND_place1", 3, ["notA", "XOR", "NAND"], 1, family_b_ok),
    ]
    scores = {}
    for hid, key, k, names, place, pred in cases:
        r = directed_of(k, names, place=place)
        res[key] = r
        ok = pred(r)
        scores[hid] = ok
        inc, outg, both = r["incoming"], r["outgoing"], r["both"]
        print(
            f"{hid} {key} pair={r['pair']} inc={inc['effect_phi']} out={outg['effect_phi']} "
            f"both={both['effect_phi']} inc_pr={inc['effect_partitioned_pr']} "
            f"out_pr={outg['effect_partitioned_pr']} both_pr={both['effect_partitioned_pr']} "
            f"spec={r['specified_effect']} sii={r['sii_seconds']}s cuts={r['seconds']}s "
            f"{'PASS' if ok else 'FAIL'}",
            flush=True,
        )

    res["scores"] = scores
    if args.write:
        (out / "results.json").write_text(json.dumps(res, indent=2, sort_keys=True) + "\n")
        print(f"wrote {out / 'results.json'}", flush=True)


if __name__ == "__main__":
    main()
