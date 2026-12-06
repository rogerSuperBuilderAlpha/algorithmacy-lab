"""The 13 cut matrices of the ring's tied grouping P1 | P2 | A P3..Pk (ring AND/AND all-ones, k = 3..6).

Run from the repo root: python org_frontier/studies/ring_matrices/run.py [--quick] [--write]
Hypotheses are fixed in hypotheses.md. Reuses per-partition scoring from cut_ties.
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

from pyphi import new_big_phi  # noqa: E402
from org_frontier.classifier.classifier import PHI_EPS  # noqa: E402
from org_frontier.studies.cut_ties import run as ct  # noqa: E402

SPEC = ("ring", "AND", "AND", 1)


def target(k):
    return sorted(["P1", "P2", "A" + "".join(f"P{i}" for i in range(3, k + 1))], key=lambda q: (len(q), q))


def swap_p1_p2(m):
    n = len(m)
    s = list(range(n))
    s[0], s[1] = 1, 0
    out = [[0] * n for _ in range(n)]
    for i in range(n):
        for j in range(n):
            out[s[i]][s[j]] = m[i][j]
    return out


def study(k):
    wiring, op, sh, bit = SPEC
    sub, labels, n = ct.build(k, wiring, op, sh, bit)
    ct.init(k, wiring, op, sh, bit)
    want = target(k)
    rows = []
    for p in new_big_phi.system_partitions(tuple(range(n)), node_labels=sub.node_labels):
        parts = sorted(("".join(sorted(labels[i] for i in q)) for q in p.parts), key=lambda q: (len(q), q))
        if parts != want:
            continue
        r = ct.ev(p)
        cm = [list(map(int, row)) for row in p.cut_matrix(n)]
        rows.append(dict(phi=r["phi"], norm_phi=r["norm_phi"], pairs=sum(map(sum, cm)), cm=cm))
    mn = min(r["norm_phi"] for r in rows)
    tied = [r for r in rows if abs(r["norm_phi"] - mn) < PHI_EPS]
    rest = sorted(r["norm_phi"] for r in rows if abs(r["norm_phi"] - mn) >= PHI_EPS)
    chosen = new_big_phi.sia(sub)
    rep_cm = [list(map(int, row)) for row in chosen.partition.cut_matrix(n)]

    def kform(m):
        sums = [sum(r) for r in m]
        return sums[0] == n - 1 and sums[1] == n - 2 and all(s == 2 for s in sums[2:])

    by_phi = {}
    for v in sorted({round(r["phi"], 9) for r in rows}):
        sel = [r for r in rows if abs(r["phi"] - v) < PHI_EPS]
        mp = max(r["pairs"] for r in sel)
        by_phi[str(v)] = dict(n_matrices=len(sel), max_pairs=mp, n_at_max_pairs=sum(1 for r in sel if r["pairs"] == mp), best_norm_phi=v / mp)
    return dict(
        k=k, n=n, n_partitions=len(rows), post_hoc_by_raw_phi=by_phi, n_distinct_matrices=len({str(r["cm"]) for r in rows}),
        n_distinct_phi=len({round(r["phi"], 9) for r in rows}), min_norm_phi=mn, n_tied=len(tied), next_norm_phi=rest[0] if rest else None,
        tied_pairs=[r["pairs"] for r in tied], tied_phi=[r["phi"] for r in tied],
        tied_kform=[kform(r["cm"]) for r in tied], tied_row_sums=[[sum(x) for x in r["cm"]] for r in tied],
        tied_swap_related=(len(tied) == 2 and swap_p1_p2(tied[0]["cm"]) == tied[1]["cm"]),
        reported_in_tied=any(r["cm"] == rep_cm for r in tied),
        all_partitions=sorted(({"phi": r["phi"], "norm_phi": r["norm_phi"], "pairs": r["pairs"], "row_sums": [sum(x) for x in r["cm"]]} for r in rows),
                              key=lambda x: (x["norm_phi"], x["phi"])),
        tied_cms=[r["cm"] for r in tied],
    )


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()
    c = study(3)
    ok = c["n_partitions"] == 13 and c["n_tied"] == 2 and abs(c["min_norm_phi"] - 0.625) < 1e-9
    print(f"C1 k=3 ring grouping P1 | P2 | A P3: {c['n_partitions']} partitions, {c['n_tied']} at the lowest normalized φ {c['min_norm_phi']:.6f}: "
          f"{'PASS' if ok else 'FAIL'}", flush=True)
    if not ok:
        raise SystemExit("control failed")
    if args.quick:
        return
    res = [c] + [study(k) for k in (4, 5, 6)]
    for r in res:
        print(f"k={r['k']} n={r['n']} partitions={r['n_partitions']} distinct matrices={r['n_distinct_matrices']} distinct raw φ={r['n_distinct_phi']} "
              f"tied={r['n_tied']} min norm={r['min_norm_phi']:.6f} next norm={r['next_norm_phi']:.6f} tied pairs={r['tied_pairs']} "
              f"tied row sums={r['tied_row_sums']} k-form={r['tied_kform']} swap-related={r['tied_swap_related']}", flush=True)
        for v, d in r["post_hoc_by_raw_phi"].items():
            print(f"     [post hoc] raw φ {float(v):.0f}: {d['n_matrices']} matrices, most pairs cut {d['max_pairs']} "
                  f"({d['n_at_max_pairs']} matrices), best normalized φ {d['best_norm_phi']:.6f}", flush=True)
        for a in r["all_partitions"]:
            print(f"     norm={a['norm_phi']:.6f} raw φ={a['phi']:.6f} pairs={a['pairs']} row sums={a['row_sums']}", flush=True)
    scores = {
        "H1": all(r["n_distinct_matrices"] == 13 and r["n_partitions"] == 13 for r in res),
        "H2": all(r["n_distinct_phi"] >= 3 for r in res),
        "H3": all(r["n_tied"] >= 1 and r["next_norm_phi"] - r["min_norm_phi"] > 1e-3 for r in res),
        "H4": res[3]["tied_kform"] == [True],
        "H5": all(r["tied_swap_related"] for r in res[:2]),
        "H6": all(not any(r["tied_kform"]) for r in res[:2]),
    }
    for h, v in scores.items():
        print(f"{h}: {'SUPPORTED' if v else 'REFUTED'}")
    if args.write:
        out = Path(__file__).with_name("results")
        out.mkdir(exist_ok=True)
        (out / "results.json").write_text(json.dumps(dict(
            pyphi_version=version("pyphi"), phi_eps=PHI_EPS,
            hypotheses={h: "SUPPORTED" if v else "REFUTED" for h, v in scores.items()}, systems=res), indent=1) + "\n")


if __name__ == "__main__":
    main()
