"""Verify and summarize the Wave 155 channel asymmetry and feedback bandwidth study."""
from __future__ import annotations

import json
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
RESULTS = HERE / "results"
GATES = ("LITERACY", "AND", "OR", "XOR", "MAJ")
SURV, NOISY, PEER = "SURVEILLANCE_VS_NUDGE", "NOISY_TELEMETRY_HARD_ENFORCEMENT", "PARALLEL_PEER_BACKCHANNEL"
REGIMES = (SURV, NOISY, PEER)
PARAMS = {SURV: (0.0, 0.2, 0.4, 0.6, 0.8, 1.0), NOISY: (0.0, 0.1, 0.2, 0.3, 0.4, 0.48), PEER: (0.0, 0.2, 0.4, 0.6, 0.8, 1.0)}


def load_artifact() -> dict:
    return json.loads((RESULTS / "summary.json").read_text(encoding="utf-8"))


def index() -> dict:
    return {(r["regime"], r["gate"], r["x"]): r for r in load_artifact()["rows"]}


def means() -> dict:
    R = index()
    out = {}
    for reg in REGIMES:
        for x in PARAMS[reg]:
            g = [R[(reg, k, x)] for k in GATES]
            m = lambda f: sum(f(y) for y in g) / len(g)
            out[(reg, x)] = {
                "aW": m(lambda y: y["actual_share_W"]),
                "aS": m(lambda y: y["actual_share_S"]),
                "aC": m(lambda y: y["actual_share_C"]),
                "aH": m(lambda y: y["actual_share_H"]),
                "phi_s": m(lambda y: y["E_pi_phi_s"]),
                "Phi": m(lambda y: y["E_pi_Phi"]),
                "TM": m(lambda y: y["mass_TRUE_MACRO_strict"]),
                "WC": m(lambda y: y["complex_mass"].get("WC", 0.0)),
                "WSC": m(lambda y: y["complex_mass"].get("WSC", 0.0)),
                "S_only": m(lambda y: y["complex_mass"].get("S", 0.0)),
                "S_in": m(lambda y: y["complex_mass"].get("_S_in_some_complex", 0.0)),
            }
    return out


def summarize() -> dict:
    d = load_artifact()
    R = index()
    M = means()
    tm = lambda reg, g, x: R[(reg, g, x)]["mass_TRUE_MACRO_strict"]
    wc = lambda reg, g, x: R[(reg, g, x)]["complex_mass"].get("WC", 0.0)
    onset = {}
    for g in GATES:
        onset[g] = next((x for x in PARAMS[SURV] if tm(SURV, g, x) > 0), None)
    slopes = {}
    for g in GATES:
        xs, ys = PARAMS[SURV], [R[(SURV, g, x)]["actual_share_S"] for x in PARAMS[SURV]]
        mx, my = sum(xs) / 6, sum(ys) / 6
        slopes[g] = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sum((x - mx) ** 2 for x in xs)
    base = [(SURV, 1.0), (NOISY, 0.0), (PEER, 0.0)]
    return {
        "formalism": d["formalism"],
        "n_rows": len(d["rows"]),
        "n_issues": len(d["issues"]),
        "n_warnings": len(d["warnings"]),
        "n_nonfinite": sum(r["n_nonfinite"] for r in d["rows"]),
        "max_stationary_residual": max(r["stationary_residual"] for r in d["rows"]),
        "baseline_identical": all(len({(R[(rg, g, x)]["E_pi_phi_s"], R[(rg, g, x)]["actual_share_S"]) for rg, x in base}) == 1 for g in GATES),
        "cm_flag_systems": [[f["regime"], f["gate"], f["x"]] for f in d["full_cm_vs_minimal_cm_differences"]],
        "cm_flags_phi_s_unchanged": all(f["max_abs_delta_phi_s"] == 0 for f in d["full_cm_vs_minimal_cm_differences"]),
        "surv_TM": {g: {x: tm(SURV, g, x) for x in PARAMS[SURV]} for g in GATES},
        "surv_onset": onset,
        "surv_aS_slopes": slopes,
        "surv_aS_monotone": all(all(R[(SURV, g, a)]["actual_share_S"] < R[(SURV, g, b)]["actual_share_S"]
                                    for a, b in zip(PARAMS[SURV], PARAMS[SURV][1:])) for g in GATES),
        "surv_WC_max": max(wc(SURV, g, x) for g in GATES for x in PARAMS[SURV]),
        "noisy_aS": {g: {x: R[(NOISY, g, x)]["actual_share_S"] for x in PARAMS[NOISY]} for g in GATES},
        "noisy_TM": {g: {x: tm(NOISY, g, x) for x in PARAMS[NOISY]} for g in GATES},
        "peer_TM_b1": {g: tm(PEER, g, 1.0) for g in GATES},
        "peer_WC_b1": {g: wc(PEER, g, 1.0) for g in GATES},
        "means": {f"{k[0]}@{k[1]}": {kk: round(vv, 6) for kk, vv in v.items()} for k, v in M.items()},
    }


if __name__ == "__main__":
    print(json.dumps(summarize(), indent=2))
