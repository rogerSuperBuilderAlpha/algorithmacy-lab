# Pre-Registered Hypotheses: Automated Mortgage Underwriting & AVM Valuation Triad (n = 4)

**Study ID:** `algorithmic_mortgage_underwriting_appraisal_n4`  
**Date:** 2026-12-18  
**Branch:** `study/dec18-mortgage-avm-n4` (off `contrib`)  
**Instrument:** Exact IIT 4.0 `pyphi.new_big_phi.sia()` (PyPhi `1.2.1.dev1470+gb78d0e342`, 77 `.py` files pre-run SHA-256 manifest `54e4f3f404e52b9604cb7c08afd6eacc8c8d975a79bbe2c038d7089e5716d471`).

---

## 1. System Definition (n = 4)

We model automated mortgage underwriting and Automated Valuation Model (AVM) governance as a 4-node discrete-time binary dynamical system with state $x = (B, L, A, G) \in \{0, 1\}^4$:

- **Node 0 — `B` (Homebuyer):** Submits borrower/property dossier and responds to loan officer guidance and automated valuation conditions.
- **Node 1 — `L` (Loan Officer):** Human originator/underwriter intermediary who interacts with the homebuyer, consumes Automated Underwriting System (AUS) / AVM outputs, and can exercise manual underwriting exception authority.
- **Node 2 — `A` (Automated Underwriting / AVM Engine):** Algorithmic valuation and underwriting engine (DU/LPA-style automated scoring) coupled to secondary-market GSE criteria and, when manual exceptions are enabled, loan officer overrides.
- **Node 3 — `G` (Secondary-Market GSE / Regulator):** Secondary-market investor/regulator setting automated eligibility standards, collateral rules, and repurchase guidelines.

### Control Parameters

- $a \in \{0.0, 0.25, 0.5, 0.75, 1.0\}$: **Automated Valuation / Underwriting Weight** (degree to which mortgage origination relies on the AVM/AUS engine `A` and GSE loop `G` versus traditional human origination `{B, L}`).
- $m \in \{0.0, 0.25, 0.5, 0.75, 1.0\}$: **Manual Underwriting Exception Authority** (degree to which human underwriting overrides and borrower context feed back into `A` and `G` under automation).
- $\text{rule} \in \{\text{AND}, \text{XOR}, \text{MAJ}\}$: 3-input binary aggregation rule applied when manual exception coupling is active:
  - $\text{AND}(x, y, z) = \mathbb{I}[x + y + z = 3]$
  - $\text{XOR}(x, y, z) = (x + y + z) \bmod 2$
  - $\text{MAJ}(x, y, z) = \mathbb{I}[x + y + z \ge 2]$
- $\varepsilon$: Independent per-node bit-flip noise ($\varepsilon = 0.05$ on the 75-cell main grid; noise sweep $\varepsilon \in \{0.01, 0.05, 0.15, 0.30, 0.50\}$ on key anchors; plus deterministic $\varepsilon = 0.0$ corners).

### Exact Transition Equations

For each state $(B, L, A, G) \in \{0, 1\}^4$, the pre-noise activation probability $q_i$ of each node is:

$$q_B = (1 - a)\,L + a\Big[(1 - m)\,L + m\,\text{rule}(B, L, A)\Big]$$
$$q_L = (1 - a)\,B + a\Big[(1 - m)\,A + m\,\text{rule}(B, A, G)\Big]$$
$$q_A = (1 - a)\cdot 0.5 + a\Big[(1 - m)\,G + m\,\text{rule}(L, A, G)\Big]$$
$$q_G = (1 - a)\cdot 0.5 + a\Big[(1 - m)\,A + m\,\text{rule}(B, A, G)\Big]$$

With independent bit-flip noise $\varepsilon \in [0, 0.5]$, the next-step marginal probability is:

$$P(X_i(t+1) = 1 \mid x(t)) = (1 - 2\varepsilon)\,q_i(x(t)) + \varepsilon$$

The explicit connectivity matrix `cm` is constructed directly from the structural dependencies with nonzero weight (never relying on `cm=None` in the main sweep).

### Experimental Grid & Scale

1. **Main grid:** $5 \times 5 \times 3 = 75$ cells at $\varepsilon = 0.05$.
2. **Noise sweep:** $\varepsilon \in \{0.01, 0.05, 0.15, 0.30, 0.50\}$ on 4 key anchors: $(a=1.0, m=1.0)$ for `AND`, `XOR`, `MAJ` and $(a=1.0, m=0.0)$ for `XOR` (20 cells; 4 overlap with main grid $\Rightarrow$ 16 additional unique cells).
3. **Deterministic corners:** $\varepsilon = 0.0$ at $(a, m) \in \{(0.0, 0.0), (1.0, 0.0), (1.0, 1.0)\}$ across all 3 rules (9 additional cells).
4. **Exact IIT-4.0 evaluation:** Every cell evaluates exact `pyphi.new_big_phi.sia()` across all $\binom{4}{2} + \binom{4}{3} + \binom{4}{4} = 11$ multi-node subsystems $\times 16$ states $= 176$ exact `sia` calls per cell. We report both raw `sia.phi` and clamped $\Phi^+ = \max(0, \text{sia.phi})$, and determine the maximal complex per state from the 11 multi-node subsystems (requiring strict uniqueness within `1e-12` for unique wins, and tracking ties explicitly).

---

## 2. Pre-Registered Hypotheses (H1–H6)

- **H1 (Algorithmic Lock-In & Human Expulsion at $(a = 1.0, m = 0.0)$):**  
  Under full AVM/AUS reliance without manual underwriting exceptions $(a = 1.0, m = 0.0, \varepsilon = 0.05)$, the automated-GSE dyad `{A, G}` uniquely wins the maximal complex in `100.0%` (`16/16`) of states across all three rules (`AND`, `XOR`, `MAJ`), expelling both Homebuyer `B` (`0.0%`) and Loan Officer `L` (`0.0%`), with mean clamped $\Phi_4 = 0.0$ bits.

- **H2 (Manual Underwriting Exception Recovery at $(a = 1.0, m = 1.0)$):**  
  Restoring full manual underwriting exception authority under full automation $(a = 1.0, m = 1.0, \varepsilon = 0.05)$ recovers both Homebuyer `B` and Loan Officer `L` to $\ge 50.0\%$ inclusion in the maximal complex across all three rules (`AND`, `XOR`, `MAJ`).

- **H3 (Traditional Baseline at $a = 0.0$ & Rule-Dependent 4-Node Integration at $(1.0, 1.0)$):**  
  (a) At $a = 0.0$ across all $m \in \{0.0, 0.25, 0.5, 0.75, 1.0\}$ and all three rules (15 cells), the human dyad `{B, L}` uniquely wins `100.0%` of states (`A = G = 0.0%`, $\Phi_4 = 0.0$).  
  (b) At $(a = 1.0, m = 1.0, \varepsilon = 0.05)$, `XOR` achieves $\ge 80.0\%$ unique 4-node `{B, L, A, G}` complex wins and strictly higher mean clamped $\Phi_4$ than both `AND` and `MAJ`, whereas `AND` and `MAJ` each achieve $< 50.0\%$ unique 4-node wins.

- **H4 (Global Rule Ordering & Monotonic Expulsion Along $m = 0.0$):**  
  (a) Across the 75-cell main grid ($\varepsilon = 0.05$), mean clamped 4-node $\Phi_4$ strictly orders $\text{XOR} > \text{AND} > \text{MAJ}$.  
  (b) Along the zero-exception slice $m = 0.0$ as $a$ increases from $0.0$ to $1.0$, Loan Officer `L` inclusion is monotonically non-increasing from `100.0%` to `0.0%` in all three rules.

- **H5 (Monotonic Noise Decay & Deterministic Corner Fidelity):**  
  (a) Across the noise sweep $\varepsilon \in \{0.01, 0.05, 0.15, 0.30, 0.50\}$, mean clamped $\Phi$ of the anchor complex ($\Phi_4$ at $(1.0, 1.0)$ for `AND`, `XOR`, `MAJ`; $\Phi_{AG}$ at $(1.0, 0.0)$ for `XOR`) decreases monotonically with $\varepsilon$ and reaches exact `0.0` at $\varepsilon = 0.50$.  
  (b) At deterministic $\varepsilon = 0.0$, boundary corners preserve the exact complex structure: `{B, L}` uniquely wins `100%` at $(0.0, 0.0)$ and `{A, G}` uniquely wins `100%` at $(1.0, 0.0)$ across all three rules.

- **H6 (Standing PyPhi 4.0 Upstream Audit):**  
  Exact IIT-4.0 execution on this mortgage underwriting sweep plus targeted diagnostic probes reproduces concrete, upstream-reportable PyPhi 4.0 defects (negative `sia.phi` values, `sbn2sbs -> sbs2sbn` round-trip precision drift mutating `infer_cm()`, `cm=None` performance slowdown and $\Phi$ drift, `1e-9` ghost-edge slowdown, `NullPhiStructure` missing `.node_indices`, `maximal_complex()` 1-node singletons and relabeling tie-break flips, `conditionally_independent()` `ValueError`, and `StateUnreachableError` pickle message doubling), logged with exact `file:line` locations and minimal reproducers in `results/pyphi_audit.json`, while leaving all 77 installed PyPhi `.py` files untouched on disk.

---

## 3. Controls (C1–C3)

- **C1 (Decoupled / Null Control):** 4-node independent max-entropy network ($P = 0.5$ everywhere, zero `cm`) yields exact clamped $\Phi = 0.0$ across all 11 multi-node subsystems $\times 16$ states (176 `sia` calls).
- **C2 (Node-Relabeling Invariance Control):** Reversing node labels $(B, L, A, G) \to (G, A, L, B)$ on 12 anchor cells ($(a, m) \in \{(0.0, 0.0), (1.0, 0.0), (0.5, 0.5), (1.0, 1.0)\} \times \{\text{AND}, \text{XOR}, \text{MAJ}\}$, 192 state pairs) tests invariance of clamped $\Phi_4$ and relabeled maximal-complex identity; any raw `sia.phi` or tie-break discrepancy under pure relabeling is explicitly logged as a PyPhi 4.0 upstream finding.
- **C3 ($\varepsilon = 0.50$ Noise Collapse Control):** At $\varepsilon = 0.50$ on $(a = 1.0, m = 1.0)$ across all three rules, all 11 multi-node subsystems $\times 16$ states yield exact clamped $\Phi = 0.0$.
