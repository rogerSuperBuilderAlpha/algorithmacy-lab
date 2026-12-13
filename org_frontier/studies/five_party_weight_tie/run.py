"""five_party_weight_tie: (2,1,1,1,1) at every quota, and exact switch points of (2,1,1) q2/q3.

python -m org_frontier.studies.five_party_weight_tie.run --jobs 2 --write   # full run
python -m org_frontier.studies.five_party_weight_tie.run --quick            # CI: (2,1,1) q2,q3 at eta 0.1 (+C3 there)
Hypotheses fixed in hypotheses.md (commit 5189d382) before this file existed.
"""

import argparse
import json
from multiprocessing import Pool
from pathlib import Path

from org_frontier.studies.five_party_weight_tie.census import census_at, line

W5, W3 = (2, 1, 1, 1, 1), (2, 1, 1)
ETAS1 = (0.1, 0.2)
GRID = (0.02, 0.05, 0.10, 0.15, 0.20, 0.25, 0.30, 0.35, 0.40)
TOL = 1e-4
C3 = {0.05: 0.010397, 0.1: 0.017672, 0.2: 0.023836, 0.3: 0.021711, 0.4: 0.013087}
C3_STATE = {2: ("0000", "1000"), 3: ("1000", "0000")}  # (eta <= 0.2, eta >= 0.3)


CACHE = Path(__file__).with_name("results") / "cache"


def cached(name, fn):
    f = CACHE / f"{name}.json"
    if f.exists():
        return json.loads(f.read_text())
    r = fn()
    CACHE.mkdir(parents=True, exist_ok=True)
    f.write_text(json.dumps(r, default=str))
    return r


def p1(args):
    q, eta = args
    return cached(f"p1_q{q}_{eta!r}", lambda: census_at(W5, q, eta, symmetric=True))


def p2(args):
    q, eta, fixed = args
    return census_at(W3, q, eta, fixed_state=fixed)


def sig(r):
    return r["state"], r["cut_type"]


def bisect(q, lo, hi, key):
    """Bracket (width <= TOL) where key(sig) changes between lo and hi."""
    a = key(sig(p2((q, lo, None))))
    while hi - lo > TOL:
        mid = (lo + hi) / 2
        if key(sig(p2((q, mid, None)))) == a:
            lo = mid
        else:
            hi = mid
    return lo, hi


def bis_job(args):
    q, lo, hi, which = args
    return q, which, bisect(q, lo, hi, (lambda s: s[0]) if which == "state" else (lambda s: s[1]))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--jobs", type=int, default=2)
    a = ap.parse_args()
    jobs = max(1, min(a.jobs, 2))
    grid = (0.10,) if a.quick else GRID
    tasks2 = [(q, e, f) for q in (2, 3) for e in grid for f in (None, "0000", "1000")]
    with Pool(jobs) as pool:
        rows2 = pool.map(p2, tasks2)
        c1 = all(r["c1"] for r in rows2)
        top = {(r["q"], r["eta"]): r for r, t in zip(rows2, tasks2) if t[2] is None}
        fix = {(r["q"], r["eta"], t[2]): r for r, t in zip(rows2, tasks2) if t[2] is not None}
        c3 = True
        for (q, e), r in sorted(top.items()):
            print(f"P2 {line(r)} cut={r['cut_type']} best={r['near'][0]['cut'].split(' / [')[0]}", flush=True)
            for f in ("0000", "1000"):
                x = fix[(q, e, f)]
                print(f"   fixed {f}: phi_s={x['phi_s']:.9f} cut={x['cut_type']} near_ties={x['near_size']}", flush=True)
            if round(e, 2) in C3:
                c3 &= abs(r["phi_s"] - C3[round(e, 2)]) < 5e-7 and r["state"] == C3_STATE[q][e > 0.25]
        print(f"C3 #1422 (2,1,1) values: {'PASS' if c3 else 'FAIL'}", flush=True)
        if a.quick:
            print(f"C1 reported partition recomputes to reported phi: {'PASS' if c1 else 'FAIL'}")
            if not (c1 and c3):
                raise SystemExit("CONTROL FAILED")
            return
        bjobs = []
        for q in (2, 3):
            for e0, e1 in zip(GRID, GRID[1:]):
                s0, s1 = sig(top[(q, e0)]), sig(top[(q, e1)])
                for k, which in ((0, "state"), (1, "cut")):
                    if s0[k] != s1[k]:
                        bjobs.append((q, e0, e1, which))
        brackets = pool.map(bis_job, bjobs)
        for q, which, (lo, hi) in brackets:
            print(f"P2 switch q{q} {which}: ({lo:.6f}, {hi:.6f}]", flush=True)
        t1 = [(1, 0.2), (6, 0.2), (2, 0.1), (5, 0.1), (3, 0.1), (4, 0.1),
              (2, 0.2), (5, 0.2), (3, 0.2), (4, 0.2), (1, 0.1), (6, 0.1)]
        rows1 = []
        for r in pool.imap(p1, t1):
            rows1.append(r)
            print(f"P1 {line(r)} cut={r['cut_type']} best={r['near'][0]['cut'].split(' / [')[0]}", flush=True)
    c1 &= all(r["c1"] for r in rows1)
    R = {(r["q"], r["eta"]): r for r in rows1}
    o = R[(1, 0.2)]
    c2 = o["state"] == "000000" and abs(o["phi_s"] - 1.110953) < 5e-7 and o["near_size"] == 31 and abs(o["ratio"] - 5) < 1e-6
    print(f"C1 reported partition recomputes to reported phi: {'PASS' if c1 else 'FAIL'}")
    print(f"C2 five-party OR eta 0.2: {'PASS' if c2 else 'FAIL'}")
    if not (c1 and c2 and c3):
        raise SystemExit("CONTROL FAILED")
    light = [2, 3, 4, 5]
    mid = [R[(q, e)] for q in (2, 3, 4, 5) for e in ETAS1]
    seq = {q: [top[(q, e)]["cut_type"] for e in GRID] for q in (2, 3)}
    br = {(q, w): (lo, hi) for q, w, (lo, hi) in brackets}
    h = {
        "H1": all(abs(R[(q, e)]["ratio"] - 5) <= 1e-6 and R[(q, e)]["near_size"] == 31 for q in (1, 6) for e in ETAS1),
        "H2": all(abs(r["ratio"] - 1) <= 1e-6 for r in mid),
        "H3": all(r["near_size"] == 4 and None not in r["near_single_parties"]
                  and sorted(r["near_single_parties"]) == light for r in mid),
        "H4": all(abs(R[(q, e)]["phi_s"] - R[(7 - q, e)]["phi_s"]) <= 1e-9 for q in (1, 2, 3) for e in ETAS1),
        "H5": all(R[(q, 0.2)]["phi_s"] > R[(q, 0.1)]["phi_s"] for q in (2, 3, 4, 5))
        and all(R[(q, 0.2)]["phi_s"] < R[(q, 0.1)]["phi_s"] for q in (1, 6)),
        "H6": all(all(top[(q, e)]["cut_type"] == "single" and top[(q, e)]["near_size"] == 2 for e in GRID if e <= 0.2)
                  and all(top[(q, e)]["cut_type"] == "joint" and top[(q, e)]["near"][0]["cut"].startswith("3 parts")
                          and top[(q, e)]["near_size"] == 1 for e in GRID if e >= 0.3)
                  and sum(x != y for x, y in zip(seq[q], seq[q][1:])) == 1 for q in (2, 3)),
        "H7": all((q, "state") in br and (q, "cut") in br and br[(q, "state")] == br[(q, "cut")] for q in (2, 3)),
        "H8": all(len({fix[(q, e, f)]["cut_type"] for e in GRID}) == 1 for q in (2, 3) for f in ("0000", "1000")),
        "H9": all(abs(top[(2, e)]["phi_s"] - top[(3, e)]["phi_s"]) <= 1e-9 for e in GRID)
        and {w: b for (q, w), b in br.items() if q == 2} == {w: b for (q, w), b in br.items() if q == 3},
    }
    for k, v in h.items():
        print(f"{k}: {'SUPPORTED' if v else 'REFUTED'}")
    if a.write:
        out = Path(__file__).with_name("results")
        out.mkdir(exist_ok=True)
        (out / "results.json").write_text(json.dumps(dict(
            hypotheses={k: "SUPPORTED" if v else "REFUTED" for k, v in h.items()},
            part1=rows1, part2_max=list(top.values()), part2_fixed=[dict(fixed=k[2], **v) for k, v in fix.items()],
            switches=[dict(q=q, which=w, lo=lo, hi=hi) for q, w, (lo, hi) in brackets]), indent=2, default=str) + "\n")


if __name__ == "__main__":
    main()
