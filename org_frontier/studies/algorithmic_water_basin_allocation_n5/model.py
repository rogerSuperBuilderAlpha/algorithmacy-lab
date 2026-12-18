"""Algorithmic River-Basin Water Allocation & Compact Governance (n = 5) model.

Nodes (LOLI index order):
  0: U - Upstream Farmers
  1: D - Downstream Cities
  2: A - Automated Hydrologic Allocation Model
  3: B - Basin Compact Authority
  4: E - Environmental Trust / Steward
"""

from __future__ import annotations

import hashlib
import itertools
import os
import pathlib
from typing import Any

os.environ.setdefault("PYPHI_WELCOME_OFF", "yes")

import numpy as np
import pyphi
from pyphi import Network, Subsystem
from pyphi.new_big_phi import sia

pyphi.config.PROGRESS_BARS = False

NODE_LABELS = ("U", "D", "A", "B", "E")
N_NODES = 5
ALL_STATES = tuple(tuple((idx >> i) & 1 for i in range(N_NODES)) for idx in range(1 << N_NODES))
ALL_MULTI_SUBSETS = tuple(
    sub for k in range(2, N_NODES + 1) for sub in itertools.combinations(range(N_NODES), k)
)
RULES = ("AND", "XOR", "MAJ")
MAIN_GRID_POINTS = (
    (0.0, 0.0),
    (0.0, 0.5),
    (0.0, 1.0),
    (0.25, 0.0),
    (0.5, 0.0),
    (0.5, 0.5),
    (0.5, 1.0),
    (0.75, 0.0),
    (1.0, 0.0),
    (1.0, 0.25),
    (1.0, 0.5),
    (1.0, 0.75),
    (1.0, 1.0),
)
NOISE_ANCHORS = ((1.0, 1.0), (0.5, 1.0))
NOISE_LEVELS = (0.01, 0.05, 0.15, 0.30, 0.50)
TIE_TOL = 1e-12


def pyphi_tree_sha256() -> dict[str, Any]:
    root = pathlib.Path(pyphi.__file__).parent
    files = sorted(root.rglob("*.py"))
    h = hashlib.sha256()
    for f in files:
        h.update((str(f.relative_to(root)) + "\0").encode() + f.read_bytes())
    return {
        "root": str(root),
        "file_count": len(files),
        "sha256": h.hexdigest(),
    }


def op(rule: str, bits: tuple[int, ...]) -> float:
    if rule == "AND":
        return 1.0 if all(bits) else 0.0
    if rule == "XOR":
        return float(sum(bits) % 2)
    if rule == "MAJ":
        if len(bits) == 2:
            return 0.5 * (bits[0] + bits[1])
        return 1.0 if sum(bits) >= (len(bits) + 1) // 2 else 0.0
    raise ValueError(f"Unknown rule: {rule}")


def build_tpm_and_cm(g: float, f: float, rule: str, eps: float = 0.05) -> tuple[np.ndarray, np.ndarray]:
    """Build exact 32x5 LOLI state-by-node TPM and structural connectivity matrix cm."""
    tpm = np.zeros((32, N_NODES), dtype=float)
    for idx, s in enumerate(ALL_STATES):
        U, D, A, B, E = s
        qU = (1.0 - g) * op(rule, (D, B)) + g * ((1.0 - f) * A + f * op(rule, (A, B)))
        qD = (1.0 - g) * op(rule, (U, B)) + g * ((1.0 - f) * A + f * op(rule, (A, B)))
        qA = g * ((1.0 - f) * op(rule, (A, B)) + f * op(rule, (U, D, E))) + (1.0 - g) * 0.5
        qB = g * ((1.0 - f) * op(rule, (A, B)) + f * op(rule, (A, E))) + (1.0 - g) * op(rule, (U, D, E))
        qE = (1.0 - g) * op(rule, (U, D)) + g * ((1.0 - f) * B + f * op(rule, (U, D, B)))
        for j, q in enumerate((qU, qD, qA, qB, qE)):
            tpm[idx, j] = eps + (1.0 - 2.0 * eps) * q

    cm = np.zeros((N_NODES, N_NODES), dtype=int)
    for src in range(N_NODES):
        mask = 1 << src
        for dst in range(N_NODES):
            for idx in range(32):
                if (idx & mask) == 0 and abs(tpm[idx, dst] - tpm[idx | mask, dst]) > 1e-12:
                    cm[src, dst] = 1
                    break
    return tpm, cm


def permute_tpm_and_cm(tpm: np.ndarray, cm: np.ndarray, perm: tuple[int, ...]) -> tuple[np.ndarray, np.ndarray]:
    """Permute node indices: new node i corresponds to old node perm[i]."""
    new_tpm = np.zeros_like(tpm)
    for new_idx in range(32):
        new_s = tuple((new_idx >> i) & 1 for i in range(N_NODES))
        old_s = [0] * N_NODES
        for new_i, old_i in enumerate(perm):
            old_s[old_i] = new_s[new_i]
        old_idx = sum(bit << i for i, bit in enumerate(old_s))
        for new_j, old_j in enumerate(perm):
            new_tpm[new_idx, new_j] = tpm[old_idx, old_j]
    new_cm = cm[np.ix_(perm, perm)].copy()
    return new_tpm, new_cm


def subset_label(sub: tuple[int, ...]) -> str:
    return "".join(NODE_LABELS[i] for i in sub)


def evaluate_network(g: float, f: float, rule: str, eps: float = 0.05) -> dict[str, Any]:
    """Run exact IIT-4.0 sia() across all 32 states and all 26 multi-node subsets."""
    tpm, cm = build_tpm_and_cm(g, f, rule, eps)
    net = Network(tpm, cm=cm, node_labels=NODE_LABELS)

    phi5_clamped = []
    phi5_raw = []
    neg_sia_calls = 0
    min_raw_phi = 0.0
    min_raw_example: dict[str, Any] | None = None

    pos_states_any = 0
    node_inc_sum = np.zeros(N_NODES, dtype=float)
    unique_winner_counts: dict[str, int] = {}
    tied_states = 0

    for idx, state in enumerate(ALL_STATES):
        best_phi = 0.0
        winners: list[tuple[int, ...]] = []
        for sub in ALL_MULTI_SUBSETS:
            res = sia(Subsystem(net, state, sub))
            raw_phi = float(res.phi)
            if raw_phi < 0.0:
                neg_sia_calls += 1
                if raw_phi < min_raw_phi:
                    min_raw_phi = raw_phi
                    min_raw_example = {
                        "state": list(state),
                        "subset": subset_label(sub),
                        "raw_phi": raw_phi,
                    }
            c_phi = raw_phi if raw_phi > 0.0 else 0.0
            if len(sub) == N_NODES:
                phi5_raw.append(raw_phi)
                phi5_clamped.append(c_phi)
            if c_phi > TIE_TOL:
                if c_phi > best_phi + TIE_TOL:
                    best_phi = c_phi
                    winners = [sub]
                elif abs(c_phi - best_phi) <= TIE_TOL:
                    winners.append(sub)

        if winners:
            pos_states_any += 1
            if len(winners) == 1:
                lbl = subset_label(winners[0])
                unique_winner_counts[lbl] = unique_winner_counts.get(lbl, 0) + 1
            else:
                tied_states += 1
            w_weight = 1.0 / len(winners)
            for w in winners:
                for node in w:
                    node_inc_sum[node] += w_weight

    if pos_states_any > 0:
        node_inclusion = {NODE_LABELS[i]: float(node_inc_sum[i] / pos_states_any) for i in range(N_NODES)}
        unique_5node_rate = float(unique_winner_counts.get("UDABE", 0) / pos_states_any)
        unique_AB_rate = float(unique_winner_counts.get("AB", 0) / pos_states_any)
    else:
        node_inclusion = {NODE_LABELS[i]: 0.0 for i in range(N_NODES)}
        unique_5node_rate = 0.0
        unique_AB_rate = 0.0

    return {
        "g": g,
        "f": f,
        "rule": rule,
        "eps": eps,
        "edges": int(cm.sum()),
        "cm": cm.tolist(),
        "sia_calls": 32 * len(ALL_MULTI_SUBSETS),
        "mean_phi5_clamped": float(np.mean(phi5_clamped)),
        "max_phi5_clamped": float(np.max(phi5_clamped)),
        "pos_phi5_states": int(sum(p > TIE_TOL for p in phi5_clamped)),
        "pos_states_any": pos_states_any,
        "tied_states": tied_states,
        "node_inclusion": node_inclusion,
        "unique_5node_rate": unique_5node_rate,
        "unique_AB_rate": unique_AB_rate,
        "unique_winner_counts": dict(sorted(unique_winner_counts.items(), key=lambda kv: (-kv[1], kv[0]))),
        "neg_sia_calls": neg_sia_calls,
        "min_raw_phi": min_raw_phi,
        "min_raw_example": min_raw_example,
        "phi5_raw_by_state": phi5_raw,
    }
