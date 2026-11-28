"""Where does the MAJ3 whole Phi jump in the reading noise eta at flip noise 0.44? (hypotheses.md committed before this ran)

Run from the repo root:
  python org_frontier/studies/maj3_jump_location/run.py --quick   # CI: MAJ3 eps 0.44 at eta 0.15 and 0.20, seconds
  python org_frontier/studies/maj3_jump_location/run.py --write   # all cases
"""
import argparse
import json
import os
import sys
from importlib.metadata import version
from multiprocessing import Pool
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
os.environ.setdefault("PYPHI_WELCOME_OFF", "true")

import pyphi  # noqa: E402
from pyphi import new_big_phi  # noqa: E402

from foundations.proxy_audit.exact_phi import reachable_states  # noqa: E402
from org_frontier.classifier.classifier import PHI_EPS  # noqa: E402
from org_frontier.probes.weighted_quorum.probe_weighted_quorum import cm_numeric, gate_c1, labels_for  # noqa: E402
from org_frontier.studies.dummy_party_noise.run import noisy_tpm  # noqa: E402

HERE = Path(__file__).parent
HYPOTHESES_COMMIT = "38a8acc0898258d37b5ea601fefce33a1e5e830c"
EPSS = (0.31, 0.34, 0.37, 0.40, 0.44, 0.48)
ETAS = [round(0.10 + 0.01 * i, 2) for i in range(21)]
JUMP = 1.5
TIE = 1e-9


def whole(case):
    eps, eta = case
    tpm = noisy_tpm((1, 1, 1), 2, eta, eps)
    net = pyphi.Network(tpm, cm=cm_numeric(tpm), node_labels=labels_for(3))
    out = {}
    for index in reachable_states(tpm, 4):
        st = tuple((index >> i) & 1 for i in range(4))
        out["".join(map(str, st))] = float(new_big_phi.sia(pyphi.Subsystem(net, st, (0, 1, 2, 3))).phi)
    best = max(out, key=lambda s: out[s])
    top = out[best]
    tied = sorted(k for k, v in out.items() if v >= top - TIE * abs(top))
    return dict(eps=eps, eta=eta, whole_phi=top, tied=tied, states=dict(sorted(out.items())))


def jumps(rows):
    """Pairs of neighbouring points (list sorted by eta) with ratio > JUMP: returns the smaller eta of each pair."""
    return [rows[i]["eta"] for i in range(len(rows) - 1) if rows[i]["whole_phi"] > 0 and rows[i + 1]["whole_phi"] / rows[i]["whole_phi"] > JUMP]


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()
    if not gate_c1():
        raise SystemExit("C1 controls failed")
    if args.quick:
        for eta in (0.15, 0.20):
            print(f"MAJ3 eps=0.44 eta={eta} whole={whole((0.44, eta))['whole_phi']:.6f}")
        return
    with Pool(os.cpu_count() or 1) as pool:
        rows = pool.map(whole, [(e, h) for e in EPSS for h in ETAS], chunksize=1)
    coarse = {e: sorted([r for r in rows if r["eps"] == e], key=lambda r: r["eta"]) for e in EPSS}
    jl = {e: jumps(coarse[e]) for e in EPSS}
    fine = {}
    for e in EPSS:
        for lo in jl[e]:
            grid = [round(lo + 0.001 * i, 3) for i in range(11)]
            with Pool(os.cpu_count() or 1) as pool:
                fr = pool.map(whole, [(e, h) for h in grid], chunksize=1)
            fine[(e, lo)] = sorted(fr, key=lambda r: r["eta"])
    loc, size, single = {}, {}, {}
    for (e, lo), fr in fine.items():
        ratios = [fr[i + 1]["whole_phi"] / fr[i]["whole_phi"] for i in range(len(fr) - 1)]
        big = [i for i, r in enumerate(ratios) if r > 2.0]
        small_ok = all(r < 1.05 for i, r in enumerate(ratios) if i not in big)
        loc[e] = fr[big[0]]["eta"] if big else None  # smaller eta of the single big step (0.001 location)
        size[e] = ratios[big[0]] if big else max(ratios)
        single[e] = (len(big) == 1) and small_ok
    e44 = coarse[0.44]
    j44 = jl[0.44]
    ties44 = all(len(r["tied"]) >= 3 for r in e44)
    after = [r["whole_phi"] for r in e44 if j44 and r["eta"] > j44[0]]
    dec = len(after) > 1 and all(after[i + 1] < after[i] for i in range(len(after) - 1))
    S, NT, R = "SUPPORTED", "NOT TESTED", "REFUTED"
    h1 = (S if len(j44) == 1 and round(j44[0], 2) in (0.16, 0.17, 0.18) else R)
    h4a = (NT if not j44 or loc.get(0.44) is None else (S if (jl[0.48] and loc.get(0.48) is not None and loc[0.48] < loc[0.44]) else R))
    h4b = (NT if not j44 or loc.get(0.44) is None else (S if (not jl[0.40] or (loc.get(0.40) is not None and loc[0.40] > loc[0.44])) else R))
    scores = {
        "H1": (h1, f"eps 0.44 jumps (0.01 grid, smaller point): {j44}"),
        "H2": ((NT if not j44 or loc.get(0.44) is None else (S if single[0.44] else R)), f"eps 0.44 0.001-location {loc.get(0.44)}, one big step and all others < 1.05: {single.get(0.44)}"),
        "H3": ((NT if loc.get(0.44) is None else (S if 2.3 <= size[0.44] <= 3.2 else R)), f"eps 0.44 step ratio {size.get(0.44)}"),
        "H4": ((NT if NT in (h4a, h4b) else (S if (h4a == S and h4b == S) else R)), f"jumps by eps: {{e: jl[e] for e in EPSS}}; 0.001 locations {loc}".replace("{e: jl[e] for e in EPSS}", str({e: jl[e] for e in EPSS}))),
        "H5": (S if not jl[0.31] and not jl[0.34] else R, f"eps 0.31 jumps {jl[0.31]}; eps 0.34 jumps {jl[0.34]}"),
        "H6": (S if ties44 else R, f"eps 0.44: min number of tied strongest states over the 21 points = {min(len(r['tied']) for r in e44)}"),
        "H7": ((NT if not j44 else (S if dec else R)), f"eps 0.44 values after the jump (0.01 grid): {[round(v, 6) for v in after]}"),
    }
    for e in EPSS:
        print(f"eps={e} jumps={jl[e]} loc={loc.get(e)} ratio={size.get(e)}")
        print("   " + " ".join(f"{r['eta']}:{r['whole_phi']:.5f}" for r in coarse[e]))
    for k, (ok, c) in scores.items():
        print(k, ok, c)
    if args.write:
        (HERE / "results").mkdir(exist_ok=True)
        (HERE / "results" / "results.json").write_text(json.dumps(dict(
            pyphi=version("pyphi"), phi_eps=PHI_EPS, hypotheses_commit=HYPOTHESES_COMMIT, jump_ratio=JUMP,
            scores={k: ok for k, (ok, _) in scores.items()}, counts={k: c for k, (_, c) in scores.items()},
            jumps={str(e): jl[e] for e in EPSS}, location_0001={str(e): loc.get(e) for e in EPSS}, step_ratio={str(e): size.get(e) for e in EPSS},
            coarse={str(e): coarse[e] for e in EPSS}, fine={f"{e}@{lo}": v for (e, lo), v in fine.items()}), indent=1) + "\n")


if __name__ == "__main__":
    main()
