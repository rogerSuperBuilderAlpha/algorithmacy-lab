"""Canonical n = 2, 3, 4 organizational network corpus for PyPhi 4.0 audit."""

from __future__ import annotations

from dataclasses import dataclass
from typing import List, Sequence, Tuple

import numpy as np
import pyphi


@dataclass(frozen=True)
class AuditNetwork:
    name: str
    n: int
    topology: str
    rule: str
    eps: float
    symmetric: bool
    tpm: np.ndarray  # (2^n, n) state-by-node in LOLI order
    cm: np.ndarray   # (n, n) adjacency matrix cm[i, j] = 1 iff i -> j
    test_states: Tuple[Tuple[int, ...], ...]
    permutations: Tuple[Tuple[int, ...], ...]

    def to_pyphi(self) -> pyphi.Network:
        return pyphi.Network(self.tpm, cm=self.cm)


def _rule_output(rule: str, incoming_bits: Sequence[int]) -> int:
    if not incoming_bits:
        return 0
    s = sum(incoming_bits)
    k = len(incoming_bits)
    if rule == "AND":
        return 1 if s == k else 0
    if rule == "XOR":
        return s % 2
    if rule == "MAJ":
        return 1 if s * 2 >= k else 0
    if rule == "OR":
        return 1 if s >= 1 else 0
    raise ValueError(f"Unknown rule: {rule}")


def build_tpm_from_cm(cm: np.ndarray, rule: str, eps: float = 0.0) -> np.ndarray:
    """Build exact (2^n, n) state-by-node TPM in PyPhi LOLI bit order."""
    n = cm.shape[0]
    tpm = np.zeros((1 << n, n), dtype=float)
    for idx in range(1 << n):
        state = [(idx >> i) & 1 for i in range(n)]
        for j in range(n):
            parents = [i for i in range(n) if cm[i, j]]
            in_bits = [state[i] for i in parents]
            det = _rule_output(rule, in_bits)
            tpm[idx, j] = (1.0 - eps) if det == 1 else eps
    return tpm


def permute_network(
    tpm: np.ndarray, cm: np.ndarray, perm: Tuple[int, ...]
) -> Tuple[np.ndarray, np.ndarray]:
    """Relabel nodes by perm: old node i becomes new node perm[i]."""
    n = cm.shape[0]
    inv = [0] * n
    for old_i, new_i in enumerate(perm):
        inv[new_i] = old_i

    new_cm = np.zeros_like(cm)
    for old_i in range(n):
        for old_j in range(n):
            new_cm[perm[old_i], perm[old_j]] = cm[old_i, old_j]

    new_tpm = np.zeros_like(tpm)
    for new_idx in range(1 << n):
        new_state = [(new_idx >> k) & 1 for k in range(n)]
        old_state = [new_state[perm[old_i]] for old_i in range(n)]
        old_idx = sum(bit << i for i, bit in enumerate(old_state))
        for new_j in range(n):
            old_j = inv[new_j]
            new_tpm[new_idx, new_j] = tpm[old_idx, old_j]

    return new_tpm, new_cm


def permute_state(state: Tuple[int, ...], perm: Tuple[int, ...]) -> Tuple[int, ...]:
    """Apply node permutation perm (old_i -> new_i = perm[old_i]) to a state tuple."""
    n = len(state)
    out = [0] * n
    for old_i, new_i in enumerate(perm):
        out[new_i] = state[old_i]
    return tuple(out)


def _cm_complete(n: int, self_loops: bool = False) -> np.ndarray:
    cm = np.ones((n, n), dtype=int)
    if not self_loops:
        np.fill_diagonal(cm, 0)
    return cm


def _cm_ring(n: int, self_loops: bool = True) -> np.ndarray:
    cm = np.zeros((n, n), dtype=int)
    for i in range(n):
        cm[i, (i + 1) % n] = 1
        if self_loops:
            cm[i, i] = 1
    return cm


def _cm_star_hub(n: int) -> np.ndarray:
    """Node 0 is hub bidirectionally connected to all leaves; leaves have self-loops."""
    cm = np.zeros((n, n), dtype=int)
    for i in range(1, n):
        cm[0, i] = 1
        cm[i, 0] = 1
        cm[i, i] = 1
    return cm


def _cm_asym_triad() -> np.ndarray:
    """Asymmetric strongly connected 3-node triad (0->1, 1->2, 2->0, 0->2, 1->1)."""
    return np.array(
        [
            [0, 1, 1],
            [0, 1, 1],
            [1, 0, 0],
        ],
        dtype=int,
    )


def _cm_asym_tetrad() -> np.ndarray:
    """Asymmetric strongly connected 4-node tetrad (cycle + hub shortcut + feedback)."""
    return np.array(
        [
            [0, 1, 1, 0],
            [0, 1, 1, 0],
            [0, 0, 0, 1],
            [1, 1, 0, 0],
        ],
        dtype=int,
    )


def find_unreachable_states(tpm: np.ndarray) -> List[Tuple[int, ...]]:
    """Return states with strictly zero incoming probability mass in full SBN TPM."""
    n = tpm.shape[1]
    n_states = 1 << n
    incoming = np.zeros(n_states, dtype=float)
    for s in range(n_states):
        bits = [(s >> j) & 1 for j in range(n)]
        col_probs = np.ones(n_states, dtype=float)
        for j, b in enumerate(bits):
            col_probs *= tpm[:, j] if b == 1 else (1.0 - tpm[:, j])
        incoming[s] = col_probs.sum()
    unreachable = []
    for s in range(n_states):
        if incoming[s] == 0.0:
            unreachable.append(tuple((s >> j) & 1 for j in range(n)))
    return unreachable


def build_corpus(quick: bool = False) -> List[AuditNetwork]:
    """Build canonical n = 2, 3, 4 audit corpus."""
    networks: List[AuditNetwork] = []
    rules = ("AND", "XOR", "MAJ")
    eps_list = (0.0, 0.05)

    # n = 2 complete (symmetric)
    cm2 = _cm_complete(2, self_loops=True)
    for rule in rules:
        for eps in eps_list:
            tpm = build_tpm_from_cm(cm2, rule, eps)
            states = ((1, 1), (0, 1), (0, 0)) if not quick else ((1, 1), (0, 1))
            networks.append(
                AuditNetwork(
                    name=f"n2_K2_{rule}_e{eps:.2f}",
                    n=2,
                    topology="K2_self",
                    rule=rule,
                    eps=eps,
                    symmetric=True,
                    tpm=tpm,
                    cm=cm2,
                    test_states=states,
                    permutations=((1, 0),),
                )
            )

    # n = 3 topologies
    topo3 = [
        ("K3", _cm_complete(3, self_loops=False), True, ((1, 2, 0), (1, 0, 2))),
        ("C3_self", _cm_ring(3, self_loops=True), True, ((1, 2, 0), (2, 1, 0))),
        ("Star3", _cm_star_hub(3), False, ((0, 2, 1), (2, 0, 1))),
        ("Asym3", _cm_asym_triad(), False, ((1, 2, 0), (2, 1, 0))),
    ]
    if quick:
        topo3 = [topo3[0], topo3[1], topo3[3]]

    for topo_name, cm3, is_sym, perms3 in topo3:
        for rule in rules:
            for eps in eps_list:
                tpm = build_tpm_from_cm(cm3, rule, eps)
                states = (
                    ((1, 1, 1), (1, 0, 0), (0, 1, 0))
                    if not quick
                    else ((1, 1, 1), (1, 0, 0))
                )
                networks.append(
                    AuditNetwork(
                        name=f"n3_{topo_name}_{rule}_e{eps:.2f}",
                        n=3,
                        topology=topo_name,
                        rule=rule,
                        eps=eps,
                        symmetric=is_sym,
                        tpm=tpm,
                        cm=cm3,
                        test_states=states,
                        permutations=perms3 if not quick else (perms3[0],),
                    )
                )

    # n = 4 topologies
    topo4 = [
        ("K4", _cm_complete(4, self_loops=False), True, ((1, 2, 3, 0), (1, 0, 3, 2))),
        ("C4_self", _cm_ring(4, self_loops=True), True, ((1, 2, 3, 0),)),
        ("Asym4", _cm_asym_tetrad(), False, ((2, 3, 0, 1),)),
    ]
    if quick:
        topo4 = [topo4[0], topo4[2]]

    for topo_name, cm4, is_sym, perms4 in topo4:
        for rule in rules:
            eps_vals = (0.0, 0.05) if not quick else (0.05,)
            for eps in eps_vals:
                tpm = build_tpm_from_cm(cm4, rule, eps)
                states = ((1, 1, 1, 1), (1, 0, 1, 0)) if not quick else ((1, 0, 1, 0),)
                networks.append(
                    AuditNetwork(
                        name=f"n4_{topo_name}_{rule}_e{eps:.2f}",
                        n=4,
                        topology=topo_name,
                        rule=rule,
                        eps=eps,
                        symmetric=is_sym,
                        tpm=tpm,
                        cm=cm4,
                        test_states=states,
                        permutations=perms4[:1],
                    )
                )

    return networks
