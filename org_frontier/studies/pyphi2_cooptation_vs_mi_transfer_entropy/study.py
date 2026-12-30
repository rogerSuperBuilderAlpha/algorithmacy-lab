#!/usr/bin/env python3
"""Parallel Stream A Study 1: IIT 4.0 phi_s vs Mutual Information & Transfer Entropy.

Uses the exact 6-unit four-mode cooptation networks from Round 43
(controllers=[0,1], intermediaries=[2,3], workers=[4,5]):
  - Pure modes: Threat, Blackmail, Inspiration, Reason
  - Coercive-to-deliberative blend: (1-w)*Threat + w*Reason for w in [0, 0.25, 0.5, 0.75, 1.0]
  - Blackmail-to-deliberative blend: (1-w)*Blackmail + w*Reason for w in [0, 0.25, 0.5, 0.75, 1.0]

Computes exact information-theoretic measures (in bits, log2) on the exact
64-state stationary Markov distribution pi (and uniform-input interventional MI):
  - Total time-lagged mutual information I(X_t; X_{t+1})
  - Multi-information / total correlation TC(X_t) = sum_i H(X_{t,i}) - H(X_t)
  - Tier-to-tier Transfer Entropy: TE(C -> W), TE(W -> C), TE(C -> M), TE(M -> C)
  - Pairwise Transfer Entropy: mean all pairs, mean top-down, mean bottom-up
Alongside exact IIT 4.0 (2026) micro phi_s (d=0 and d=1), maximal_complex(),
and macro.complexes().
"""

from __future__ import annotations

import json
import math
import os
import sys
import time
from pathlib import Path
from typing import Any

os.environ.setdefault("PYPHI_WELCOME_OFF", "1")
import numpy as np
import pyphi
from pyphi import macro

pyphi.config.progress_bars = False


def _sigmoid(x: float) -> float:
    if x >= 0:
        return 1.0 / (1.0 + math.exp(-x))
    ex = math.exp(x)
    return ex / (1.0 + ex)


def build_platform_factors_n6(
    weights: dict[str, float],
) -> tuple[list[np.ndarray], list[list[int]]]:
    """Exact Round 43 6-unit 3-tier platform FactoredTPM builder."""
    n = 6
    n_c, n_m, n_w = 2, 2, 2
    w_t = float(weights.get("threat", 0.0))
    w_b = float(weights.get("blackmail", 0.0))
    w_i = float(weights.get("inspiration", 0.0))
    w_r = float(weights.get("reason", 0.0))
    w_sum = w_t + w_b + w_i + w_r
    w_t, w_b, w_i, w_r = w_t / w_sum, w_b / w_sum, w_i / w_sum, w_r / w_sum

    factors, parents_list = [], []
    for u in range(n):
        if u < n_c:
            peer = (u + 1) % n_c
            inter = n_c + (u % n_m)
            wrk = n_c + n_m + (u % n_w)
            pars = sorted({u, peer, inter, wrk})
            role = "C"
            up_idx, down_idx, peer_idx, gate_idx = wrk, inter, peer, wrk
        elif u < n_c + n_m:
            local = u - n_c
            peer = n_c + ((local + 1) % n_m)
            ctrl = local % n_c
            wrk = n_c + n_m + (local % n_w)
            pars = sorted({u, peer, ctrl, wrk})
            role = "M"
            up_idx, down_idx, peer_idx, gate_idx = ctrl, wrk, peer, ctrl
        else:
            local = u - n_c - n_m
            peer = n_c + n_m + ((local + 1) % n_w)
            inter = n_c + (local % n_m)
            ctrl = local % n_c
            pars = sorted({u, peer, inter, ctrl})
            role = "W"
            up_idx, down_idx, peer_idx, gate_idx = inter, ctrl, peer, ctrl

        pos = {p: idx for idx, p in enumerate(pars)}
        shape = (2,) * len(pars)
        p_on = np.empty(shape, dtype=np.float64)

        for bits in np.ndindex(*shape):
            s_self = 1.0 if bits[pos[u]] else -1.0
            s_peer = 1.0 if bits[pos[peer_idx]] else -1.0
            s_up = 1.0 if bits[pos[up_idx]] else -1.0
            s_down = 1.0 if bits[pos[down_idx]] else -1.0
            b_gate = bits[pos[gate_idx]]
            b_self = bits[pos[u]]

            if role == "C":
                p_threat = _sigmoid(1.4 * (s_self + s_peer))
            elif role == "M":
                p_threat = _sigmoid(2.2 * s_up + 0.4 * s_self)
            else:
                p_threat = _sigmoid(2.4 * s_up + 0.8 * s_down + 0.2 * s_self)

            if role == "C":
                p_blackmail = _sigmoid(1.3 * (s_self + s_peer))
            else:
                if b_gate == 1:
                    p_blackmail = 0.94
                else:
                    p_blackmail = 0.62 if b_self == 1 else 0.38

            p_insp = _sigmoid(0.95 * (s_self + s_peer + s_up + s_down))
            parity = sum(bits) % 2
            p_reason = 0.85 if parity == 1 else 0.15

            p_val = w_t * p_threat + w_b * p_blackmail + w_i * p_insp + w_r * p_reason
            p_on[bits] = float(np.clip(p_val, 0.02, 0.98))

        factors.append(np.stack([1.0 - p_on, p_on], axis=-1))
        parents_list.append(pars)

    return factors, parents_list


def _entropy_bits(p: np.ndarray) -> float:
    p = p[p > 1e-15]
    return float(-np.sum(p * np.log2(p)))


def _stationary_distribution(P: np.ndarray) -> np.ndarray:
    n_states = P.shape[0]
    pi = np.full(n_states, 1.0 / n_states, dtype=np.float64)
    for _ in range(5000):
        pi_next = pi @ P
        if np.sum(np.abs(pi_next - pi)) < 1e-14:
            pi = pi_next
            break
        pi = pi_next
    return pi / np.sum(pi)


def _subset_code(states_bits: np.ndarray, idxs: tuple[int, ...]) -> np.ndarray:
    code = np.zeros(states_bits.shape[0], dtype=int)
    for bit_pos, u in enumerate(idxs):
        code |= (states_bits[:, u] << bit_pos)
    return code


def _transfer_entropy(
    joint_t_t1: np.ndarray,
    states_bits: np.ndarray,
    src: tuple[int, ...],
    dst: tuple[int, ...],
) -> float:
    """Exact TE(src -> dst) = I(src_t; dst_{t+1} | dst_t) in bits."""
    n_src = 1 << len(src)
    n_dst = 1 << len(dst)
    c_src = _subset_code(states_bits, src)
    c_dst = _subset_code(states_bits, dst)

    # Accumulate P(src_t, dst_t, dst_{t+1})
    p_sdd = np.zeros((n_src, n_dst, n_dst), dtype=np.float64)
    for x in range(64):
        sx = c_src[x]
        dx = c_dst[x]
        for y in range(64):
            p_sdd[sx, dx, c_dst[y]] += joint_t_t1[x, y]

    p_dd = p_sdd.sum(axis=0)        # P(dst_t, dst_{t+1})
    p_sd = p_sdd.sum(axis=2)        # P(src_t, dst_t)
    p_d = p_dd.sum(axis=1)          # P(dst_t)

    # H(dst_{t+1} | dst_t) - H(dst_{t+1} | dst_t, src_t)
    h_dst1_given_dst = _entropy_bits(p_dd.ravel()) - _entropy_bits(p_d.ravel())
    h_dst1_given_both = _entropy_bits(p_sdd.ravel()) - _entropy_bits(p_sd.ravel())
    return max(0.0, h_dst1_given_dst - h_dst1_given_both)


def compute_info_metrics(sub: pyphi.Substrate) -> dict[str, float]:
    """Compute exact stationary & uniform-input MI, TC, and tier/pairwise TE."""
    sbu = np.asarray(sub.tpm.to_joint(), dtype=np.float64)[..., 1]
    P = pyphi.convert.state_by_unit2state_by_state(sbu)
    states_bits = np.array([pyphi.convert.le_index2state(i, 6) for i in range(64)], dtype=int)

    pi = _stationary_distribution(P)
    joint_stat = pi[:, None] * P

    # Stationary total time-lagged MI: I(X_t; X_{t+1}) = H(X_{t+1}) - H(X_{t+1} | X_t)
    p_x1_stat = joint_stat.sum(axis=0)
    h_x1_stat = _entropy_bits(p_x1_stat)
    h_cond_stat = float(sum(pi[x] * _entropy_bits(P[x]) for x in range(64)))
    mi_stat = max(0.0, h_x1_stat - h_cond_stat)

    # Uniform-input interventional time-lagged MI
    u_dist = np.full(64, 1.0 / 64.0)
    p_x1_unif = u_dist @ P
    mi_unif = max(0.0, _entropy_bits(p_x1_unif) - float(np.mean([_entropy_bits(P[x]) for x in range(64)])))

    # Multi-information / Total Correlation TC(X_t) = sum_i H(X_{t,i}) - H(X_t)
    h_joint_stat = _entropy_bits(pi)
    h_marg_sum = 0.0
    for u in range(6):
        p1 = float(np.sum(pi[states_bits[:, u] == 1]))
        h_marg_sum += _entropy_bits(np.array([1.0 - p1, p1]))
    tc_stat = max(0.0, h_marg_sum - h_joint_stat)

    # Tier-to-tier Transfer Entropy
    C, M, W = (0, 1), (2, 3), (4, 5)
    te_c_to_w = _transfer_entropy(joint_stat, states_bits, C, W)
    te_w_to_c = _transfer_entropy(joint_stat, states_bits, W, C)
    te_c_to_m = _transfer_entropy(joint_stat, states_bits, C, M)
    te_m_to_c = _transfer_entropy(joint_stat, states_bits, M, C)
    te_m_to_w = _transfer_entropy(joint_stat, states_bits, M, W)
    te_w_to_m = _transfer_entropy(joint_stat, states_bits, W, M)
    te_cw_asym = (te_c_to_w - te_w_to_c) / max(1e-12, te_c_to_w + te_w_to_c)

    # Pairwise TE across all 30 ordered pairs
    def tier(u: int) -> int:
        return 0 if u < 2 else (1 if u < 4 else 2)

    all_pw, td_pw, bu_pw = [], [], []
    for i in range(6):
        for j in range(6):
            if i == j:
                continue
            val = _transfer_entropy(joint_stat, states_bits, (i,), (j,))
            all_pw.append(val)
            if tier(i) < tier(j):
                td_pw.append(val)
            elif tier(i) > tier(j):
                bu_pw.append(val)

    return {
        "mi_stationary_bits": round(mi_stat, 6),
        "mi_uniform_bits": round(mi_unif, 6),
        "total_correlation_bits": round(tc_stat, 6),
        "stationary_entropy_bits": round(h_joint_stat, 6),
        "te_c_to_w_bits": round(te_c_to_w, 6),
        "te_w_to_c_bits": round(te_w_to_c, 6),
        "te_c_to_m_bits": round(te_c_to_m, 6),
        "te_m_to_c_bits": round(te_m_to_c, 6),
        "te_m_to_w_bits": round(te_m_to_w, 6),
        "te_w_to_m_bits": round(te_w_to_m, 6),
        "te_cw_asymmetry": round(te_cw_asym, 6),
        "mean_pairwise_te_bits": round(float(np.mean(all_pw)), 6),
        "mean_top_down_pairwise_te_bits": round(float(np.mean(td_pw)), 6),
        "mean_bottom_up_pairwise_te_bits": round(float(np.mean(bu_pw)), 6),
    }


def eval_regime(name: str, weights: dict[str, float]) -> dict[str, Any]:
    factors, parents = build_platform_factors_n6(weights)
    sub = pyphi.Substrate(pyphi.FactoredTPM.from_factors(factors, parents))
    st_d0 = (1, 1, 1, 1, 1, 1)
    st_d1 = (1, 1, 1, 1, 1, 0)

    info = compute_info_metrics(sub)

    with pyphi.config.override(pyphi.iit4_2026, mip_search="EXACT"):
        phi_d0 = round(float(sub.sia(st_d0).phi), 6)
        phi_d1 = round(float(sub.sia(st_d1).phi), 6)
        mc = sub.maximal_complex(st_d0)
        mc_units = list(mc.unit_indices) if mc is not None else []
        mc_phi = round(float(mc.phi), 6) if mc is not None else 0.0

        mres = macro.complexes(
            sub,
            [st_d0],
            bounds=macro.SearchBounds(max_micro_units=3, max_update_grain=1),
        )
        mw = mres.maximal_complex
        mus = getattr(mw, "macro_units", None) or ()
        macro_groups = [[int(i) for i in u.constituents] for u in mus] if mus else [[int(i)] for i in mw.unit_indices]
        covered = {u for g in macro_groups for u in g}
        macro_ctrl_only = bool(covered) and covered.issubset({0, 1})
        macro_all3 = bool(covered & {0, 1}) and bool(covered & {2, 3}) and bool(covered & {4, 5})

    return {
        "regime": name,
        "weights": weights,
        "phi_s_d0": phi_d0,
        "phi_s_d1": phi_d1,
        "micro_mc_units": mc_units,
        "micro_mc_phi": mc_phi,
        "macro_win_phi": round(float(mw.phi), 6),
        "macro_win_groups": macro_groups,
        "macro_controller_only": macro_ctrl_only,
        "macro_unifies_all_tiers": macro_all3,
        **info,
    }


def run() -> dict[str, Any]:
    t0 = time.perf_counter()
    regimes: list[tuple[str, dict[str, float]]] = [
        ("pure_threat", {"threat": 1.0}),
        ("pure_blackmail", {"blackmail": 1.0}),
        ("pure_inspiration", {"inspiration": 1.0}),
        ("pure_reason", {"reason": 1.0}),
        ("threat_to_reason_w0.25", {"threat": 0.75, "reason": 0.25}),
        ("threat_to_reason_w0.50", {"threat": 0.50, "reason": 0.50}),
        ("threat_to_reason_w0.75", {"threat": 0.25, "reason": 0.75}),
        ("blackmail_to_reason_w0.25", {"blackmail": 0.75, "reason": 0.25}),
        ("blackmail_to_reason_w0.50", {"blackmail": 0.50, "reason": 0.50}),
        ("blackmail_to_reason_w0.75", {"blackmail": 0.25, "reason": 0.75}),
    ]
    rows = [eval_regime(name, w) for name, w in regimes]
    by_name = {r["regime"]: r for r in rows}

    threat = by_name["pure_threat"]
    blackmail = by_name["pure_blackmail"]
    insp = by_name["pure_inspiration"]
    reason = by_name["pure_reason"]

    headlines = {
        "threat_phi_s_zero_but_high_mi_tc_te": (
            threat["phi_s_d0"] == 0.0
            and threat["macro_controller_only"]
            and threat["mi_stationary_bits"] > 1.0
            and threat["total_correlation_bits"] > 1.0
            and threat["te_c_to_m_bits"] > 0.1
        ),
        "blackmail_phi_s_zero_but_positive_mi_tc_te": (
            blackmail["phi_s_d0"] == 0.0
            and blackmail["macro_controller_only"]
            and blackmail["mi_stationary_bits"] > 0.5
            and blackmail["total_correlation_bits"] > 0.5
        ),
        "threat_mi_exceeds_reason_mi_despite_zero_phi_s": (
            threat["mi_stationary_bits"] > reason["mi_stationary_bits"]
            and threat["phi_s_d0"] == 0.0
            and reason["phi_s_d0"] > 0.5
        ),
        "threat_tc_exceeds_reason_tc_despite_zero_phi_s": (
            threat["total_correlation_bits"] > reason["total_correlation_bits"]
            and threat["phi_s_d0"] == 0.0
            and reason["phi_s_d0"] > 0.5
        ),
        "pure_mode_comparison": {
            m: {
                "phi_s_d0": by_name[m]["phi_s_d0"],
                "phi_s_d1": by_name[m]["phi_s_d1"],
                "macro_ctrl_only": by_name[m]["macro_controller_only"],
                "mi_stat_bits": by_name[m]["mi_stationary_bits"],
                "tc_bits": by_name[m]["total_correlation_bits"],
                "te_c_to_w": by_name[m]["te_c_to_w_bits"],
                "te_w_to_c": by_name[m]["te_w_to_c_bits"],
                "te_cw_asym": by_name[m]["te_cw_asymmetry"],
            }
            for m in ("pure_threat", "pure_blackmail", "pure_inspiration", "pure_reason")
        },
    }

    return {
        "study": "pyphi2_cooptation_vs_mi_transfer_entropy",
        "pyphi_version": pyphi.__version__,
        "formalism": "IIT_4_0_2026",
        "headlines": headlines,
        "rows": rows,
        "elapsed_s": round(time.perf_counter() - t0, 3),
    }


def main() -> int:
    out_dir = Path(__file__).resolve().parent / "results"
    out_dir.mkdir(parents=True, exist_ok=True)
    res = run()
    out_path = out_dir / "summary.json"
    out_path.write_text(json.dumps(res, indent=2) + "\n")
    print(json.dumps(res["headlines"], indent=2))
    print(f"Wrote {out_path} in {res['elapsed_s']}s")
    return 0


if __name__ == "__main__":
    sys.exit(main())
