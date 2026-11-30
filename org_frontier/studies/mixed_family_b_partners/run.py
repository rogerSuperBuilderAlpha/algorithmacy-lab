"""Two different Family B partners still leave the ignore-listener cut free.

Run from the repo root: python org_frontier/studies/mixed_family_b_partners/run.py [--quick] [--write] [--procs N]
Hypotheses are fixed in hypotheses.md. Builds on why_free_cut_cause_is_three and why_peel_cut_free.
"""
import argparse
import json
import os
import sys
import time
from importlib.metadata import version
from multiprocessing import Pool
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

STATE = (1, 1, 1, 1, 0, 0, 0)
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
A_RULES = ("NOR", "notPi", "A_and_notPi")
B_PAIRS = (("XOR", "NAND"), ("XOR", "notA"), ("NAND", "notA"))
HYPOTHESES_COMMIT = "077348e2f20160d3e01995934f62a89663f14a68"
_G = {}


def listener_rule(i, name):
    t = TABLES[name]
    return lambda s: t[CELLS.index((s[i], s[3]))]


def build(names):
    rules, labels = lm4.system(3, "AND", "P1")
    rules = list(rules)
    for i, name in enumerate(names):
        rules[4 + i] = listener_rule(i, name)
    n = len(rules)
    net = pyphi.Network(tpm_from_rules(rules, n), cm=cm_from_rules(rules, n), node_labels=labels)
    return pyphi.Subsystem(net, STATE, tuple(range(n))), labels, n


def init(names):
    sub, labels, n = build(names)
    _G.update(sub=sub, labels=labels, n=n, state=new_big_phi.system_intrinsic_information(sub))


def ev(p):
    e = new_big_phi.evaluate_partition(p, _G["sub"], _G["state"])
    return (float(e.normalized_phi), float(e.phi))


def direction(p, n, pair):
    S = set(pair)
    C = set(range(n)) - S
    M = np.asarray(p.cut_matrix(n))
    inc_cut = all(M[i, j] == 1 for i in C for j in S)
    inc_only = inc_cut and all(M[i, j] == 0 for i in S for j in C)
    out_cut = all(M[i, j] == 1 for i in S for j in C)
    out_only = out_cut and all(M[i, j] == 0 for i in C for j in S)
    if inc_cut and out_cut:
        return "both"
    if inc_only:
        return "incoming"
    if out_only:
        return "outgoing"
    return "other"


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
    return GeneralSetPartition(
        tuple(range(n)),
        M,
        set_partition=(tuple(sorted(C)), tuple(sorted(S))),
        node_labels=node_labels,
    )


def directed_of_pair(names, place=0):
    sub, labels, n = build(names)
    sii = new_big_phi.system_intrinsic_information(sub)
    pair = (place, 4 + place)
    rows = []
    for kind in ("both", "incoming", "outgoing"):
        p = make_directed(n, pair, kind, sub.node_labels)
        e = new_big_phi.evaluate_partition(p, sub, sii)
        rows.append(
            dict(
                direction=direction(p, n, pair),
                raw_phi=float(e.phi),
                normalized=float(e.normalized_phi),
                cause_phi=float(e.cause.phi) if e.cause is not None else None,
                effect_phi=float(e.effect.phi) if e.effect is not None else None,
            )
        )
    return dict(rules=list(names), place=f"E{place + 1}", n_directed=len(rows), directed=rows)


def incoming_ok(r):
    inc = [d for d in r["directed"] if d["direction"] == "incoming"]
    if len(inc) != 1:
        return False
    d = inc[0]
    if d["cause_phi"] is None or d["effect_phi"] is None:
        return False
    return abs(d["raw_phi"]) <= 1e-9 and abs(d["effect_phi"]) <= 1e-9 and abs(d["cause_phi"] - 3.0) <= 1e-9


def scan(names, procs):
    sub, labels, n = build(names)
    plist = list(new_big_phi.system_partitions(tuple(range(n)), node_labels=sub.node_labels))
    t0 = time.time()
    with Pool(procs, initializer=init, initargs=(names,)) as pool:
        rows = pool.map(ev, plist, chunksize=64)
    mn = min(r[0] for r in rows)
    tied = [i for i, r in enumerate(rows) if abs(r[0] - mn) < PHI_EPS]
    best = min(tied, key=lambda i: -rows[i][1])
    parts = sorted(sorted(labels[i] for i in q) for q in plist[best].parts)
    return dict(
        rules=list(names),
        state=list(STATE),
        n=n,
        n_partitions=len(rows),
        seconds=round(time.time() - t0),
        min_normalized=mn,
        n_at_min=len(tied),
        chosen_raw_phi=rows[best][1],
        chosen_parts=parts,
    )


def pair_chosen(r):
    want = sorted(["E1", "P1"])
    parts = r["chosen_parts"]
    return len(parts) == 2 and any(list(p) == want for p in parts)


def jobs():
    out = []
    for brules in B_PAIRS:
        for arule in A_RULES:
            names = (arule, brules[0], brules[1])
            key = f"A_{arule}_B_{brules[0]}_{brules[1]}_at_E1"
            out.append((key, names, arule, brules))
    return out


def fmt_directed(r):
    return ", ".join(
        f"{d['direction']} raw={d['raw_phi']:.9f} cause={d['cause_phi']} effect={d['effect_phi']}"
        for d in r["directed"]
    )


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--procs", type=int, default=6)
    args = ap.parse_args()
    c = lm4.whole_phi_all_ones((2, "AND", "P1"))
    if abs(c["whole_phi_all_ones"] - 2.0) > 1e-9:
        raise SystemExit(f"control failed: m=2 AND-rule all-ones whole φ {c['whole_phi_all_ones']}")
    print("C1 m=2 AND-rule listeners, all-ones whole φ is 2.0: PASS", flush=True)
    if args.quick:
        return

    s3 = directed_of_pair(("XOR", "XOR", "NOR"), 2)
    if not incoming_ok(s3):
        raise SystemExit(f"control failed: S3 directed cuts {s3}")
    print("C2 S3 (XOR, XOR, NOR) incoming-only cause φ is 3, raw φ is 0, effect φ is 0: PASS", flush=True)

    out = Path(__file__).with_name("results")
    if args.write:
        out.mkdir(exist_ok=True)
    res = {"S3_reproduction": s3}

    h1 = h2 = True
    for key, names, arule, brules in jobs():
        r = scan(names, args.procs)
        d = directed_of_pair(names, 0)
        r["a_rule"] = arule
        r["b_rules"] = list(brules)
        r["directed"] = d["directed"]
        r["n_directed"] = d["n_directed"]
        res[key] = r
        ok1 = abs(r["chosen_raw_phi"]) < 1e-9
        ok2 = pair_chosen(r) and incoming_ok(d)
        h1 &= ok1
        h2 &= ok2
        print(
            f"H1/H2 {key} {'/'.join(names)} {r['seconds']}s φ={r['chosen_raw_phi']:.9f} "
            f"{'ok' if ok1 else 'MISS'} parts={r['chosen_parts']} "
            f"pair+incoming={'ok' if ok2 else 'MISS'} ties={r['n_at_min']} " + fmt_directed(d),
            flush=True,
        )
        if args.write:
            (out / "partial.json").write_text(json.dumps(res, indent=1) + "\n")

    scores = {"H1": h1, "H2": h2}
    for h, v in scores.items():
        print(f"{h}: {'SUPPORTED' if v else 'REFUTED'}")
    if args.write:
        (out / "results.json").write_text(
            json.dumps(
                dict(
                    pyphi_version=version("pyphi"),
                    phi_eps=PHI_EPS,
                    hypotheses_commit=HYPOTHESES_COMMIT,
                    state=list(STATE),
                    hypotheses={h: "SUPPORTED" if v else "REFUTED" for h, v in scores.items()},
                    systems=res,
                ),
                indent=1,
            )
            + "\n"
        )


if __name__ == "__main__":
    main()
