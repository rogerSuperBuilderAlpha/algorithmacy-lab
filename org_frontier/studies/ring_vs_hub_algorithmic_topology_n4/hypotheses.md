# Pre-Registered Hypotheses: Peer-to-Peer Ring vs. Centralized Algorithmic Hub Topology (n = 4)

- **Study path**: `org_frontier/studies/ring_vs_hub_algorithmic_topology_n4/`
- **Branch**: `study/dec18-cyclic-ring-vs-star-n4`
- **Date**: 2026-12-18
- **Instrument**: Exact IIT 4.0 `pyphi.new_big_phi.sia()` (PyPhi pinned `1.2.1.dev1470+gb78d0e342`), evaluated across all 11 multi-node subsets (6 pairs, 4 triples, 1 full 4-node system) $\times$ 16 binary states.
- **Pre-registration commitment**: This file is committed alone (Commit 1) before any PyPhi code is written or executed.

---

## 1. Research Question

When three human peers coordinate in a decentralized peer-to-peer ring and an algorithmic platform hub progressively centralizes their communication into a hub-and-spoke star, does centralization **raise** or **destroy** whole-system integrated information ($\Phi_4$) relative to the peer-to-peer ring—and how does that depend on hub reciprocity (top-down broadcast vs. bidirectional feedback) and the aggregation rule (`AND`, `XOR`, `MAJ`)?

---

## 2. Distinct Causal Model (Ring-to-Hub Topology Interpolation)

Four binary nodes $s = (h_1, h_2, h_3, a) \in \{0, 1\}^4$ ordered `(H1, H2, H3, A)`:
- `H1, H2, H3` (indices `0, 1, 2`): three symmetric human peers.
- `A` (index `3`): central algorithmic platform hub.

### Parameters
1. **Hub centralization** $w \in \{0.0, 0.25, 0.50, 0.75, 1.0\}$: fraction of each human peer's coordination input routed through the algorithmic hub `A` instead of direct peer-to-peer ring links.
2. **Hub reciprocity (bidirectional feedback)** $r \in \{0.0, 0.50, 1.0\}$: weight of upward feedback from `(H1, H2, H3)` into `A` vs. hub self-inertia.
   - $r = 0.0$: top-down broadcast hub (`A` self-persists with noise $\varepsilon$, ignoring human peers).
   - $r = 1.0$: full bidirectional feedback (`A` aggregates all three peers via $f_{\text{rule}}$).
3. **Coordination / aggregation rule** $\text{rule} \in \{\text{AND}, \text{XOR}, \text{MAJ}\}$:
   - Peer-ring 2-input function $g_{\text{rule}}(x, y)$ on each peer's two ring neighbors $(h_{\text{prev}(i)}, h_{\text{next}(i)})$:
     - `AND`: $g_{\text{AND}}(x, y) = x \cdot y$
     - `XOR`: $g_{\text{XOR}}(x, y) = x \oplus y$
     - `MAJ`: $g_{\text{MAJ}}(x, y) = \frac{1}{2}(x + y)$ (1 if both peers agree on 1, 0 if both agree on 0, 0.5 if split)
   - Hub 3-input aggregation function $f_{\text{rule}}(h_1, h_2, h_3)$:
     - `AND`: $f_{\text{AND}}(h_1, h_2, h_3) = h_1 \cdot h_2 \cdot h_3$
     - `XOR`: $f_{\text{XOR}}(h_1, h_2, h_3) = h_1 \oplus h_2 \oplus h_3$
     - `MAJ`: $f_{\text{MAJ}}(h_1, h_2, h_3) = \mathbf{1}[h_1 + h_2 + h_3 \ge 2]$
4. **Channel noise** $\varepsilon \in \{0.0, 0.01, 0.05, 0.15, 0.30, 0.50\}$.

### Exact Transition Equations (State-by-Node TPM)
For each human peer $i \in \{0, 1, 2\}$ with ring neighbors $(h_{\text{prev}(i)}, h_{\text{next}(i)})$:
$$p_{H_i}^{\text{det}}(s) = (1 - w)\, g_{\text{rule}}(h_{\text{prev}(i)}, h_{\text{next}(i)}) + w\, a$$
$$P(H_i' = 1 \mid s) = (1 - 2\varepsilon)\, p_{H_i}^{\text{det}}(s) + \varepsilon$$

For the central algorithmic hub `A` (index 3):
$$p_A^{\text{det}}(s) = (1 - r)\, a + r\, f_{\text{rule}}(h_1, h_2, h_3)$$
$$P(A' = 1 \mid s) = (1 - 2\varepsilon)\, p_A^{\text{det}}(s) + \varepsilon$$

### Exact Analytical Connectivity Matrix (CM)
- $H_j \to H_i$ ($j \neq i$) iff $w < 1.0$; self-loop $H_i \to H_i$ is always $0$.
- $A \to H_i$ iff $w > 0.0$.
- $H_j \to A$ iff $r > 0.0$; self-loop $A \to A$ iff $r < 1.0$.

### Experimental Grid
- **Main grid**: $5 \times 3 \times 3 = 45$ networks at $\varepsilon = 0.05$.
- **Noise sweep**: $\varepsilon \in \{0.0, 0.01, 0.05, 0.15, 0.30, 0.50\}$ across 4 structural corners:
  1. Pure peer-to-peer ring: $(w = 0.0, r = 0.0)$
  2. Ring + passive algorithmic observer: $(w = 0.0, r = 1.0)$
  3. Hybrid ring + bidirectional hub: $(w = 0.50, r = 1.0)$
  4. Pure centralized bidirectional star: $(w = 1.0, r = 1.0)$
  $\times 3$ rules $= 72$ corner-noise cells (60 additional unique networks beyond the 12 overlapping $\varepsilon = 0.05$ main-grid cells), for **105 unique 4-node networks** total.

---

## 3. Pre-Registered Hypotheses (H1–H6)

All $\Phi$ comparisons use clamped $\Phi = \max(0.0, \text{raw } \text{sia.phi})$ while logging every negative raw `sia.phi` for the PyPhi 4.0 upstream audit. A subset uniquely wins a state if it achieves the strictly highest clamped $\Phi > 10^{-9}$ among all 11 multi-node subsets (ties within $10^{-9}$ are recorded as ties, not unique wins).

- **H1 (Pure peer-to-peer ring excludes hub `A`)**: At $(w = 0.0, \varepsilon = 0.05)$, across all $r \in \{0.0, 0.50, 1.0\}$ and all three rules (`AND`, `XOR`, `MAJ`), the 3-node human peer ring `{H1, H2, H3}` uniquely wins 100% of positive-$\Phi$ states, hub `A` inclusion is `0.0%`, and whole-system mean clamped $\Phi_4 = 0.0$ bits.
- **H2 (Top-down broadcast hub collapses all integration)**: At $(w = 1.0, r = 0.0, \varepsilon = 0.05)$ (pure unidirectional broadcast from `A` to `H1, H2, H3`), whole-system $\Phi_4 = 0.0$ bits and every multi-node subset has clamped $\Phi = 0.0$ bits on 16/16 states across all three rules (`AND`, `XOR`, `MAJ`).
- **H3 (Pure bidirectional star under `XOR` vs. peer ring)**: At $(w = 1.0, r = 1.0, \varepsilon = 0.05)$, `XOR` achieves $\ge 80\%$ unique 4-node `{H1, H2, H3, A}` wins on positive-$\Phi$ states and strictly higher mean clamped $\Phi_4$ than both `AND` and `MAJ`; furthermore, `XOR` pure-star mean $\Phi_4$ at $(1.0, 1.0, 0.05)$ strictly exceeds `XOR` pure-ring mean $\Phi_3(\{H_1, H_2, H_3\})$ at $(0.0, 0.0, 0.05)$.
- **H4 (Main-grid rule ordering & peak centralization)**: Across the 45-cell main grid ($\varepsilon = 0.05$), mean clamped $\Phi_4$ strictly orders `XOR > AND > MAJ`, and at full reciprocity ($r = 1.0$) each rule's peak whole-system mean $\Phi_4$ over $w \in \{0.0, 0.25, 0.50, 0.75, 1.0\}$ occurs at full centralization ($w = 1.0$) rather than an intermediate hybrid ($w \in \{0.25, 0.50, 0.75\}$).
- **H5 (Monotonic noise decay)**: Across all 12 corner $\times$ rule noise curves ($\varepsilon \in \{0.0, 0.01, 0.05, 0.15, 0.30, 0.50\}$), mean winning-complex clamped $\Phi$ decays monotonically (non-increasing within $10^{-9}$) to `0.0` bits at $\varepsilon = 0.50$.
- **H6 (PyPhi 4.0 upstream software-engineering audit)**: Running this study against pinned PyPhi `1.2.1.dev1470+gb78d0e342` reproduces $\ge 7/10$ documented PyPhi 4.0 upstream defects directly on this study's ring-vs-hub networks (negative raw `sia.phi`, C2 node-relabeling asymmetry, `infer_cm()` false edges, `cm=None` slowdown/drift, `1e-9` ghost edge, `maximal_complex()` singletons/flips/`NullPhiStructure`, `StateUnreachableError` pickle doubling in `ProcessPoolExecutor`, `conditionally_independent()` defect, `_cut_matrices(4, symmetric=True)` asymmetry, and `jsonify.dumps(sia)` warnings/tie drops) while keeping all 77 `site-packages/pyphi/**/*.py` files untouched on disk.

---

## 4. Pre-Registered Controls (C1–C3)

- **C1 (Analytical TPM/CM & maximum-noise null)**: Every generated state-by-node TPM has shape `(16, 4)`, entries in `[0, 1]`, matches closed-form equations within $10^{-12}$, has exact analytical CM, and yields clamped $\Phi = 0.0$ across all 11 subsets $\times$ 16 states at $\varepsilon = 0.50$.
- **C2 (Node-relabeling invariance)**: Test full node reversal `(H1, H2, H3, A) -> (A, H3, H2, H1)` and peer transposition `(H1, H2, H3, A) -> (H2, H1, H3, A)` on corners `(0.0, 0.0)`, `(0.50, 1.0)`, and `(1.0, 1.0)` $\times$ `{AND, XOR, MAJ}` at $\varepsilon = 0.05$. Report both clamped and raw `sia.phi` discrepancies; any clamped discrepancy $> 10^{-9}$ is flagged as a PyPhi 4.0 upstream defect.
- **C3 (PyPhi disk integrity & quick-mode determinism)**: Combined SHA-256 across all 77 `site-packages/pyphi/**/*.py` files remains `54e4f3f404e52b9604cb7c08afd6eacc8c8d975a79bbe2c038d7089e5716d471` before and after execution, and `--quick --jobs 2` completes deterministically in `< 25 s`.
