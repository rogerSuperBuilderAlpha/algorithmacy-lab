"""Looking forward, the outgoing and both-ways cuts cost 1.

Run from the repo root: python org_frontier/studies/outgoing_effect_is_one/run.py [--quick] [--write]
Hypotheses are fixed in hypotheses.md. Builds on outgoing_cause_is_platform_count.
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
    "XOR": (0, 1, 1, 0),
    "NAND": (1, 1, 1, 0),
}
HYPOTHESES_COMMIT = "2a858301798b0634c6e23af1cafb7a526dc7ec94"
PEEL_SII_TIMEOUT_SEC = 30 * 60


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


def effect_ok(r):
    return (
        close(r["outgoing"]["effect_phi"], 1.0)
        and close(r["both"]["effect_phi"], 1.0)
        and close(r["incoming"]["effect_phi"], 0.0)
    )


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
        ("H1", "k1_NOR", 1, ["NOR"], 0),
        ("H2", "k3_all_NAND", 3, ["NAND", "NAND", "NAND"], 0),
        ("H3", "k4_place1_NOR_XOR", 4, ["NOR", "XOR", "XOR", "XOR"], 1),
    ]
    scores = {"H1": True, "H2": True, "H3": True}
    for hid, key, k, names, place in cases:
        r = directed_of(k, names, place=place)
        res[key] = r
        ok = effect_ok(r)
        scores[hid] = ok
        print(
            f"{hid} {key} sii={r['sii_seconds']}s cuts={r['seconds']}s pair={r['pair']} "
            f"spec_eff={r['specified_effect']} "
            f"out_eff={r['outgoing']['effect_phi']} part={r['outgoing']['effect_partitioned_pr']} "
            f"both_eff={r['both']['effect_phi']} part={r['both']['effect_partitioned_pr']} "
            f"inc_eff={r['incoming']['effect_phi']} part={r['incoming']['effect_partitioned_pr']} "
            f"{'ok' if ok else 'MISS'}",
            flush=True,
        )
        if args.write:
            (out / "partial.json").write_text(json.dumps(res, indent=1) + "\n")

    # H4: k=6, with a hard 30-minute cap on the intact calculation.
    import multiprocessing as mp

    h4_status = "NOT_COMPUTABLE"
    print("H4 starting k=6 free-cut intact calculation (30-minute cap)", flush=True)

    def _h4_worker(qpath):
        rr = directed_of(6, ["NOR", "XOR", "XOR", "XOR", "XOR", "XOR"], place=0)
        Path(qpath).write_text(json.dumps(rr) + "\n")

    h4_path = out / "h4_k6.json" if args.write else Path("/tmp/outgoing_effect_k6.json")
    h4_path.parent.mkdir(exist_ok=True)
    proc = mp.Process(target=_h4_worker, args=(str(h4_path),))
    proc.start()
    proc.join(PEEL_SII_TIMEOUT_SEC)
    if proc.is_alive():
        proc.terminate()
        proc.join(30)
        if proc.is_alive():
            proc.kill()
            proc.join(10)
        res["k6_NOR_XOR"] = dict(computable=False, reason="intact calculation exceeded 30 minutes")
        print("H4 k6_NOR_XOR NOT COMPUTABLE: intact calculation exceeded 30 minutes", flush=True)
    elif h4_path.exists():
        r = json.loads(h4_path.read_text())
        res["k6_NOR_XOR"] = r
        if r.get("sii_seconds", 0) > PEEL_SII_TIMEOUT_SEC:
            print(f"H4 k6_NOR_XOR sii={r['sii_seconds']}s exceeded cap: NOT COMPUTABLE", flush=True)
        else:
            ok = effect_ok(r)
            scores["H4"] = ok
            h4_status = "SUPPORTED" if ok else "REFUTED"
            print(
                f"H4 k6_NOR_XOR sii={r['sii_seconds']}s cuts={r['seconds']}s pair={r['pair']} "
                f"spec_eff={r['specified_effect']} "
                f"out_eff={r['outgoing']['effect_phi']} part={r['outgoing']['effect_partitioned_pr']} "
                f"both_eff={r['both']['effect_phi']} part={r['both']['effect_partitioned_pr']} "
                f"inc_eff={r['incoming']['effect_phi']} part={r['incoming']['effect_partitioned_pr']} "
                f"{'ok' if ok else 'MISS'}",
                flush=True,
            )
    else:
        res["k6_NOR_XOR"] = dict(computable=False, reason="child exited without writing results", exitcode=proc.exitcode)
        print(f"H4 k6_NOR_XOR NOT COMPUTABLE: child exit={proc.exitcode}", flush=True)

    for h, v in scores.items():
        print(f"{h}: {'SUPPORTED' if v else 'REFUTED'}")
    if h4_status == "NOT_COMPUTABLE":
        print("H4: NOT COMPUTABLE")
    elif h4_status == "NOT_COMPUTED":
        print("H4: NOT COMPUTABLE")
    if args.write:
        hyp = {h: ("SUPPORTED" if v else "REFUTED") for h, v in scores.items()}
        if h4_status == "NOT_COMPUTABLE" or (h4_status == "NOT_COMPUTED"):
            hyp["H4"] = "NOT COMPUTABLE"
        (out / "results.json").write_text(
            json.dumps(
                dict(
                    pyphi_version=version("pyphi"),
                    phi_eps=PHI_EPS,
                    hypotheses_commit=HYPOTHESES_COMMIT,
                    hypotheses=hyp,
                    systems=res,
                ),
                indent=1,
            )
            + "\n"
        )


if __name__ == "__main__":
    main()
