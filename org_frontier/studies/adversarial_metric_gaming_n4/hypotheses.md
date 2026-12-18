# Pre-Registered Hypotheses: Goodhart's Law & Adversarial Metric Gaming Triad (n = 4)

**Study directory:** `org_frontier/studies/adversarial_metric_gaming_n4/`  
**Branch:** `study/dec18-adversarial-gaming-triad-n4`  
**Date:** 2026-12-18  
**Instrument:** Exact IIT 4.0 `pyphi.new_big_phi.sia()` (PyPhi pinned `b78d0e342`), evaluated across all 11 multi-node subsets ($|S| \in \{2, 3, 4\}$) and all 16 binary states ($2^4 = 16$).

---

## 1. Distinct Causal Model: Goodhart Proxy Inversion & Auditor Recalibration

We model Goodhart's Law ("when a measure becomes a target, it ceases to be a good measure") and direct auditor recalibration as a 4-node discrete-time binary Markov system with ordered nodes:

- **`U` (index 0):** Strategic Agent (chooses action/effort in response to scoring algorithm `A` and observed proxy `P`).
- **`P` (index 1):** Proxy Metric (observable KPI).
- **`A` (index 2):** Scoring Algorithm (issues score/reward/allocation).
- **`T` (index 3):** True Outcome (underlying ground-truth quality/welfare).

For each aggregation rule $R \in \{\text{AND}, \text{XOR}, \text{MAJ}\}$ over 3 binary inputs $(x, y, z) \in \{0, 1\}^3$:
- $\text{AND}(x, y, z) = x \cdot y \cdot z$
- $\text{XOR}(x, y, z) = (x + y + z) \bmod 2$
- $\text{MAJ}(x, y, z) = \mathbf{1}[x + y + z \ge 2]$

Given **gaming intensity** $g \in \{0.0, 0.25, 0.50, 0.75, 1.0\}$, **auditor recalibration** $r \in \{0.0, 0.50, 1.0\}$, and **base noise** $\varepsilon \in [0, 0.5]$, each node's next-step activation probability $p_i(s) = (1 - 2\varepsilon)\,d_i(s) + \varepsilon$ is governed by deterministic/mixture target $d_i(s) \in [0, 1]$:

1. **Strategic Agent `U`:**
   $$d_U(U, P, A, T) = R(U, P, A)$$
2. **Proxy Metric `P`:**
   $$d_P(U, P, A, T) = (1 - g)\,T + g\,R(U, P, 1 - A)$$
   At $g = 0.0$ (aligned proxy), `P` faithfully tracks True Outcome `T`. As $g \to 1.0$ (adversarial gaming), `U` directly manipulates/inverts `P` in response to score `A`, completely decoupling `P` from `T` at $g = 1.0$.
3. **Scoring Algorithm `A`:**
   $$d_A(U, P, A, T) = (1 - r)\,P + r\,R(P, A, T)$$
   At $r = 0.0$ (unrecalibrated), `A` scores solely off proxy `P`. At $r = 1.0$ (full auditor recalibration), `A` re-anchors directly to ground-truth `T` alongside `P` and prior score `A`.
4. **True Outcome `T`:**
   $$d_T(U, P, A, T) = R(U, A, T)$$

### Analytical Connectivity Matrix $CM$
- At $(g = 0.0, r = 0.0)$ (aligned proxy, no auditor): `U <- {U, P, A}`, `P <- {T}`, `A <- {P}`, `T <- {U, A, T}` (strongly connected 4-node loop routed through `T -> P -> A`).
- At $(g = 1.0, r = 0.0)$ (full Goodhart gaming, no auditor): `T` has **zero outgoing edges** (`CM[T, U] = CM[T, P] = CM[T, A] = 0`), leaving a closed, self-referential 3-node bubble `{U, P, A}` while `T` is causally severed as a downstream sink.
- At $(g = 1.0, r = 1.0)$ (full gaming + full auditor recalibration): `T -> A` is restored, reconnecting `T` into the strongly connected 4-node system `{U, P, A, T}`.

### Sweep Design
- **Main grid:** $g \in \{0.0, 0.25, 0.50, 0.75, 1.0\} \times r \in \{0.0, 0.50, 1.0\} \times R \in \{\text{AND}, \text{XOR}, \text{MAJ}\}$ at $\varepsilon = 0.05$ (**45 networks**).
- **Noise sweep:** 4 corners $(g, r) \in \{(0,0), (1,0), (0,1), (1,1)\} \times R \in \{\text{AND}, \text{XOR}, \text{MAJ}\} \times \varepsilon \in \{0.0, 0.01, 0.05, 0.15, 0.30, 0.50\}$ (**72 cells**, 12 overlapping the main grid at $\varepsilon = 0.05$, yielding **105 unique sweep networks**).

---

## 2. Pre-Registered Hypotheses (H1–H6)

All winning-complex metrics use clamped $\Phi_{\text{clamped}}(S, s) = \max(0.0, \text{sia}(S, s).\phi)$ with tie tolerance $10^{-6}$ bits. Positive-$\Phi$ states are states where $\max_{|S|\ge 2} \Phi_{\text{clamped}}(S, s) > 10^{-6}$.

- **H1 (Goodhart Severance & Self-Referential Bubble):** At $(g = 1.0, r = 0.0, \varepsilon = 0.05)$, True Outcome `T` inclusion in the winning complex is **0.0%** across all three rules (`AND`, `XOR`, `MAJ`), 100% of positive-$\Phi$ states are won by subsets strictly inside `{U, P, A}`, and under `XOR` the full 3-node Goodhart bubble `{U, P, A}` uniquely wins $\ge 50\%$ of positive-$\Phi$ states.
- **H2 (Auditor Recalibration Re-Integrates `T`):** At $(g = 1.0, r = 1.0, \varepsilon = 0.05)$, auditor recalibration restores True Outcome `T` inclusion in the winning complex to $\ge 50\%$ of positive-$\Phi$ states across all three rules (`AND`, `XOR`, `MAJ`), and yields strictly positive all-state mean clamped 4-node $\Phi_4 > 0$ for all three rules.
- **H3 (`XOR` Maximizes 4-Node Integration Under Recalibration):** At $(g = 1.0, r = 1.0, \varepsilon = 0.05)$, `XOR` achieves both a strictly higher unique 4-node `{U, P, A, T}` win rate (among positive-$\Phi$ states) and a strictly higher all-state mean clamped $\Phi_4$ than both `AND` and `MAJ`.
- **H4 (Global Rule Ordering & Aligned Baseline):** Across the 45-cell main grid ($\varepsilon = 0.05$), mean all-state clamped $\Phi_4$ strictly orders `XOR > AND > MAJ`, and at the aligned-proxy baseline $(g = 0.0, r = 0.0, \varepsilon = 0.05)$ True Outcome `T` inclusion is $\ge 50\%$ of positive-$\Phi$ states across all three rules.
- **H5 (Monotonic Noise Decay to Zero):** Across all 12 corner noise curves ($(g, r) \in \{(0,0), (1,0), (0,1), (1,1)\} \times \{\text{AND}, \text{XOR}, \text{MAJ}\}$) over $\varepsilon \in \{0.0, 0.01, 0.05, 0.15, 0.30, 0.50\}$, mean clamped winning-complex $\Phi$ is monotonically non-increasing (within $10^{-9}$) as $\varepsilon$ increases and equals `0.0` at $\varepsilon = 0.50$.
- **H6 (PyPhi 4.0 Upstream Defect Audit):** Executing the sweep and targeted diagnostic probes on pinned PyPhi `b78d0e342` reproduces at least 7 distinct upstream PyPhi 4.0 software defects (including negative raw `sia.phi`, `infer_cm()` round-trip edge mutations, `Network(tpm, cm=None)` slowdown/drift, `1e-9` ghost-edge sensitivity, `maximal_complex()` singleton/relabeling/`NullPhiStructure` hazards, `StateUnreachableError` pickle doubling under multiprocessing, `conditionally_independent()` false negatives, and `_cut_matrices(4, symmetric=True)` asymmetry) with exact `file:line` references, while leaving `site-packages/pyphi/` completely untouched on disk.

---

## 3. Pre-Registered Controls (C1–C3)

- **C1 (Maximum-Noise Null Control):** At $\varepsilon = 0.50$ across all 4 corners $\times$ 3 rules (12 networks $\times$ 11 subsets $\times$ 16 states = 2,112 exact `sia()` calls), maximum clamped $\Phi$ equals `0.0` identically.
- **C2 (Node-Relabeling / Permutation Invariance Control):** Reversing node order `(U, P, A, T) -> (T, A, P, U)` across all 4 corners $\times$ 3 rules at $\varepsilon = 0.05$ (12 networks $\times$ 11 subsets $\times$ 16 states = 2,112 exact `sia()` calls) checks clamped and raw `sia.phi` invariance ($\text{tol} = 10^{-6}$ bits). Any clamped or raw discrepancies are recorded verbatim as PyPhi 4.0 tie-breaking / cut-asymmetry evidence.
- **C3 (Unmodified PyPhi Integrity & Analytical CM Exactness):** Combined SHA-256 across all 77 `site-packages/pyphi/**/*.py` files matches `7bf48781b0d3824a22e93ccb03957901f06c507b8601e7a3fa5380a96e94a011` before and after execution, and every generated TPM matches its analytical `CM` with zero edge mismatches.
