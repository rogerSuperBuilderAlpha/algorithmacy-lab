"""five_party_high_noise_swap (FS-38): does (2,1,1,1,1) swap its max-phi state at high noise like (2,1,1), and does
the other state carry a joint cut of all four light parties?

python -m org_frontier.studies.five_party_high_noise_swap.study --quick            # CI: C1 + C3 (one census, ~35 s)
python -m org_frontier.studies.five_party_high_noise_swap.study --jobs 2 --write   # full run (36 censuses)
Hypotheses fixed in hypotheses.md (commit c4809214) before this file existed. census.py is copied unchanged from #1452.
"""

import argparse
import json
import re
from multiprocessing import Pool
from pathlib import Path

from org_frontier.studies.five_party_high_noise_swap.census import census_at

W = (2, 1, 1, 1, 1)
ETAS = (0.25, 0.30, 0.35, 0.40)
STATES = ("000000", "100000", "011111", "111111")
LIGHT = {"P2", "P3", "P4", "P5"}


def flip(st):
    return "".join("1" if c == "0" else "0" for c in st)


def parts_of(cut):
    m = re.match(r"\d+ parts: \{([^}]*)\}", cut)
    return [set(re.findall(r"S|P\d", p)) for p in m.group(1).split(",")] if m else []


def joint_four(cut):
    for p in parts_of(cut):
        if "S" in p and "P1" in p and not (p & LIGHT):
            return True
    return False


def job(args):
    q, eta, st = args
    r = census_at(W, q, eta, fixed_state=st)
    r["joint_four"] = [joint_four(x["cut"]) for x in r["near"]]
    r["fixed"] = st
    return r


def show(r):
    cuts = sorted({x["cut"].split(" / [")[0] for x in r["near"]})
    return (f"q{r['q']} eta={r['eta']:.2f} state={r['fixed']} phi={r['phi_s']:.9f} near_ties={r['near_size']} "
            f"cut={r['cut_type']} singles={r['near_single_parties'] if r['near_size'] <= 8 else '...'} "
            f"joint_four={any(r['joint_four'])} c1={r['c1']} cuts={cuts[:4]}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--jobs", type=int, default=2)
    a = ap.parse_args()
    jobs = max(1, min(a.jobs, 2))
    c3r = job((2, 0.1, "000000"))
    c3 = (abs(c3r["phi_s"] - 0.026631750) < 5e-9 and c3r["near_size"] == 4
          and sorted(c3r["near_single_parties"]) == [2, 3, 4, 5])
    print(f"C3 #1452 q2 eta=0.10 000000: phi={c3r['phi_s']:.9f} near_ties={c3r['near_size']} "
          f"singles={c3r['near_single_parties']} {'PASS' if c3 else 'FAIL'}", flush=True)
    if a.quick:
        print(f"C1 reported partition recomputes to reported phi: {'PASS' if c3r['c1'] else 'FAIL'}")
        if not (c3 and c3r["c1"]):
            raise SystemExit("CONTROL FAILED")
        return
    tasks = [(q, e, st) for q in (2, 3) for e in ETAS for st in STATES]
    tasks += [(5, 0.30, flip(st)) for st in STATES[:2]] + [(4, 0.30, flip(st)) for st in STATES[:2]]
    with Pool(jobs) as pool:
        rows = []
        for r in pool.imap(job, tasks):
            rows.append(r)
            print(show(r), flush=True)
    R = {(r["q"], r["eta"], r["fixed"]): r for r in rows}
    c1 = c3r["c1"] and all(r["c1"] for r in rows)
    c2 = all(abs(R[(7 - q, 0.30, flip(st))]["phi_s"] - R[(q, 0.30, st)]["phi_s"]) <= 1e-9
             for q in (2, 3) for st in STATES[:2])
    print(f"C1 reported partition recomputes to reported phi: {'PASS' if c1 else 'FAIL'}")
    print(f"C2 mirror duality q2<->q5, q3<->q4 at eta 0.30: {'PASS' if c2 else 'FAIL'}")
    if not (c1 and c2 and c3):
        raise SystemExit("CONTROL FAILED")
    best = {}
    for q in (2, 3):
        print(f"\n== q{q}: Phi by state (000000 / 100000 / 011111 / 111111), max state ==")
        for e in ETAS:
            vals = [R[(q, e, st)]["phi_s"] for st in STATES]
            mx = max(vals)
            b = STATES[vals.index(mx)]
            best[(q, e)] = b
            gap = sorted(vals)[-1] - sorted(vals)[-2]
            print(f"  eta={e:.2f} " + " / ".join(f"{v:.9f}" for v in vals) + f" max={b} gap_to_2nd={gap:.9f} "
                  + " cut types " + "/".join(R[(q, e, st)]["cut_type"] for st in STATES))
    h = {}
    h["H1"] = all(best[(q, e)] != "000000" for q in (2, 3) for e in (0.30, 0.40))
    swapped = [(q, e) for (q, e), b in best.items() if b != "000000"]
    h["H2"] = bool(swapped) and all(any(R[(q, e, best[(q, e)])]["joint_four"]) for q, e in swapped)
    h["H3"] = all(len({R[(q, e, st)]["cut_type"] for e in ETAS}) == 1 for q in (2, 3) for st in STATES)
    h["H4"] = all(R[(q, e, "000000")]["near_size"] == 4 and sorted(R[(q, e, "000000")]["near_single_parties"]) == [2, 3, 4, 5]
                  for q in (2, 3) for e in ETAS)
    h["H5"] = all(R[(q, e, st)]["phi_s"] >= -1e-9 for q in (2, 3) for e in ETAS for st in STATES)
    print(f"\nmax states: {dict((f'q{q} {e:.2f}', b) for (q, e), b in best.items())}")
    print(f"states with a joint four-light near-tie cut: "
          f"{sorted(set((q, e, st) for (q, e, st), r in R.items() if q in (2, 3) and any(r['joint_four'])))}")
    for k, v in h.items():
        print(f"{k}: {'SUPPORTED' if v else 'REFUTED'}")
    if a.write:
        out = Path(__file__).with_name("results")
        out.mkdir(exist_ok=True)
        (out / "results.json").write_text(json.dumps(dict(
            hypotheses={k: "SUPPORTED" if v else "REFUTED" for k, v in h.items()},
            controls=dict(C1=c1, C2=c2, C3=c3), c3_row=c3r, max_states={f"q{q}_{e}": b for (q, e), b in best.items()},
            rows=rows), default=str) + "\n")


if __name__ == "__main__":
    main()
