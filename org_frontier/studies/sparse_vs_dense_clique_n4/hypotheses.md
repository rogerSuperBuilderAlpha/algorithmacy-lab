# Pre-Registered Hypotheses: Topology Density Spectrum — Directed 4-Cycle to Complete Clique K_4 (n = 4)

- **Study path**: `org_frontier/studies/sparse_vs_dense_clique_n4/`
- **Branch**: `study/dec18-sparse-vs-dense-clique-n4`
- **Date**: 2026-12-18
- **Instrument**: Exact IIT 4.0 `pyphi.new_big_phi.sia()` (PyPhi pinned `1.2.1.dev1470+gb78d0e342`), evaluated across all 11 multi-node subsets (6 pairs, 4 triples, 1 full 4-node system) $\times$ 16 binary states.
- **Pre-registration commitment**: This file is committed alone (Commit 1) before any PyPhi code is written or executed.

---

## 1. Research Question

IIT predicts that integration requires both differentiation and connection, and that a system that is **too densely connected** (every unit copying or pooling the same inputs) can lose integrated information through redundancy. Sweeping seven canonical 4-node directed topologies from the sparsest recurrent graph (directed 4-cycle, 4 edges) to the complete clique with self-loops (`K_4+`, 16 edges), does whole-system integrated information $\Phi_4$ **peak at sparse or intermediate connectivity** (`C_4`, `B_4`, chorded ring) and **collapse as density reaches `K_4` / `K_4+`** — and does the answer depend on the update rule (`AND`, `XOR`, `MAJ`, `THRESH_2`, `THRESH_3`)?

---

## 2. Distinct Causal Model (Topology Density Spectrum)

Four binary nodes $s = (a, b, c, d) \in \{0, 1\}^4$ ordered `(A, B, C, D)`, arranged on a square `A–B–C–D–A` (ring edges `A–B`, `B–C`, `C–D`, `D–A`; diagonals `A–C`, `B–D`).

### Topologies (connectivity matrix `CM[src, dst] = 1` iff `src → dst`; edge counts include self-loops)
| # | Topology | Edges | Definition |
|---|---|---|---|
| 1 | `C4` directed 4-cycle | 4 | `A→B→C→D→A` |
| 2 | `B4` bidirectional ring | 8 | both directions of the 4 ring edges |
| 3 | `CHORD` chorded ring | 10 | `B4` + diagonal `A↔C` |
| 4 | `W4` bidirectional wheel | 12 | hub `A` ↔ each of `{B, C, D}` + rim `B↔C`, `C↔D` (no `B–D` rim edge) |
| 5 | `K4E` `K_4 − e` | 11 | all 12 off-diagonal directed edges except `C→D` |
| 6 | `K4` complete loopless clique | 12 | all 12 off-diagonal directed edges |
| 7 | `K4P` `K_4+` | 16 | `K4` + 4 self-loops |

**Pre-registered structural notes (stated before running):**
- `W4` as defined is isomorphic to `K4` (both are the complete graph `K_4`): `W4` misses rim edge `B–D` but has `A–C`; the isomorphism is `A↔B, B↔A, C↔C, D↔D`. So the seven labels contain **six distinct isomorphism classes**, and `W4` vs `K4` is a built-in isomorphism/relabeling check rather than a density step.
- `K4E` (11 edges) is **less** dense than `W4` (12). Ordered by edge count the spectrum is `C4 (4) < B4 (8) < CHORD (10) < K4E (11) < W4 = K4 (12) < K4P (16)`. All density-ordering analyses use this edge-count order; `K4E` is also asymmetric (node `D` has in-degree 2, the others 3), unlike the vertex-transitive `C4`, `B4`, `K4`, `K4P`.

### Update rules
Each node `j` reads the current values of its in-neighbours $N(j) = \{ i : \text{CM}[i, j] = 1 \}$ (including itself iff it has a self-loop), $k_j = |N(j)|$, and computes $f_{\text{rule}}$:
- `AND`: 1 iff all $k_j$ inputs are 1.
- `XOR`: parity of the $k_j$ inputs.
- `MAJ`: 1 if more than half the inputs are 1, 0 if fewer than half, **0.5 on an exact tie** (even $k_j$).
- `THRESH_2`: 1 iff at least 2 inputs are 1.
- `THRESH_3`: 1 iff at least 3 inputs are 1.

With channel noise $\varepsilon$: $P(j' = 1 \mid s) = (1 - 2\varepsilon)\, f_{\text{rule}}(s_{N(j)}) + \varepsilon$.

### Experimental grid
- **Main grid**: 7 topologies $\times$ 5 rules at $\varepsilon = 0.05$ = **35** networks.
- **Noise sweep**: $\varepsilon \in \{0.0, 0.01, 0.05, 0.15, 0.30, 0.50\}$ on focal topologies `{C4, B4, K4, K4P}` $\times$ rules `{AND, XOR, MAJ}` = 72 cells, of which 12 overlap the main grid, adding **60** networks.
- **Total: 95 unique 4-node networks** (16,720 exact `sia()` calls for the main sweep, plus controls and audit probes).

---

## 3. Pre-Registered Hypotheses (H1–H6)

All $\Phi$ comparisons use clamped $\Phi = \max(0.0, \text{raw } \text{sia.phi})$ while logging every negative raw `sia.phi` for the PyPhi 4.0 audit. A subset uniquely wins a state if it has the strictly highest clamped $\Phi > 10^{-9}$ among the 11 multi-node subsets (ties within $10^{-9}$ are ties).

- **H1 (Over-connection / redundancy collapse)**: For **every** rule, the topology maximizing mean clamped $\Phi_4$ at $\varepsilon = 0.05$ lies in the sparse/intermediate set `{C4, B4, CHORD}`, and both dense cliques are strictly below that peak: $\Phi_4(K4) < \max$ and $\Phi_4(K4P) < \max$.
- **H2 (Sparse directed cycle under threshold rules)**: At `C4` ($\varepsilon = 0.05$), where every node has in-degree 1, `THRESH_2` and `THRESH_3` give mean clamped $\Phi = 0$ for every multi-node subset in every state (threshold never reached), while `AND`, `XOR`, and `MAJ` (which copy the single input) each give mean winning-complex $\Phi > 0$.
- **H3 (Rule ordering on the dense end)**: On `K4` and on `K4P` at $\varepsilon = 0.05$, mean clamped $\Phi_4$ orders `XOR > THRESH_2 > AND`, `XOR > MAJ`, and `THRESH_2 > THRESH_3`; and across all 35 main-grid cells the rule grand means order `XOR > THRESH_2 > AND > MAJ > THRESH_3`.
- **H4 (Symmetry-group / automorphism invariance)**: For `C4` (automorphisms: rotation `(A,B,C,D) → (B,C,D,A)` and reflection `(A,B,C,D) → (A,D,C,B)`) and `K4` (automorphisms: 3-cycle `(A,B,C,D) → (B,C,A,D)` and transposition `(A,B,C,D) → (B,A,C,D)`), plus full reversal `(D,C,B,A)` on both, clamped $\Phi$ is invariant within $10^{-9}$ for every subset $\times$ state and every rule at $\varepsilon = 0.05$; and the isomorphic pair `W4`/`K4` agrees on mean clamped $\Phi_4$ within $10^{-9}$ for every rule. Raw `sia.phi` discrepancies are logged as PyPhi defects.
- **H5 (Monotonic noise decay)**: Across all 12 focal topology $\times$ rule noise curves, mean winning-complex clamped $\Phi$ is non-increasing (within $10^{-9}$) in $\varepsilon$ and reaches `0.0` at $\varepsilon = 0.50$.
- **H6 (PyPhi 4.0 upstream audit)**: Running this study against pinned PyPhi `b78d0e342` reproduces $\ge 7/10$ documented upstream defects on this study's networks (negative raw `sia.phi`, relabeling asymmetry, `infer_cm()` false edges, `cm=None` slowdown/drift, `1e-9` ghost edge, `maximal_complex()` singletons/flips/`NullPhiStructure`, `StateUnreachableError` pickle doubling, `conditionally_independent()` on 2D TPM, `_cut_matrices(4, symmetric=True)` asymmetry, `jsonify.dumps(sia)` warnings/tie drops) with all 77 `site-packages/pyphi/**/*.py` files untouched.

---

## 4. Pre-Registered Controls (C1–C3)

- **C1 (Analytical TPM/CM & maximum-noise null)**: Every TPM has shape `(16, 4)`, entries in `[0, 1]`, matches the closed-form rule equations within $10^{-12}$, its CM equals the exact functional-dependence matrix, and at $\varepsilon = 0.50$ clamped $\Phi = 0$ across all 11 subsets $\times$ 16 states.
- **C2 (Automorphism & reversal relabeling invariance)**: The H4 relabelings; report raw and clamped discrepancies. Any clamped discrepancy $> 10^{-9}$ fails C2 and is flagged as a PyPhi 4.0 upstream defect.
- **C3 (PyPhi disk integrity & quick-mode determinism)**: Combined SHA-256 across all 77 `site-packages/pyphi/**/*.py` files remains `54e4f3f404e52b9604cb7c08afd6eacc8c8d975a79bbe2c038d7089e5716d471` before and after execution, and `--quick --jobs 2` completes deterministically in `< 30 s`.
