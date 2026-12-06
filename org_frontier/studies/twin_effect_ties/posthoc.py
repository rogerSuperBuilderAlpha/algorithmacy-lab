"""Score hypotheses H1-H6 of twin_effect_ties from results/results.json."""
import json
from pathlib import Path

HERE = Path(__file__).parent
TOL = 1e-9


def main():
    res = json.loads((HERE / "results" / "results.json").read_text())
    levels, pooled = {}, []
    for eps in res["levels"]:
        runs = [r for r in res["runs"] if r["eps"] == eps]
        st = [(r["table"], s) for r in runs for s in r["states"]]
        eff = [(t, s) for t, s in st if s["n_effect"] > 1]
        levels[str(eps)] = dict(
            networks=len(runs), states=len(st),
            cause_tied_states=sum(s["n_cause"] > 1 for _, s in st),
            share_states_cause=round(sum(s["n_cause"] > 1 for _, s in st) / len(st), 6),
            effect_tied_states=len(eff), networks_with_effect_tie=len({t for t, _ in eff}),
            effect_tied_with_spread=sum(max(s["phis"]) - min(s["phis"]) > TOL for _, s in eff))
        pooled += [s for _, s in eff]
    spread = sum(max(s["phis"]) - min(s["phis"]) > TOL for s in pooled)
    scored = dict(
        effect_tied_states=len(pooled), with_spread=spread,
        share_with_spread=round(spread / len(pooled), 6) if pooled else None,
        all_exactly_two=all(s["n_effect"] == 2 for s in pooled) if pooled else None,
        max_effect_ties=max((s["n_effect"] for s in pooled), default=0),
        mirror_pairs=sum(1 for s in pooled if s["mirror"]),
        max_spread=max((max(s["phis"]) - min(s["phis"]) for s in pooled), default=0.0))
    out = dict(levels=levels, scored=scored)
    (HERE / "results" / "posthoc.json").write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
