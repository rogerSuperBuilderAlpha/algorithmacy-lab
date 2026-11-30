"""Write predictions.json from laws.py (no PyPhi)."""
import json
from pathlib import Path

from org_frontier.studies.asymmetric_both_families_cut import laws

HERE = Path(__file__).parent


def extrema():
    recs = []
    for p10, p01, q10, q01 in laws.SETTINGS:
        for m in laws.MS:
            for state in ("on", "off"):
                for e, s in laws.pairs_for(m):
                    recs.append(dict(
                        m=m, state=state, e=e, s=s,
                        p10=p10, p01=p01, q10=q10, q01=q01,
                        effect=laws.predict_effect(m, p10, p01, q10, q01, e, s, state),
                        cause=laws.predict_cause(m, p10, p01, q10, q01, e, s, state),
                    ))
    ones = [r for r in recs if r["e"] == 1 and r["s"] == 1]
    return dict(
        smallest_11_effect=min(ones, key=lambda r: r["effect"]),
        largest_11_effect=max(ones, key=lambda r: r["effect"]),
        smallest_11_cause=min(ones, key=lambda r: r["cause"]),
        largest_11_cause=max(ones, key=lambda r: r["cause"]),
    )


def main():
    out = dict(
        study="asymmetric_both_families_cut",
        bars={k: 1e-6 for k in (
            "c1_linklaw", "c2_system_phi",
            "h1_effect", "h2_cause", "h3_other_pairs", "h4_off_twin", "h5_hub_only",
        )},
        settings=[list(t) for t in laws.SETTINGS],
        m=list(laws.MS),
        pairs=[list(p) for p in laws.PAIRS],
        n_networks=len(laws.cells()),
        extrema=extrema(),
    )
    HERE.joinpath("predictions.json").write_text(json.dumps(out, indent=1) + "\n")
    print("wrote", HERE / "predictions.json")
    ext = out["extrema"]
    for k, r in ext.items():
        print(k, f"{r['effect' if 'effect' in k else 'cause']:.6f}", r)


if __name__ == "__main__":
    main()
