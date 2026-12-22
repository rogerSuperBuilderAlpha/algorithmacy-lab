"""Verify and summarize the Wave 205 cross-team AI bridge in quads study."""
from __future__ import annotations

import json
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
RESULTS = HERE / "results"
GATES = ("AND", "OR", "XOR", "MAJORITY")
BS = (0.0, 0.25, 0.5, 0.75, 1.0)
AIO, LIA, HYB = "ai_only_bridge", "direct_human_liaison_bridge", "hybrid_ai_and_liaison_bridge"
REGIMES = (AIO, LIA, HYB)
KEYS = ("E_pi_phi_s", "E_pi_Phi", "P_W_eq_C", "P_W_eq_D", "actual_share_W", "actual_share_S", "actual_share_C", "actual_share_D", "stationary", "complex_mass")


def load_artifact() -> dict:
    return json.loads((RESULTS / "summary.json").read_text(encoding="utf-8"))


def index() -> dict:
    return {(r["regime"], r["gate"], r["x"]): r for r in load_artifact()["rows"]}


def cm_(r: dict, k: str) -> float:
    return r["complex_mass"].get(k, 0.0)


def means() -> dict:
    R = index()
    out = {}
    for reg in REGIMES:
        for b in BS:
            g = [R[(reg, k, b)] for k in GATES]
            f_ = lambda f: sum(f(y) for y in g) / len(g)
            out[(reg, b)] = {
                "aW": f_(lambda y: y["actual_share_W"]), "aS": f_(lambda y: y["actual_share_S"]),
                "aC": f_(lambda y: y["actual_share_C"]), "aD": f_(lambda y: y["actual_share_D"]),
                "aH": f_(lambda y: y["actual_share_H"]),
                "P_WC": f_(lambda y: y["P_W_eq_C"]), "P_WD": f_(lambda y: y["P_W_eq_D"]),
                "phi_s": f_(lambda y: y["E_pi_phi_s"]), "Phi": f_(lambda y: y["E_pi_Phi"]),
                "WC": f_(lambda y: cm_(y, "WC")), "WSC": f_(lambda y: cm_(y, "WSC")),
                "WSCD": f_(lambda y: cm_(y, "WSCD")), "SD": f_(lambda y: cm_(y, "SD")),
                "CD": f_(lambda y: cm_(y, "CD")), "SCD": f_(lambda y: cm_(y, "SCD")),
                "D": f_(lambda y: cm_(y, "D")), "empty": f_(lambda y: cm_(y, "_empty")),
            }
    return out


def summarize() -> dict:
    d = load_artifact()
    R = index()
    rows = d["rows"]
    same = lambda a, b: all(a[k] == b[k] for k in KEYS)
    return {
        "formalism": d["formalism"], "node_order": d["node_order"], "n_rows": len(rows), "n_issues": len(d["issues"]),
        "n_warnings": len(d["warnings"]), "n_nonfinite": sum(r["n_nonfinite"] for r in rows),
        "max_stationary_residual": max(r["stationary_residual"] for r in rows),
        "cm_flags": [[f["regime"], f["gate"], f["x"], f["max_abs_delta_phi_s"], round(f["max_abs_delta_big_phi"], 4)] for f in d["full_cm_vs_minimal_cm_differences"]],
        "cm_none_all_ones": all(r["cm_none_check"]["cm_none"] == [[1] * 4] * 4 for r in rows),
        "max_cm_none_delta_phi_s": max(r["cm_none_check"]["max_abs_delta_phi_s_vs_minimal"] for r in rows),
        "b0_equal_across_architectures": all(same(R[(AIO, g, 0.0)], R[(x, g, 0.0)]) for x in (LIA, HYB) for g in GATES),
        "no_four_node_complex": all(cm_(r, "WSCD") == 0.0 for r in rows),
        "means": {f"{k[0]}@{k[1]}": {kk: round(vv, 6) for kk, vv in v.items()} for k, v in means().items()},
    }


if __name__ == "__main__":
    print(json.dumps(summarize(), indent=2))
