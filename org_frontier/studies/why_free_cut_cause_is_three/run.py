"""Why the backward-looking part of the free incoming cut is 3.

Run from the repo root: python org_frontier/studies/why_free_cut_cause_is_three/run.py [--quick] [--write]
Hypotheses are fixed in hypotheses.md (commit 20bee56e). Builds on why_peel_cut_free.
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
B_NEW = ("NAND", "notA", "Pi_and_notA")
HYPOTHESES_COMMIT = "20bee56e72375e4d8cf9cd4f7a8252aacc56a23d"
CAUSE_TARGET = 3.0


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


def cut_matrix(p, n):
    return np.asarray(p.cut_matrix(n))


def direction(p, n, pair):
    """incoming = rest→pair cut, outgoing = pair→rest cut, both, or other."""
    S = set(pair)
    C = set(range(n)) - S
    M = cut_matrix(p, n)
    inc = all(M[i, j] == 1 for i in C for j in S) and all(M[i, j] == 0 for i in S for j in C)
    out = all(M[i, j] == 1 for i in S for j in C) and all(M[i, j] == 0 for i in C for j in S)
    if inc and out:
        return "both"
    if inc:
        return "incoming"
    if out:
        return "outgoing"
    return "other"


def pair_parts(p, labels, place):
    want = frozenset((f"E{place + 1}", f"P{place + 1}"))
    parts = [frozenset(labels[i] for i in part) for part in p.parts]
    return len(parts) == 2 and want in parts


def directed_of_pair(names, place):
    sub, labels, n = build(names)
    sii = new_big_phi.system_intrinsic_information(sub)
    pair = (place, 4 + place)  # Pi index, Ei index
    rows = []
    t0 = time.time()
    for p in new_big_phi.system_partitions(tuple(range(n)), node_labels=sub.node_labels):
        if not pair_parts(p, labels, place):
            continue
        e = new_big_phi.evaluate_partition(p, sub, sii)
        d = direction(p, n, pair)
        rows.append(
            dict(
                direction=d,
                raw_phi=float(e.phi),
                normalized=float(e.normalized_phi),
                cause_phi=float(e.cause.phi) if e.cause is not None else None,
                effect_phi=float(e.effect.phi) if e.effect is not None else None,
            )
        )
    return dict(
        rules=list(names),
        place=f"E{place + 1}",
        n_directed=len(rows),
        seconds=round(time.time() - t0, 3),
        directed=rows,
    )


def incoming_row(r):
    inc = [d for d in r["directed"] if d["direction"] == "incoming"]
    return inc[0] if len(inc) == 1 else None


def cause_is_three(r):
    inc = incoming_row(r)
    if inc is None or inc["cause_phi"] is None:
        return False
    return abs(inc["cause_phi"] - CAUSE_TARGET) <= 1e-9


def s3_control_ok(r):
    inc = incoming_row(r)
    if inc is None:
        return False
    if abs(inc["raw_phi"]) > 1e-9:
        return False
    if inc["effect_phi"] is None or abs(inc["effect_phi"]) > 1e-9:
        return False
    if inc["cause_phi"] is None or abs(inc["cause_phi"] - CAUSE_TARGET) > 1e-9:
        return False
    return True


def xor_jobs():
    out = []
    for place in range(3):
        for arule in A_RULES:
            names = ["XOR", "XOR", "XOR"]
            names[place] = arule
            key = f"A_{arule}_at_E{place + 1}"
            out.append((key, tuple(names), place, arule, key == "A_NOR_at_E3"))
    return out


def new_b_jobs():
    out = []
    for brule in B_NEW:
        for arule in A_RULES:
            names = [arule, brule, brule]
            key = f"A_{arule}_B_{brule}_at_E1"
            out.append((key, tuple(names), 0, arule, brule))
    return out


def fmt_directed(r):
    bits = []
    for d in r["directed"]:
        bits.append(
            f"{d['direction']} raw={d['raw_phi']:.9f} cause={d['cause_phi']} effect={d['effect_phi']}"
        )
    return ", ".join(bits)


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

    s3 = directed_of_pair(("XOR", "XOR", "NOR"), 2)
    if not s3_control_ok(s3):
        raise SystemExit(f"control failed: S3 directed cuts {s3}")
    print(
        "C2 S3 (XOR, XOR, NOR) incoming-only cause φ is 3, raw φ is 0, effect φ is 0: PASS",
        flush=True,
    )

    out = Path(__file__).with_name("results")
    if args.write:
        out.mkdir(exist_ok=True)
    res = {"S3_reproduction": s3}

    h1 = True
    for key, names, place, arule, is_s3 in xor_jobs():
        if is_s3:
            r = s3
        else:
            r = directed_of_pair(names, place)
        r["a_rule"] = arule
        res[key] = r
        ok = cause_is_three(r)
        if not is_s3:
            h1 &= ok
        tag = "reproduction" if is_s3 else ("ok" if ok else "MISS")
        print(f"H1 {key} {'/'.join(names)} directed={r['n_directed']} {tag} " + fmt_directed(r), flush=True)
        if args.write:
            (out / "partial.json").write_text(json.dumps(res, indent=1) + "\n")

    h2 = True
    for key, names, place, arule, brule in new_b_jobs():
        r = directed_of_pair(names, place)
        r["a_rule"] = arule
        r["b_rule"] = brule
        res[key] = r
        ok = cause_is_three(r)
        h2 &= ok
        tag = "ok" if ok else "MISS"
        print(f"H2 {key} {'/'.join(names)} directed={r['n_directed']} {tag} " + fmt_directed(r), flush=True)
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
