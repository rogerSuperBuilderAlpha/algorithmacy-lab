# Pre-Registered Hypotheses: Collective k-of-3 Human Quorum Veto vs. Algorithmic Proposer (n = 5)

**Study ID:** `org_frontier/studies/collective_quorum_veto_threshold_n5`  
**Branch:** `study/dec18-collective-veto-quorum-n5`  
**Date:** 2026-12-18  
**Framework:** Exact IIT 4.0 via PyPhi (`pyphi.new_big_phi.sia()`, pinned commit `b78d0e342`)

---

## 1. Research Question

When three human stakeholders \((H_1, H_2, H_3)\) share governance over a binding institutional outcome \(O\) with an algorithmic proposer \(A\), which collective human voting/quorum rule best preserves human membership in the winning integrated complex and maximizes whole-system integration \(\Phi_5\) as algorithmic authority \(a\) increases?

Specifically, we compare four distinct 3-human aggregation rules:
1. **`k1_OR`** (\(k = 1\), 1-of-3 unilateral veto / `OR`): \(Q(H_1, H_2, H_3) = \mathbb{I}[H_1 + H_2 + H_3 \ge 1]\)
2. **`k2_MAJ`** (\(k = 2\), 2-of-3 majority quorum / `MAJ`): \(Q(H_1, H_2, H_3) = \mathbb{I}[H_1 + H_2 + H_3 \ge 2]\)
3. **`k3_AND`** (\(k = 3\), 3-of-3 unanimity / `AND`): \(Q(H_1, H_2, H_3) = \mathbb{I}[H_1 + H_2 + H_3 = 3]\)
4. **`PARITY_XOR`** (3-input contrastive parity / `XOR`): \(Q(H_1, H_2, H_3) = (H_1 + H_2 + H_3) \bmod 2\)

---

## 2. Exact n = 5 Causal Model

Nodes are ordered \((H_1, H_2, H_3, A, O)\) with indices \((0, 1, 2, 3, 4)\) and binary state \(s^t = (h_1, h_2, h_3, a_t, o_t) \in \{0, 1\}^5\).

For each node \(i\), let \(p_i(s^t) \in [0, 1]\) denote its noiseless activation probability, and apply symmetric bit-flip noise \(\varepsilon \in [0, 0.5]\):
\[
P(X_i^{t+1} = 1 \mid s^t) = (1 - 2\varepsilon)\,p_i(s^t) + \varepsilon.
\]

The noiseless update equations are:
- **Human stakeholders (feedback from outcome \(O\)):**
  \[
  p_{H_1}(s^t) = o_t, \qquad p_{H_2}(s^t) = o_t, \qquad p_{H_3}(s^t) = o_t.
  \]
- **Algorithmic proposer (retraining/feedback from outcome \(O\)):**
  \[
  p_A(s^t) = o_t.
  \]
- **Binding institutional outcome \(O\) (authority blend of \(A\) and human quorum \(Q\)):**
  \[
  p_O(s^t) = a \cdot a_t + (1 - a) \cdot Q(h_1, h_2, h_3),
  \]
  where \(a \in \{0.0, 0.25, 0.50, 0.75, 1.0\}\) is **algorithmic authority**.

The explicit sparse connectivity matrix \(\text{CM} \in \{0, 1\}^{5 \times 5}\) (with \(\text{CM}[u, v] = 1\) iff node \(u\) causally influences node \(v\)) has:
- \(\text{CM}[O, H_1] = \text{CM}[O, H_2] = \text{CM}[O, H_3] = \text{CM}[O, A] = 1\) (for \(\varepsilon < 0.5\)),
- \(\text{CM}[A, O] = 1\) iff \(a > 0\) and \(\varepsilon < 0.5\),
- \(\text{CM}[H_1, O] = \text{CM}[H_2, O] = \text{CM}[H_3, O] = 1\) iff \(a < 1\) and \(\varepsilon < 0.5\),
- All other entries \(0\).

### Parameter Grid
- **Main grid (20 cells):** \(\text{quorum} \in \{\text{k1\_OR}, \text{k2\_MAJ}, \text{k3\_AND}, \text{PARITY\_XOR}\} \times a \in \{0.0, 0.25, 0.50, 0.75, 1.0\}\) at \(\varepsilon = 0.05\).
- **Noise sweep (72 cells; 60 additional beyond the 12 main-grid overlaps):** \(\text{quorum} \in \{\text{k1\_OR}, \text{k2\_MAJ}, \text{k3\_AND}, \text{PARITY\_XOR}\} \times a \in \{0.0, 0.50, 1.0\} \times \varepsilon \in \{0.0, 0.01, 0.05, 0.15, 0.30, 0.50\}\).
- **Exact IIT 4.0 evaluation:** For every network, evaluate `pyphi.new_big_phi.sia()` over all \(2^5 - 1 - 5 = 26\) multi-node subsets \(\times\) all \(32\) states (\(832\) exact `sia()` calls per network). Clamped \(\Phi = \max(0, \text{sia.phi})\) is used for complex selection; raw `sia.phi` is logged in full for the PyPhi 4.0 audit.

---

## 3. Pre-Registered Hypotheses (H1–H6)

- **H1 (Full Algorithmic Authority Expels All Human Quorum Members):**  
  At \(a = 1.0, \varepsilon = 0.05\), across all four quorum rules, the 2-node algorithmic dyad \(\{A, O\}\) uniquely wins \(32/32\) states (\(100\%\)), mean human inclusion is \(0.0\%\) for each of \(H_1, H_2, H_3\), and mean clamped \(\Phi_5 = 0.0\) bits.

- **H2 (Quorum Threshold Ordering of Whole-System Integration \(\Phi_5\)):**  
  Across the 20-cell main grid (\(\varepsilon = 0.05\)), mean clamped whole-system \(\Phi_5\) follows the pivotal-voter synergy ordering:
  \[
  \overline{\Phi}_5(\text{PARITY\_XOR}) > \overline{\Phi}_5(\text{k2\_MAJ}) > \max\bigl(\overline{\Phi}_5(\text{k1\_OR}),\, \overline{\Phi}_5(\text{k3\_AND})\bigr),
  \]
  both averaged across the main grid and specifically at the balanced authority midpoint \(a = 0.50\).

- **H3 (Parity Quorum Maximizes Human Inclusion Under Shared Authority):**  
  At intermediate algorithmic authority (\(a = 0.50\) and \(a = 0.75\), \(\varepsilon = 0.05\)), `PARITY_XOR` achieves strictly higher mean per-human inclusion (across positive-\(\Phi\) winning complexes) than `k2_MAJ`, `k1_OR`, and `k3_AND`, and retains \(\ge 50\%\) per-human inclusion at \(a = 0.50\).

- **H4 (Pure Human Quorum Hierarchy and De Morgan Symmetry at \(a = 0.0\)):**  
  At \(a = 0.0, \varepsilon = 0.05\) (zero algorithmic authority), \(A\) is excluded from every winning complex (\(0.0\%\) inclusion), `k1_OR` and `k3_AND` yield equal mean clamped 4-node human-quorum integration \(\Phi_{\{H_1, H_2, H_3, O\}}\) (within \(10^{-9}\) bits by De Morgan duality), and:
  \[
  \overline{\Phi}_4(\text{PARITY\_XOR}) > \overline{\Phi}_4(\text{k2\_MAJ}) > \overline{\Phi}_4(\text{k1\_OR}) = \overline{\Phi}_4(\text{k3\_AND}).
  \]

- **H5 (Monotonic Noise Decay to Zero):**  
  Across all 12 noise-sweep curves (\(4\text{ quorums} \times 3\text{ authority levels } a \in \{0.0, 0.50, 1.0\}\)) over \(\varepsilon \in \{0.0, 0.01, 0.05, 0.15, 0.30, 0.50\}\), mean clamped winning \(\Phi\) decays monotonically with \(\varepsilon\) (within \(10^{-9}\) tolerance) and equals \(0.0\) bits at \(\varepsilon = 0.50\).

- **H6 (PyPhi 4.0 `n = 5` Upstream Software-Engineering Audit):**  
  Running this \(n = 5\) study against unmodified pinned PyPhi 4.0 (`b78d0e342`) reproduces at least 6 distinct upstream PyPhi 4.0 defects (negative raw `sia.phi`, node-relabeling asymmetry, `infer_cm()` false edges, `cm=None` slowdown/drift, `1e-9` ghost edge, `maximal_complex()` singletons/`NullPhiStructure`/flips, `StateUnreachableError` at \(\varepsilon = 0.0\), `_cut_matrices(5, symmetric=True)` asymmetry) with exact `file:line` references, while keeping `site-packages/pyphi/**/*.py` SHA-256 unchanged (\(0/77\) files modified).

---

## 4. Controls (C1–C3)

- **C1 (TPM, CM, and Pure-Noise Boundary Check):**  
  Every generated TPM has shape `(32, 5)` with entries in `[0, 1]`; at \(\varepsilon = 0.50\) all TPM entries equal `0.5` and all 26 subsets have \(\Phi = 0.0\); explicit sparse `CM` has zero outgoing edges from \(A\) at \(a = 0.0\) and zero outgoing edges from \(H_1, H_2, H_3\) at \(a = 1.0\).

- **C2 (Node-Relabeling Invariance Audit):**  
  Reversing node indices \((H_1, H_2, H_3, A, O) \to (O, A, H_3, H_2, H_1)\) across all 4 quorum rules at \(a = 0.50, \varepsilon = 0.05\) (\(4 \times 26 \times 32 = 3{,}328\) paired `sia()` calls) verifies clamped invariance and logs any raw or clamped PyPhi tie-breaking asymmetries.

- **C3 (Exact De Morgan Duality Control):**  
  Comparing `k1_OR` at state \(s\) against `k3_AND` at bit-flipped state \(1 - s\) across all 5 values of \(a\) at \(\varepsilon = 0.05\) verifies exact TPM duality (\(\max |\Delta\text{TPM}| \le 10^{-15}\)) and audits whether PyPhi's `sia()` preserves clamped and raw De Morgan duality across all \(5 \times 26 \times 32 = 4{,}160\) paired calls.
