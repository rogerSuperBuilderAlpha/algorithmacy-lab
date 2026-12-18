"""listening_vs_speaking_noise: mishearing (party -> mediator link noise) vs mis-copying (mediator -> party)
on the canonical AND triad, exact IIT-4.0.

python -m org_frontier.studies.listening_vs_speaking_noise.run            # full run (3 grids, 192 cells)
python -m org_frontier.studies.listening_vs_speaking_noise.run --write    # also save results/results.json
python -m org_frontier.studies.listening_vs_speaking_noise.run --quick    # controls only
Hypotheses fixed in hypotheses.md (commit d5a379b3) before this file existed.
"""
import argparse
import json
from pathlib import Path

from org_frontier.studies.listening_vs_speaking_noise._core import analyze, tpm_from_probs

LABELS = ("W", "S", "C")
GRID = (0.0, 0.05, 0.1, 0.15, 0.2, 0.3, 0.4, 0.5)
ROWS = (0.05, 0.1, 0.15, 0.2, 0.3, 0.4)
TOL = 1e-9
# grid name -> which two noises its axes are (row, column)
GRIDS = {"A": ("u_W", "u_C"), "B": ("u_W", "d_C"), "C": ("u_W", "d_W")}


def probs(u_W=0.0, u_C=0.0, d_W=0.0, d_C=0.0):
    def p_read(bit, u):  # P(mediator reads 1 | true bit)
        return (1 - u) if bit else u
    return [
        lambda x: (1 - 2 * d_W) * x[1] + d_W,
        lambda x: p_read(x[0], u_W) * p_read(x[2], u_C),  # AND of the two noisy readings
        lambda x: (1 - 2 * d_C) * x[1] + d_C,
    ]


def cell(grid, a, b):
    ka, kb = GRIDS[grid]
    kw = {ka: a, kb: b}
    r = analyze(tpm_from_probs(probs(**kw)), LABELS)
    r.update(grid=grid, row=ka, col=kb, row_eta=a, col_eta=b)
    print(f"grid {grid} {ka}={a:.2f} {kb}={b:.2f} whole={r['whole_phi']:.6f} (state {r['whole_state']}) "
          f"core={r['core'] or '-'} core_phi={r['core_phi']:.6f} irr_states={r['n_irreducible']}", flush=True)
    return r


def ridge(res, g):
    ok, rep = True, []
    for a in ROWS:
        vals = {b: res[(g, a, b)]["whole_phi"] for b in GRID if b < 0.5}
        best = max(vals.values())
        arg = [b for b, v in vals.items() if v >= best - TOL]
        rep.append(f"row {a}: diag {vals[a]:.6f} max {best:.6f} at {arg}")
        ok &= vals[a] >= best - TOL
    return ok, rep


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--quick", action="store_true")
    a = ap.parse_args()
    res = {}
    for k in [("B", 0.0, 0.0), ("B", 0.0, 0.05), ("B", 0.0, 0.1)]:
        res[k] = cell(*k)
    z = res[("B", 0.0, 0.0)]
    c1 = abs(z["whole_phi"] - 2.0) < 1e-6 and z["core"] == "W+S+C"
    c2 = (abs(res[("B", 0.0, 0.05)]["whole_phi"] - 0.879699) < 1e-6
          and abs(res[("B", 0.0, 0.1)]["whole_phi"] - 0.763197) < 1e-6)
    print(f"C1 noiseless anchor (whole 2.0, core W+S+C): {'PASS' if c1 else 'FAIL'}")
    print(f"C2 output-noise row matches #1419: {'PASS' if c2 else 'FAIL'}")
    if not (c1 and c2):
        raise SystemExit("CONTROL FAILED")
    if a.quick:
        print("(quick: controls only; hypotheses are scored on the full run)")
        return
    for g in GRIDS:
        for x in GRID:
            for y in GRID:
                if (g, x, y) not in res:
                    res[(g, x, y)] = cell(g, x, y)
    h = {}
    d1 = max(max(abs(res[("A", x, y)]["whole_phi"] - res[("A", y, x)]["whole_phi"]),
                 abs(res[("A", x, y)]["core_phi"] - res[("A", y, x)]["core_phi"])) for x in GRID for y in GRID)
    print(f"H1 largest mirror gap (grid A): {d1:.3e}")
    h["H1"] = d1 <= TOL
    h["H2"] = all(r["whole_phi"] < TOL for (g, x, y), r in res.items() if 0.5 in (x, y))
    h3 = True
    for x in ROWS:
        up, down = res[("C", x, 0.0)]["whole_phi"], res[("C", 0.0, x)]["whole_phi"]
        print(f"one-sided at {x}: mishear u_W {up:.6f} (core {res[('C', x, 0.0)]['core']}) vs "
              f"mis-copy d_W {down:.6f} (core {res[('C', 0.0, x)]['core']})")
        h3 &= up > down + TOL
    h["H3"] = h3
    for g, key in (("A", "H4"), ("B", "H5")):
        ok, rep = ridge(res, g)
        print(f"ridge grid {g}: {'on diagonal in every row' if ok else 'OFF diagonal in some row'}")
        for line in rep:
            print("   ", line)
        h[key] = ok
    rises = [(x, y1, y2) for x in GRID for y1, y2 in zip(GRID, GRID[1:])
             if res[("C", x, y2)]["whole_phi"] > res[("C", x, y1)]["whole_phi"] + TOL]
    rises += [(y, x1, x2) for y in GRID for x1, x2 in zip(GRID, GRID[1:])
              if res[("C", x2, y)]["whole_phi"] > res[("C", x1, y)]["whole_phi"] + TOL]
    print(f"H6 rises in grid C: {len(rises)}")
    for r_ in rises[:12]:
        print("   ", r_)
    h["H6"] = not rises
    # post hoc (added after the scored run, not a hypothesis): off-diagonal law f(max) * (1 - min),
    # with f(z) = whole Phi with one noise z and the other 0 (grid B, u_W = 0 row)
    f = {z: res[("B", 0.0, z)]["whole_phi"] for z in GRID}
    for g in GRIDS:
        off = max(abs(res[(g, x, y)]["whole_phi"] - f[max(x, y)] * (1 - min(x, y)))
                  for x in GRID for y in GRID if x != y)
        dia = max(abs(res[(g, x, x)]["whole_phi"] - f[x] * (1 - x)) for x in GRID)
        print(f"post hoc grid {g}: largest |phi - f(max)(1-min)| off-diagonal {off:.3e}, on diagonal {dia:.3e}")
    diff_ac = max(abs(res[("A", x, y)]["whole_phi"] - res[("C", x, y)]["whole_phi"]) for x in GRID for y in GRID)
    print(f"post hoc largest |grid A - grid C| whole: {diff_ac:.3e}")
    for g in GRIDS:
        tri = sum(1 for k, r in res.items() if k[0] == g and r["core"] == "W+S+C")
        print(f"post hoc grid {g}: cells with core W+S+C {tri} of 64")
    for k, v in h.items():
        print(f"{k}: {'SUPPORTED' if v else 'REFUTED'}")
    if a.write:
        out = Path(__file__).with_name("results")
        out.mkdir(exist_ok=True)
        (out / "results.json").write_text(json.dumps(dict(
            hypotheses={k: "SUPPORTED" if v else "REFUTED" for k, v in h.items()},
            rows=list(res.values())), indent=2) + "\n")


if __name__ == "__main__":
    main()
