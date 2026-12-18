"""Diverse benchmark corpus of real algorithmacy-lab TPMs (n = 3, 4, 5)."""

from __future__ import annotations

from typing import Dict, List, Tuple

import numpy as np
import pyphi


def le_states(n: int) -> List[Tuple[int, ...]]:
    return [pyphi.convert.le_index2state(i, n) for i in range(1 << n)]


def permute_sbn_tpm(tpm_sbn: np.ndarray, perm: Tuple[int, ...]) -> np.ndarray:
    """Relabel nodes so new node i corresponds to old node perm[i]."""
    n = tpm_sbn.shape[1]
    out = np.zeros_like(tpm_sbn)
    for new_idx in range(1 << n):
        new_st = pyphi.convert.le_index2state(new_idx, n)
        old_st = [0] * n
        for new_i, old_i in enumerate(perm):
            old_st[old_i] = new_st[new_i]
        old_idx = pyphi.convert.state2le_index(tuple(old_st))
        for new_i, old_i in enumerate(perm):
            out[new_idx, new_i] = tpm_sbn[old_idx, old_i]
    return out


def permute_state(state: Tuple[int, ...], perm: Tuple[int, ...]) -> Tuple[int, ...]:
    return tuple(state[p] for p in perm)


def exact_cm(tpm_sbn: np.ndarray, tol: float = 1e-12) -> np.ndarray:
    n = tpm_sbn.shape[1]
    cm = np.zeros((n, n), dtype=int)
    states = le_states(n)
    for src in range(n):
        for dst in range(n):
            max_diff = 0.0
            for idx, st in enumerate(states):
                if st[src] == 0:
                    flipped = list(st)
                    flipped[src] = 1
                    idx2 = pyphi.convert.state2le_index(tuple(flipped))
                    d = abs(float(tpm_sbn[idx2, dst]) - float(tpm_sbn[idx, dst]))
                    if d > max_diff:
                        max_diff = d
            if max_diff > tol:
                cm[src, dst] = 1
    return cm


# 1. C-OUTAGE (n = 4): Near-outage q=0.9999 Mediated_Star & Peer_Backup_Ring (PYPHI-SHOCK-03)
def build_near_outage_tpm(
    topology: str = "Mediated_Star",
    rule: str = "AND",
    q: float = 0.9999,
    eps: float = 0.05,
    mode: str = "freeze0",
) -> Tuple[np.ndarray, Tuple[str, ...]]:
    """Nodes: 0=P, 1=W1, 2=W2, 3=C."""
    tpm = np.zeros((16, 4), dtype=np.float64)
    for idx, (p, w1, w2, c) in enumerate(le_states(4)):
        if rule == "AND":
            r = w1 & w2 & c
        elif rule == "XOR":
            r = w1 ^ w2 ^ c
        elif rule == "MAJ":
            r = 1 if (w1 + w2 + c) >= 2 else 0
        else:
            raise ValueError(rule)
        base_p = (1.0 - eps) if r else eps
        shock_val = 0.0 if mode == "freeze0" else 0.5
        p_P = (1.0 - q) * base_p + q * shock_val
        p_w1 = (1.0 - eps) if p else eps
        p_w2 = (1.0 - eps) if p else eps
        if topology == "Peer_Backup_Ring":
            p_c = (1.0 - eps) if (p | w1) else eps
        else:
            p_c = (1.0 - eps) if p else eps
        tpm[idx] = [p_P, p_w1, p_w2, p_c]
    return tpm, ("P", "W1", "W2", "C")


# 2. C-SYM-ALGO (n = 4): Two_Independent_Algos (c=0, e=1) reproducing PYPHI-COL-06
def build_two_independent_algos_tpm(
    c: float = 0.0,
    e: float = 1.0,
    eps: float = 0.05,
    eta0: float = 0.02,
) -> Tuple[np.ndarray, Tuple[str, ...]]:
    """Nodes: 0=F1, 1=F2, 2=A1, 3=A2. Exact symmetry under (1, 0, 3, 2)."""
    tpm = np.zeros((16, 4), dtype=np.float64)
    d_half = eps + (1.0 - 2.0 * eps) * (1.0 - 0.5 * e)
    for idx, (f1, f2, a1, a2) in enumerate(le_states(4)):
        h = 0.5 * (f1 + f2)
        d_bar = eps + (1.0 - 2.0 * eps) * (1.0 - e * h)
        g_f1 = (1.0 - c) * d_bar + c * a1
        g_f2 = (1.0 - c) * d_bar + c * a2
        g_a = (f1 * f2) + (f1 ^ f2) * d_half
        tpm[idx, 0] = eta0 + (1.0 - 2.0 * eta0) * g_f1
        tpm[idx, 1] = eta0 + (1.0 - 2.0 * eta0) * g_f2
        tpm[idx, 2] = eta0 + (1.0 - 2.0 * eta0) * g_a
        tpm[idx, 3] = eta0 + (1.0 - 2.0 * eta0) * g_a
    return tpm, ("F1", "F2", "A1", "A2")


# 3. C-MACRO-PK (n = 3, 4): Macro-timescale Markov powers P^k with real float roundoff
def build_macro_pk_tpm(n: int = 4, k: int = 2, eps: float = 0.13) -> Tuple[np.ndarray, np.ndarray, Tuple[str, ...]]:
    """Build a decoupled modular base TPM, raise its SBS matrix to power k, convert back to SBN.
    Returns (tpm_sbn_pk, true_cm, labels).
    """
    base = np.zeros((1 << n, n), dtype=np.float64)
    if n == 3:
        # Modular: {0,1} coupled XOR/COPY, {2} independent sticky node
        for idx, (a, b, c) in enumerate(le_states(3)):
            base[idx, 0] = (1.0 - eps) if b else eps
            base[idx, 1] = (1.0 - eps) if (a ^ b) else eps
            base[idx, 2] = (1.0 - eps) if c else eps
        true_cm = np.array([[0, 1, 0], [1, 1, 0], [0, 0, 1]], dtype=int)
        labels = ("A", "B", "C")
    elif n == 4:
        # Two decoupled dyads: {0,1} and {2,3}
        for idx, (a, b, c, d) in enumerate(le_states(4)):
            base[idx, 0] = (1.0 - eps) if b else eps
            base[idx, 1] = (1.0 - eps) if (a ^ b) else eps
            base[idx, 2] = (1.0 - eps) if d else eps
            base[idx, 3] = (1.0 - eps) if (c ^ d) else eps
        true_cm = np.array(
            [
                [0, 1, 0, 0],
                [1, 1, 0, 0],
                [0, 0, 0, 1],
                [0, 0, 1, 1],
            ],
            dtype=int,
        )
        labels = ("A1", "B1", "A2", "B2")
    else:
        raise ValueError(n)

    sbs = pyphi.convert.state_by_node2state_by_state(base)
    sbs_k = np.linalg.matrix_power(sbs, k)
    # Convert SBS^k back to SBN marginal probabilities (exact for decoupled blocks,
    # introduces ~1e-16 IEEE-754 roundoff across decoupled blocks!)
    sbn_k = np.zeros((1 << n, n), dtype=np.float64)
    states_arr = np.array(le_states(n), dtype=np.float64)
    for row in range(1 << n):
        sbn_k[row] = sbs_k[row] @ states_arr
    # True CM for P^k on two decoupled blocks has block-diagonal ones
    true_cm_k = exact_cm(sbn_k, tol=1e-12)
    return sbn_k, true_cm_k, labels


# 4. C-STICKY (n = 3, 4): Near-identity sticky self-loop + weak cross-coupling
def build_sticky_tpm(n: int = 4, stick: float = 0.85, couple: float = 0.12) -> Tuple[np.ndarray, Tuple[str, ...]]:
    tpm = np.zeros((1 << n, n), dtype=np.float64)
    for idx, st in enumerate(le_states(n)):
        for i in range(n):
            prev_n = st[(i - 1) % n]
            next_n = st[(i + 1) % n]
            p = stick * st[i] + (1.0 - stick) * (0.5 * (1.0 - couple) + couple * (prev_n ^ next_n))
            tpm[idx, i] = np.clip(p, 0.01, 0.99)
    labels = tuple(f"S{i}" for i in range(n))
    return tpm, labels


# 5. C-SPARSE-MOD (n = 3, 4, 5): Mediated triad/quad/pentad + decoupled sparse n=5
def build_mediated_ring_tpm(n: int = 4, rule: str = "XOR", eps: float = 0.05) -> Tuple[np.ndarray, Tuple[str, ...]]:
    """Strongly connected symmetric ring/mediated form for n = 3, 4, 5."""
    tpm = np.zeros((1 << n, n), dtype=np.float64)
    for idx, st in enumerate(le_states(n)):
        for i in range(n):
            left = st[(i - 1) % n]
            right = st[(i + 1) % n]
            if rule == "XOR":
                val = left ^ right
            elif rule == "AND":
                val = left & right
            elif rule == "COPY_MAJ":
                val = 1 if (left + st[i] + right) >= 2 else 0
            else:
                raise ValueError(rule)
            tpm[idx, i] = (1.0 - eps) if val else eps
    labels = tuple(f"N{i}" for i in range(n))
    return tpm, labels


def build_sparse_modular_n5_tpm(eps: float = 0.07) -> Tuple[np.ndarray, np.ndarray, Tuple[str, ...]]:
    """n = 5 sparse modular: coupled triad {0,1,2} + decoupled dyad {3,4}, lifted via P^2."""
    base = np.zeros((32, 5), dtype=np.float64)
    for idx, (a, b, c, d, e) in enumerate(le_states(5)):
        base[idx, 0] = (1.0 - eps) if (b ^ c) else eps
        base[idx, 1] = (1.0 - eps) if a else eps
        base[idx, 2] = (1.0 - eps) if (a & b) else eps
        base[idx, 3] = (1.0 - eps) if e else eps
        base[idx, 4] = (1.0 - eps) if (d ^ e) else eps
    sbs = pyphi.convert.state_by_node2state_by_state(base)
    sbs2 = sbs @ sbs
    states_arr = np.array(le_states(5), dtype=np.float64)
    sbn2 = sbs2 @ states_arr
    true_cm = exact_cm(sbn2, tol=1e-12)
    return sbn2, true_cm, ("T0", "T1", "T2", "D0", "D1")


def build_weak_edge_tpm(n: int = 3, edge_strength: float = 1e-6) -> Tuple[np.ndarray, np.ndarray]:
    """n = 3 TPM with strong 0<->1 coupling and a single planted weak edge 0->2 of magnitude edge_strength."""
    tpm = np.zeros((1 << n, n), dtype=np.float64)
    for idx, (a, b, c) in enumerate(le_states(n)):
        tpm[idx, 0] = 0.9 if b else 0.1
        tpm[idx, 1] = 0.9 if (a ^ b) else 0.1
        tpm[idx, 2] = (0.5 + edge_strength) if a else 0.5
    expected_cm = np.array([[0, 1, 1], [1, 1, 0], [0, 0, 0]], dtype=int)
    return tpm, expected_cm


# 6. C-UNREACH (n = 3, 4): Deterministic networks with guaranteed unreachable states
def build_unreachable_tpm(n: int = 3, variant: str = "AND_COPY") -> Tuple[np.ndarray, List[Tuple[int, ...]]]:
    """Deterministic TPM where several states have exact probability 0 of being reached."""
    tpm = np.zeros((1 << n, n), dtype=np.float64)
    reachable = set()
    for idx, st in enumerate(le_states(n)):
        if n == 3:
            a, b, c = st
            if variant == "AND_COPY":
                nxt = (a & b, a & b, b | c)
            else:
                nxt = (a | b, a | b, a & c)
        else:
            a, b, c, d = st
            nxt = (a & b, a & b, c | d, c | d)
        tpm[idx] = [float(x) for x in nxt]
        reachable.add(nxt)
    unreachable = [st for st in le_states(n) if st not in reachable]
    return tpm, unreachable


# 7. C-NULL: Disconnected control network
def build_disconnected_tpm(n: int = 3) -> Tuple[np.ndarray, np.ndarray]:
    tpm = np.full((1 << n, n), 0.5, dtype=np.float64)
    cm = np.zeros((n, n), dtype=int)
    return tpm, cm
