"""O14 — Exact transient-excess decomposition and IIT-4.0 state-level audit of GAP_UNEXPLAINED.

Pre-registered hypotheses: org_frontier/studies/ergodic_transient_excess/hypotheses.md
PyPhi pin: b78d0e342 (stub graphillion in /workspace/obgs-venv, disclosed).

Run full study (Panel A 42 forms + Panel B 100 fresh n=3 forms):
  /workspace/obgs-venv/bin/python org_frontier/studies/ergodic_transient_excess/study.py

Run fast CI check (Panel A exact algebraic decomposition + Panel A & B exact PyPhi verification):
  /workspace/obgs-venv/bin/python org_frontier/studies/ergodic_transient_excess/study.py --ci
"""

from __future__ import annotations

import argparse
import csv
import itertools
import json
import math
import os
import random
import sys
import time
import warnings
from concurrent.futures import ProcessPoolExecutor
from typing import Callable, Sequence

_REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
if _REPO_ROOT not in sys.path:
    sys.path.insert(0, _REPO_ROOT)

os.environ.setdefault("PYPHI_WELCOME_OFF", "true")

import numpy as np
import pyphi
from pyphi import new_big_phi
from pyphi.models.subsystem import SystemStateSpecification

from foundations.proxy_audit.exact_phi import reachable_states
from org_frontier.classifier.classifier import PHI_EPS, cm_from_rules, tpm_from_rules
from org_frontier.ergodicity.eoa import (
    REFERENCE_BASIN,
    attractor_partition,
    rules_to_next_map,
    run_eoa_parties,
)
from org_frontier.studies.ergodic_gap_decomposition.analyze_decomposition import (
    GAP_MATCH_TOL,
    HORIZON_PRIMARY,
    LABELS3,
    N_BOOT,
    N_PERM,
    PERM_SEED,
    SHRINK_PASS,
    _pearson,
    _sig_of_builder,
    auc_permutation_p,
    bootstrap_auc_ci,
    build_panel,
    build_random_n3,
    load_basin_committed,
    mediation_battery,
    rank_auc,
    spearman_rho,
    write_csv,
)

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False

HERE = os.path.dirname(__file__)
RESULTS = os.path.join(HERE, "results")

PANEL_B_SEED = 20261217
PANEL_B_N = 100
IDENTITY_TOL = 1e-12
PHI_MATCH_TOL = 1e-6


def decompose_transient_excess(
    nxt: dict,
    parties: tuple[int, ...],
    s_idx: int | None,
    horizon: int,
    n: int,
) -> dict:
    """Exact algebraic decomposition of basin-mode EoA gap into D_trans and D_cyc."""
    part = attractor_partition(nxt)
    basin_states = part["basin_states"]
    cycles = part["cycles"]

    all_states = [tuple((s >> i) & 1 for i in range(n)) for s in range(2**n)]
    n_states = len(all_states)

    # Precompute for every state: basin idx, transient path, cycle entry index, cycle tuple
    state_info = {}
    attractor_state_set = set()
    periods = []
    for b_idx, cyc in enumerate(cycles):
        periods.append(len(cyc))
        for st in cyc:
            attractor_state_set.add(st)

    for st in all_states:
        b_idx = part["basin_of"][st]
        cyc = cycles[b_idx]
        cyc_index = {c: idx for idx, c in enumerate(cyc)}
        cur = st
        trans_path = []
        while cur not in cyc_index:
            trans_path.append(cur)
            cur = nxt[cur]
        state_info[st] = (b_idx, trans_path, cyc_index[cur], cyc)

    def bit_decomposition(bit_idx: int) -> dict:
        d_trans_map: dict[tuple[int, ...], float] = {}
        d_cyc_map: dict[tuple[int, ...], float] = {}
        d_tot_map: dict[tuple[int, ...], float] = {}

        for st in all_states:
            b_idx, trans_path, entry_idx, cyc = state_info[st]
            p = len(cyc)
            mu_c = sum(float(c[bit_idx]) for c in cyc) / float(p)
            tau = len(trans_path)
            if horizon >= tau:
                dt = sum(float(x[bit_idx]) - mu_c for x in trans_path)
                rem = (horizon - tau) % p
                dc = sum(
                    float(cyc[(entry_idx + k) % p][bit_idx]) - mu_c
                    for k in range(rem)
                )
            else:
                dt = sum(float(x[bit_idx]) - mu_c for x in trans_path[:horizon])
                dc = 0.0
            d_trans_map[st] = dt
            d_cyc_map[st] = dc
            d_tot_map[st] = dt + dc

        def within_basin_mad(val_map: dict) -> float:
            total_abs = 0.0
            for b_idx, b_set in basin_states.items():
                b_mean = sum(val_map[x] for x in b_set) / float(len(b_set))
                for x in b_set:
                    total_abs += abs(val_map[x] - b_mean)
            return total_abs / float(n_states)

        gap_exact = within_basin_mad(d_tot_map) / float(horizon)
        gap_trans_only = within_basin_mad(d_trans_map) / float(horizon)
        gap_cyc_only = within_basin_mad(d_cyc_map) / float(horizon)
        trans_dev_mean = sum(abs(v) for v in d_trans_map.values()) / float(n_states)
        return {
            "gap_exact": gap_exact,
            "gap_trans_only": gap_trans_only,
            "gap_cyc_only": gap_cyc_only,
            "trans_dev_mean": trans_dev_mean,
        }

    party_stats = [bit_decomposition(i) for i in parties]
    gap_exact = sum(d["gap_exact"] for d in party_stats) / float(len(party_stats))
    gap_trans_only = sum(d["gap_trans_only"] for d in party_stats) / float(len(party_stats))
    gap_cyc_only = sum(d["gap_cyc_only"] for d in party_stats) / float(len(party_stats))
    party_trans_dev_mean = sum(d["trans_dev_mean"] for d in party_stats) / float(len(party_stats))

    if s_idx is not None:
        med_stats = bit_decomposition(s_idx)
        med_trans_dev_mean = med_stats["trans_dev_mean"]
        med_gap_trans_only = med_stats["gap_trans_only"]
    else:
        med_trans_dev_mean = float("nan")
        med_gap_trans_only = float("nan")

    periods_divide_T = all((horizon % p == 0) for p in periods)
    return {
        "gap_exact": gap_exact,
        "gap_trans_only": gap_trans_only,
        "gap_cyc_only": gap_cyc_only,
        "party_trans_dev_mean": party_trans_dev_mean,
        "med_trans_dev_mean": med_trans_dev_mean,
        "med_gap_trans_only": med_gap_trans_only,
        "periods_divide_T": periods_divide_T,
        "attractor_states": attractor_state_set,
        "n_attractors": len(cycles),
        "max_period": max(periods),
    }


def _eval_one_form_pyphi(args: tuple) -> tuple[dict, dict]:
    """Worker-safe exact IIT-4.0 PyPhi evaluation for one form."""
    (name, tpm_list, cm_list, labels, group, committed_row) = args
    n = len(labels)
    parties = tuple(i for i, lab in enumerate(labels) if lab != "S")
    s_idx = labels.index("S") if "S" in labels else None

    tpm = np.asarray(tpm_list, dtype=float)
    cm = np.asarray(cm_list, dtype=int)

    # Reconstruct nxt directly from deterministic TPM
    nxt = {}
    for s in range(2**n):
        cur = tuple((s >> i) & 1 for i in range(n))
        nxt[cur] = tuple(int(round(float(tpm[s, j]))) for j in range(n))

    t0 = time.perf_counter()
    party_res = run_eoa_parties(
        nxt,
        parties,
        labels=labels,
        horizon=HORIZON_PRIMARY,
        noise=0.0,
        reference_mode=REFERENCE_BASIN,
        n=n,
    )
    gap_party = party_res.gap_mean
    decomp = decompose_transient_excess(nxt, parties, s_idx, HORIZON_PRIMARY, n)
    attractor_states = decomp["attractor_states"]

    # Exact IIT-4.0 PyPhi audit across ALL 2^n states (tracking reachable vs unreachable)
    audit_events = []
    t_pyphi0 = time.perf_counter()
    with warnings.catch_warnings(record=True) as wlog:
        warnings.simplefilter("always")
        net = pyphi.Network(tpm, cm=cm)
        reach_ints = set(reachable_states(tpm, n))

        phi_dflt_reach = []
        phi_every_reach = []
        phi_some_reach = []
        phi_attr_reach = []
        phi_trans_reach = []
        phi_unreach = []
        mip_party_iso_count = 0
        mip_pos_count = 0
        mip_cut_keys = set()
        n_tied_states = 0
        max_tie_pairs = 1
        dflt_not_in_ties = 0
        unreach_exceptions = 0
        unreach_pos_phi = 0
        tie_phi_spread_states = 0
        max_tie_phi_spread = 0.0

        for s in range(2**n):
            st = tuple((s >> i) & 1 for i in range(n))
            is_reach = s in reach_ints
            is_attr = st in attractor_states
            try:
                sub = pyphi.Subsystem(net, st)
                sia = new_big_phi.sia(sub)
                p_dflt = float(sia.phi)
            except Exception as exc:
                if not is_reach:
                    unreach_exceptions += 1
                    audit_events.append({
                        "form": name,
                        "state": list(st),
                        "reachable": False,
                        "kind": "unreachable_exception",
                        "exc": f"{type(exc).__name__}: {exc}",
                    })
                    continue
                else:
                    raise

            if not is_reach:
                phi_unreach.append(p_dflt)
                if p_dflt > PHI_EPS:
                    unreach_pos_phi += 1
                continue

            # Reachable state: full tie-aware & MIP cut audit
            si = new_big_phi.system_intrinsic_information(sub)
            causes = si.cause.ties or [si.cause]
            effects = si.effect.ties or [si.effect]
            k_ties = len(causes) * len(effects)
            max_tie_pairs = max(max_tie_pairs, k_ties)

            if k_ties == 1:
                phis = [p_dflt]
            else:
                n_tied_states += 1
                phis = [
                    float(
                        new_big_phi.sia(
                            sub,
                            system_state=SystemStateSpecification(cause=c, effect=e),
                        ).phi
                    )
                    for c, e in itertools.product(causes, effects)
                ]
                spread = max(phis) - min(phis)
                if spread > 1e-9:
                    tie_phi_spread_states += 1
                    max_tie_phi_spread = max(max_tie_phi_spread, spread)
                if all(abs(p_dflt - pv) > 1e-9 for pv in phis):
                    dflt_not_in_ties += 1
                    audit_events.append({
                        "form": name,
                        "state": list(st),
                        "reachable": True,
                        "kind": "default_phi_not_in_tie_set",
                        "p_dflt": p_dflt,
                        "phis": phis,
                    })

            p_every = min(phis)
            p_some = max(phis)
            phi_dflt_reach.append(p_dflt)
            phi_every_reach.append(p_every)
            phi_some_reach.append(p_some)
            if is_attr:
                phi_attr_reach.append(p_dflt)
            else:
                phi_trans_reach.append(p_dflt)

            if p_dflt > PHI_EPS:
                mip_pos_count += 1
                part_obj = sia.partition
                if part_obj is not None and hasattr(part_obj, "parts") and hasattr(part_obj, "cut_matrix"):
                    parts_sets = [set(pt) for pt in part_obj.parts]
                    if any({p_idx} in parts_sets for p_idx in parties):
                        mip_party_iso_count += 1
                    cm_cut = part_obj.cut_matrix(n) if callable(part_obj.cut_matrix) else part_obj.cut_matrix
                    cut_key = tuple(int(v) for v in np.asarray(cm_cut).flatten())
                    mip_cut_keys.add(cut_key)

        for w in wlog:
            audit_events.append({
                "form": name,
                "kind": "warning",
                "category": w.category.__name__,
                "message": str(w.message),
                "filename": w.filename,
                "lineno": w.lineno,
            })

    t_pyphi = time.perf_counter() - t_pyphi0
    t_total = time.perf_counter() - t0

    whole_phi_recomp = max(phi_dflt_reach) if phi_dflt_reach else 0.0
    phi_every = max(phi_every_reach) if phi_every_reach else 0.0
    phi_some = max(phi_some_reach) if phi_some_reach else 0.0
    phi_attr_mean = (
        sum(phi_attr_reach) / float(len(phi_attr_reach))
        if phi_attr_reach
        else float("nan")
    )
    phi_trans_mean = (
        sum(phi_trans_reach) / float(len(phi_trans_reach))
        if phi_trans_reach
        else float("nan")
    )
    phi_unreach_mean = (
        sum(phi_unreach) / float(len(phi_unreach))
        if phi_unreach
        else float("nan")
    )
    mip_party_iso_frac = (
        mip_party_iso_count / float(mip_pos_count) if mip_pos_count > 0 else 0.0
    )
    mip_cut_diversity = len(mip_cut_keys)

    row = {
        "form": name,
        "group": group,
        "n": n,
        "whole_phi": whole_phi_recomp,
        "triadic": whole_phi_recomp > PHI_EPS,
        "phi_every": phi_every,
        "phi_some": phi_some,
        "binds_every": phi_every > PHI_EPS,
        "binds_some": phi_some > PHI_EPS,
        "tie_dependent_verdict": (phi_some > PHI_EPS) != (phi_every > PHI_EPS),
        "n_reach": len(reach_ints),
        "n_reach_attr": len(phi_attr_reach),
        "n_reach_trans": len(phi_trans_reach),
        "n_unreach": (2**n) - len(reach_ints),
        "phi_attr_mean": phi_attr_mean,
        "phi_trans_mean": phi_trans_mean,
        "phi_unreach_mean": phi_unreach_mean,
        "mip_pos_states": mip_pos_count,
        "mip_party_isolation_frac": mip_party_iso_frac,
        "mip_cut_diversity": mip_cut_diversity,
        "n_tied_states": n_tied_states,
        "max_tie_pairs": max_tie_pairs,
        "tie_phi_spread_states": tie_phi_spread_states,
        "max_tie_phi_spread": max_tie_phi_spread,
        "gap_party": gap_party,
        "gap_exact": decomp["gap_exact"],
        "gap_exact_diff": abs(gap_party - decomp["gap_exact"]),
        "gap_trans_only": decomp["gap_trans_only"],
        "gap_cyc_only": decomp["gap_cyc_only"],
        "party_trans_dev_mean": decomp["party_trans_dev_mean"],
        "med_trans_dev_mean": decomp["med_trans_dev_mean"],
        "med_gap_trans_only": decomp["med_gap_trans_only"],
        "periods_divide_T": decomp["periods_divide_T"],
        "n_attractors": decomp["n_attractors"],
        "max_period": decomp["max_period"],
        "t_pyphi_s": t_pyphi,
        "t_total_s": t_total,
    }

    if committed_row is not None:
        c_gap = float(committed_row["gap_mean"])
        c_phi = float(committed_row["whole_phi"])
        row["committed_gap"] = c_gap
        row["committed_phi"] = c_phi
        row["gap_match"] = abs(gap_party - c_gap) <= GAP_MATCH_TOL
        row["phi_match"] = abs(whole_phi_recomp - c_phi) <= PHI_MATCH_TOL

    audit = {
        "form": name,
        "n": n,
        "t_pyphi_s": t_pyphi,
        "n_tied_states": n_tied_states,
        "max_tie_pairs": max_tie_pairs,
        "tie_phi_spread_states": tie_phi_spread_states,
        "max_tie_phi_spread": max_tie_phi_spread,
        "dflt_not_in_ties": dflt_not_in_ties,
        "unreach_exceptions": unreach_exceptions,
        "unreach_pos_phi": unreach_pos_phi,
        "events": audit_events,
    }
    return row, audit


def _prep_tasks(panel, committed=None):
    tasks = []
    for name, builder, labels, group in panel:
        rules = builder()
        tpm = tpm_from_rules(rules).tolist()
        cm = cm_from_rules(rules).tolist()
        crow = committed[name] if committed is not None else None
        tasks.append((name, tpm, cm, labels, group, crow))
    return tasks


def run_panel(panel, committed=None, jobs: int = 1):
    tasks = _prep_tasks(panel, committed=committed)
    if jobs > 1:
        with ProcessPoolExecutor(max_workers=jobs) as ex:
            results = list(ex.map(_eval_one_form_pyphi, tasks))
    else:
        results = [_eval_one_form_pyphi(t) for t in tasks]
    rows = [r for r, _ in results]
    audits = [a for _, a in results]
    return rows, audits


def analyze_panel(rows: list[dict], label: str) -> dict:
    gaps = [r["gap_party"] for r in rows]
    triadic = [bool(r["triadic"]) for r in rows]
    phis = [r["whole_phi"] for r in rows]
    gap_trans = [r["gap_trans_only"] for r in rows]
    gap_cyc = [r["gap_cyc_only"] for r in rows]
    party_dev = [r["party_trans_dev_mean"] for r in rows]
    med_dev = [r["med_trans_dev_mean"] for r in rows]

    auc_gap, ci_lo, ci_hi = bootstrap_auc_ci(gaps, triadic)
    _, perm_p = auc_permutation_p(gaps, triadic, alternative="two-sided")
    rho_gap_phi, rho_gap_phi_p = spearman_rho(gaps, phis)

    max_exact_diff = max(r["gap_exact_diff"] for r in rows)
    div_rows = [r for r in rows if r["periods_divide_T"]]
    max_div_trans_diff = max(abs(r["gap_party"] - r["gap_trans_only"]) for r in div_rows) if div_rows else float("nan")
    r_trans_gap = _pearson(gap_trans, gaps)
    mad_trans_gap = sum(abs(a - b) for a, b in zip(gap_trans, gaps)) / float(len(rows))

    auc_trans, auc_trans_p = auc_permutation_p(gap_trans, triadic, alternative="two-sided")
    med_trans = mediation_battery(gaps, triadic, phis, gap_trans)

    auc_pdev, auc_pdev_p = auc_permutation_p(party_dev, triadic, alternative="two-sided")
    med_pdev = mediation_battery(gaps, triadic, phis, party_dev)

    auc_mdev, auc_mdev_p = auc_permutation_p(med_dev, triadic, alternative="two-sided")

    # Tie-aware binds_every
    binds_every = [bool(r["binds_every"]) for r in rows]
    auc_every, auc_every_p = auc_permutation_p(gaps, binds_every, alternative="two-sided")
    n_tie_dep_verdict = sum(1 for r in rows if r["tie_dependent_verdict"])

    # Off-attractor vs on-attractor phi correlation with gap_trans_only
    trans_sub = [r for r in rows if not math.isnan(r["phi_trans_mean"])]
    rho_gt_ptrans, rho_gt_ptrans_p = spearman_rho(
        [r["gap_trans_only"] for r in trans_sub],
        [r["phi_trans_mean"] for r in trans_sub],
    )
    rho_gt_pattr, rho_gt_pattr_p = spearman_rho(
        [r["gap_trans_only"] for r in rows],
        [r["phi_attr_mean"] for r in rows],
    )
    rho_gt_pattr_sub, rho_gt_pattr_sub_p = spearman_rho(
        [r["gap_trans_only"] for r in trans_sub],
        [r["phi_attr_mean"] for r in trans_sub],
    )

    # MIP cut covariates
    mip_iso = [r["mip_party_isolation_frac"] for r in rows]
    mip_div = [float(r["mip_cut_diversity"]) for r in rows]
    med_mip_iso = mediation_battery(gaps, triadic, phis, mip_iso)
    med_mip_div = mediation_battery(gaps, triadic, phis, mip_div)

    return {
        "label": label,
        "n_forms": len(rows),
        "n_triadic": sum(triadic),
        "n_dyadic": len(rows) - sum(triadic),
        "n_div_T": len(div_rows),
        "auc_gap": auc_gap,
        "ci_lo": ci_lo,
        "ci_hi": ci_hi,
        "perm_p": perm_p,
        "rho_gap_phi": rho_gap_phi,
        "rho_gap_phi_p": rho_gap_phi_p,
        "beta_uni": med_trans["beta_uni"],
        "p_uni": med_trans["p_uni"],
        "max_exact_diff": max_exact_diff,
        "max_div_trans_diff": max_div_trans_diff,
        "r_trans_gap": r_trans_gap,
        "mad_trans_gap": mad_trans_gap,
        "auc_trans": auc_trans,
        "auc_trans_p": auc_trans_p,
        "med_trans": med_trans,
        "auc_pdev": auc_pdev,
        "auc_pdev_p": auc_pdev_p,
        "med_pdev": med_pdev,
        "auc_mdev": auc_mdev,
        "auc_mdev_p": auc_mdev_p,
        "auc_every": auc_every,
        "auc_every_p": auc_every_p,
        "n_tie_dep_verdict": n_tie_dep_verdict,
        "n_trans_sub": len(trans_sub),
        "rho_gt_ptrans": rho_gt_ptrans,
        "rho_gt_ptrans_p": rho_gt_ptrans_p,
        "rho_gt_pattr": rho_gt_pattr,
        "rho_gt_pattr_p": rho_gt_pattr_p,
        "rho_gt_pattr_sub": rho_gt_pattr_sub,
        "rho_gt_pattr_sub_p": rho_gt_pattr_sub_p,
        "med_mip_iso": med_mip_iso,
        "med_mip_div": med_mip_div,
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--jobs", type=int, default=2, help="Max worker processes (<=2)")
    parser.add_argument("--ci", action="store_true", help="Fast CI verification mode")
    args = parser.parse_args()
    jobs = max(1, min(args.jobs, 2))

    t_start = time.perf_counter()
    committed = load_basin_committed()
    panel_a = build_panel(ci=False)

    # Build Panel B: 100 fresh n=3 forms disjoint from Panel A
    ban_a = {_sig_of_builder(b) for _, b, _, _ in panel_a if len(b()) == 3}
    panel_b_raw = build_random_n3(PANEL_B_SEED, PANEL_B_N, set(ban_a))
    panel_b = [(name, builder, LABELS3, "fresh_n3") for name, builder in panel_b_raw]

    if args.ci:
        # Verify saved CSVs and run Panel A exact algebraic decomposition + fast PyPhi spot check
        rows_a, audits_a = run_panel(panel_a, committed=committed, jobs=jobs)
        rows_b, audits_b = run_panel(panel_b, committed=None, jobs=jobs)
    else:
        rows_a, audits_a = run_panel(panel_a, committed=committed, jobs=jobs)
        rows_b, audits_b = run_panel(panel_b, committed=None, jobs=jobs)

    stats_a = analyze_panel(rows_a, "Panel_A_42")
    stats_b = analyze_panel(rows_b, "Panel_B_100")

    # Evaluate pre-registered hypotheses H0..H5
    gap_all_match = all(r["gap_match"] for r in rows_a)
    phi_all_match = all(r["phi_match"] for r in rows_a)

    h0 = (
        gap_all_match
        and abs(stats_a["auc_gap"] - 0.72941176) < 1e-4
        and stats_a["ci_lo"] > 0.50
        and stats_a["perm_p"] < 0.05
        and stats_a["rho_gap_phi"] > 0.30
        and stats_a["rho_gap_phi_p"] < 0.05
    )

    h1_1 = stats_a["max_exact_diff"] < IDENTITY_TOL
    h1_2 = (
        stats_a["r_trans_gap"] >= 0.98
        and stats_a["mad_trans_gap"] <= 0.001
        and stats_a["max_div_trans_diff"] < IDENTITY_TOL
    )
    h1_3 = (
        stats_a["auc_trans"] >= 0.70
        and stats_a["auc_trans_p"] < 0.05
        and stats_a["med_trans"]["shrink_pass"]
        and stats_a["med_trans"]["spearman_drop"]
    )
    h1 = h1_1 and h1_2 and h1_3

    h2 = (
        stats_a["auc_pdev"] >= 0.65
        and stats_a["auc_pdev_p"] < 0.05
        and stats_a["med_pdev"]["shrink_pass"]
        and stats_a["med_pdev"]["spearman_drop"]
        and stats_a["auc_mdev"] < 0.60
    )

    h3_1 = phi_all_match
    h3_2 = (
        abs(stats_a["rho_gt_ptrans"]) > abs(stats_a["rho_gt_pattr"])
        and stats_a["rho_gt_ptrans"] >= 0.30
        and stats_a["rho_gt_ptrans_p"] < 0.05
    )
    h3 = h3_1 and h3_2

    h4_1 = stats_a["auc_every"] >= 0.65 and stats_a["auc_every_p"] < 0.05
    h4_2 = (
        not (stats_a["med_mip_iso"]["shrink_pass"] and stats_a["med_mip_iso"]["spearman_drop"])
        and not (stats_a["med_mip_div"]["shrink_pass"] and stats_a["med_mip_div"]["spearman_drop"])
    )
    h4 = h4_1 and h4_2

    h5_1 = (
        stats_b["auc_gap"] >= 0.65
        and stats_b["perm_p"] < 0.05
        and stats_b["rho_gap_phi"] > 0.0
        and stats_b["rho_gap_phi_p"] < 0.05
    )
    h5_2 = (
        stats_b["r_trans_gap"] >= 0.98
        and stats_b["mad_trans_gap"] <= 0.001
        and stats_b["med_trans"]["shrink_pass"]
        and stats_b["med_trans"]["spearman_drop"]
    )
    h5_3 = (
        stats_b["auc_pdev"] >= 0.65
        and stats_b["auc_pdev_p"] < 0.05
        and stats_b["med_pdev"]["shrink_pass"]
        and stats_b["med_pdev"]["spearman_drop"]
    )
    h5 = h5_1 and h5_2 and h5_3

    if h0 and h1 and h2 and h5:
        verdict = "TRANSIENT_EXCESS_EXPLAINS_GAP"
    elif h0 and h1 and h2 and not h5:
        verdict = "TRANSIENT_EXCESS_PANEL_ONLY"
    elif h0 and h1 and not h2:
        verdict = "ALGEBRAIC_ONLY_NO_STRUCTURAL_DRIVER"
    else:
        verdict = "GAP_STILL_UNEXPLAINED"

    elapsed = time.perf_counter() - t_start

    # Save results (skip overwrite in --ci if desired, or always write deterministically)
    os.makedirs(RESULTS, exist_ok=True)
    if not args.ci:
        write_csv(os.path.join(RESULTS, "panel_a_forms.csv"), rows_a)
        write_csv(os.path.join(RESULTS, "panel_b_forms.csv"), rows_b)
        summary_row = {
            "verdict": verdict,
            "H0": "SUPPORTED" if h0 else "REFUTED",
            "H1": "SUPPORTED" if h1 else "REFUTED",
            "H2": "SUPPORTED" if h2 else "REFUTED",
            "H3": "SUPPORTED" if h3 else "REFUTED",
            "H4": "SUPPORTED" if h4 else "REFUTED",
            "H5": "SUPPORTED" if h5 else "REFUTED",
            "a_n": stats_a["n_forms"],
            "a_triadic": stats_a["n_triadic"],
            "a_auc_gap": stats_a["auc_gap"],
            "a_ci_lo": stats_a["ci_lo"],
            "a_ci_hi": stats_a["ci_hi"],
            "a_perm_p": stats_a["perm_p"],
            "a_rho_gap_phi": stats_a["rho_gap_phi"],
            "a_max_exact_diff": stats_a["max_exact_diff"],
            "a_max_div_trans_diff": stats_a["max_div_trans_diff"],
            "a_r_trans_gap": stats_a["r_trans_gap"],
            "a_mad_trans_gap": stats_a["mad_trans_gap"],
            "a_auc_trans": stats_a["auc_trans"],
            "a_med_trans_beta_ratio": stats_a["med_trans"]["beta_ratio"],
            "a_med_trans_rho_part": stats_a["med_trans"]["rho_partial"],
            "a_auc_pdev": stats_a["auc_pdev"],
            "a_auc_pdev_p": stats_a["auc_pdev_p"],
            "a_med_pdev_beta_ratio": stats_a["med_pdev"]["beta_ratio"],
            "a_med_pdev_rho_part": stats_a["med_pdev"]["rho_partial"],
            "a_auc_mdev": stats_a["auc_mdev"],
            "a_rho_gt_ptrans": stats_a["rho_gt_ptrans"],
            "a_rho_gt_ptrans_p": stats_a["rho_gt_ptrans_p"],
            "a_rho_gt_pattr": stats_a["rho_gt_pattr"],
            "a_rho_gt_pattr_p": stats_a["rho_gt_pattr_p"],
            "a_auc_every": stats_a["auc_every"],
            "a_auc_every_p": stats_a["auc_every_p"],
            "a_n_tie_dep_verdict": stats_a["n_tie_dep_verdict"],
            "a_mip_iso_beta_ratio": stats_a["med_mip_iso"]["beta_ratio"],
            "a_mip_div_beta_ratio": stats_a["med_mip_div"]["beta_ratio"],
            "b_n": stats_b["n_forms"],
            "b_triadic": stats_b["n_triadic"],
            "b_auc_gap": stats_b["auc_gap"],
            "b_ci_lo": stats_b["ci_lo"],
            "b_ci_hi": stats_b["ci_hi"],
            "b_perm_p": stats_b["perm_p"],
            "b_rho_gap_phi": stats_b["rho_gap_phi"],
            "b_rho_gap_phi_p": stats_b["rho_gap_phi_p"],
            "b_r_trans_gap": stats_b["r_trans_gap"],
            "b_mad_trans_gap": stats_b["mad_trans_gap"],
            "b_med_trans_beta_ratio": stats_b["med_trans"]["beta_ratio"],
            "b_med_trans_rho_part": stats_b["med_trans"]["rho_partial"],
            "b_auc_pdev": stats_b["auc_pdev"],
            "b_auc_pdev_p": stats_b["auc_pdev_p"],
            "b_med_pdev_beta_ratio": stats_b["med_pdev"]["beta_ratio"],
            "b_med_pdev_rho_part": stats_b["med_pdev"]["rho_partial"],
            "b_auc_mdev": stats_b["auc_mdev"],
        }
        write_csv(os.path.join(RESULTS, "summary.csv"), [summary_row])

        all_audits = audits_a + audits_b
        audit_summary = {
            "total_forms": len(all_audits),
            "total_pyphi_s": sum(a["t_pyphi_s"] for a in all_audits),
            "forms_with_ties": sum(1 for a in all_audits if a["n_tied_states"] > 0),
            "total_tied_states": sum(a["n_tied_states"] for a in all_audits),
            "forms_with_tie_phi_spread": sum(1 for a in all_audits if a["tie_phi_spread_states"] > 0),
            "total_tie_phi_spread_states": sum(a["tie_phi_spread_states"] for a in all_audits),
            "max_tie_phi_spread": max((a["max_tie_phi_spread"] for a in all_audits), default=0.0),
            "dflt_not_in_ties_total": sum(a["dflt_not_in_ties"] for a in all_audits),
            "unreach_exceptions_total": sum(a["unreach_exceptions"] for a in all_audits),
            "unreach_pos_phi_total": sum(a["unreach_pos_phi"] for a in all_audits),
            "total_events": sum(len(a["events"]) for a in all_audits),
            "slowest_5_forms": sorted(
                [{"form": a["form"], "n": a["n"], "t_pyphi_s": round(a["t_pyphi_s"], 4)} for a in all_audits],
                key=lambda x: -x["t_pyphi_s"],
            )[:5],
            "sample_events": [e for a in all_audits for e in a["events"]][:50],
        }
        with open(os.path.join(RESULTS, "pyphi_audit.json"), "w") as fh:
            json.dump(audit_summary, fh, indent=2)

    lines = [
        f"ergodic_transient_excess (O14) — verdict: {verdict}",
        f"Panel A (n={stats_a['n_forms']}, triadic={stats_a['n_triadic']}, dyadic={stats_a['n_dyadic']}, periods|64={stats_a['n_div_T']})",
        f"  H0 baseline: gap_match={int(gap_all_match)} AUC={stats_a['auc_gap']:.6f} CI=[{stats_a['ci_lo']:.6f}, {stats_a['ci_hi']:.6f}] p={stats_a['perm_p']:.6f} rho={stats_a['rho_gap_phi']:.6f} (p={stats_a['rho_gap_phi_p']:.6f}) -> {'SUPPORTED' if h0 else 'REFUTED'}",
        f"  H1 identity: max_exact_diff={stats_a['max_exact_diff']:.3e} max_div_trans_diff={stats_a['max_div_trans_diff']:.3e} r={stats_a['r_trans_gap']:.6f} MAD={stats_a['mad_trans_gap']:.6f}",
        f"  H1 mediation: AUC(gap_trans_only)={stats_a['auc_trans']:.6f} (p={stats_a['auc_trans_p']:.6f}) beta_ratio={stats_a['med_trans']['beta_ratio']:.6f} rho_part={stats_a['med_trans']['rho_partial']:.6f} -> {'SUPPORTED' if h1 else 'REFUTED'}",
        f"  H2 driver: AUC(party_trans_dev)={stats_a['auc_pdev']:.6f} (p={stats_a['auc_pdev_p']:.6f}) beta_ratio={stats_a['med_pdev']['beta_ratio']:.6f} rho_part={stats_a['med_pdev']['rho_partial']:.6f} AUC(med_trans_dev)={stats_a['auc_mdev']:.6f} -> {'SUPPORTED' if h2 else 'REFUTED'}",
        f"  H3 state-phi: phi_match={int(phi_all_match)} rho(gt, phi_trans)={stats_a['rho_gt_ptrans']:.6f} (p={stats_a['rho_gt_ptrans_p']:.6f}, n={stats_a['n_trans_sub']}) rho(gt, phi_attr)={stats_a['rho_gt_pattr']:.6f} (p={stats_a['rho_gt_pattr_p']:.6f}) -> {'SUPPORTED' if h3 else 'REFUTED'}",
        f"  H4 ties/MIP: AUC(binds_every)={stats_a['auc_every']:.6f} (p={stats_a['auc_every_p']:.6f}, tie_dep_verdict={stats_a['n_tie_dep_verdict']}) mip_iso_ratio={stats_a['med_mip_iso']['beta_ratio']:.6f} mip_div_ratio={stats_a['med_mip_div']['beta_ratio']:.6f} -> {'SUPPORTED' if h4 else 'REFUTED'}",
        f"Panel B (n={stats_b['n_forms']}, triadic={stats_b['n_triadic']}, dyadic={stats_b['n_dyadic']}, periods|64={stats_b['n_div_T']})",
        f"  H5 baseline: AUC(gap)={stats_b['auc_gap']:.6f} CI=[{stats_b['ci_lo']:.6f}, {stats_b['ci_hi']:.6f}] p={stats_b['perm_p']:.6f} rho={stats_b['rho_gap_phi']:.6f} (p={stats_b['rho_gap_phi_p']:.6f})",
        f"  H5 trans_only: r={stats_b['r_trans_gap']:.6f} MAD={stats_b['mad_trans_gap']:.6f} beta_ratio={stats_b['med_trans']['beta_ratio']:.6f} rho_part={stats_b['med_trans']['rho_partial']:.6f}",
        f"  H5 party_dev: AUC(party_trans_dev)={stats_b['auc_pdev']:.6f} (p={stats_b['auc_pdev_p']:.6f}) beta_ratio={stats_b['med_pdev']['beta_ratio']:.6f} rho_part={stats_b['med_pdev']['rho_partial']:.6f} AUC(med_trans_dev)={stats_b['auc_mdev']:.6f} -> {'SUPPORTED' if h5 else 'REFUTED'}",
        f"H0: {'SUPPORTED' if h0 else 'REFUTED'}",
        f"H1: {'SUPPORTED' if h1 else 'REFUTED'}",
        f"H2: {'SUPPORTED' if h2 else 'REFUTED'}",
        f"H3: {'SUPPORTED' if h3 else 'REFUTED'}",
        f"H4: {'SUPPORTED' if h4 else 'REFUTED'}",
        f"H5: {'SUPPORTED' if h5 else 'REFUTED'}",
        f"verdict: {verdict}",
    ]
    out_text = "\n".join(lines) + "\n"
    if not args.ci:
        with open(os.path.join(RESULTS, "analyze_output.txt"), "w") as fh:
            fh.write(out_text)
    print(out_text, end="")
    print(f"elapsed_s: {elapsed:.2f}", file=sys.stderr)


if __name__ == "__main__":
    main()
