"""Post-hoc tabulation from results/results.json (found after H1-H8 were scored; descriptions, not tests).

Run from the repo root: python org_frontier/studies/lockstep_tie_choices/posthoc.py [--write]
"""
import json
import statistics as st
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).parent
E = 1e-9
res = json.loads((HERE / "results" / "results.json").read_text())
out = {}
for name in ("nosym", "order2_sample"):
    R = res[name]
    art = lambda r: r["best_share"] < 0.5
    out[name] = dict(
        classes=len(R),
        artefact=sum(art(r) for r in R),
        not_artefact=sum(not art(r) for r in R),
        default_binds=sum(r["phi_default"] > E for r in R),
        artefact_and_default_binds=sum(art(r) and r["phi_default"] > E for r in R),
        artefact_and_default_zero=sum(art(r) and r["phi_default"] <= E for r in R),
        not_artefact_and_default_binds=sum((not art(r)) and r["phi_default"] > E for r in R),
        not_artefact_and_default_zero=sum((not art(r)) and r["phi_default"] <= E for r in R),
        median_best_share=st.median(r["best_share"] for r in R),
        median_all_share=st.median(r["all_share"] for r in R),
        best_state_tied_choices=dict(sorted(Counter(r["best_choices"] for r in R).items())),
        best_state_binding_choices=dict(sorted(Counter(r["best_binding"] for r in R).items())),
        reachable_states=dict(Counter(r["n_states"] for r in R)),
        tied_states=dict(sorted(Counter(r["n_tied_states"] for r in R).items())),
        states_binding_somewhere=dict(sorted(Counter(r["states_binding_somewhere"] for r in R).items())),
        distinct_binding_values=dict(sorted(Counter(r["distinct_binding_values"] for r in R).items())),
        effect_side_ties=sum(r["best_n_effect"] > 1 for r in R),
        cause_side_ties=sum(r["best_n_cause"] > 1 for r in R),
        max_phi_some=max(r["phi_some"] for r in R),
        min_phi_some=min(r["phi_some"] for r in R),
    )
# tables = 24 renamings per no-symmetry class
out["nosym_tables"] = dict(total=24 * len(res["nosym"]), artefact=24 * out["nosym"]["artefact"],
                           default_binds=24 * out["nosym"]["default_binds"])
if "--write" in sys.argv:
    (HERE / "results" / "posthoc.json").write_text(json.dumps(out, indent=1) + "\n")
print(json.dumps(out, indent=1))
