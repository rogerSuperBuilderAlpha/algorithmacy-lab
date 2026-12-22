"""Verify and summarize triadic mediation noise, separation, actual causation, and relational crossover artifacts."""
from __future__ import annotations

import json
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
RESULTS = HERE / "results"


def load_artifact() -> dict:
    return json.loads((RESULTS / "triadic_mediation_noise_and_causation_summary.json").read_text(encoding="utf-8"))


def summarize() -> dict:
    d = load_artifact()
    return {
        "asymmetric_max_ratio": d["asymmetric_mediator_noise_fingerprint"]["max_mediator_amplification_ratio"],
        "stationary_rho_2023_2026_active18": d["stationary_3era_resolution"]["stationary_rho_2023_vs_2026_active18"],
        "o1_over_eps_ratio_0005": d["o1_over_eps_mediation_separation"]["ats_over_gig_2026"]["0.005"],
        "actual_causation_rho_all25": d["actual_causation_orthogonality"]["rho_sum_alpha_vs_phi_s_2026_all25"],
        "big_phi_rho_all25": d["stationary_big_phi_25forms"]["rho_big_phi_vs_phi_s_2026_all25"],
        "ats_R_share": d["stationary_big_phi_25forms"]["ats_triad_mediator"]["R_share"],
        "kS4_lossless_R_share": d["mediator_bandwidth_relational_crossover_n3"]["kS_4_lossless"]["R_share"],
    }


if __name__ == "__main__":
    print(json.dumps(summarize(), indent=2))
