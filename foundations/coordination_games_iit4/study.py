"""Verify and summarize the Wave 129 coordination games study."""
from __future__ import annotations

import json
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
RESULTS = HERE / "results"


def load_artifact() -> dict:
    return json.loads((RESULTS / "summary.json").read_text(encoding="utf-8"))


def summarize() -> dict:
    d = load_artifact()
    R = {(r["game"], r["architecture"], r["beta"]): r for r in d["rows"]}
    mediated = [r for r in d["rows"] if r["architecture"] != "DIRECT"]
    return {
        "formalism": d["formalism"],
        "n_rows": len(d["rows"]),
        "n_issues": len(d["issues"]),
        "n_full_cm_differences": len(d["full_cm_vs_minimal_cm_differences"]),
        "n_free_lunch": sum(r["welfare_autonomy_class"] == "free_lunch" for r in mediated),
        "n_welfare_gains": sum(r["delta_U_vs_direct"] > 1e-9 for r in mediated),
        "direct_S_passive": all(R[(g, "DIRECT", b)]["cm_minimal"][1][0] == 0 and R[(g, "DIRECT", b)]["cm_minimal"][1][2] == 0
                                and R[(g, "DIRECT", b)]["cm_minimal"][0][1] == 0 and R[(g, "DIRECT", b)]["cm_minimal"][2][1] == 0
                                for g in d["games"] for b in (1.0, 2.0, 4.0)),
        "matching_pennies_zero_welfare": all(abs(r["welfare"]) < 1e-9 for r in d["rows"] if r["game"] == "MatchingPennies"),
        "staghunt_enforcer_beta1_class": R[("StagHunt", "ENFORCER", 1.0)]["welfare_autonomy_class"],
        "bos_enforcer_beta4_TM": R[("BattleOfSexes", "ENFORCER", 4.0)]["mass_TRUE_MACRO_strict"],
    }


if __name__ == "__main__":
    print(json.dumps(summarize(), indent=2))

