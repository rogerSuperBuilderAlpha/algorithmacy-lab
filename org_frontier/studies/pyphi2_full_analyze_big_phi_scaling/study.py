#!/usr/bin/env python3
"""PyPhi 2.0 (PR #187) Study: Full analyze() Distinction & Relation Structure Scaling.

Runs exact full pyphi.analyze() (phi_s, big_phi, distinction count |D|, relation
count |R|, big_phi / phi_s ratio, relation degree spectrum, and maximal_complex)
across n = 3, 4, 5, 6 for four canonical governance architectures:
  1. coercive_one_way          (one-way top-down forcing cascade)
  2. conformist_ising_ring     (symmetric ferromagnetic Ising ring, beta=1.5)
  3. deliberative_parity_ring  (2-neighbor XOR parity ring, eps=0.05)
  4. mobius_heterarchy         (cross-cutting non-bipartite XOR heterarchy, eps=0.05)

Evaluates both consensus (d = 0) and single-unit dissent (d = 1) states under
both IIT_4_0_2023 and IIT_4_0_2026 formalisms on PyPhi PR #187 (404a74b81).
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

SIZES: tuple[int, ...] = (3, 4, 5, 6)
FORMALISMS: tuple[str, ...] = ("IIT_4_0_2023", "IIT_4_0_2026")
EPS: float = 0.05
ISING_BETA: float = 1.5


def build_coercive_one_way(n: int, eps: float = EPS) -> np.ndarray:
    """One-way forcing cascade: unit 0 self-reinforces, unit u follows unit u-1."""
    tpm = np.zeros((1 << n, n), dtype=float)
    for idx in range(1 << n):
        b = [(idx >> u) & 1 for u in range(n)]
        for u in range(n):
            tgt = b[0] if u == 0 else b[u - 1]
            tpm[idx, u] = (1.0 - eps) if tgt else eps
    return tpm


def build_conformist_ising_ring(n: int, beta: float = ISING_BETA) -> np.ndarray:
    """Ferromagnetic 2-neighbor Ising ring with inverse temperature beta."""
    tpm = np.zeros((1 << n, n), dtype=float)
    for idx in range(1 << n):
        b = [(idx >> u) & 1 for u in range(n)]
        spins = [1.0 if x else -1.0 for x in b]
        for u in range(n):
            h = spins[(u - 1) % n] + spins[(u + 1) % n]
            tpm[idx, u] = 1.0 / (1.0 + np.exp(-2.0 * beta * h))
    return tpm


def build_deliberative_parity_ring(n: int, eps: float = EPS) -> np.ndarray:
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
            if n == 3:
                tgt = b[(u + 1) % 3] ^ b[(u + 2) % 3]
            elif n == 4:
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


ARCHITECTURES = (
    ("coercive_one_way", build_coercive_one_way),
    ("conformist_ising_ring", build_conformist_ising_ring),
    ("deliberative_parity_ring", build_deliberative_parity_ring),
    ("mobius_heterarchy", build_mobius_heterarchy),
)


def summarize_analysis(sub: pyphi.Substrate, state: tuple[int, ...], formalism: str) -> dict[str, Any]:
    """Run exact pyphi.analyze() and maximal_complex() and extract structure metrics."""
    res = pyphi.analyze(sub, state, formalism=formalism)
    preset = pyphi.iit4_2023 if formalism == "IIT_4_0_2023" else pyphi.iit4_2026
    with pyphi.config.override(preset):
        mc = sub.maximal_complex(state)

    phi_s = float(res.phi)
    big_phi = float(res.big_phi)
    n_distinctions = int(len(res.distinctions))
    n_relations = int(res.relations.num_relations())
    rel_sum_phi = float(res.relations.sum_phi())
    dist_sum_phi = float(sum(float(d.phi) for d in res.distinctions))

    spectrum = res.relations.degree_spectrum()
    # Store compact summary of degree spectrum: max degree and counts for degrees 1..4 + >=5
    max_deg = int(max(spectrum.keys())) if spectrum else 0
    deg_counts = {str(k): int(v[0] if isinstance(v, tuple) else v) for k, v in sorted(spectrum.items()) if k <= 4}
    high_deg_count = int(sum(int(v[0] if isinstance(v, tuple) else v) for k, v in spectrum.items() if k >= 5))

    ratio = round(big_phi / phi_s, 6) if phi_s > 1e-12 else None
    rel_density = round(n_relations / n_distinctions, 6) if n_distinctions > 0 else 0.0

    return {
        "phi_s": round(phi_s, 10),
        "big_phi": round(big_phi, 10),
        "distinction_count": n_distinctions,
        "relation_count": n_relations,
        "distinction_sum_phi": round(dist_sum_phi, 10),
        "relation_sum_phi": round(rel_sum_phi, 10),
        "big_phi_over_phi_s": ratio,
        "relations_per_distinction": rel_density,
        "max_relation_degree": max_deg,
        "degree_counts_1_to_4": deg_counts,
        "degree_count_ge_5": high_deg_count,
        "whole_system_is_maximal_complex": list(mc.unit_indices) == list(range(len(state))),
        "maximal_complex_units": [int(i) for i in mc.unit_indices],
        "maximal_complex_phi_s": round(float(mc.phi), 10),
    }


def main() -> None:
    rows: list[dict[str, Any]] = []
    by_key: dict[tuple[int, str, str, str], dict[str, Any]] = {}

    for n in SIZES:
        states = {
            "d0_consensus": (0,) * n,
            "d1_dissent": (1,) + (0,) * (n - 1),
        }
        for arch_name, builder in ARCHITECTURES:
            sub = pyphi.Substrate(builder(n))
            for state_label, state in states.items():
                for formalism in FORMALISMS:
                    metrics = summarize_analysis(sub, state, formalism)
                    row = {
                        "n": n,
                        "architecture": arch_name,
                        "state_label": state_label,
                        "state": list(state),
                        "formalism": formalism,
                        **metrics,
                    }
                    rows.append(row)
                    by_key[(n, arch_name, state_label, formalism)] = row

    # Compute cross-architecture and 2023-vs-2026 headline comparisons
    structure_invariance_2023_vs_2026 = True
    max_big_phi_diff_23_26 = 0.0
    for n in SIZES:
        for arch_name, _ in ARCHITECTURES:
            for state_label in ("d0_consensus", "d1_dissent"):
                r23 = by_key[(n, arch_name, state_label, "IIT_4_0_2023")]
                r26 = by_key[(n, arch_name, state_label, "IIT_4_0_2026")]
                diff = abs(r23["big_phi"] - r26["big_phi"])
                max_big_phi_diff_23_26 = max(max_big_phi_diff_23_26, diff)
                if (
                    diff > 1e-9
                    or r23["distinction_count"] != r26["distinction_count"]
                    or r23["relation_count"] != r26["relation_count"]
                ):
                    structure_invariance_2023_vs_2026 = False

    scaling_ratios: dict[str, Any] = {}
    for n in SIZES:
        ising_23 = by_key[(n, "conformist_ising_ring", "d0_consensus", "IIT_4_0_2023")]
        parity_23 = by_key[(n, "deliberative_parity_ring", "d0_consensus", "IIT_4_0_2023")]
        mobius_23 = by_key[(n, "mobius_heterarchy", "d0_consensus", "IIT_4_0_2023")]
        scaling_ratios[f"n{n}"] = {
            "mobius_vs_ising_big_phi_ratio": round(mobius_23["big_phi"] / ising_23["big_phi"], 4),
            "mobius_vs_ising_relation_ratio": round(mobius_23["relation_count"] / ising_23["relation_count"], 4),
            "parity_vs_ising_big_phi_ratio": round(parity_23["big_phi"] / ising_23["big_phi"], 4),
            "mobius_d0_big_phi_2023": mobius_23["big_phi"],
            "ising_d0_big_phi_2023": ising_23["big_phi"],
            "parity_d0_big_phi_2023": parity_23["big_phi"],
        }

    # Single-dissent survival at n=6
    d1_n6 = {
        arch: {
            form: {
                "phi_s": by_key[(6, arch, "d1_dissent", form)]["phi_s"],
                "big_phi": by_key[(6, arch, "d1_dissent", form)]["big_phi"],
                "relation_count": by_key[(6, arch, "d1_dissent", form)]["relation_count"],
                "whole_system_is_maximal_complex": by_key[(6, arch, "d1_dissent", form)]["whole_system_is_maximal_complex"],
            }
            for form in FORMALISMS
        }
        for arch, _ in ARCHITECTURES
    }

    summary = {
        "study": "pyphi2_full_analyze_big_phi_scaling",
        "parameters": {
            "sizes": list(SIZES),
            "formalisms": list(FORMALISMS),
            "eps": EPS,
            "ising_beta": ISING_BETA,
            "architectures": [name for name, _ in ARCHITECTURES],
            "states": ["d0_consensus", "d1_dissent"],
        },
        "headline": {
            "total_exact_analyses": len(rows),
            "ces_invariant_between_2023_and_2026": structure_invariance_2023_vs_2026,
            "max_big_phi_diff_2023_vs_2026": round(max_big_phi_diff_23_26, 12),
            "scaling_ratios_d0_2023": scaling_ratios,
            "d1_dissent_n6": d1_n6,
        },
        "rows": rows,
    }

    RESULTS_PATH.parent.mkdir(parents=True, exist_ok=True)
    RESULTS_PATH.write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    print(f"Wrote {RESULTS_PATH} ({len(rows)} exact analyses)")


if __name__ == "__main__":
    main()
