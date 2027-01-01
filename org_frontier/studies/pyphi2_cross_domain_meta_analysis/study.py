#!/usr/bin/env python3
"""Cross-Domain Governance Meta-Analysis across 24 PyPhi 2.0 Studies.

Programmatically reads the verified results/summary.json files of 24 distinct
institutional governance domains studied on PR #187 (IIT_4_0_2026) and computes
exact cross-domain aggregate statistics:
  - Fraction of domains with exact phi_s = 0 under coercive / one-way capture
  - Fraction of domains with controller-only / non-worker-inclusive macro capture
  - Median and mean phi_s lift of reciprocal/deliberative co-governance over
    nominal/consultative/weak-override regimes at n = 6 and n = 20
  - d = 1 dissent survival rate across coercive vs nominal/conformist vs deliberative regimes
"""

from __future__ import annotations

import json
import statistics
import sys
from pathlib import Path
from typing import Any

STUDIES_ROOT = Path(__file__).resolve().parent.parent

# Exact mapping of 24 governance domains -> (study_dir, coercive_id, nominal_or_conformist_id, deliberative_id)
DOMAIN_SPECS: list[tuple[str, str, str | float, str | float | None, str | float]] = [
    ("Four-Mode Cooptation (Mobius)", "pyphi2_cooptation_four_modes_mobius", "pure_threat", "pure_inspiration", "pure_reason"),
    ("Gig Platform Management", "pyphi2_algorithmic_management_gig_platform", "opaque_deactivation_lock_in", "algorithmic_transparency_appeal", "cooperative_cogoverned_dispatch"),
    ("Supply Chain Procurement", "pyphi2_supply_chain_algorithmic_procurement", "monopsony_squeeze", "collaborative_visibility", "cooperative_risk_sharing"),
    ("Clinical AI Triage", "pyphi2_healthcare_clinical_ai_triage", "automated_prior_auth_lockin", "alert_fatigue_friction_override", "shared_clinical_cogovernance"),
    ("Financial Clearinghouse", "pyphi2_financial_clearinghouse_contagion", "opaque_margin_cascade", "circuit_breaker_decoupled", "multilateral_risk_clearing"),
    ("Recommender Ranking", "pyphi2_recommender_bridging_ranking", "engagement_echo_chamber", "chronological_unamplified", "bridging_based_ranking"),
    ("Content Moderation & Appeals", "pyphi2_content_moderation_appeal_governance", "opaque_shadowbanning", "rubber_stamp_appeal_bot", "deliberative_community_notes"),
    ("Credit Scoring & Recourse", "pyphi2_credit_scoring_algorithmic_recourse", "blackbox_redlining", "explanation_without_recourse", "binding_contestation_retraining"),
    ("OSS Maintainer Bus-Factor", "pyphi2_oss_maintainer_bus_factor", "corporate_captured_oss", "bdfl_bottleneck", "federated_rfc_governance"),
    ("Academic Peer Review", "pyphi2_academic_peer_review_governance", "closed_editorial_gatekeeping", "blind_review_with_rebuttal", "open_living_benchmark_review"),
    ("Smart City Governance", "pyphi2_smart_city_participatory_governance", "technocratic_sensor_control", "consultative_public_comment", "participatory_budgeting_binding"),
    ("AI Human Oversight (HITL)", "pyphi2_ai_human_oversight_delegation", 0.0, 0.5, 1.0),
    ("Whistleblower Protection", "pyphi2_whistleblower_protection_threshold", 0.0, 0.5, 1.0),
    ("Antitrust Breakup vs Interop", "pyphi2_platform_regulation_antitrust_split", "monopoly_capture", "horizontal_breakup", "fiduciary_board_cogovernance"),
    ("Algorithmic Collusion Cartel", "pyphi2_algorithmic_collusion_cartel", "tacit_algo_collusion", "competitive_independent", "consumer_responsive_co_market"),
    ("Federalism & Subsidiarity", "pyphi2_federalism_subsidiarity_complexes", "unitary_centralized", "subsidiarity_federalism", "cross_cutting_mobius_federation"),
    ("Liquid Democracy Delegation", "pyphi2_liquid_democracy_delegation", "super_delegate_capture", "competing_delegates_with_recall", "direct_deliberative"),
    ("Multi-Agent LLM Teams", "pyphi2_llm_multiagent_orchestration", "one_way_fanout_orchestrator", "orchestrator_plus_critic_loop", "mobius_heterarchical_team"),
    ("Adaptive AI Tutoring", "pyphi2_adaptive_ai_tutoring_governance", "automated_drill_lms", "instructor_dashboard_only", "socratic_adaptive_colearning"),
    ("DAO Plutocracy vs Bicameral", "pyphi2_dao_plutocracy_vs_bicameral", "whale_token_plutocracy", "passive_snapshot_signaling", "bicameral_quadratic_crosscheck"),
    ("Smart Grid Demand Response", "pyphi2_smart_grid_demand_response", "unilateral_load_shedding", "price_broadcast_only", "transactive_microgrid_cogov"),
    ("Workplace Bossware vs Autonomy", "pyphi2_workplace_bossware_vs_autonomy", "invasive_bossware_lockin", "kpi_dashboard_management", "codetermined_autonomous_team"),
    ("Information Cascade Herding", "pyphi2_information_cascade_herding", "sequential_herding_cascade", "conformist_majority_pool", "deliberative_signal_crosscheck"),
    ("Regulatory Capture (Revolving Door)", "pyphi2_regulatory_capture_revolving_door", 1.0, 0.5, 0.0),
]

def _get_row_id(row: dict[str, Any]) -> Any:
    for k in ("mode", "regime", "model", "remedy", "arch", "architecture", "pattern", "alpha_human", "p_protect", "r_capture"):
        if k in row:
            return row[k]
    return None


def _extract_n6_metrics(row: dict[str, Any]) -> dict[str, Any]:
    # Schema 1: formalisms -> IIT_4_0_2026
    if "formalisms" in row and "IIT_4_0_2026" in row["formalisms"]:
        f26 = row["formalisms"]["IIT_4_0_2026"]
        phi_d0 = float(f26.get("phi_d0", f26.get("phi_all1", 0.0)))
        phi_d1 = float(f26.get("phi_d1", f26.get("phi_d1_worker", f26.get("phi_bus_factor_1", 0.0))))
        mac = f26.get("macro", {})
        unifies = bool(mac.get("unifies_all_tiers", False))
        # Controller-only / excludes lower tier
        ctrl_only = any(bool(mac.get(k, False)) for k in mac if k.endswith("_only") or k.startswith("excludes_")) or (not unifies)
        ac_obj = row.get("actual_causation", {})
        ac_asym = float(ac_obj.get("asymmetry_index", ac_obj.get("ac_asymmetry_index", ac_obj.get("asymmetry", 0.0))))
        return {"phi_d0": phi_d0, "phi_d1": phi_d1, "macro_excludes_lower": ctrl_only, "macro_unifies": unifies, "ac_asymmetry": ac_asym}

    # Schema 2: iit4_2026
    if "iit4_2026" in row:
        f26 = row["iit4_2026"]
        phi_d0 = float(f26.get("phi_all1", f26.get("phi_d0", 0.0)))
        d1_keys = [k for k in f26 if k.startswith("phi_d1")]
        phi_d1 = float(f26[d1_keys[0]]) if d1_keys else 0.0
        unifies = bool(f26.get("macro_unifies_all_tiers", False))
        ctrl_only = any(bool(f26.get(k, False)) for k in f26 if k.startswith("macro_") and k.endswith("_only")) or (not unifies)
        ac_asym = float(row.get("ac_asymmetry_index", 0.0))
        return {"phi_d0": phi_d0, "phi_d1": phi_d1, "macro_excludes_lower": ctrl_only, "macro_unifies": unifies, "ac_asymmetry": ac_asym}

    # Schema 3: IIT_4_0_2026 directly (federalism / liquid democracy)
    if "IIT_4_0_2026" in row:
        f26 = row["IIT_4_0_2026"]
        phi_d0 = float(f26.get("phi_d0", f26.get("phi_s_d0", 0.0)))
        phi_d1 = float(f26.get("phi_d1", f26.get("phi_s_d1", 0.0)))
        if "macro_delegates_only" in row:
            ctrl_only = bool(row["macro_delegates_only"])
            unifies = bool(row.get("macro_covers_voters", False))
        else:
            mw = row.get("macro_winner", {})
            units = mw.get("units", [])
            unifies = (len(units) == 6)
            ctrl_only = not unifies
        ac_asym = float(row.get("ac_asymmetry", 0.0))
        return {"phi_d0": phi_d0, "phi_d1": phi_d1, "macro_excludes_lower": ctrl_only, "macro_unifies": unifies, "ac_asymmetry": ac_asym}

    # Schema 4: cooptation_four_modes_mobius
    phi_d0 = float(row.get("phi_2026_all1", 0.0))
    phi_d1 = float(row.get("phi_2026_d1", 0.0))
    unifies = bool(row.get("macro_unifies_all_tiers", False))
    ctrl_only = bool(row.get("macro_controller_only", not unifies))
    ac_asym = float(row.get("ac_asymmetry_index", 0.0))
    return {"phi_d0": phi_d0, "phi_d1": phi_d1, "macro_excludes_lower": ctrl_only, "macro_unifies": unifies, "ac_asymmetry": ac_asym}


def _find_n6_list(data: dict[str, Any]) -> list[dict[str, Any]]:
    for k in (
        "part_a_n6_exact", "n6_exact", "part_a_n6_regimes", "part_a_n6_models",
        "part_a_n6_remedies", "part_a_n6_modes", "part_a_n6_oversight_sweep",
        "part_a_n6_sweep", "n6_rows", "part_a_n6",
    ):
        if k in data and isinstance(data[k], list):
            return data[k]
    raise KeyError(list(data.keys()))


def _find_large_list(data: dict[str, Any]) -> list[dict[str, Any]]:
    for k in ("part_b_large_n_scaling", "large_n_scaling", "large_rows", "part_b_large_n"):
        if k in data and isinstance(data[k], list):
            return data[k]
    return []


def _match_id(val: Any, target: Any) -> bool:
    if val == target:
        return True
    if isinstance(val, str) and isinstance(target, str):
        # e.g., pure_threat -> threat in large_n
        return target.replace("pure_", "") == val or val.replace("pure_", "") == target
    if isinstance(val, (int, float)) and isinstance(target, (int, float)):
        return abs(float(val) - float(target)) < 1e-6
    return False


def _extract_large_n20(large_rows: list[dict[str, Any]], target: Any) -> dict[str, float] | None:
    cand = [r for r in large_rows if r.get("n") == 20 and _match_id(_get_row_id(r), target)]
    if not cand:
        # Fallback to largest n <= 20 (e.g., n = 18 or 16)
        ns = sorted({r.get("n", 0) for r in large_rows if _match_id(_get_row_id(r), target)})
        if not ns:
            return None
        best_n = ns[-1]
        cand = [r for r in large_rows if r.get("n") == best_n and _match_id(_get_row_id(r), target)]
    r = cand[0]
    phi_d0 = float(r.get("phi_d0", r.get("phi_all1", r.get("phi_s_d0", r.get("phi_s", 0.0)))))
    d1_keys = [k for k in r if k.startswith("phi_d1") or k == "phi_s_d1" or k == "phi_bus_factor_1_surviving"]
    phi_d1 = float(r[d1_keys[0]]) if d1_keys else 0.0
    return {"n": int(r["n"]), "phi_d0": phi_d0, "phi_d1": phi_d1}


def run() -> dict[str, Any]:
    domain_records: list[dict[str, Any]] = []

    for domain_name, study_dir, coerc_id, nom_id, delib_id in DOMAIN_SPECS:
        p = STUDIES_ROOT / study_dir / "results" / "summary.json"
        data = json.loads(p.read_text())
        n6_list = _find_n6_list(data)
        large_list = _find_large_list(data)

        def pick(tid: Any) -> dict[str, Any] | None:
            for r in n6_list:
                if _match_id(_get_row_id(r), tid):
                    return _extract_n6_metrics(r)
            return None

        c_m = pick(coerc_id)
        n_m = pick(nom_id) if nom_id is not None else None
        d_m = pick(delib_id)
        assert c_m is not None and d_m is not None, f"Missing rows in {study_dir}: {coerc_id}, {delib_id}"

        c_l = _extract_large_n20(large_list, coerc_id)
        n_l = _extract_large_n20(large_list, nom_id) if nom_id is not None else None
        d_l = _extract_large_n20(large_list, delib_id)

        domain_records.append({
            "domain": domain_name,
            "study": study_dir,
            "coercive_id": coerc_id,
            "nominal_id": nom_id,
            "deliberative_id": delib_id,
            "n6_coercive": c_m,
            "n6_nominal": n_m,
            "n6_deliberative": d_m,
            "large_coercive": c_l,
            "large_nominal": n_l,
            "large_deliberative": d_l,
        })

    n_domains = len(domain_records)
    coerc_zero_phi = sum(1 for r in domain_records if r["n6_coercive"]["phi_d0"] == 0.0)
    coerc_macro_excl = sum(1 for r in domain_records if r["n6_coercive"]["macro_excludes_lower"])
    delib_pos_d0 = sum(1 for r in domain_records if r["n6_deliberative"]["phi_d0"] > 0.0)

    # Dissent (d=1) survival across regimes at n=6
    coerc_d1_pos = sum(1 for r in domain_records if r["n6_coercive"]["phi_d1"] > 0.0)
    nom_rows = [r for r in domain_records if r["n6_nominal"] is not None]
    nom_d1_pos = sum(1 for r in nom_rows if r["n6_nominal"]["phi_d1"] > 0.0)
    delib_d1_pos = sum(1 for r in domain_records if r["n6_deliberative"]["phi_d1"] > 0.0)

    # n=6 phi_s lift of deliberative over nominal/consultative
    n6_lifts = [
        r["n6_deliberative"]["phi_d0"] - r["n6_nominal"]["phi_d0"]
        for r in nom_rows
    ]
    n6_nom_zero = sum(1 for r in nom_rows if r["n6_nominal"]["phi_d0"] == 0.0)
    n6_ratios = [
        r["n6_deliberative"]["phi_d0"] / r["n6_nominal"]["phi_d0"]
        for r in nom_rows if r["n6_nominal"]["phi_d0"] > 0.0
    ]

    # Large-n (n=20) statistics
    large_delib_rows = [r for r in domain_records if r["large_deliberative"] is not None]
    large_coerc_rows = [r for r in domain_records if r["large_coercive"] is not None]
    large_nom_rows = [r for r in domain_records if r["large_nominal"] is not None and r["large_deliberative"] is not None]

    large_coerc_zero = sum(1 for r in large_coerc_rows if r["large_coercive"]["phi_d0"] == 0.0)
    large_delib_pos = sum(1 for r in large_delib_rows if r["large_deliberative"]["phi_d0"] > 0.0)
    large_delib_d1_pos = sum(1 for r in large_delib_rows if r["large_deliberative"]["phi_d1"] > 0.0)
    large_lifts = [
        r["large_deliberative"]["phi_d0"] - r["large_nominal"]["phi_d0"]
        for r in large_nom_rows
    ]

    headlines = {
        "n_domains": n_domains,
        "n6_coercive_zero_phi_count": coerc_zero_phi,
        "n6_coercive_zero_phi_rate": round(coerc_zero_phi / n_domains, 4),
        "n6_coercive_macro_excludes_lower_count": coerc_macro_excl,
        "n6_coercive_macro_excludes_lower_rate": round(coerc_macro_excl / n_domains, 4),
        "n6_deliberative_positive_d0_count": delib_pos_d0,
        "n6_deliberative_positive_d0_rate": round(delib_pos_d0 / n_domains, 4),
        "n6_nominal_zero_phi_count": n6_nom_zero,
        "n6_delib_minus_nominal_mean_lift": round(statistics.mean(n6_lifts), 6),
        "n6_delib_minus_nominal_median_lift": round(statistics.median(n6_lifts), 6),
        "n6_delib_over_nominal_median_ratio_when_pos": round(statistics.median(n6_ratios), 4) if n6_ratios else None,
        "n6_d1_survival_rates": {
            "coercive": round(coerc_d1_pos / n_domains, 4),
            "nominal_or_conformist": round(nom_d1_pos / len(nom_rows), 4),
            "deliberative": round(delib_d1_pos / n_domains, 4),
        },
        "large_n_domains_covered": len(large_delib_rows),
        "large_n_coercive_zero_rate": round(large_coerc_zero / len(large_coerc_rows), 4) if large_coerc_rows else None,
        "large_n_deliberative_positive_rate": round(large_delib_pos / len(large_delib_rows), 4) if large_delib_rows else None,
        "large_n_deliberative_d1_survival_rate": round(large_delib_d1_pos / len(large_delib_rows), 4) if large_delib_rows else None,
        "large_n_delib_minus_nominal_mean_lift": round(statistics.mean(large_lifts), 6) if large_lifts else None,
        "large_n_delib_minus_nominal_median_lift": round(statistics.median(large_lifts), 6) if large_lifts else None,
    }

    return {
        "study": "pyphi2_cross_domain_meta_analysis",
        "formalism": "IIT_4_0_2026",
        "headlines": headlines,
        "domains": domain_records,
    }


def main() -> int:
    out_dir = Path(__file__).resolve().parent / "results"
    out_dir.mkdir(parents=True, exist_ok=True)
    res = run()
    out_path = out_dir / "summary.json"
    out_path.write_text(json.dumps(res, indent=2) + "\n")
    print(json.dumps(res["headlines"], indent=2))
    print(f"Wrote {out_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
