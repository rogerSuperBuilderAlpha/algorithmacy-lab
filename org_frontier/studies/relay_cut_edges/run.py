"""Why a third relay doubles φ: φ of every cut equals the number of cut real edges; Φ = largest edge count among the cuts of smallest edges / cut-matrix size.

Run from the repo root: python org_frontier/studies/relay_cut_edges/run.py [--quick] [--write] [--k5]
Chain S -> B1..Bk -> P1..P3 -> S, OR3 (mediator quota 1), r = 0, all-zero state. Hypotheses are in hypotheses.md.
"""
import argparse
import json
import os
import sys
from fractions import Fraction
from importlib.metadata import version
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
os.environ.setdefault("PYPHI_WELCOME_OFF", "true")

import numpy as np  # noqa: E402
import pyphi  # noqa: E402
from pyphi import config, new_big_phi  # noqa: E402
from pyphi.new_big_phi import evaluate_partition, system_partitions  # noqa: E402

from org_frontier.probes.weighted_quorum.probe_weighted_quorum import gate_c1  # noqa: E402
from org_frontier.studies.three_relays.run import net_for  # noqa: E402

pyphi.config.PROGRESS_BARS = False
DQ = {(r["form"], r["r"], r["d"]): r["whole_phi"]
      for r in json.loads((ROOT / "org_frontier/studies/delay_quorum/results/results.json").read_text())["rows"]}
KNOWN = {0: 3.0, 1: 1.0, 2: 1.0, 3: 2.0}  # k = 3 from relay_control_diagnosis (stored, whole Φ = all-zero state)
PRED_K4 = 2.0


def build(k):
    _, net, nn = net_for("OR3", 1, 0.0, (0.0,) * k)
    sub = pyphi.Subsystem(net, (0,) * nn, range(nn))
    return net, nn, sub, np.array(net.cm) > 0


def partitions(k):
    net, nn, sub, real = build(k)
    for part in system_partitions(sub.node_indices, node_labels=sub.node_labels, partition_scheme=config.SYSTEM_PARTITION_TYPE):
        cutm = np.array(part.cut_matrix(nn)) > 0
        yield part, int(cutm.sum()), int((cutm & real).sum())


def minimizer(k):
    """Formula only (no TPM evaluation): smallest (cut edges)/(cut-matrix entries), largest edge count among ties; and L_e table."""
    best, table = None, {}
    for _, links, pe in partitions(k):
        if links == 0:
            continue
        if pe > 0 and links > table.get(pe, 0):
            table[pe] = links
        key = (Fraction(pe, links), -pe)
        if best is None or key < best[0]:
            best = (key, pe, links)
    return dict(k=k, phi=best[1], links=best[2], ratio=str(best[0][0]), L={str(e): table[e] for e in sorted(table)[:4]})


def compare(k):
    """PyPhi φ of every partition at the all-zero state vs the number of cut real edges."""
    net, nn, sub, real = build(k)
    state = new_big_phi.system_intrinsic_information(sub)
    bad = tot = 0
    worst = 0.0
    for part in system_partitions(sub.node_indices, node_labels=sub.node_labels, partition_scheme=config.SYSTEM_PARTITION_TYPE):
        pe = int(((np.array(part.cut_matrix(nn)) > 0) & real).sum())
        r = evaluate_partition(part, sub, state)
        d = abs(float(r.phi) - pe)
        worst = max(worst, d)
        tot += 1
        bad += d > 1e-9
    return dict(k=k, partitions=tot, mismatches=int(bad), worst=worst)


def pyphi_k(k):
    net, nn, sub, real = build(k)
    s = new_big_phi.sia(sub)
    cutm = np.array(s.partition.cut_matrix(nn)) > 0
    return dict(k=k, phi=float(s.phi), links=int(cutm.sum()), cut_real_edges=int((cutm & real).sum()))


def job(spec):
    kind, k = spec
    return {"compare": compare, "pyphi": pyphi_k, "minimizer": minimizer}[kind](k)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--k5", action="store_true", help="also run the formula for k = 5 (about 20 minutes, no PyPhi evaluation)")
    args = ap.parse_args()
    if not gate_c1():
        raise SystemExit("C1 controls failed")
    for k in (0, 1, 2):  # control: stored delay_quorum d = 0, 1, 2
        if abs(DQ[("OR3", 0.0, k)] - KNOWN[k]) > 1e-6:
            raise SystemExit(f"CONTROL failed: delay_quorum d={k} is {DQ[('OR3', 0.0, k)]}, expected {KNOWN[k]}")
    if args.quick:  # CI: the formula-only minimizer at k = 0..2 (narrower than the full run: no PyPhi partitions, no k = 3, 4)
        print("minimizer phi at k = 0, 1, 2:", [minimizer(k)["phi"] for k in (0, 1, 2)], flush=True)
        return
    from multiprocessing import Pool
    specs = [("minimizer", k) for k in (0, 1, 2, 3, 4)] + [("compare", k) for k in (1, 2, 3)] + [("pyphi", 4)]
    if args.k5:
        specs.append(("minimizer", 5))
    with Pool(3) as pool:
        out = pool.map(job, specs, chunksize=1)
    mins = {x["k"]: x for s, x in zip(specs, out) if s[0] == "minimizer"}
    cmp_ = {x["k"]: x for s, x in zip(specs, out) if s[0] == "compare"}
    p4 = out[specs.index(("pyphi", 4))]
    for x in out:
        print(x, flush=True)
    print("CONTROL (delay_quorum d = 0, 1, 2 = 3, 1, 1): PASS")
    h1 = all(cmp_[k]["mismatches"] == 0 for k in (1, 2, 3))
    h2 = all(abs(mins[k]["phi"] - KNOWN[k]) <= 1e-9 for k in KNOWN)
    h3 = abs(p4["phi"] - PRED_K4) <= 1e-6
    h4 = p4["cut_real_edges"] == 2 and p4["links"] == 36
    h5 = (all(mins[k]["L"]["1"] == 3 * (k + 1) for k in range(5))
          and [mins[k]["L"]["2"] > 2 * mins[k]["L"]["1"] for k in range(5)] == [False, False, False, True, True])
    scores = dict(H1=h1, H2=h2, H3=h3, H4=h4, H5=h5)
    for h, ok in scores.items():
        print(f"{h}: {'SUPPORTED' if ok else 'REFUTED'}")
    if args.write:
        o = Path(__file__).with_name("results")
        o.mkdir(exist_ok=True)
        (o / "results.json").write_text(json.dumps(dict(
            pyphi_version=version("pyphi"), hypotheses={h: "SUPPORTED" if ok else "REFUTED" for h, ok in scores.items()},
            minimizer=mins, compare=cmp_, pyphi_k4=p4), indent=1, default=str) + "\n")


if __name__ == "__main__":
    main()
