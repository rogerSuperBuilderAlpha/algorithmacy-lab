# Pre-Registered Hypotheses: Algorithmic Supply Chain & Auto-Replenishment Triad (n = 4)

**Study directory:** `org_frontier/studies/algorithmic_supply_chain_inventory_bullwhip_n4/`  
**Date pre-registered:** 2026-12-18  
**Branch:** `study/dec18-supply-chain-n4`  
**PyPhi runtime:** `/workspace/obgs-venv/bin/python` (PyPhi pinned `b78d0e342`; baseline SHA-256 of 77 `pyphi/**/*.py` files `cefe174c4b2a5828138a52d5a1f3d8bd39575ba248944625003c5bbd7a970b52`; unused `graphillion` stub present at `site-packages/graphillion.py`, never called by whole-system `sia`).

---

## 1. Research Question & System Model

In modern retail supply chains, demand-forecasting and auto-replenishment AI platforms (automated EDI / vendor-managed inventory) increasingly link retail point-of-sale demand directly to upstream supplier production, bypassing regional distributors or reducing them to passive warehouses. When demand shocks hit, automated over-correction can amplify bullwhip oscillations unless human distributors exercise manual buffer overrides.

We model this four-actor coordination system as a discrete-time binary Markov network on $n = 4$ nodes:

- **`S` (node 0 — Upstream Supplier):** `0 = baseline production`, `1 = expedited/surge production`.
- **`D` (node 1 — Regional Distributor):** `0 = standard pass-through`, `1 = manual buffer build / surge smoothing`.
- **`A` (node 2 — Demand-Forecasting & Auto-Replenishment AI):** `0 = normal forecast`, `1 = automated surge replenishment trigger`.
- **`B` (node 3 — Retail Buyer):** `0 = baseline retail demand`, `1 = demand spike / panic order`.

### Control Parameters
- **Auto-replenishment autonomy** $a \in \{0.0, 0.25, 0.50, 0.75, 1.0\}$: fraction of ordering weight routed through the automated AI channel (`B <-> A <-> S`) rather than the legacy distributor channel (`B <-> D <-> S`).
- **Manual distributor buffer override** $m \in \{0.0, 0.25, 0.50, 0.75, 1.0\}$: weight with which the Regional Distributor `D` overrides the AI forecast `A` and modulates Supplier `S` under auto-replenishment.
- **Aggregation rules** $R \in \{\text{AND}, \text{XOR}, \text{MAJ}\}$:
  - `AND`: $g_{\text{AND}}(u, v; \text{self}) = u \land v$ (conjunctive consensus replenishment).
  - `XOR`: $g_{\text{XOR}}(u, v; \text{self}) = u \oplus v$ (discrepancy-sensitive / bullwhip error-amplifying response).
  - `MAJ`: $g_{\text{MAJ}}(u, v; \text{self}) = \mathbb{I}(u + v + \text{self} \ge 2)$ (three-input threshold majority with inventory persistence).

### Conditional Update Equations
For current state $(s, d, i, b) \in \{0, 1\}^4$ (corresponding to `(S, D, A, B)`), the noiseless next-step activation probabilities are:
- $p_S(s, d, i, b) = (1 - a)\,g_R(d, b; s) + a\big[(1 - m)\,g_R(i, b; s) + m\,g_R(i, d; s)\big]$
- $p_D(s, d, i, b) = (1 - a)\,g_R(b, s; d) + a\,g_R(i, b; d)$
- $p_A(s, d, i, b) = (1 - m)\,g_R(b, s; i) + m\,g_R(b, d; i)$
- $p_B(s, d, i, b) = (1 - a)\,g_R(d, s; b) + a\,g_R(i, s; b)$

Symmetric channel noise $\varepsilon$ is then applied independently to each node:
$$P(X_k(t+1) = 1 \mid \mathbf{x}) = (1 - \varepsilon)\,p_k(\mathbf{x}) + \varepsilon\,(1 - p_k(\mathbf{x})).$$

At the boundary $(a=1, m=0)$, `D` receives inputs from `(A, B)` (and self under `MAJ`) but has zero outgoing causal edges to `{S, A, B}` (a pure feedforward sink). Symmetrically, at $(a=0, m=0)$, `A` is a pure shadow-mode sink with zero outgoing edges to `{S, D, B}`. At $(a=1, m=1)$ and in the interior $(0 < a < 1, 0 < m < 1)$, all four nodes participate in a strongly connected causal graph.

---

## 2. Experimental Grid & Exact IIT 4.0 Measurements

1. **Main Grid (75 cells):** $a \in \{0.0, 0.25, 0.50, 0.75, 1.0\} \times m \in \{0.0, 0.25, 0.50, 0.75, 1.0\} \times R \in \{\text{AND}, \text{XOR}, \text{MAJ}\}$ at $\varepsilon = 0.05$.
2. **Noise Sweep (60 cells):** $\varepsilon \in \{0.01, 0.05, 0.15, 0.30, 0.50\}$ across 4 anchor regimes:
   - `legacy_manual`: $(a=0.0, m=0.0)$
   - `full_auto_no_override`: $(a=1.0, m=0.0)$
   - `full_auto_full_override`: $(a=1.0, m=1.0)$
   - `hybrid_balanced`: $(a=0.50, m=0.50)$
   across all 3 rules ($4 \times 5 \times 3 = 60$ cells; 48 distinct from the main grid).
3. **Deterministic Anchors (12 cells):** $\varepsilon = 0.0$ across the same 4 anchor regimes $\times$ 3 rules.
4. **Exact IIT 4.0 Evaluation:** For every cell and every state $s \in \{0, 1\}^4$ (16 states), we compute exact IIT 4.0 `sia` (using exact connectivity matrix `cm`) on all 11 multi-node candidate subsystems (4 triads, 6 dyads, 1 whole 4-node system) = 176 `sia` calls per cell ($147 \times 176 = 25,872$ exact `sia` calls across the grid + controls).
   - Clamped integration is $\Phi^+ = \max(0, \text{sia.phi})$.
   - A state is positive if $\max_{|M| \ge 2} \Phi^+(M) > 10^{-9}$. Winning complexes on a positive state are all multi-node subsystems within $10^{-9}$ of the state maximum.

---

## 3. Mandatory Controls

- **C1 (White-Noise & Disconnected Null Control):** At $\varepsilon = 0.50$ across all 4 anchors $\times$ 3 rules (12 cells, 2,112 `sia` calls), every multi-node subsystem must yield $\Phi^+ = 0.0$ (within $10^{-12}$) and 0 positive states. An independent 4-node copy network must also yield $\Phi_4^+ = 0.0$ on 16/16 states.
- **C2 (Node-Relabeling Invariance Control):** Applying permutation $\pi = (2, 0, 3, 1)$ to TPM, CM, and state across all 4 anchor regimes $\times$ 3 rules at $\varepsilon = 0.05$ (12 networks $\times$ 16 states = 192 state comparisons) must preserve clamped $\Phi_4^+$ within $10^{-9}$ and preserve the mapped set of winning multi-node complexes on 100% of states. (Any raw negative `sia.phi` relabeling asymmetry is separately logged in the PyPhi audit.)
- **C3 (Feedforward-Sink Boundary Control):** At $(a=1.0, m=0.0, \varepsilon=0.05)$ (column `D` identically zero in `cm`) and $(a=0.0, m=0.0, \varepsilon=0.05)$ (column `A` identically zero in `cm`), exact $\Phi_4^+ = 0.0$ on 16/16 states across all 3 rules.

---

## 4. Falsifiable Pre-Registered Hypotheses

- **H1 (Auto-Replenishment Sidelines the Regional Distributor):** At $(a=1.0, m=0.0, \varepsilon=0.05)$, Regional Distributor `D` has `0.0%` any-winner inclusion across all three rules (`AND`, `XOR`, `MAJ`), and the automated triad `{S, A, B}` uniquely wins `100.0%` of positive states across all three rules.
- **H2 (Manual Override Restores Distributor Inclusion):** Turning on full manual distributor override under full auto-replenishment ($(a=1.0, m=1.0, \varepsilon=0.05)$) restores Regional Distributor `D` any-winner inclusion to `> 50.0%` of positive states across all three rules (`AND`, `XOR`, `MAJ`).
- **H3 (Full Override Achieves a Unique 4-Node Complex):** At $(a=1.0, m=1.0, \varepsilon=0.05)$, at least one rule achieves `>= 50.0%` unique 4-node `{S, D, A, B}` complex wins across positive states.
- **H4 (Bullwhip Discrepancy Rule `XOR` Maximizes Whole-System Integration):** Across the 75-cell main grid ($\varepsilon = 0.05$), mean clamped 4-node integration $\bar{\Phi}_4^+$ strictly orders `XOR > AND > MAJ`.
- **H5 (Monotonic Noise Decay):** Across the noise sweep $\varepsilon \in \{0.01, 0.05, 0.15, 0.30, 0.50\}$ on the two strongly-connected anchor regimes `(a=1.0, m=1.0)` and `(a=0.50, m=0.50)` for all three rules (6 curves), mean clamped $\bar{\Phi}_4^+(\varepsilon)$ is monotonically non-increasing with $\varepsilon$ (within tolerance $10^{-9}$) and reaches `0.0` at $\varepsilon = 0.50$.
- **H6 (PyPhi 4.0 Upstream Audit):** Running the study and targeted PyPhi 4.0 diagnostic probes reproduces at least 6 distinct upstream PyPhi 4.0 issues (bugs, silent numeric hazards, performance bottlenecks, or API inconsistencies) with exact `file:line` locations and minimal reproducers logged in `results/pyphi_audit.json`.
