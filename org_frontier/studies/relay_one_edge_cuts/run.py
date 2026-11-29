"""Why the best one-edge cut jumps by 4 at four relays: it is the largest |A|*|B| of a two-part split with exactly one real edge from A to B.

Run from the repo root: python org_frontier/studies/relay_one_edge_cuts/run.py [--quick] [--write]
Chain S -> B1..Bk -> P1..P3 -> S, OR3 (mediator quota 1), r = 0. Hypotheses are in hypotheses.md.
The k = 5 full enumeration saves progress to /workspace/partials/relay_one_edge_k5.json (or $PARTIALS) and resumes from it.
"""
import argparse
import json
import os
import sys
from importlib.metadata import version
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
os.environ.setdefault("PYPHI_WELCOME_OFF", "true")

import numpy as np  # noqa: E402
import pyphi  # noqa: E402
from pyphi import config  # noqa: E402
from pyphi.new_big_phi import system_partitions  # noqa: E402

from org_frontier.probes.weighted_quorum.probe_weighted_quorum import gate_c1  # noqa: E402
from org_frontier.studies.three_relays.run import net_for  # noqa: E402

pyphi.config.PROGRESS_BARS = False
DQ = {(r["form"], r["r"], r["d"]): r["whole_phi"]
      for r in json.loads((ROOT / "org_frontier/studies/delay_quorum/results/results.json").read_text())["rows"]}
STORED_L1 = [3, 6, 9, 12, 16]
CHUNK = 100_000


def real_edges(k):
    _, net, nn = net_for("OR3", 1, 0.0, (0.0,) * k)
    return nn, np.array(net.cm) > 0


def two_part_l1(k):
    """Largest |A|*|B| over splits {A, B} with exactly one real edge from A to B (PyPhi's connectivity matrix)."""
    nn, real = real_edges(k)
    idx = np.arange(nn)
    best = 0
    for m in range(1, 2 ** nn - 1):
        a = ((m >> idx) & 1).astype(bool)
        if int(real[np.ix_(a, ~a)].sum()) == 1:
            best = max(best, int(a.sum()) * int((~a).sum()))
    return best


def full_table(k, partial_path):
    """Full PyPhi partition enumeration: largest cut-matrix size per number of cut real edges. Saves/resumes progress."""
    nn, real = real_edges(k)
    sub = pyphi.Subsystem(net_for("OR3", 1, 0.0, (0.0,) * k)[1], (0,) * nn, range(nn))
    st = dict(done=0, table={})
    if partial_path.exists():
        st = json.loads(partial_path.read_text())
    table = {int(e): v for e, v in st["table"].items()}
    done = st["done"]
    i = 0
    for part in system_partitions(sub.node_indices, node_labels=sub.node_labels, partition_scheme=config.SYSTEM_PARTITION_TYPE):
        i += 1
        if i <= done:
            continue
        cutm = np.array(part.cut_matrix(nn)) > 0
        links, pe = int(cutm.sum()), int((cutm & real).sum())
        if pe > 0 and links > table.get(pe, 0):
            table[pe] = links
        if i % CHUNK == 0:
            partial_path.parent.mkdir(parents=True, exist_ok=True)
            partial_path.write_text(json.dumps(dict(done=i, table=table)))
            print(f"  k={k}: {i} partitions", flush=True)
    return dict(k=k, partitions=i, L={str(e): table[e] for e in sorted(table)[:5]})


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()
    if not gate_c1():
        raise SystemExit("C1 controls failed")
    for k in (0, 1, 2):
        if abs(DQ[("OR3", 0.0, k)] - [3.0, 1.0, 1.0][k]) > 1e-6:
            raise SystemExit(f"CONTROL failed: delay_quorum d={k} is {DQ[('OR3', 0.0, k)]}")
    stored = json.loads((ROOT / "org_frontier/studies/relay_cut_edges/results/results.json").read_text())["minimizer"]
    if [stored[str(k)]["L"]["1"] for k in range(5)] != STORED_L1:
        raise SystemExit("CONTROL failed: stored relay_cut_edges L_1 is not 3, 6, 9, 12, 16")
    if args.quick:  # CI: two-part search at k = 0..4 only (narrower than the full run: no k >= 5, no full enumeration)
        print("two-part L1 at k = 0..4:", [two_part_l1(k) for k in range(5)], flush=True)
        return
    two = {k: two_part_l1(k) for k in range(11)}
    print("two-part L1:", two, flush=True)
    part = Path(os.environ.get("PARTIALS", "/workspace/partials")) / "relay_one_edge_k5.json"
    f5 = full_table(5, part)
    print(f5, flush=True)
    print("CONTROL (delay_quorum d = 0, 1, 2 = 3, 1, 1; stored L_1 = 3, 6, 9, 12, 16): PASS")
    pred = {k: (k + 4) ** 2 // 4 for k in range(5, 11)}
    h1 = [two[k] for k in range(5)] == STORED_L1
    h2 = all(two[k] == pred[k] for k in pred)
    h3 = f5["L"]["1"] == 20
    h4 = h3 and two[5] == 20
    scores = dict(H1=h1, H2=h2, H3=h3, H4=h4)
    for h, ok in scores.items():
        print(f"{h}: {'SUPPORTED' if ok else 'REFUTED'}")
    if args.write:
        o = Path(__file__).with_name("results")
        o.mkdir(exist_ok=True)
        (o / "results.json").write_text(json.dumps(dict(
            pyphi_version=version("pyphi"), hypotheses={h: "SUPPORTED" if ok else "REFUTED" for h, ok in scores.items()},
            two_part_L1={str(k): v for k, v in two.items()}, predicted_k5_to_10={str(k): v for k, v in pred.items()},
            full_k5=f5), indent=1) + "\n")


if __name__ == "__main__":
    main()
