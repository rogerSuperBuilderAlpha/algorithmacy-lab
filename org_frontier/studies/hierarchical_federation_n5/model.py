"""Exact Independent-Channel Gating TPM builder for 5-node two-tier federations.

Nodes (ordered 0..4):
  0: A1 (Worker / Local Agent 1)
  1: L1 (Local Manager / Sub-Platform 1)
  2: P  (Central Meta-Platform / HQ)
  3: L2 (Local Manager / Sub-Platform 2)
  4: A2 (Worker / Local Agent 2)

Architectures:
  - Tree:             A1 <-> L1 <-> P <-> L2 <-> A2
  - Bridged-Managers: Tree + (L1 <-> L2)
  - Bridged-Workers:  Tree + (A1 <-> A2)
  - Ring-with-Hub:    Tree + (L1 <-> L2) + (A1 <-> A2)

Rules:
  - COPY_MAJ: symmetric stochastic majority / copy
  - AND:      unanimous conjunction
  - XOR:      parity / contrast
  - NOISY_OR: disjunctive escalation
"""

from __future__ import annotations

from itertools import combinations
from typing import Dict, List, Sequence, Tuple

import numpy as np

NODE_LABELS: Tuple[str, ...] = ("A1", "L1", "P", "L2", "A2")
MIRROR_PERM: Tuple[int, ...] = (4, 3, 2, 1, 0)

ARCHITECTURES: Tuple[str, ...] = (
    "Tree",
    "Bridged-Managers",
    "Bridged-Workers",
    "Ring-with-Hub",
)

RULES: Tuple[str, ...] = ("COPY_MAJ", "AND", "XOR", "NOISY_OR")

ALL_SUBSETS: Tuple[Tuple[int, ...], ...] = tuple(
    comb for r in range(2, 6) for comb in combinations(range(5), r)
)

ALL_STATES: Tuple[Tuple[int, ...], ...] = tuple(
    tuple((s >> i) & 1 for i in range(5)) for s in range(32)
)


def subset_name(subset: Sequence[int]) -> str:
    return "+".join(NODE_LABELS[i] for i in subset)


def subset_family(subset: Sequence[int]) -> str:
    s = tuple(sorted(subset))
    if s == (0, 1, 2, 3, 4):
        return "WHOLE_5"
    if s == (1, 2, 3):
        return "MGMT_TRIAD"
    if s in ((0, 1), (3, 4)):
        return "LOCAL_DYAD"
    if s in ((0, 1, 2), (2, 3, 4)):
        return "BRANCH_TRIAD"
    if s in ((1, 3), (0, 4)):
        return "LATERAL_DYAD"
    if s == (0, 1, 3, 4):
        return "RING_4"
    if len(s) == 4:
        return "OTHER_4"
    if len(s) == 3:
        return "OTHER_3"
    return "OTHER_2"


def mirror_state(state: Sequence[int]) -> Tuple[int, ...]:
    return tuple(state[i] for i in MIRROR_PERM)


def mirror_subset(subset: Sequence[int]) -> Tuple[int, ...]:
    return tuple(sorted(MIRROR_PERM[i] for i in subset))


def _eval_rule(rule: str, vals: Sequence[int]) -> float:
    k = len(vals)
    if k == 0:
        return 0.5
    if k == 1:
        return float(vals[0])
    if rule == "COPY_MAJ":
        if k == 2:
            return 0.5 * (vals[0] + vals[1])
        return 1.0 if sum(vals) >= 2 else 0.0
    if rule == "AND":
        return 1.0 if all(v == 1 for v in vals) else 0.0
    if rule == "XOR":
        acc = 0
        for v in vals:
            acc ^= v
        return float(acc)
    if rule == "NOISY_OR":
        return 1.0 if any(v == 1 for v in vals) else 0.0
    raise ValueError(f"Unknown rule: {rule}")


def incoming_channels(
    arch: str, alpha_up: float, alpha_down: float, beta: float
) -> Dict[int, List[Tuple[int, float]]]:
    """Return {target_node: [(source_node, weight), ...]} for an architecture."""
    if arch not in ARCHITECTURES:
        raise ValueError(f"Unknown architecture: {arch}")
    mgr_beta = beta if arch in ("Bridged-Managers", "Ring-with-Hub") else 0.0
    wrk_beta = beta if arch in ("Bridged-Workers", "Ring-with-Hub") else 0.0

    channels: Dict[int, List[Tuple[int, float]]] = {
        0: [(1, alpha_down)],
        1: [(0, alpha_up), (2, alpha_down)],
        2: [(1, alpha_up), (3, alpha_up)],
        3: [(4, alpha_up), (2, alpha_down)],
        4: [(3, alpha_down)],
    }
    if wrk_beta > 0.0:
        channels[0].append((4, wrk_beta))
        channels[4].append((0, wrk_beta))
    if mgr_beta > 0.0:
        channels[1].append((3, mgr_beta))
        channels[3].append((1, mgr_beta))
    return channels


def build_tpm(
    arch: str,
    rule: str,
    alpha_up: float,
    alpha_down: float,
    beta: float,
    eps: float,
) -> np.ndarray:
    """Build state-by-node TPM in PyPhi LOLI order with shape (32, 5).

    Index s corresponds to state (s_0, s_1, s_2, s_3, s_4) with s_i = (s >> i) & 1.
    """
    if rule not in RULES:
        raise ValueError(f"Unknown rule: {rule}")
    channels = incoming_channels(arch, alpha_up, alpha_down, beta)
    tpm = np.zeros((32, 5), dtype=np.float64)

    for s in range(32):
        state = [(s >> i) & 1 for i in range(5)]
        for node in range(5):
            ch = channels[node]
            m = len(ch)
            p_raw = 0.0
            for mask in range(1 << m):
                prob = 1.0
                active_vals: List[int] = []
                for bit in range(m):
                    src, w = ch[bit]
                    if (mask >> bit) & 1:
                        prob *= w
                        active_vals.append(state[src])
                    else:
                        prob *= 1.0 - w
                if prob == 0.0:
                    continue
                p_raw += prob * _eval_rule(rule, active_vals)
            tpm[s, node] = (1.0 - 2.0 * eps) * p_raw + eps
    return tpm


def effective_cm_from_tpm(tpm: np.ndarray, tol: float = 1e-12) -> np.ndarray:
    """Infer exact causal connectivity matrix cm[src, dst] from state-by-node TPM."""
    n = tpm.shape[1]
    cm = np.zeros((n, n), dtype=int)
    for src in range(n):
        bit = 1 << src
        for s in range(1 << n):
            if s & bit:
                continue
            s_flip = s | bit
            diff = np.abs(tpm[s_flip] - tpm[s])
            for dst in range(n):
                if diff[dst] > tol:
                    cm[src, dst] = 1
    return cm


def check_mirror_invariance(tpm: np.ndarray) -> float:
    """Return max |TPM[s, i] - TPM[pi(s), pi(i)]| under left-right mirror pi."""
    max_diff = 0.0
    for s in range(32):
        st = [(s >> i) & 1 for i in range(5)]
        mst = [st[i] for i in MIRROR_PERM]
        ms = sum(mst[i] << i for i in range(5))
        for i in range(5):
            diff = abs(float(tpm[s, i]) - float(tpm[ms, MIRROR_PERM[i]]))
            if diff > max_diff:
                max_diff = diff
    return max_diff
