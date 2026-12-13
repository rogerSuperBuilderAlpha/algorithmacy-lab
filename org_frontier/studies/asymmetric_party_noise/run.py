"""asymmetric_party_noise: canonical AND triad with unequal flip noise on the two parties, exact IIT-4.0.

python -m org_frontier.studies.asymmetric_party_noise.run            # print, full grid at eta_S 0 and 0.1
python -m org_frontier.studies.asymmetric_party_noise.run --write    # also save results/results.json
python -m org_frontier.studies.asymmetric_party_noise.run --quick    # a few cells
Hypotheses fixed in hypotheses.md (Dec 7 commit fbfe9e6e) before this file existed.
"""
import argparse
import json
from pathlib import Path

from org_frontier.studies.asymmetric_party_noise._core import analyze, noisy_tpm

LABELS = ("W", "S", "C")
RULES = [lambda x: x[1], lambda x: x[0] & x[2], lambda x: x[1]]
GRID = (0.0, 0.05, 0.1, 0.15, 0.2, 0.3, 0.4, 0.5)
TOL = 1e-9


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--quick", action="store_true", help="a few cells only")
    a = ap.parse_args()
    if a.quick:
        cells = [(0.0, 0.0, 0.0), (0.0, 0.4, 0.0), (0.4, 0.0, 0.0), (0.0, 0.5, 0.0)]
    else:
        cells = [(ew, ec, es) for es in (0.0, 0.1) for ew in GRID for ec in GRID]
    res = {}
    for ew, ec, es in cells:
        r = analyze(noisy_tpm(RULES, (ew, es, ec)), LABELS)
        r.update(eta_W=ew, eta_C=ec, eta_S=es)
        res[(ew, ec, es)] = r
        print(f"eta_S={es:.2f} eta_W={ew:.2f} eta_C={ec:.2f} whole={r['whole_phi']:.6f} (state {r['whole_state']}) "
              f"core={r['core'] or '-'} core_phi={r['core_phi']:.6f} irr_states={r['n_irreducible']}", flush=True)
    z = res[(0.0, 0.0, 0.0)]
    c1 = abs(z["whole_phi"] - 2.0) < 1e-6 and z["core"] == "W+S+C"
    print(f"C1 noiseless anchor (whole 2.0, core W+S+C): {'PASS' if c1 else 'FAIL'}")
    if not c1:
        raise SystemExit("C1 FAILED")
    h = {}
    h["H1"] = all(abs(r["whole_phi"] - res[(ec, ew, es)]["whole_phi"]) <= TOL
                  and abs(r["core_phi"] - res[(ec, ew, es)]["core_phi"]) <= TOL
                  for (ew, ec, es), r in res.items() if (ec, ew, es) in res)
    h["H2"] = all(r["whole_phi"] < TOL for (ew, ec, es), r in res.items() if 0.5 in (ew, ec))
    if not a.quick:
        g = lambda w, c: res[(w, c, 0.0)]["whole_phi"]  # noqa: E731
        h3 = True
        for total in (0.2, 0.4):
            line = [(w, round(total - w, 10)) for w in GRID if round(total - w, 10) in GRID]
            vals = {p: g(*p) for p in line}
            half = round(total / 2, 10)
            print(f"line eta_W+eta_C={total}: " + ", ".join(f"({w},{c})={v:.6f}" for (w, c), v in sorted(vals.items())))
            h3 &= vals[(half, half)] >= max(vals.values()) - TOL
        h["H3"] = h3
        rises = [(w, c1_, c2_, g(w, c1_), g(w, c2_)) for w in GRID for c1_, c2_ in zip(GRID, GRID[1:])
                 if g(w, c2_) > g(w, c1_) + TOL]
        rises += [(c, w1, w2, g(w1, c), g(w2, c)) for c in GRID for w1, w2 in zip(GRID, GRID[1:])
                  if g(w2, c) > g(w1, c) + TOL]
        print(f"H4 rises (fixed, from, to, phi_from, phi_to): {len(rises)}")
        for x in rises[:20]:
            print("   ", x)
        onto_diag = all(abs(x[0] - x[2]) < 1e-12 for x in rises)
        print(f"every rise ends on eta_W = eta_C: {onto_diag}")
        h["H4"] = not rises
    h["H5"] = res[(0.0, 0.4, 0.0)]["core"] == "W+S"
    if a.quick:
        print("(quick: four cells; H3 and H4 and the full H1/H2 are scored on the full run)")
    for k, v in h.items():
        print(f"{k}: {'SUPPORTED' if v else 'REFUTED'}")
    if a.write and not a.quick:
        out = Path(__file__).with_name("results")
        out.mkdir(exist_ok=True)
        (out / "results.json").write_text(json.dumps(dict(
            hypotheses={k: "SUPPORTED" if v else "REFUTED" for k, v in h.items()},
            rows=list(res.values())), indent=2) + "\n")


if __name__ == "__main__":
    main()
