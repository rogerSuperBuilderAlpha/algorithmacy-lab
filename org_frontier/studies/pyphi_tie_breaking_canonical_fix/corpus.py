"""Deterministic 324-form (n = 3, 4, 5) benchmark corpus across 6 lab families."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, List, Optional, Tuple

import numpy as np
from pyphi import convert


@dataclass
class CorpusForm:
    form_id: str
    family: str
    n: int
    tpm: np.ndarray  # 2D state-by-node (2^n, n), little-endian state indexing
    true_cm: Optional[np.ndarray]  # Ground-truth CM when analytically known
    has_absent_edges: bool
    weak_edge_strength: Optional[float]  # For C2 sensitivity controls
    states: List[Tuple[int, ...]]  # Deterministic states to evaluate
    perm: Tuple[int, ...]  # Deterministic non-trivial node permutation


def _bits_le(idx: int, n: int) -> Tuple[int, ...]:
    return tuple((idx >> i) & 1 for i in range(n))


def _state_to_idx_le(state: Tuple[int, ...]) -> int:
    idx = 0
    for i, b in enumerate(state):
        if b:
            idx |= 1 << i
    return idx


def permute_tpm_and_cm(
    tpm: np.ndarray,
    perm: Tuple[int, ...],
    cm: Optional[np.ndarray] = None,
) -> Tuple[np.ndarray, Optional[np.ndarray]]:
    """Relabel nodes by permutation perm: new node j corresponds to old node perm[j].

    If old state is s = (s_0, ..., s_{n-1}), new state is s' where s'_j = s_{perm[j]}.
    Then T'(s')_j = T(s)_{perm[j]}.
    """
    n = len(perm)
    n_states = 1 << n
    tpm_p = np.zeros_like(tpm, dtype=float)
    for idx_new in range(n_states):
        s_new = _bits_le(idx_new, n)
        s_old = [0] * n
        for j, old_i in enumerate(perm):
            s_old[old_i] = s_new[j]
        idx_old = _state_to_idx_le(tuple(s_old))
        for j, old_i in enumerate(perm):
            tpm_p[idx_new, j] = tpm[idx_old, old_i]

    cm_p = None
    if cm is not None:
        cm_p = np.zeros_like(cm, dtype=int)
        for a_new, a_old in enumerate(perm):
            for b_new, b_old in enumerate(perm):
                cm_p[a_new, b_new] = cm[a_old, b_old]
    return tpm_p, cm_p


def permute_state(state: Tuple[int, ...], perm: Tuple[int, ...]) -> Tuple[int, ...]:
    return tuple(state[old_i] for old_i in perm)


def _deterministic_perm(rng: np.random.Generator, n: int) -> Tuple[int, ...]:
    ident = tuple(range(n))
    while True:
        p = tuple(int(x) for x in rng.permutation(n))
        if p != ident:
            return p


def _pick_states(n: int, k: int, rng: np.random.Generator) -> List[Tuple[int, ...]]:
    """Pick k deterministic distinct states, always including all-0 and a mixed state."""
    base = [
        tuple([0] * n),
        tuple([1] + [0] * (n - 1)),
        tuple([1] * n),
        tuple(i % 2 for i in range(n)),
    ]
    out: List[Tuple[int, ...]] = []
    for s in base:
        if s not in out:
            out.append(s)
        if len(out) == k:
            return out
    all_idx = rng.permutation(1 << n)
    for idx in all_idx:
        s = _bits_le(int(idx), n)
        if s not in out:
            out.append(s)
        if len(out) == k:
            break
    return out


def _apply_flip_noise(tpm_det: np.ndarray, eps: float) -> np.ndarray:
    return np.where(tpm_det > 0.5, 1.0 - eps, eps).astype(float)


def _analytic_cm_from_tpm(tpm: np.ndarray, atol: float = 1e-12) -> np.ndarray:
    n = tpm.shape[1]
    cm = np.zeros((n, n), dtype=int)
    for a in range(n):
        bit = 1 << a
        for idx in range(1 << n):
            if idx & bit:
                continue
            diff = np.abs(tpm[idx] - tpm[idx | bit])
            for b in range(n):
                if diff[b] > atol:
                    cm[a, b] = 1
    return cm


# ---------------------------------------------------------------------------
# Family 1: symmetric_triads_quads (72 forms: 36 n=3 + 36 n=4)
# ---------------------------------------------------------------------------


def _build_symmetric_triads_quads(rng: np.random.Generator) -> List[CorpusForm]:
    forms: List[CorpusForm] = []

    def rules_n3(x):
        a, b, c = x
        return {
            "sym_xor": (b ^ c, a ^ c, a ^ b),
            "sym_and": (b & c, a & c, a & b),
            "sym_or": (b | c, a | c, a | b),
            "sym_maj": (int(a + b + c >= 2),) * 3,
            "sym_cycle": (c, a, b),
            "sym_bidir_ring": (b ^ c, a ^ c, a | b),
            "hub_xor": (b ^ c, a, a),
            "hub_and": (b & c, a, a),
            "hub_or": (b | c, a, a),
            "veto_triad": (b & (1 - c), a & c, a ^ b),
            "parity_self": (a ^ b, b ^ c, c ^ a),
            "nand_sym": (1 - (b & c), 1 - (a & c), 1 - (a & b)),
        }

    names_n3 = list(rules_n3((0, 0, 0)).keys())
    for rname in names_n3:
        tpm_det = np.zeros((8, 3), dtype=float)
        for idx in range(8):
            s = _bits_le(idx, 3)
            tpm_det[idx] = rules_n3(s)[rname]
        for eps in (0.0, 0.05, 0.15):
            tpm = _apply_flip_noise(tpm_det, eps)
            cm = _analytic_cm_from_tpm(tpm, atol=1e-12)
            forms.append(
                CorpusForm(
                    form_id=f"sym3_{rname}_e{int(round(eps*100)):02d}",
                    family="symmetric_triads_quads",
                    n=3,
                    tpm=tpm,
                    true_cm=cm,
                    has_absent_edges=bool(np.any(cm == 0)),
                    weak_edge_strength=None,
                    states=_pick_states(3, 3, rng),
                    perm=_deterministic_perm(rng, 3),
                )
            )

    def rules_n4(x):
        a, b, c, d = x
        return {
            "quad_xor_ring": (b ^ d, a ^ c, b ^ d, a ^ c),
            "quad_and_ring": (b & d, a & c, b & d, a & c),
            "quad_or_ring": (b | d, a | c, b | d, a | c),
            "quad_maj3": (
                int(b + c + d >= 2),
                int(a + c + d >= 2),
                int(a + b + d >= 2),
                int(a + b + c >= 2),
            ),
            "quad_cycle": (d, a, b, c),
            "quad_hub_xor": (b ^ c ^ d, a, a, a),
            "quad_hub_and": (b & c & d, a, a, a),
            "quad_two_dyads_coupled": (b ^ c, a, d ^ a, c),
            "quad_parity_all": (a ^ b ^ c, b ^ c ^ d, c ^ d ^ a, d ^ a ^ b),
            "quad_veto_mix": (b & (1 - d), a | c, b ^ d, a & c),
            "quad_and_xor_pair": (b & c, a ^ d, a & d, b ^ c),
            "quad_sym_k2": (
                int(a + b + c + d >= 2),
                int(a + b + c + d >= 2),
                int(a + b + c + d >= 2),
                int(a + b + c + d >= 2),
            ),
        }

    names_n4 = list(rules_n4((0, 0, 0, 0)).keys())
    for rname in names_n4:
        tpm_det = np.zeros((16, 4), dtype=float)
        for idx in range(16):
            s = _bits_le(idx, 4)
            tpm_det[idx] = rules_n4(s)[rname]
        for eps in (0.0, 0.05, 0.15):
            tpm = _apply_flip_noise(tpm_det, eps)
            cm = _analytic_cm_from_tpm(tpm, atol=1e-12)
            forms.append(
                CorpusForm(
                    form_id=f"sym4_{rname}_e{int(round(eps*100)):02d}",
                    family="symmetric_triads_quads",
                    n=4,
                    tpm=tpm,
                    true_cm=cm,
                    has_absent_edges=bool(np.any(cm == 0)),
                    weak_edge_strength=None,
                    states=_pick_states(4, 2, rng),
                    perm=_deterministic_perm(rng, 4),
                )
            )
    return forms


# ---------------------------------------------------------------------------
# Family 2: stochastic_logistic (72 forms: 30 n=3 + 30 n=4 + 12 n=5)
# ---------------------------------------------------------------------------


def _logistic_tpm(W: np.ndarray, b: np.ndarray, beta: float) -> np.ndarray:
    n = W.shape[0]
    tpm = np.zeros((1 << n, n), dtype=float)
    for idx in range(1 << n):
        x = np.array(_bits_le(idx, n), dtype=float)
        z = beta * (x @ W + b)
        z = np.clip(z, -30.0, 30.0)
        tpm[idx] = 1.0 / (1.0 + np.exp(-z))
    return tpm


def _build_stochastic_logistic(rng: np.random.Generator) -> List[CorpusForm]:
    forms: List[CorpusForm] = []
    counts = [(3, 30, 3), (4, 30, 3), (5, 12, 2)]
    betas = (1.5, 3.0, 6.0)
    for n, count, n_states in counts:
        for i in range(count):
            beta = betas[i % len(betas)]
            mode = i % 3
            if mode == 0:
                A = rng.choice([-1.0, 0.0, 1.0], size=(n, n), p=[0.25, 0.35, 0.40])
                W = 0.5 * (A + A.T)
                np.fill_diagonal(W, rng.choice([0.0, 0.5], size=n))
                b = np.full(n, -0.5 * (n - 1) * 0.25)
            elif mode == 1:
                W = np.zeros((n, n), dtype=float)
                for u in range(n):
                    W[u, (u + 1) % n] = 1.0
                    W[u, (u - 1) % n] = float(rng.choice([-1.0, 0.0, 1.0]))
                b = rng.uniform(-0.8, 0.4, size=n)
            else:
                W = rng.normal(0.0, 1.0, size=(n, n))
                mask = rng.random((n, n)) < 0.65
                W = W * mask
                b = rng.uniform(-0.5, 0.5, size=n)
            tpm = _logistic_tpm(W, b, beta)
            cm = (np.abs(W) > 1e-12).astype(int)
            forms.append(
                CorpusForm(
                    form_id=f"log{n}_m{mode}_b{int(beta*10):02d}_{i:02d}",
                    family="stochastic_logistic",
                    n=n,
                    tpm=tpm,
                    true_cm=cm,
                    has_absent_edges=bool(np.any(cm == 0)),
                    weak_edge_strength=None,
                    states=_pick_states(n, n_states, rng),
                    perm=_deterministic_perm(rng, n),
                )
            )
    return forms


# ---------------------------------------------------------------------------
# Family 3: weighted_quorums (48 forms: 16 n=3 + 24 n=4 + 8 n=5)
# ---------------------------------------------------------------------------


def _quorum_tpm(
    weights: Tuple[int, ...],
    q: int,
    eta: float,
    rho: float = 0.0,
) -> np.ndarray:
    n = len(weights) + 1
    tpm = np.zeros((1 << n, n), dtype=float)
    for idx in range(1 << n):
        s = _bits_le(idx, n)
        S = s[0]
        parties = s[1:]
        vote = int(sum(w * p for w, p in zip(weights, parties)) >= q)
        p_S = (1.0 - eta) if vote == 1 else eta
        p_party_base = (1.0 - eta) if S == 1 else eta
        tpm[idx, 0] = p_S
        for j in range(1, n):
            if rho > 0.0:
                p_j = (1.0 - rho * 0.25) * p_party_base + (rho * 0.25) * (
                    (1.0 - eta) if parties[j - 1] == 1 else eta
                )
            else:
                p_j = p_party_base
            tpm[idx, j] = np.clip(p_j, 0.0, 1.0)
    return tpm


def _build_weighted_quorums(rng: np.random.Generator) -> List[CorpusForm]:
    forms: List[CorpusForm] = []

    specs_n3 = [
        ("11q1", (1, 1), 1),
        ("11q2", (1, 1), 2),
        ("21q2", (2, 1), 2),
        ("21q3", (2, 1), 3),
    ]
    for name, w, q in specs_n3:
        for eta, rho in ((0.0, 0.0), (0.10, 0.0), (0.30, 0.0), (0.35, 0.75)):
            tpm = _quorum_tpm(w, q, eta, rho)
            cm = _analytic_cm_from_tpm(tpm, atol=1e-12)
            forms.append(
                CorpusForm(
                    form_id=f"q3_{name}_e{int(eta*100):02d}_r{int(rho*100):02d}",
                    family="weighted_quorums",
                    n=3,
                    tpm=tpm,
                    true_cm=cm,
                    has_absent_edges=bool(np.any(cm == 0)),
                    weak_edge_strength=None,
                    states=_pick_states(3, 3, rng),
                    perm=_deterministic_perm(rng, 3),
                )
            )

    specs_n4 = [
        ("111q1", (1, 1, 1), 1),
        ("111q2", (1, 1, 1), 2),
        ("111q3", (1, 1, 1), 3),
        ("211q2", (2, 1, 1), 2),
        ("211q3", (2, 1, 1), 3),
        ("321q4", (3, 2, 1), 4),
    ]
    for name, w, q in specs_n4:
        for eta, rho in ((0.0, 0.0), (0.10, 0.0), (0.30, 0.0), (0.35, 0.75)):
            tpm = _quorum_tpm(w, q, eta, rho)
            cm = _analytic_cm_from_tpm(tpm, atol=1e-12)
            forms.append(
                CorpusForm(
                    form_id=f"q4_{name}_e{int(eta*100):02d}_r{int(rho*100):02d}",
                    family="weighted_quorums",
                    n=4,
                    tpm=tpm,
                    true_cm=cm,
                    has_absent_edges=bool(np.any(cm == 0)),
                    weak_edge_strength=None,
                    states=_pick_states(4, 2, rng),
                    perm=_deterministic_perm(rng, 4),
                )
            )

    specs_n5 = [
        ("1111q2", (1, 1, 1, 1), 2),
        ("2111q3", (2, 1, 1, 1), 3),
        ("2211q3", (2, 2, 1, 1), 3),
        ("3221q4", (3, 2, 2, 1), 4),
    ]
    for name, w, q in specs_n5:
        for eta, rho in ((0.05, 0.0), (0.35, 0.75)):
            tpm = _quorum_tpm(w, q, eta, rho)
            cm = _analytic_cm_from_tpm(tpm, atol=1e-12)
            forms.append(
                CorpusForm(
                    form_id=f"q5_{name}_e{int(eta*100):02d}_r{int(rho*100):02d}",
                    family="weighted_quorums",
                    n=5,
                    tpm=tpm,
                    true_cm=cm,
                    has_absent_edges=bool(np.any(cm == 0)),
                    weak_edge_strength=None,
                    states=_pick_states(5, 1, rng),
                    perm=_deterministic_perm(rng, 5),
                )
            )
    return forms


# ---------------------------------------------------------------------------
# Family 4: macro_timescale_pk (60 forms: 30 n=3 + 30 n=4)
# ---------------------------------------------------------------------------


def _matrix_power_marginal_tpm(tpm_1: np.ndarray, k: int) -> np.ndarray:
    p1 = convert.state_by_node2state_by_state(tpm_1)
    pk = np.linalg.matrix_power(p1, k)
    return convert.to_2dimensional(convert.state_by_state2state_by_node(pk))


def _build_macro_timescale_pk(rng: np.random.Generator) -> List[CorpusForm]:
    forms: List[CorpusForm] = []

    def base_n3(x):
        a, b, c = x
        return {
            "const_c": (b, a, 0),
            "dyad_plus_iso": (b, a, c),
            "hub_bipartite": (b ^ c, a, a),
            "feedforward": (0, a, b),
            "cycle3": (c, a, b),
        }

    for name in base_n3((0, 0, 0)).keys():
        tpm_det = np.zeros((8, 3), dtype=float)
        for idx in range(8):
            tpm_det[idx] = base_n3(_bits_le(idx, 3))[name]
        for eps in (0.01, 0.05, 0.10):
            tpm1 = _apply_flip_noise(tpm_det, eps)
            for k in (2, 3):
                tpmk = _matrix_power_marginal_tpm(tpm1, k)
                true_cm = _analytic_cm_from_tpm(tpmk, atol=1e-10)
                forms.append(
                    CorpusForm(
                        form_id=f"pk3_{name}_e{int(eps*100):02d}_k{k}",
                        family="macro_timescale_pk",
                        n=3,
                        tpm=tpmk,
                        true_cm=true_cm,
                        has_absent_edges=bool(np.any(true_cm == 0)),
                        weak_edge_strength=None,
                        states=_pick_states(3, 3, rng),
                        perm=_deterministic_perm(rng, 3),
                    )
                )

    def base_n4(x):
        a, b, c, d = x
        return {
            "cycle4": (d, a, b, c),
            "triad_plus_const": (b ^ c, a & c, a ^ b, 0),
            "triad_plus_iso": (b ^ c, a ^ c, a ^ b, d),
            "hub4_bipartite": (b ^ c ^ d, a, a, a),
            "two_dyads": (b, a, d, c),
        }

    for name in base_n4((0, 0, 0, 0)).keys():
        tpm_det = np.zeros((16, 4), dtype=float)
        for idx in range(16):
            tpm_det[idx] = base_n4(_bits_le(idx, 4))[name]
        for eps in (0.01, 0.05, 0.10):
            tpm1 = _apply_flip_noise(tpm_det, eps)
            for k in (2, 3):
                tpmk = _matrix_power_marginal_tpm(tpm1, k)
                true_cm = _analytic_cm_from_tpm(tpmk, atol=1e-10)
                forms.append(
                    CorpusForm(
                        form_id=f"pk4_{name}_e{int(eps*100):02d}_k{k}",
                        family="macro_timescale_pk",
                        n=4,
                        tpm=tpmk,
                        true_cm=true_cm,
                        has_absent_edges=bool(np.any(true_cm == 0)),
                        weak_edge_strength=None,
                        states=_pick_states(4, 2, rng),
                        perm=_deterministic_perm(rng, 4),
                    )
                )
    return forms


# ---------------------------------------------------------------------------
# Family 5: readonly_observer (40 forms: 20 n=3 + 20 n=4)
# ---------------------------------------------------------------------------


def _build_readonly_observer(rng: np.random.Generator) -> List[CorpusForm]:
    forms: List[CorpusForm] = []

    core2_rules = {
        "copy_dyad": lambda a, b: (b, a),
        "xor_dyad": lambda a, b: (a ^ b, a),
        "and_dyad": lambda a, b: (a & b, a | b),
        "nand_dyad": lambda a, b: (1 - (a & b), a),
    }
    for cname, fn in core2_rules.items():
        for tau, roundtrip in ((0.5, False), (0.8, False), (0.8, True), (0.95, True)):
            tpm = np.zeros((8, 3), dtype=float)
            eps = 0.05
            for idx in range(8):
                a, b, t = _bits_le(idx, 3)
                na, nb = fn(a, b)
                pa = (1.0 - eps) if na else eps
                pb = (1.0 - eps) if nb else eps
                pt = tau if a else (1.0 - tau)
                tpm[idx] = (pa, pb, pt)
            if roundtrip:
                sbs = convert.state_by_node2state_by_state(tpm)
                sbs = sbs / sbs.sum(axis=1, keepdims=True)
                tpm = convert.to_2dimensional(convert.state_by_state2state_by_node(sbs))
                tpm = np.clip(tpm + rng.normal(0.0, 2e-16, size=tpm.shape), 0.0, 1.0)
            true_cm = _analytic_cm_from_tpm(tpm, atol=1e-10)
            true_cm[2, :] = 0
            forms.append(
                CorpusForm(
                    form_id=f"obs3_{cname}_t{int(tau*100):02d}_{'rt' if roundtrip else 'ex'}",
                    family="readonly_observer",
                    n=3,
                    tpm=tpm,
                    true_cm=true_cm,
                    has_absent_edges=True,
                    weak_edge_strength=None,
                    states=_pick_states(3, 3, rng),
                    perm=_deterministic_perm(rng, 3),
                )
            )

    for r_idx, r_val in enumerate((1e-6, 1e-4, 1e-3, 1e-2)):
        tpm = np.zeros((8, 3), dtype=float)
        eps = 0.05
        for idx in range(8):
            a, b, t = _bits_le(idx, 3)
            pa = ((1.0 - eps) if b else eps) * (1.0 - r_val) + (0.9 if t else 0.1) * r_val
            pb = (1.0 - eps) if a else eps
            pt = 0.85 if a else 0.15
            tpm[idx] = (pa, pb, pt)
        true_cm = np.array([[0, 1, 1], [1, 0, 0], [1, 0, 0]], dtype=int)
        forms.append(
            CorpusForm(
                form_id=f"obs3_weak_r{r_idx}",
                family="readonly_observer",
                n=3,
                tpm=tpm,
                true_cm=true_cm,
                has_absent_edges=True,
                weak_edge_strength=r_val,
                states=_pick_states(3, 3, rng),
                perm=_deterministic_perm(rng, 3),
            )
        )

    core3_rules = {
        "and_core": lambda u, p, c: (p, u & c, p),
        "xor_core": lambda u, p, c: (p ^ c, u ^ c, u ^ p),
        "asym_core": lambda u, p, c: (p, u | c, p & u),
        "maj_core": lambda u, p, c: (int(u + p + c >= 2), u ^ c, p),
    }
    for cname, fn in core3_rules.items():
        for tau, roundtrip in ((0.5, False), (0.8, False), (0.8, True), (0.95, True)):
            tpm = np.zeros((16, 4), dtype=float)
            eps = 0.05
            for idx in range(16):
                u, p, c, t = _bits_le(idx, 4)
                nu, np_, nc = fn(u, p, c)
                pu = (1.0 - eps) if nu else eps
                pp = (1.0 - eps) if np_ else eps
                pc = (1.0 - eps) if nc else eps
                pt = tau if p else (1.0 - tau)
                tpm[idx] = (pu, pp, pc, pt)
            if roundtrip:
                sbs = convert.state_by_node2state_by_state(tpm)
                sbs = sbs / sbs.sum(axis=1, keepdims=True)
                tpm = convert.to_2dimensional(convert.state_by_state2state_by_node(sbs))
                tpm = np.clip(tpm + rng.normal(0.0, 2e-16, size=tpm.shape), 0.0, 1.0)
            true_cm = _analytic_cm_from_tpm(tpm, atol=1e-10)
            true_cm[3, :] = 0
            forms.append(
                CorpusForm(
                    form_id=f"obs4_{cname}_t{int(tau*100):02d}_{'rt' if roundtrip else 'ex'}",
                    family="readonly_observer",
                    n=4,
                    tpm=tpm,
                    true_cm=true_cm,
                    has_absent_edges=True,
                    weak_edge_strength=None,
                    states=_pick_states(4, 2, rng),
                    perm=_deterministic_perm(rng, 4),
                )
            )

    for r_idx, r_val in enumerate((1e-6, 1e-4, 1e-3, 1e-2)):
        tpm = np.zeros((16, 4), dtype=float)
        eps = 0.05
        for idx in range(16):
            u, p, c, t = _bits_le(idx, 4)
            pu = ((1.0 - eps) if p else eps) * (1.0 - r_val) + (0.9 if t else 0.1) * r_val
            pp = (1.0 - eps) if (u & c) else eps
            pc = (1.0 - eps) if p else eps
            pt = 0.85 if p else 0.15
            tpm[idx] = (pu, pp, pc, pt)
        true_cm = _analytic_cm_from_tpm(tpm, atol=1e-12)
        true_cm[3, 0] = 1
        forms.append(
            CorpusForm(
                form_id=f"obs4_weak_r{r_idx}",
                family="readonly_observer",
                n=4,
                tpm=tpm,
                true_cm=true_cm,
                has_absent_edges=True,
                weak_edge_strength=r_val,
                states=_pick_states(4, 2, rng),
                perm=_deterministic_perm(rng, 4),
            )
        )
    return forms


# ---------------------------------------------------------------------------
# Family 6: near_identity_chains (32 forms: 16 n=3 + 16 n=4)
# ---------------------------------------------------------------------------


def _build_near_identity_chains(rng: np.random.Generator) -> List[CorpusForm]:
    forms: List[CorpusForm] = []
    lambdas = (0.9, 0.99, 0.999, 0.9999)

    base3 = {
        "xor": lambda a, b, c: (b ^ c, a ^ c, a ^ b),
        "and": lambda a, b, c: (b & c, a & c, a & b),
        "hub": lambda a, b, c: (b ^ c, a, a),
        "cyc": lambda a, b, c: (c, a, b),
    }
    for name, fn in base3.items():
        for lam in lambdas:
            tpm = np.zeros((8, 3), dtype=float)
            for idx in range(8):
                s = _bits_le(idx, 3)
                f = fn(*s)
                tpm[idx] = [lam * s[i] + (1.0 - lam) * f[i] for i in range(3)]
            cm = _analytic_cm_from_tpm(tpm, atol=1e-12)
            forms.append(
                CorpusForm(
                    form_id=f"nid3_{name}_l{str(lam).replace('.', '')}",
                    family="near_identity_chains",
                    n=3,
                    tpm=tpm,
                    true_cm=cm,
                    has_absent_edges=bool(np.any(cm == 0)),
                    weak_edge_strength=None,
                    states=_pick_states(3, 3, rng),
                    perm=_deterministic_perm(rng, 3),
                )
            )

    base4 = {
        "xor": lambda a, b, c, d: (b ^ d, a ^ c, b ^ d, a ^ c),
        "and": lambda a, b, c, d: (b & d, a & c, b & d, a & c),
        "hub": lambda a, b, c, d: (b ^ c ^ d, a, a, a),
        "cyc": lambda a, b, c, d: (d, a, b, c),
    }
    for name, fn in base4.items():
        for lam in lambdas:
            tpm = np.zeros((16, 4), dtype=float)
            for idx in range(16):
                s = _bits_le(idx, 4)
                f = fn(*s)
                tpm[idx] = [lam * s[i] + (1.0 - lam) * f[i] for i in range(4)]
            cm = _analytic_cm_from_tpm(tpm, atol=1e-12)
            forms.append(
                CorpusForm(
                    form_id=f"nid4_{name}_l{str(lam).replace('.', '')}",
                    family="near_identity_chains",
                    n=4,
                    tpm=tpm,
                    true_cm=cm,
                    has_absent_edges=bool(np.any(cm == 0)),
                    weak_edge_strength=None,
                    states=_pick_states(4, 2, rng),
                    perm=_deterministic_perm(rng, 4),
                )
            )
    return forms


def build_corpus(seed: int = 20261218, quick: bool = False) -> List[CorpusForm]:
    """Build the full 324-form corpus (or a 36-form stratified --quick subset)."""
    rng = np.random.default_rng(seed)
    all_forms = (
        _build_symmetric_triads_quads(rng)
        + _build_stochastic_logistic(rng)
        + _build_weighted_quorums(rng)
        + _build_macro_timescale_pk(rng)
        + _build_readonly_observer(rng)
        + _build_near_identity_chains(rng)
    )
    if not quick:
        return all_forms

    by_fam: Dict[str, List[CorpusForm]] = {}
    for f in all_forms:
        by_fam.setdefault(f.family, []).append(f)

    quick_forms: List[CorpusForm] = []
    for fam, flist in by_fam.items():
        if fam == "readonly_observer":
            ro = [f for f in flist if f.weak_edge_strength is None]
            wk = [f for f in flist if f.weak_edge_strength is not None]
            step = max(1, len(ro) // 4)
            quick_forms.extend(ro[::step][:4])
            quick_forms.extend(wk[:2])
        else:
            step = max(1, len(flist) // 6)
            chosen = flist[::step][:6]
            n5 = [f for f in flist if f.n == 5]
            if n5 and not any(f.n == 5 for f in chosen):
                chosen[-1] = n5[0]
            quick_forms.extend(chosen)
    for qf in quick_forms:
        if qf.n >= 4:
            qf.states = qf.states[:1]
        else:
            qf.states = qf.states[:2]
    return quick_forms
