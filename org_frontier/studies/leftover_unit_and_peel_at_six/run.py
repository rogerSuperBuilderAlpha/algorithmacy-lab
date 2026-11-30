"""The leftover unit and the peel costs still hold at six platforms.

Run from the repo root: python org_frontier/studies/leftover_unit_and_peel_at_six/run.py [--quick] [--write]
Hypotheses are fixed in hypotheses.md. Builds on leftover_unit_follows_group_size and outgoing_cause_is_platform_count.
"""
import argparse
import json
import math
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
}
HYPOTHESES_COMMIT = "61efd3e35caae0911f282fd9827fe7e51d2fb0fe"
SCAN_TIMEOUT_SEC = 45 * 60
M2_FULL_IF_M1_UNDER_SEC = 20 * 60
PEEL_SII_TIMEOUT_SEC = 30 * 60
UNIT_R7 = math.log2(128 / 127)


def xor_listener(i, a):
    return lambda s, i=i, a=a: TABLES["XOR"][CELLS.index((s[i], s[a]))]


def build_leftover(k, m):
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


def isolate_incoming(n, isolated, node_labels):
    iso = list(isolated)
    leftover = tuple(j for j in range(n) if j not in iso)
    parts = tuple((i,) for i in iso) + ((leftover,) if leftover else ())
    M = np.zeros((n, n), dtype=int)
    for j in iso:
        for i in range(n):
            if i != j:
                M[i, j] = 1
    return GeneralSetPartition(
        tuple(range(n)),
        M,
        set_partition=parts,
        node_labels=node_labels,
    )


def all_singletons_incoming(n, node_labels):
    return isolate_incoming(n, list(range(n)), node_labels)


def eval_cut(p, sub, sii, labels):
    e = new_big_phi.evaluate_partition(p, sub, sii)
    parts = sorted(sorted(labels[i] for i in q) for q in p.parts)
    return dict(
        raw_phi=float(e.phi),
        normalized=float(e.normalized_phi),
        cause_phi=float(e.cause.phi) if e.cause is not None else None,
        effect_phi=float(e.effect.phi) if e.effect is not None else None,
        parts=parts,
    )


def targeted(sub, labels, n, isolated_named, extra_named=None):
    name_to_i = {lab: i for i, lab in enumerate(labels)}
    sii = new_big_phi.system_intrinsic_information(sub)
    cuts = {}
    for name, labs in isolated_named.items():
        idxs = [name_to_i[x] for x in labs]
        cuts[name] = eval_cut(isolate_incoming(n, idxs, sub.node_labels), sub, sii, labels)
    if extra_named:
        for name, labs in extra_named.items():
            idxs = [name_to_i[x] for x in labs]
            cuts[name] = eval_cut(isolate_incoming(n, idxs, sub.node_labels), sub, sii, labels)
    cuts["all_singletons"] = eval_cut(all_singletons_incoming(n, sub.node_labels), sub, sii, labels)
    return sii, cuts


def scan(sub, labels, n, state, timeout_sec):
    t_sii = time.time()
    sii = new_big_phi.system_intrinsic_information(sub)
    sii_seconds = round(time.time() - t_sii, 3)
    t_list = time.time()
    plist = list(new_big_phi.system_partitions(tuple(range(n)), node_labels=sub.node_labels))
    list_seconds = round(time.time() - t_list, 3)
    t0 = time.time()
    rows = []
    timed_out = False
    for i, p in enumerate(plist):
        e = new_big_phi.evaluate_partition(p, sub, sii)
        rows.append((float(e.normalized_phi), float(e.phi)))
        if (i + 1) % 200 == 0 and (time.time() - t0) > timeout_sec:
            timed_out = True
            break
    result = dict(
        state=list(state),
        n=n,
        n_partitions=len(plist),
        n_evaluated=len(rows),
        sii_seconds=sii_seconds,
        list_seconds=list_seconds,
        seconds=round(time.time() - t0, 3),
        full_scan=not timed_out and len(rows) == len(plist),
    )
    if not rows:
        result.update(timed_out=True, min_normalized=None, n_at_min=None, chosen_raw_phi=None, chosen_parts=None)
        return result
    mn = min(r[0] for r in rows)
    tied = [j for j, r in enumerate(rows) if abs(r[0] - mn) < PHI_EPS]
    best = min(tied, key=lambda j: -rows[j][1])
    parts = sorted(sorted(labels[i] for i in q) for q in plist[best].parts)
    result.update(
        timed_out=timed_out,
        min_normalized=mn,
        n_at_min=len(tied),
        chosen_raw_phi=rows[best][1],
        chosen_parts=parts,
    )
    return result


def singletons(r):
    parts = r.get("chosen_parts") or []
    return {p[0] for p in parts if len(p) == 1}


def phi_ok(val, expected):
    return val is not None and abs(val - expected) <= 1e-9


def build_free(k, names):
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
    state = (1,) * k + (1,) + (0,) * k
    net = pyphi.Network(tpm_from_rules(rules, n), cm=cm_from_rules(rules, n), node_labels=labels)
    return pyphi.Subsystem(net, state, tuple(range(n))), labels, n, state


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


def directed_of(k, names, place=0):
    sub, labels, n, state = build_free(k, names)
    t_sii = time.time()
    sii = new_big_phi.system_intrinsic_information(sub)
    sii_seconds = round(time.time() - t_sii, 3)
    pair = (place, k + 1 + place)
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
        sii_seconds=sii_seconds,
        seconds=round(time.time() - t0, 3),
        directed=rows,
        incoming=by["incoming"],
        outgoing=by["outgoing"],
        both=by["both"],
    )


def close(a, b):
    return a is not None and abs(a - b) <= 1e-9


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

    sub, labels, n, state = build_leftover(3, 1)
    r = scan(sub, labels, n, state, timeout_sec=10 * 60)
    r.update(k=3, m=1, r_leftover=4, rules=["XOR"])
    res["k3_m1_XOR_reproduction"] = r
    if not phi_ok(r.get("chosen_raw_phi"), math.log2(16 / 15)) or "P1" not in singletons(r) or ({"P2", "P3"} & singletons(r)):
        raise SystemExit(f"control failed: k=3 one XOR {r}")
    print(
        f"C2 k=3 one XOR listeners-off whole φ is log2(16/15), isolates only P1: "
        f"PASS φ={r['chosen_raw_phi']:.12f} parts={r['chosen_parts']}",
        flush=True,
    )
    if args.write:
        (out / "partial.json").write_text(json.dumps(res, indent=1) + "\n")

    s3 = directed_of(3, ["XOR", "XOR", "NOR"], place=2)
    res["k3_S3_reproduction"] = s3
    if not incoming_s3_ok(s3):
        raise SystemExit(f"control failed: S3 incoming {s3['incoming']}")
    print(
        f"C3 S3 (XOR, XOR, NOR) incoming-only cause φ is 3, raw φ is 0, effect φ is 0: "
        f"PASS cause={s3['incoming']['cause_phi']}",
        flush=True,
    )
    if args.write:
        (out / "partial.json").write_text(json.dumps(res, indent=1) + "\n")

    # H1: k=6 m=1, try full scan
    print("H1 starting k=6 m=1 leftover-unit scan", flush=True)
    sub, labels, n, state = build_leftover(6, 1)
    r = scan(sub, labels, n, state, timeout_sec=SCAN_TIMEOUT_SEC)
    r.update(k=6, m=1, r_leftover=7, rules=["XOR"])
    m1_full = bool(r.get("full_scan"))
    m1_scan_seconds = r.get("seconds") or 0
    if m1_full:
        h1 = (
            phi_ok(r.get("chosen_raw_phi"), UNIT_R7)
            and "P1" in singletons(r)
            and not ({"P2", "P3", "P4", "P5", "P6"} & singletons(r))
        )
        r["mode"] = "full_scan"
        print(
            f"H1 k6_m1_XOR full {r['seconds']}s n_part={r['n_partitions']} φ={r['chosen_raw_phi']:.12f} "
            f"expect={UNIT_R7:.12f} {'ok' if h1 else 'MISS'} parts={r['chosen_parts']} "
            f"singletons={sorted(singletons(r))} ties={r['n_at_min']}",
            flush=True,
        )
    else:
        _, cuts = targeted(
            sub,
            labels,
            n,
            isolated_named={"isolate_P1": ["P1"], "isolate_P2": ["P2"], "isolate_A": ["A"]},
            extra_named={"isolate_P1_E1": ["P1", "E1"]},
        )
        r["mode"] = "targeted"
        r["targeted"] = cuts
        h1 = phi_ok(cuts["isolate_P1"]["raw_phi"], UNIT_R7)
        print(
            f"H1 k6_m1_XOR targeted (full scan not completed, evaluated {r.get('n_evaluated')} of {r.get('n_partitions')}) "
            f"isolate_P1 φ={cuts['isolate_P1']['raw_phi']:.12f} expect={UNIT_R7:.12f} "
            f"{'ok' if h1 else 'MISS'} cuts={ {k: v['raw_phi'] for k, v in cuts.items()} }",
            flush=True,
        )
    res["k6_m1_XOR"] = r
    if args.write:
        (out / "partial.json").write_text(json.dumps(res, indent=1) + "\n")

    # H2: k=6 m=2 (fresh result dict; never reuse H1's)
    do_full_m2 = m1_full and m1_scan_seconds < M2_FULL_IF_M1_UNDER_SEC
    print(
        f"H2 starting k=6 m=2 leftover-unit ({'full scan' if do_full_m2 else 'targeted cuts; m=1 full scan not under 20 min'})",
        flush=True,
    )
    sub, labels, n, state = build_leftover(6, 2)
    r2 = dict(k=6, m=2, r_leftover=7, rules=["XOR", "XOR"], n=n, state=list(state))
    used_full = False
    if do_full_m2:
        scanned = scan(sub, labels, n, state, timeout_sec=SCAN_TIMEOUT_SEC)
        r2.update(scanned)
        if scanned.get("full_scan"):
            h2 = (
                phi_ok(r2.get("chosen_raw_phi"), 2 * UNIT_R7)
                and {"P1", "P2"} <= singletons(r2)
                and not ({"P3", "P4", "P5", "P6"} & singletons(r2))
            )
            r2["mode"] = "full_scan"
            used_full = True
            print(
                f"H2 k6_m2_XOR full {r2['seconds']}s n_part={r2['n_partitions']} φ={r2['chosen_raw_phi']:.12f} "
                f"expect={2 * UNIT_R7:.12f} {'ok' if h2 else 'MISS'} parts={r2['chosen_parts']} "
                f"singletons={sorted(singletons(r2))} ties={r2['n_at_min']}",
                flush=True,
            )
    if not used_full:
        _, cuts = targeted(
            sub,
            labels,
            n,
            isolated_named={"isolate_P1_P2": ["P1", "P2"], "isolate_P1": ["P1"]},
            extra_named={"isolate_P1_P2_P3": ["P1", "P2", "P3"]},
        )
        r2["mode"] = "targeted"
        r2["targeted"] = cuts
        h2 = phi_ok(cuts["isolate_P1_P2"]["raw_phi"], 2 * UNIT_R7)
        print(
            f"H2 k6_m2_XOR targeted isolate_P1_P2 φ={cuts['isolate_P1_P2']['raw_phi']:.12f} "
            f"expect={2 * UNIT_R7:.12f} {'ok' if h2 else 'MISS'} "
            f"cuts={ {k: v['raw_phi'] for k, v in cuts.items()} }",
            flush=True,
        )
    res["k6_m2_XOR"] = r2
    if args.write:
        (out / "partial.json").write_text(json.dumps(res, indent=1) + "\n")

    # H3: peel at k=6. Hard cap via a child process.
    h3_status = "NOT_COMPUTABLE"
    h3 = None
    print("H3 starting k=6 free-cut peel (30-minute cap on the intact calculation)", flush=True)
    import multiprocessing as mp

    def _peel_worker(qpath):
        rr = directed_of(6, ["NOR", "XOR", "XOR", "XOR", "XOR", "XOR"], place=0)
        Path(qpath).write_text(json.dumps(rr) + "\n")

    peel_path = out / "h3_peel.json" if args.write else Path("/tmp/leftover_peel_k6.json")
    peel_path.parent.mkdir(exist_ok=True)
    proc = mp.Process(target=_peel_worker, args=(str(peel_path),))
    proc.start()
    proc.join(PEEL_SII_TIMEOUT_SEC)
    if proc.is_alive():
        proc.terminate()
        proc.join(30)
        if proc.is_alive():
            proc.kill()
            proc.join(10)
        res["k6_peel"] = dict(computable=False, reason="intact calculation exceeded 30 minutes")
        print("H3 k6_peel NOT COMPUTABLE: intact calculation exceeded 30 minutes", flush=True)
    elif peel_path.exists():
        rr = json.loads(peel_path.read_text())
        res["k6_peel"] = rr
        if rr.get("sii_seconds", 0) > PEEL_SII_TIMEOUT_SEC:
            print(f"H3 k6_peel sii={rr['sii_seconds']}s exceeded cap: NOT COMPUTABLE", flush=True)
        else:
            h3 = (
                close(rr["incoming"]["cause_phi"], 6.0)
                and close(rr["outgoing"]["cause_phi"], 6.0)
                and close(rr["both"]["cause_phi"], 12.0)
            )
            h3_status = "SUPPORTED" if h3 else "REFUTED"
            print(
                f"H3 k6_peel sii={rr['sii_seconds']}s cuts={rr['seconds']}s "
                f"inc_cause={rr['incoming']['cause_phi']} out_cause={rr['outgoing']['cause_phi']} "
                f"both_cause={rr['both']['cause_phi']} {'ok' if h3 else 'MISS'}",
                flush=True,
            )
    else:
        res["k6_peel"] = dict(computable=False, reason="child exited without writing results", exitcode=proc.exitcode)
        print(f"H3 k6_peel NOT COMPUTABLE: child exit={proc.exitcode}", flush=True)

    scores = {"H1": h1, "H2": h2}
    for h, v in scores.items():
        print(f"{h}: {'SUPPORTED' if v else 'REFUTED'}")
    if h3 is None:
        print("H3: NOT COMPUTABLE")
    else:
        print(f"H3: {h3_status}")
    if args.write:
        hyp = {h: ("SUPPORTED" if v else "REFUTED") for h, v in scores.items()}
        hyp["H3"] = h3_status if h3 is not None else "NOT COMPUTABLE"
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
