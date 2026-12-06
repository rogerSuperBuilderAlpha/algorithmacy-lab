"""Why peeling a Family A listener off with its platform costs nothing.

Run from the repo root: python org_frontier/studies/why_peel_cut_free/run.py [--quick] [--write] [--procs N]
Hypotheses are fixed in hypotheses.md (commit b2668767). Builds on listener_zero_any_a.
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


def cut_matrix(p, n):
    M = p.cut_matrix(n)
    return np.asarray(M)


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
    return dict(rules=list(names), place=f"E{place + 1}", n_directed=len(rows), directed=rows)


def incoming_ok(r):
    inc = [d for d in r["directed"] if d["direction"] == "incoming"]
    others = [d for d in r["directed"] if d["direction"] != "incoming"]
    if len(inc) != 1 or not others:
        return False
    if abs(inc[0]["raw_phi"]) > 1e-9:
        return False
    if inc[0]["effect_phi"] is None or abs(inc[0]["effect_phi"]) > 1e-9:
        return False
    return all(d["raw_phi"] > 1e-9 for d in others)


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


def xor_jobs():
    out = []
    for place in range(3):
        for arule in A_RULES:
            names = ["XOR", "XOR", "XOR"]
            names[place] = arule
            key = f"A_{arule}_at_E{place + 1}"
            # S3 is NOR at E3: reproduction, not a new H1 test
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


def pair_chosen(r):
    want = sorted(["E1", "P1"])
    parts = r["chosen_parts"]
    return len(parts) == 2 and any(list(p) == want for p in parts)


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
    print("C2 S3 (XOR, XOR, NOR) incoming-only raw φ is 0, other directions > 0: PASS", flush=True)

    out = Path(__file__).with_name("results")
    if args.write:
        out.mkdir(exist_ok=True)
    res = {"S3_reproduction": s3}

    h1 = True
    for key, names, place, arule, is_s3 in xor_jobs():
        r = directed_of_pair(names, place)
        r["a_rule"] = arule
        res[key] = r
        ok = incoming_ok(r)
        if not is_s3:
            h1 &= ok
        tag = "reproduction" if is_s3 else ("ok" if ok else "MISS")
        print(
            f"H1 {key} {'/'.join(names)} directed={r['n_directed']} {tag} "
            + ", ".join(
                f"{d['direction']} raw={d['raw_phi']:.9f} effect={d['effect_phi']}"
                for d in r["directed"]
            ),
            flush=True,
        )
        if args.write:
            (out / "partial.json").write_text(json.dumps(res, indent=1) + "\n")

    h2 = h3 = True
    for key, names, place, arule, brule in new_b_jobs():
        r = scan(names, args.procs)
        d = directed_of_pair(names, place)
        r["a_rule"] = arule
        r["b_rule"] = brule
        r["directed"] = d["directed"]
        r["n_directed"] = d["n_directed"]
        res[key] = r
        ok2 = abs(r["chosen_raw_phi"]) < 1e-9
        ok3 = pair_chosen(r) and incoming_ok(d)
        h2 &= ok2
        h3 &= ok3
        print(
            f"H2/H3 {key} {'/'.join(names)} {r['seconds']}s φ={r['chosen_raw_phi']:.9f} "
            f"{'ok' if ok2 else 'MISS'} parts={r['chosen_parts']} "
            f"pair+incoming={'ok' if ok3 else 'MISS'} ties={r['n_at_min']}",
            flush=True,
        )
        if args.write:
            (out / "partial.json").write_text(json.dumps(res, indent=1) + "\n")

    scores = {"H1": h1, "H2": h2, "H3": h3}
    for h, v in scores.items():
        print(f"{h}: {'SUPPORTED' if v else 'REFUTED'}")
    if args.write:
        (out / "results.json").write_text(
            json.dumps(
                dict(
                    pyphi_version=version("pyphi"),
                    phi_eps=PHI_EPS,
                    hypotheses_commit="b2668767d35599f8f7ce70f0b45bb4b4ec6fc0bc",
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
