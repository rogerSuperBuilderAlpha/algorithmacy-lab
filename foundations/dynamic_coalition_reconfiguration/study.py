"""Verify and summarize the Wave 136 dynamic coalition study."""
from __future__ import annotations

import json
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
RESULTS = HERE / "results"


def load_artifact() -> dict:
    return json.loads((RESULTS / "summary.json").read_text(encoding="utf-8"))


def summarize() -> dict:
    d = load_artifact()
    R = {(r["architecture"], r["gate"], r["c"]): r for r in d["rows"]}
    gates = ["PASSIVE", "AND", "OR", "XOR", "MAJ"]
    pos = [r for r in d["rows"] if r["c"] > 0]
    gate_avg = {}
    for g in gates:
        sel = [r for r in pos if r["gate"] == g]
        gate_avg[g] = {"mean_alpha_W3": round(sum(r["actual_share_W3"] for r in sel) / len(sel), 4),
                       "mean_W3_in_complex": round(sum(r["complex_mass"]["W3_in_some_complex"] for r in sel) / len(sel), 4)}
    coal = {g: {str(c): {"W1W2": R[("COALITION_2V1", g, c)]["complex_mass"]["human_only_W1W2"],
                         "W1W2S": R[("COALITION_2V1", g, c)]["complex_mass"]["outsider_excluded_W1W2S"],
                         "full4": R[("COALITION_2V1", g, c)]["complex_mass"]["full4"],
                         "W3_in": R[("COALITION_2V1", g, c)]["complex_mass"]["W3_in_some_complex"],
                         "S_in": R[("COALITION_2V1", g, c)]["complex_mass"]["S_in_some_complex"]}
                for c in (0.3, 0.7)} for g in gates}
    c0 = [r for r in d["rows"] if r["c"] == 0.0]
    return {
        "formalism": d["formalism"],
        "n_rows": len(d["rows"]),
        "n_issues": len(d["issues"]),
        "n_cm_flags": len(d["full_cm_vs_minimal_cm_differences"]),
        "max_stationary_residual": max(r["stationary_residual"] for r in d["rows"]),
        "c0_architectures_identical": all(
            len({(r["E_pi_phi_s"], r["actual_share_W3"]) for r in c0 if r["gate"] == g}) == 1 for g in gates),
        "gate_avg_c_positive": gate_avg,
        "coalition_2v1": coal,
        "gatekeeper_xor_c07_W3_in": R[("GATEKEEPER_FEED", "XOR", 0.7)]["complex_mass"]["W3_in_some_complex"],
    }


if __name__ == "__main__":
    print(json.dumps(summarize(), indent=2))
