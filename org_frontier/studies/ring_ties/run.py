"""Which partitions tie in the ring AND/AND all-ones system (k = 3, 4, 5), and is the reported one special?

Run from the repo root: python org_frontier/studies/ring_ties/run.py [--quick] [--write]
Hypotheses are fixed in hypotheses.md. Reuses the per-partition scoring of cut_ties.
"""
import argparse
import json
import os
import re
import sys
from importlib.metadata import version
from multiprocessing import Pool
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
os.environ.setdefault("PYPHI_WELCOME_OFF", "true")

from pyphi import new_big_phi  # noqa: E402
from org_frontier.classifier.classifier import PHI_EPS  # noqa: E402
from org_frontier.studies.cut_ties import run as ct  # noqa: E402

SPEC = ("ring", "AND", "AND", 1)


def ev(p):
    N = len(ct._G["labels"])
    r = ct.ev(p)
    r["cm"] = [list(map(int, row)) for row in p.cut_matrix(N)]
    r["cut_pairs"] = int(p.cut_matrix(N).sum())
    return r


def sig(parts):
    return tuple(sorted(parts))


def split_labels(s):
    return re.findall(r"P\d+|A", s)


def study(k, procs):
    wiring, op, sh, bit = SPEC
    sub, labels, n = ct.build(k, wiring, op, sh, bit)
    plist = list(new_big_phi.system_partitions(tuple(range(n)), node_labels=sub.node_labels))
    with Pool(procs, initializer=ct.init, initargs=(k, wiring, op, sh, bit)) as pool:
        rows = pool.map(ev, plist, chunksize=8)
    # normalise label strings: platforms are "Pi", the shared node is "A" -> keep part strings as produced by ct.ev
    for i, r in enumerate(rows):
        r["order"] = i
        r["sig"] = sig(r["parts"])
    mnn = min(r["norm_phi"] for r in rows)
    tied = [r for r in rows if abs(r["norm_phi"] - mnn) < PHI_EPS]
    chosen = new_big_phi.sia(sub)
    N = n
    rep_cm = [list(map(int, row)) for row in chosen.partition.cut_matrix(N)]
    rep_rows = [r for r in rows if r["cm"] == rep_cm]
    assert len(rep_rows) == 1
    rep_row = rep_rows[0]
    return sub, rows, tied, rep_row, float(chosen.phi), mnn


def shape(r):
    return sorted(len(split_labels(q)) for q in r["parts"])


def analyse(k, procs):
    sub, rows, tied, rep_row, sia_phi, mnn = study(k, procs)
    # rotations of the reported cut, as sorted label groups
    def rot_sig(sg):
        def r(lab):
            return f"P{int(lab[1:]) % k + 1}" if lab.startswith("P") else lab
        return sig("".join(sorted(r(x) for x in split_labels(q))) if q else q for q in sg)
    rots, cur = [], rep_row["sig"]
    for _ in range(k):
        rots.append(cur)
        cur = rot_sig(cur)
    rot_set = set(rots)
    tied_sigs = {r["sig"] for r in tied}
    maxraw = max(r["phi"] for r in tied)
    at_max = sorted((r for r in tied if abs(r["phi"] - maxraw) < PHI_EPS), key=lambda r: r["order"])
    extras = [r for r in tied if r["sig"] not in rot_set]
    low = min(rows, key=lambda r: r["phi"])
    return dict(
        k=k, n=len(sub.node_labels), n_partitions=len(rows), min_norm_phi=mnn, reported_phi=sia_phi, reported_parts=rep_row["parts"],
        n_tied=len(tied), n_rotations=len(rot_set),
        tied=sorted(({"parts": r["parts"], "phi": r["phi"], "order": r["order"], "cut_pairs": r["cut_pairs"], "phi_over_norm": r["phi"] / r["norm_phi"]}
                     for r in tied), key=lambda x: x["order"]),
        shapes=sorted({tuple(shape(r)) for r in tied}),
        all_rotations_tied=all(s in tied_sigs for s in rots),
        tied_equals_rotations=tied_sigs == rot_set,
        rotation_phis=[r["phi"] for r in tied if r["sig"] in rot_set],
        variants_per_grouping=sorted({sum(1 for r in tied if r["sig"] == s) for s in rot_set}),
        variants_all_partitions=sorted({sum(1 for r in rows if r["sig"] == s) for s in rot_set}),
        distinct_cut_matrices_in_tied=len({str(r["cm"]) for r in tied}),
        reported_cm=rep_row["cm"],
        extras_below_reported=all(r["phi"] < sia_phi - PHI_EPS for r in extras),
        n_extras=len(extras), n_at_max=len(at_max),
        reported_is_first_at_max=at_max[0]["sig"] == rep_row["sig"],
        reported_order=rep_row["order"], first_at_max_order=at_max[0]["order"],
        lowest_raw_phi=low["phi"], lowest_raw_parts=low["parts"], lowest_in_tied=low["sig"] in tied_sigs,
    )


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--procs", type=int, default=3)
    args = ap.parse_args()
    r3 = analyse(3, args.procs)
    ok = r3["n_tied"] == 6 and abs(r3["reported_phi"] - 5.0) < 1e-6
    print(f"C1 k=3 ring AND/AND: {r3['n_tied']} tied partitions, reported φ={r3['reported_phi']:.6f}: {'PASS' if ok else 'FAIL'}", flush=True)
    if not ok:
        raise SystemExit("control failed")
    if args.quick:
        return
    res = [r3] + [analyse(k, args.procs) for k in (4, 5)]
    for r in res:
        print(f"k={r['k']} tied={r['n_tied']} rotations={r['n_rotations']} shapes={r['shapes']} reported φ={r['reported_phi']:.6f} "
              f"rotation φ in tied={sorted(set(round(x, 9) for x in r['rotation_phis']))} at_max={r['n_at_max']} variants/grouping tied={r['variants_per_grouping']} all={r['variants_all_partitions']} reported first at max={r['reported_is_first_at_max']} "
              f"lowest raw {r['lowest_raw_phi']:.1f} in tied={r['lowest_in_tied']}", flush=True)
        for t in r["tied"]:
            print(f"   order {t['order']:>5}  φ={t['phi']:.6f}  cut pairs={t['cut_pairs']}  {' | '.join(t['parts'])}", flush=True)
    scores = {
        "H1": all(r["shapes"] == [tuple([1, 1, r["k"] - 1])] for r in res),
        "H2": all(r["all_rotations_tied"] for r in res),
        "H3": res[2]["tied_equals_rotations"],
        "H4": "VACUOUS" if all(r["n_extras"] == 0 for r in res[:2]) else all(r["extras_below_reported"] for r in res[:2]),
        "H5": all(len(set(round(x, 9) for x in r["rotation_phis"])) == 1 and r["reported_is_first_at_max"] for r in res),
        "H6": all(not r["lowest_in_tied"] for r in res),
    }
    for h, v in scores.items():
        print(f"{h}: {v if isinstance(v, str) else ('SUPPORTED' if v else 'REFUTED')}")
    if args.write:
        out = Path(__file__).with_name("results")
        out.mkdir(exist_ok=True)
        (out / "results.json").write_text(json.dumps(dict(
            pyphi_version=version("pyphi"), phi_eps=PHI_EPS,
            hypotheses={h: v if isinstance(v, str) else ("SUPPORTED" if v else "REFUTED") for h, v in scores.items()}, systems=res), indent=1, default=list) + "\n")


if __name__ == "__main__":
    main()
