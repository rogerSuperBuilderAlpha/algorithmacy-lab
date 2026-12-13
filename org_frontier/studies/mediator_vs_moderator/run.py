"""mediator_vs_moderator: mediator, moderator and bypass triads, exact IIT-4.0.

python -m org_frontier.studies.mediator_vs_moderator.run            # print, both noise settings
python -m org_frontier.studies.mediator_vs_moderator.run --write    # also save results/results.json
python -m org_frontier.studies.mediator_vs_moderator.run --quick    # deterministic only
Hypotheses fixed in hypotheses.md (Dec 7 commit efed023b) before this file existed.
"""
import argparse
import json
from pathlib import Path

from org_frontier.studies.mediator_vs_moderator._core import analyze, noisy_tpm

LABELS = ("W", "S", "C")
TOL = 1e-9
# rules: [W', S', C'] as functions of x = (W, S, C)
FORMS = {
    "F1 mediator": [lambda x: x[1], lambda x: x[0] & x[2], lambda x: x[1]],
    "F2 direct dyad": [lambda x: x[2], lambda x: x[1], lambda x: x[0]],
    "F3 static moderator": [lambda x: x[2] & x[1], lambda x: x[1], lambda x: x[0] & x[1]],
    "F4 responsive moderator": [lambda x: x[2] & x[1], lambda x: x[0] & x[2], lambda x: x[0] & x[1]],
    "F5 one-reader moderator": [lambda x: x[2] & x[1], lambda x: x[0], lambda x: x[0] & x[1]],
    "F6 override moderator": [lambda x: x[2] | x[1], lambda x: x[1], lambda x: x[0] | x[1]],
    "F7 one-sided moderator": [lambda x: x[2] & x[1], lambda x: x[1], lambda x: x[0]],
    "F8 mediator plus bypass": [lambda x: x[1] & x[2], lambda x: x[0] & x[2], lambda x: x[1] & x[0]],
}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--quick", action="store_true", help="deterministic setting only")
    a = ap.parse_args()
    etas = (0.0,) if a.quick else (0.0, 0.1)
    res = {}
    for eta in etas:
        for key, rules in FORMS.items():
            r = analyze(noisy_tpm(rules, (eta,) * 3), LABELS)
            r.update(form=key, eta=eta)
            res[(key, eta)] = r
            print(f"eta={eta:.1f} {key:<26} whole={r['whole_phi']:.6f} (state {r['whole_state']}) "
                  f"core={r['core'] or '-'} core_phi={r['core_phi']:.6f} irr_states={r['n_irreducible']}", flush=True)
    f1 = res[("F1 mediator", 0.0)]
    c1 = abs(f1["whole_phi"] - 2.0) < 1e-6 and f1["core"] == "W+S+C"
    print(f"C1 mediator anchor (whole 2.0, core W+S+C): {'PASS' if c1 else 'FAIL'}")
    if not c1:
        raise SystemExit("C1 FAILED")
    g = lambda k, e: res[(k, e)]  # noqa: E731
    same = all(FORMS["F4 responsive moderator"][j](x) == FORMS["F8 mediator plus bypass"][j](x)
               for j in range(3) for x in [tuple((s >> i) & 1 for i in range(3)) for s in range(8)])
    print(f"F4 and F8 have identical rules: {same}")
    h = {}
    h["H1"] = all(g(k, e)["whole_phi"] < TOL and "S" not in g(k, e)["core"].split("+")
                  for k in ("F3 static moderator", "F6 override moderator", "F7 one-sided moderator") for e in etas)
    h["H2"] = all(g("F4 responsive moderator", e)["whole_phi"] > TOL and g("F4 responsive moderator", e)["core"] == "W+S+C"
                  for e in etas)
    h["H3"] = g("F4 responsive moderator", 0.0)["whole_phi"] >= g("F1 mediator", 0.0)["whole_phi"] - TOL
    h["H4"] = all(g("F8 mediator plus bypass", e)["whole_phi"] > TOL and g("F8 mediator plus bypass", e)["core"] == "W+S+C"
                  for e in etas)
    h["H5"] = g("F5 one-reader moderator", 0.0)["whole_phi"] > TOL and g("F5 one-reader moderator", 0.0)["core"] == "W+S+C"
    if not a.quick:
        h["H6"] = all(set(g(k, 0.1)["core"].split("+")) == set(g(k, 0.0)["core"].split("+")) for k in FORMS)
    else:
        print("(quick: deterministic only; H6 and the noisy half of H1/H2/H4 are scored on the full run)")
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
