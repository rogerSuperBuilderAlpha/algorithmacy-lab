#!/usr/bin/env python3
"""PyPhi 2.0 (PR #187) Study: Hoel Effective Information (EI) & Shannon Entropy vs IIT 4.0.

Across n = 4, 5, 6 and five canonical governance regimes:
  1. coercive_one_way     (one-way top-down forcing cascade)
  2. pure_blackmail       (asymmetric conditional leverage, zero worker->controller link)
  3. conformist_ising     (symmetric ferromagnetic Ising ring, beta=1.5)
  4. deliberative_parity  (2-neighbor XOR parity ring, eps=0.05)
  5. mobius_heterarchy    (cross-cutting non-bipartite XOR heterarchy, eps=0.05)

Computes exact:
  - Hoel Effective Information EI = I(U_t; X_{t+1}) under uniform intervention U_t (bits)
  - Determinism = n - mean_s H(P(.|s)) (bits & normalized [0,1])
  - Degeneracy  = n - H(E_D)           (bits & normalized [0,1])
  - Exact identity check: EI == Determinism - Degeneracy
  - Exact stationary distribution pi, Shannon Entropy H(X), and stationary MI I(X_t; X_{t+1})
  - Exact IIT_4_0_2026 and IIT_4_0_2023 phi_s (and full pyphi.analyze() big_phi at n = 4, 5)
"""

from __future__ import annotations

import json
import os
from pathlib import Path
from typing import Any

os.environ.setdefault("PYPHI_WELCOME_OFF", "1")

import numpy as np
import pyphi

STUDY_DIR = Path(__file__).resolve().parent
RESULTS_PATH = STUDY_DIR / "results" / "summary.json"

SIZES: tuple[int, ...] = (4, 5, 6)
EPS: float = 0.05
ISING_BETA: float = 1.5


def build_coercive_one_way(n: int, eps: float = EPS) -> np.ndarray:
    """One-way forcing cascade: unit 0 self-reinforces, unit u follows u-1."""
    tpm = np.zeros((1 << n, n), dtype=float)
    for idx in range(1 << n):
        b = [(idx >> u) & 1 for u in range(n)]
        for u in range(n):
            tgt = b[0] if u == 0 else b[u - 1]
            tpm[idx, u] = (1.0 - eps) if tgt else eps
    return tpm


def build_pure_blackmail(n: int, eps: float = EPS) -> np.ndarray:
    """Asymmetric blackmail: controller 0 self-reinforces, mid-units conditionally
    penalize/gate downstream units, zero upward feedback into controller 0."""
    tpm = np.zeros((1 << n, n), dtype=float)
    for idx in range(1 << n):
        b = [(idx >> u) & 1 for u in range(n)]
        for u in range(n):
            if u == 0:
                tgt = b[0]
            elif u == 1:
                tgt = b[0] | (b[1] & b[2])
            else:
                tgt = b[0] & b[u - 1]
            tpm[idx, u] = (1.0 - eps) if tgt else eps
    return tpm


def build_conformist_ising(n: int, beta: float = ISING_BETA) -> np.ndarray:
    """Symmetric ferromagnetic 2-neighbor Ising ring."""
    tpm = np.zeros((1 << n, n), dtype=float)
    for idx in range(1 << n):
        b = [(idx >> u) & 1 for u in range(n)]
        spins = [1.0 if x else -1.0 for x in b]
        for u in range(n):
            h = spins[(u - 1) % n] + spins[(u + 1) % n]
            tpm[idx, u] = 1.0 / (1.0 + np.exp(-2.0 * beta * h))
    return tpm


def build_deliberative_parity(n: int, eps: float = EPS) -> np.ndarray:
    """2-neighbor deliberative XOR parity ring."""
    tpm = np.zeros((1 << n, n), dtype=float)
    for idx in range(1 << n):
        b = [(idx >> u) & 1 for u in range(n)]
        for u in range(n):
            tgt = b[(u - 1) % n] ^ b[(u + 1) % n]
            tpm[idx, u] = (1.0 - eps) if tgt else eps
    return tpm


def build_mobius_heterarchy(n: int, eps: float = EPS) -> np.ndarray:
    """Cross-cutting Mobius heterarchy breaking even/odd parity decoupling."""
    tpm = np.zeros((1 << n, n), dtype=float)
    for idx in range(1 << n):
        b = [(idx >> u) & 1 for u in range(n)]
        for u in range(n):
            if n == 4:
                tier_peer = u ^ 1
                cross_peer = 0 if u == 3 else (u + 2) % 4
                tgt = b[tier_peer] ^ b[cross_peer]
            elif n == 5:
                tgt = b[(u + 1) % 5] ^ b[(u + 2) % 5]
            elif n == 6:
                tier = u // 2
                lane = u % 2
                nxt = ((tier + 1) % 3) * 2 + lane
                prv = ((tier - 1) % 3) * 2 + (1 - lane)
                tgt = b[nxt] ^ b[prv]
            else:
                raise ValueError(f"Unsupported n={n}")
            tpm[idx, u] = (1.0 - eps) if tgt else eps
    return tpm


REGIMES = (
    ("coercive_one_way", build_coercive_one_way),
    ("pure_blackmail", build_pure_blackmail),
    ("conformist_ising", build_conformist_ising),
    ("deliberative_parity", build_deliberative_parity),
    ("mobius_heterarchy", build_mobius_heterarchy),
)


def state_by_node_to_sbs(tpm_sbn: np.ndarray) -> np.ndarray:
    """Convert conditionally independent state-by-node TPM (N, n) to state-by-state P (N, N)."""
    num_states, n = tpm_sbn.shape
    bits = np.array([[(j >> u) & 1 for u in range(n)] for j in range(num_states)], dtype=float)
    # P[i, j] = prod_u (p[i,u] if bits[j,u]==1 else 1-p[i,u])
    p = tpm_sbn[:, None, :]  # (N, 1, n)
    b = bits[None, :, :]     # (1, N, n)
    probs = np.where(b == 1.0, p, 1.0 - p)
    P = np.prod(probs, axis=2)
    return P


def shannon_entropy_bits(dist: np.ndarray) -> float:
    mask = dist > 0.0
    return float(-np.sum(dist[mask] * np.log2(dist[mask])))


def stationary_distribution(P: np.ndarray) -> np.ndarray:
    """Exact unique stationary distribution pi solving pi @ P = pi, sum(pi) = 1."""
    N = P.shape[0]
    A = P.T - np.eye(N)
    A[-1, :] = 1.0
    b = np.zeros(N, dtype=float)
    b[-1] = 1.0
    pi = np.linalg.solve(A, b)
    pi = np.clip(pi, 0.0, 1.0)
    pi /= np.sum(pi)
    err = float(np.max(np.abs(pi @ P - pi)))
    if err > 1e-9:
        raise RuntimeError(f"Stationary distribution residual too large: {err}")
    return pi


def compute_info_metrics(tpm_sbn: np.ndarray) -> dict[str, float]:
    """Compute exact Hoel EI, Determinism, Degeneracy, stationary H(X), and stationary MI."""
    N, n = tpm_sbn.shape
    P = state_by_node_to_sbs(tpm_sbn)

    row_entropies = np.array([shannon_entropy_bits(P[i]) for i in range(N)], dtype=float)
    mean_row_h = float(np.mean(row_entropies))

    ed = np.mean(P, axis=0)
    h_ed = shannon_entropy_bits(ed)

    ei_bits = h_ed - mean_row_h
    determinism_bits = float(n) - mean_row_h
    degeneracy_bits = float(n) - h_ed

    if abs(ei_bits - (determinism_bits - degeneracy_bits)) > 1e-11:
        raise RuntimeError("EI != Determinism - Degeneracy")

    pi = stationary_distribution(P)
    h_stat = shannon_entropy_bits(pi)
    mi_stat = h_stat - float(np.sum(pi * row_entropies))

    return {
        "effective_information_bits": round(ei_bits, 10),
        "effective_information_norm": round(ei_bits / n, 10),
        "determinism_bits": round(determinism_bits, 10),
        "determinism_norm": round(determinism_bits / n, 10),
        "degeneracy_bits": round(degeneracy_bits, 10),
        "degeneracy_norm": round(degeneracy_bits / n, 10),
        "stationary_shannon_entropy_bits": round(h_stat, 10),
        "stationary_shannon_entropy_norm": round(h_stat / n, 10),
        "stationary_mutual_info_bits": round(mi_stat, 10),
    }


def main() -> None:
    rows: list[dict[str, Any]] = []
    by_key: dict[tuple[int, str], dict[str, Any]] = {}

    for n in SIZES:
        state = (0,) * n
        for regime_name, builder in REGIMES:
            tpm = builder(n)
            info = compute_info_metrics(tpm)
            sub = pyphi.Substrate(tpm)

            with pyphi.config.override(pyphi.iit4_2026):
                phi_s_2026 = float(pyphi.System(sub, state).sia().phi)
                mc_2026 = sub.maximal_complex(state)
            with pyphi.config.override(pyphi.iit4_2023):
                phi_s_2023 = float(pyphi.System(sub, state).sia().phi)

            big_phi_2026: float | None = None
            distinction_count: int | None = None
            relation_count: int | None = None
            if n in (4, 5):
                res = pyphi.analyze(sub, state, formalism="IIT_4_0_2026")
                big_phi_2026 = round(float(res.big_phi), 10)
                distinction_count = int(len(res.distinctions))
                relation_count = int(res.relations.num_relations())

            row = {
                "n": n,
                "regime": regime_name,
                "state": list(state),
                **info,
                "phi_s_2026": round(phi_s_2026, 10),
                "phi_s_2023": round(phi_s_2023, 10),
                "whole_system_is_mc_2026": list(mc_2026.unit_indices) == list(range(n)),
                "big_phi_2026": big_phi_2026,
                "distinction_count": distinction_count,
                "relation_count": relation_count,
            }
            rows.append(row)
            by_key[(n, regime_name)] = row

    # Quantify the pre-registered separation: coercive_one_way EI & Determinism vs phi_s = 0
    coercive_vs_mobius: dict[str, Any] = {}
    for n in SIZES:
        c = by_key[(n, "coercive_one_way")]
        b = by_key[(n, "pure_blackmail")]
        i = by_key[(n, "conformist_ising")]
        m = by_key[(n, "mobius_heterarchy")]
        coercive_vs_mobius[f"n{n}"] = {
            "coercive_ei_bits": c["effective_information_bits"],
            "coercive_determinism_norm": c["determinism_norm"],
            "coercive_phi_s_2026": c["phi_s_2026"],
            "ising_ei_bits": i["effective_information_bits"],
            "ising_phi_s_2026": i["phi_s_2026"],
            "mobius_ei_bits": m["effective_information_bits"],
            "mobius_phi_s_2026": m["phi_s_2026"],
            "coercive_over_ising_ei_ratio": round(
                c["effective_information_bits"] / i["effective_information_bits"], 4
            ),
            "coercive_over_mobius_ei_ratio": round(
                c["effective_information_bits"] / m["effective_information_bits"], 4
            ),
            "blackmail_ei_bits": b["effective_information_bits"],
            "blackmail_phi_s_2026": b["phi_s_2026"],
        }

    summary = {
        "study": "pyphi2_effective_information_vs_iit4",
        "parameters": {
            "sizes": list(SIZES),
            "regimes": [r for r, _ in REGIMES],
            "eps": EPS,
            "ising_beta": ISING_BETA,
            "state": "all_zero_consensus",
        },
        "headline": {
            "preregistered_answer_coercive_high_ei_zero_phi_s": all(
                by_key[(n, "coercive_one_way")]["effective_information_bits"] > 1.5
                and by_key[(n, "coercive_one_way")]["phi_s_2026"] == 0.0
                for n in SIZES
            ),
            "coercive_beats_ising_in_ei_at_every_n": all(
                by_key[(n, "coercive_one_way")]["effective_information_bits"]
                > by_key[(n, "conformist_ising")]["effective_information_bits"]
                for n in SIZES
            ),
            "by_size": coercive_vs_mobius,
        },
        "rows": rows,
    }

    RESULTS_PATH.parent.mkdir(parents=True, exist_ok=True)
    RESULTS_PATH.write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    print(f"Wrote {RESULTS_PATH} ({len(rows)} regime-size evaluations)")


if __name__ == "__main__":
    main()
