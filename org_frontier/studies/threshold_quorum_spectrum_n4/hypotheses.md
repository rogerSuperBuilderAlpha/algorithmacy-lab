# Pre-Registered Hypotheses: Threshold / Quorum Spectrum of Human vs Algorithmic Nodes (n = 4)

- **Study path**: `org_frontier/studies/threshold_quorum_spectrum_n4/`
- **Branch**: `study/dec18-threshold-spectrum-n4`
- **Date**: 2026-12-18
- **Instrument**: Exact IIT 4.0 `pyphi.new_big_phi.sia()` (PyPhi pinned `1.2.1.dev1470+gb78d0e342`), evaluated across all 11 multi-node subsets (6 pairs, 4 triples, 1 full 4-node system) $\times$ 16 binary states = 176 exact `sia()` calls per network.
- **Pre-registration commitment**: This file is committed alone (Commit 1) before any PyPhi code is written or executed.

---

## 1. Research Question

In a 4-node human–algorithm–outcome system, each node fires only when enough of its inputs are on. Does the **firing threshold** (the quorum a node demands) change how integrated the system is, and does it matter whether the **human** nodes and the **algorithmic/outcome** nodes demand the same quorum or different ones? Sweeping the human threshold $k_H$ against the algorithmic threshold $k_A$ asks whether integration peaks at majority rule, whether OR and AND are exact mirror images, whether mismatched thresholds break integration, what self-memory (self-loops) does, and whether strict human thresholds push humans out of the winning complex.

---

## 2. Distinct Causal Model

Four binary nodes $s = (H_1, H_2, A, O) \in \{0, 1\}^4$, ordered `(H1, H2, A, O)`: two human peers, one algorithmic node, one outcome node.

### Topologies (connectivity matrix `CM[src, dst] = 1` iff `src → dst`)
| Topology | Edges | In-degree of every node |
|---|---|---|
| `K4` complete clique, no self-loops | 12 | $d = 3$ (the other three nodes) |
| `K4P` `K_4+`, complete with self-loops | 16 | $d = 4$ (the other three nodes plus itself) |

### Threshold rules
Node $j$ has threshold $k_j = k_H$ if $j \in \{H_1, H_2\}$ and $k_j = k_A$ if $j \in \{A, O\}$. Let $\sigma_j(s)$ be the number of $j$'s in-neighbours (including itself on `K4P`) that are 1. The deterministic output is
$$f_j(s) = \mathbb{1}[\sigma_j(s) \ge k_j].$$
Labels: $k = 1$ = OR, $k = 2$ = MAJ (strict majority of 3 inputs on `K4`; "at least 2 of 4" on `K4P`), $k = 3$ = AND on `K4` ("at least 3 of 4" on `K4P`), $k = 4$ = AND on `K4P`.

### Coupling and noise
The coupling $c \in \{0.5, 1.0\}$ shrinks each node's deterministic output toward chance, and channel noise $\varepsilon$ then mixes toward uniform:
$$P(j' = 1 \mid s) = (1 - 2\varepsilon)\,\big[\tfrac{1}{2} + c\,(f_j(s) - \tfrac{1}{2})\big] + \varepsilon.$$
At $c = 1.0$ this is the standard noisy threshold channel $P = (1-2\varepsilon) f_j + \varepsilon$; at $c = 0.5$ the rule's swing is halved ($P \in \{0.5 \pm 0.25(1-2\varepsilon)\}$). All edges are causal under both couplings when $\varepsilon < 0.5$.

### Experimental grid
- **Main grid**: 9 threshold pairs $(k_H, k_A) \in \{1, 2, 3\}^2$ $\times$ 2 topologies $\times$ 2 couplings at $\varepsilon = 0.05$ = **36** networks, plus the homogeneous `K4P` diagonal extension $(k_H, k_A) = (4, 4)$ at both couplings, $\varepsilon = 0.05$ = **2** networks.
- **Corner noise sweeps**: $\varepsilon \in \{0.0, 0.01, 0.05, 0.15, 0.30, 0.50\}$ on the four corner pairs $\{(1,1), (1,3), (3,1), (3,3)\}$ $\times$ 2 topologies at $c = 1.0$; $\varepsilon = 0.05$ overlaps the main grid, adding $4 \times 2 \times 5 = $ **40** networks.
- **Total: 78 unique 4-node networks** (13,728 exact `sia()` calls for the main sweep, plus controls and audit probes).

---

## 3. Pre-Registered Hypotheses (H1–H6)

All $\Phi$ comparisons use clamped $\Phi = \max(0.0, \text{raw } \text{sia.phi})$, while every negative raw `sia.phi` is logged for the PyPhi 4.0 audit. A subset uniquely wins a state if it has the strictly highest clamped $\Phi > 10^{-9}$ among the 11 multi-node subsets (ties within $10^{-9}$ are ties). $\Phi_4$ is the clamped $\Phi$ of the full system $\{H_1, H_2, A, O\}$, averaged over the 16 states. Cells are written $(k_H, k_A)$.

- **H1 (Majority beats OR and AND on `K4`)**: On `K4` at $\varepsilon = 0.05$, for **both** couplings $c \in \{0.5, 1.0\}$, the homogeneous majority cell $(2, 2)$ has strictly higher mean $\Phi_4$ than both $(1, 1)$ and $(3, 3)$: $\Phi_4(2,2) > \Phi_4(1,1)$ and $\Phi_4(2,2) > \Phi_4(3,3)$.
- **H2 (Exact OR/AND duality)**: On `K4` ($d = 3$), the map $s \mapsto \bar s$ (flip every bit) sends the $(1,1)$ network to the $(3,3)$ network, because $\sigma_j(\bar s) = 3 - \sigma_j(s)$ and "$\sigma \ge 1$" becomes "$\sigma \le 2$", i.e. NOT "$\sigma \ge 3$". Therefore, at $\varepsilon = 0.05$ and both couplings, $(1,1)$ and $(3,3)$ on `K4` agree within $10^{-9}$ on mean $\Phi_4$ and on clamped $\Phi$ of every subset in complementary states. On `K4P` ($d = 4$) the dual of $k$ is $5 - k$, so the prediction is instead $(1,1) \equiv (4,4)$ and $(2,2) \equiv (3,3)$, while $(1,1)$ vs $(3,3)$ is **not** predicted to agree. Raw `sia.phi` disagreements are logged as PyPhi defects.
- **H3 (Threshold mismatch lowers integration)**: On `K4` at $\varepsilon = 0.05$, $c = 1.0$, each mismatched corner $(1,3)$ and $(3,1)$ has mean $\Phi_4$ strictly below the mean of the homogeneous diagonal $\{(1,1), (2,2), (3,3)\}$. The same comparison is reported for $c = 0.5$ and for `K4P`.
- **H4 (Self-loops reduce integration)**: At $\varepsilon = 0.05$, $c = 1.0$, for **every** one of the 9 threshold pairs, mean $\Phi_4$ on `K4P` is strictly lower than on `K4`. The count of pairs satisfying this at $c = 0.5$ is reported.
- **H5 (Strict human thresholds exclude humans)**: Inclusion of the human pair is the fraction of states with positive winning $\Phi$ in which **every** tied winning subset contains both `H1` and `H2`. On `K4` at $\varepsilon = 0.05$, $c = 1.0$, averaging over $k_A \in \{1, 2, 3\}$, human-pair inclusion is strictly higher under the permissive human threshold $k_H = 1$ than under the strict human threshold $k_H = 3$. Single-human inclusion (`H1` or `H2` in at least one winning subset) is reported alongside.
- **H6 (PyPhi 4.0 upstream audit)**: Running this study against pinned PyPhi `b78d0e342` reproduces $\ge 7/10$ documented upstream defects on this study's networks (negative raw `sia.phi`, relabeling asymmetry, `infer_cm()` false/missing edges, `cm=None` slowdown/drift, `1e-9` ghost edge, `maximal_complex()` singletons/flips/`NullPhiStructure`, `StateUnreachableError` pickle doubling, `conditionally_independent()` on 2D TPM, `_cut_matrices(4, symmetric=True)` asymmetry, `jsonify.dumps(sia)` warnings/tie drops), with all 77 `site-packages/pyphi/**/*.py` files untouched.

---

## 4. Pre-Registered Controls (C1–C3)

- **C1 (Analytical TPM/CM & maximum-noise null)**: Every TPM has shape `(16, 4)`, entries in `[0, 1]`, matches the closed-form coupling/noise equation within $10^{-12}$, every structural CM edge is a functional dependence for $\varepsilon < 0.5$, and at $\varepsilon = 0.50$ clamped $\Phi = 0$ across all 11 subsets $\times$ 16 states of every $\varepsilon = 0.50$ cell.
- **C2 (Relabeling invariance, raw + clamped)**: Both topologies are symmetric under swapping the two humans `(H2, H1, A, O)`, swapping `A` and `O` `(H1, H2, O, A)`, and full reversal `(O, A, H2, H1)`. At $\varepsilon = 0.05$, $c = 1.0$, all homogeneous cells $(k, k)$ on both topologies (plus `(4,4)` on `K4P`) are checked under all three relabelings, for every subset $\times$ state. Raw and clamped discrepancies are reported separately; any clamped discrepancy $> 10^{-9}$ fails C2 and is flagged as a PyPhi 4.0 upstream defect. The swap `H1 ↔ H2` is also checked on the heterogeneous cells $(1,3)$ and $(3,1)$.
- **C3 (PyPhi disk integrity & quick-mode determinism)**: Combined SHA-256 across all 77 `site-packages/pyphi/**/*.py` files remains `54e4f3f404e52b9604cb7c08afd6eacc8c8d975a79bbe2c038d7089e5716d471` before and after execution, and `--quick --jobs 2` completes deterministically in `< 45 s`.
