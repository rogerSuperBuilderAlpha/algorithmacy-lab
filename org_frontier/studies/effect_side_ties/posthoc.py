"""Score hypotheses H1-H6 of effect_side_ties from results/results.json."""
import json
from pathlib import Path

HERE = Path(__file__).parent
TOL = 1e-9


def main():
    res = json.loads((HERE / "results" / "results.json").read_text())
    by = {}
    for r in res["runs"]:
        by.setdefault(r["eps"], []).append(r)
    levels = {}
    effect_states = []
    for eps, runs in sorted(by.items()):
        states = [(r["net"], s) for r in runs for s in r["states"]]
        n = len(states)
        c = sum(1 for _, s in states if s["n_cause"] > 1)
        e = sum(1 for _, s in states if s["n_effect"] > 1)
        nets_e = len({k for k, s in states if s["n_effect"] > 1})
        nets_c = len({k for k, s in states if s["n_cause"] > 1})
        both = sum(1 for _, s in states if s["n_effect"] > 1 and s["n_cause"] > 1)
        levels[str(eps)] = dict(networks=len(runs), states=n, cause_tied_states=c, effect_tied_states=e,
                                both_tied_states=both, networks_with_effect_tie=nets_e, networks_with_cause_tie=nets_c,
                                share_states_cause=round(c / n, 6), share_states_effect=round(e / n, 6),
                                share_networks_effect=round(nets_e / len(runs), 6),
                                max_choices=max(s["n_cause"] * s["n_effect"] for _, s in states))
        if eps > 0:
            effect_states += [s for _, s in states if s["n_effect"] > 1]
    spread = [max(s["phis"]) - min(s["phis"]) > TOL for s in effect_states]
    out = dict(levels=levels, scored=dict(
        effect_tied_states_noisy=len(effect_states),
        effect_tied_with_phi_spread=sum(spread),
        share_effect_tied_with_spread=round(sum(spread) / len(spread), 6) if spread else None))
    (HERE / "results" / "posthoc.json").write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
