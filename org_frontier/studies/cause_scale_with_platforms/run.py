"""The backward-looking 3 is the number of rest inputs to the platform.

Run from the repo root: python org_frontier/studies/cause_scale_with_platforms/run.py [--quick] [--write]
Hypotheses are fixed in hypotheses.md (commit 5ba9efdf). Builds on why_free_cut_cause_is_three.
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
}
A_RULES = ("NOR", "notPi", "A_and_notPi")
HYPOTHESES_COMMIT = "5ba9efdf2ed9a52ac04831e59be26c3500c92ac4"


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


def pair_indices(k, place):
    return (place, k + 1 + place)  # Pi, Ei


def direction(p, n, pair):
    """incoming = rest→pair cut, outgoing = pair→rest cut, both, or other."""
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
    part_C = tuple(sorted(C))
    part_S = tuple(sorted(S))
    return GeneralSetPartition(
        tuple(range(n)),
        M,
        set_partition=(part_C, part_S),
        node_labels=node_labels,
    )


def directed_of_pair(k, names, place):
    sub, labels, n, state = build(k, names)
    sii = new_big_phi.system_intrinsic_information(sub)
    pair = pair_indices(k, place)
    rows = []
    t0 = time.time()
    for kind in ("both", "incoming", "outgoing"):
        p = make_directed(n, pair, kind, sub.node_labels)
        e = new_big_phi.evaluate_partition(p, sub, sii)
        d = direction(p, n, pair)
        rows.append(
            dict(
                direction=d,
                requested=kind,
                raw_phi=float(e.phi),
                normalized=float(e.normalized_phi),
                cause_phi=float(e.cause.phi) if e.cause is not None else None,
                effect_phi=float(e.effect.phi) if e.effect is not None else None,
            )
        )
    return dict(
        k=k,
        rules=list(names),
        place=f"E{place + 1}",
        state=list(state),
        n=n,
        n_directed=len(rows),
        seconds=round(time.time() - t0, 3),
        directed=rows,
    )


def incoming_row(r):
    inc = [d for d in r["directed"] if d["direction"] == "incoming"]
    return inc[0] if len(inc) == 1 else None


def incoming_matches(r, cause_target):
    inc = incoming_row(r)
    if inc is None or inc["cause_phi"] is None or inc["effect_phi"] is None:
        return False
    if abs(inc["cause_phi"] - cause_target) > 1e-9:
        return False
    if abs(inc["raw_phi"]) > 1e-9:
        return False
    if abs(inc["effect_phi"]) > 1e-9:
        return False
    return True


def scan(k, names, place):
    sub, labels, n, state = build(k, names)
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
        k=k,
        rules=list(names),
        state=list(state),
        n=n,
        n_partitions=len(rows),
        seconds=round(time.time() - t0, 3),
        min_normalized=mn,
        n_at_min=len(tied),
        chosen_raw_phi=rows[best][1],
        chosen_parts=parts,
    )


def pair_chosen(r):
    want = sorted(["E1", "P1"])
    parts = r["chosen_parts"]
    return len(parts) == 2 and any(list(p) == want for p in parts)


def fmt_directed(r):
    return ", ".join(
        f"{d['direction']} raw={d['raw_phi']:.9f} cause={d['cause_phi']} effect={d['effect_phi']}"
        for d in r["directed"]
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

    s3 = directed_of_pair(3, ("XOR", "XOR", "NOR"), 2)
    if not incoming_matches(s3, 3.0):
        raise SystemExit(f"control failed: S3 directed cuts {s3}")
    print(
        "C2 S3 (XOR, XOR, NOR) incoming-only cause φ is 3, raw φ is 0, effect φ is 0: PASS",
        flush=True,
    )

    out = Path(__file__).with_name("results")
    if args.write:
        out.mkdir(exist_ok=True)
    res = {"S3_reproduction": s3}

    h1 = h2 = True
    for arule in A_RULES:
        names = (arule, "XOR")
        key = f"k2_A_{arule}_at_E1"
        d = directed_of_pair(2, names, 0)
        r = scan(2, names, 0)
        r["a_rule"] = arule
        r["directed"] = d["directed"]
        r["n_directed"] = d["n_directed"]
        res[key] = r
        ok1 = incoming_matches(d, 2.0)
        ok2 = abs(r["chosen_raw_phi"]) < 1e-9 and pair_chosen(r)
        h1 &= ok1
        h2 &= ok2
        print(
            f"H1/H2 {key} {'/'.join(names)} {r['seconds']}s "
            f"incoming={'ok' if ok1 else 'MISS'} whole={'ok' if ok2 else 'MISS'} "
            f"φ={r['chosen_raw_phi']:.9f} parts={r['chosen_parts']} ties={r['n_at_min']} "
            + fmt_directed(d),
            flush=True,
        )
        if args.write:
            (out / "partial.json").write_text(json.dumps(res, indent=1) + "\n")

    h3 = True
    for arule in A_RULES:
        names = (arule, "XOR", "XOR", "XOR")
        key = f"k4_A_{arule}_at_E1"
        d = directed_of_pair(4, names, 0)
        d["a_rule"] = arule
        res[key] = d
        ok3 = incoming_matches(d, 4.0)
        h3 &= ok3
        print(
            f"H3 {key} {'/'.join(names)} {d['seconds']}s "
            f"{'ok' if ok3 else 'MISS'} " + fmt_directed(d),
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
