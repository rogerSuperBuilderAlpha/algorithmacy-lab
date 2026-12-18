# Pre-Registered Hypotheses: Algorithmic Electric Grid Demand-Response & Automated Load-Shedding Triad (n = 4)

**Study directory:** `org_frontier/studies/algorithmic_electric_grid_demand_response_n4/`  
**Branch:** `study/dec18-grid-demand-n4`  
**Date:** 2026-12-18  
**Instrument:** Exact IIT 4.0 `pyphi.new_big_phi.sia()` on pinned PyPhi `1.2.1.dev1470+gb78d0e342` (no disk modifications to `site-packages/pyphi/`).

---

## 1. System Definition

We model an electric grid demand-response and automated load-shedding coordination system with $n = 4$ binary actors, state $s = (h, g, a_{\text{node}}, r) \in \{0, 1\}^4$ where `1` denotes active curtailment / peak-alert / load-shedding and `0` denotes normal uncurtailed operation:

- **0: `H` — Household Prosumer** (smart thermostat, rooftop solar/battery, or EV charger participating in demand response)
- **1: `G` — Utility Grid Operator** (distribution control room managing feeder stability and manual dispatch)
- **2: `A` — Automated Load-Shedding AI** (DERMS / automated real-time curtailment engine)
- **3: `R` — Regional ISO / Regulator** (Independent System Operator setting emergency reserve alerts and compliance dispatch)

### Logic Rules

For an input bit tuple $u$ of length $k \in \{1, 2, 3\}$, we evaluate three discrete rules $f_{\text{rule}}(u) \in \{0, 1\}$:
- **`AND`:** $1$ iff $\sum u = k$, else $0$.
- **`XOR`:** $\sum u \bmod 2$.
- **`MAJ`:** $1$ iff $\sum u \ge \lceil k / 2 \rceil$ (identity for $k=1$, weak majority / `OR` for $k=2$, exact 2-of-3 majority for $k=3$).

### Parameterized Transition Probabilities

We sweep two continuous institutional parameters:
- **Automated load-shedding weight** $a \in \{0.0, 0.25, 0.50, 0.75, 1.0\}$
- **Prosumer/operator manual override weight** $o \in \{0.0, 0.25, 0.50, 0.75, 1.0\}$

Before noise, each node's next-step activation probability $q_i(s; a, o, \text{rule}) \in [0, 1]$ is:

$$q_H = (1 - a)\, g + a\,\bigl[(1 - o)\, a_{\text{node}} + o\, f_{\text{rule}}(g, a_{\text{node}})\bigr]$$

$$q_G = (1 - o)\,\bigl[(1 - a)\, h + a\, r\bigr] + o\, f_{\text{rule}}(h, r)$$

$$q_A = (1 - a)\cdot 0.5 + a\,\bigl[(1 - o)\, r + o\, f_{\text{rule}}(r, h, g)\bigr]$$

$$q_R = (1 - a)\,\bigl[(1 - o)\cdot 0.5 + o\, f_{\text{rule}}(h, g)\bigr] + a\,\bigl[(1 - o)\, a_{\text{node}} + o\, f_{\text{rule}}(a_{\text{node}}, g)\bigr]$$

Symmetric channel noise $\varepsilon \in [0, 0.5]$ maps each probability via:

$$P(X_i' = 1 \mid s) = (1 - 2\varepsilon)\, q_i(s) + \varepsilon$$

The exact connectivity matrix $CM \in \{0, 1\}^{4 \times 4}$ has $CM[i, j] = 1$ iff flipping source bit $i$ changes $P(X_j' = 1 \mid s)$ by $> 10^{-12}$ for at least one state $s \in \{0, 1\}^4$.

### Experimental Grid

1. **Main grid (75 cells):** $a \in \{0.0, 0.25, 0.50, 0.75, 1.0\} \times o \in \{0.0, 0.25, 0.50, 0.75, 1.0\} \times \{\text{AND}, \text{XOR}, \text{MAJ}\}$ at $\varepsilon = 0.05$.
2. **Noise sweep (60 anchor-noise evaluations; 48 new unique cells beyond $\varepsilon = 0.05$):** Four anchor corners $\{(0.0, 0.0), (1.0, 0.0), (0.0, 1.0), (1.0, 1.0)\} \times \{\text{AND}, \text{XOR}, \text{MAJ}\} \times \varepsilon \in \{0.01, 0.05, 0.15, 0.30, 0.50\}$.
3. **Deterministic corners (12 unique cells):** Four anchor corners $\times \{\text{AND}, \text{XOR}, \text{MAJ}\}$ at $\varepsilon = 0.0$ (testing reachability and exact deterministic $\Phi$).

For every cell and every reachable state $s \in \{0, 1\}^4$, we evaluate all 11 multi-node subsystems ($|S| \ge 2$) with exact `pyphi.new_big_phi.sia()`. Clamped integration is $\Phi_{\text{clamped}} = \max(0, \text{sia.phi})$. A state's winning complex is the subsystem (or tied set of subsystems within $10^{-9}$ bits) maximizing $\Phi_{\text{clamped}}$ among subsystems with $\Phi_{\text{clamped}} > 10^{-9}$. A node's inclusion rate is the fraction of positive-$\Phi$ states in which that node appears in every winning complex (with exact tie counts reported).

---

## 2. Pre-Registered Hypotheses (H1–H6)

- **H1 (Automation expulsion at $(a = 1.0, o = 0.0, \varepsilon = 0.05)$):**  
  Under full automated load-shedding with zero manual override, the $\{A, R\}$ dyad uniquely wins $100.0\%$ ($16/16$) of states across all three rules (`AND`, `XOR`, `MAJ`), expelling Household Prosumer `H` and Utility Grid Operator `G` to $0.0\%$ inclusion and reducing mean clamped 4-node $\Phi_4$ to $0.000000$ bits.

- **H2 (Manual override restores human and utility inclusion at $(a = 1.0, o = 1.0, \varepsilon = 0.05)$):**  
  Restoring full prosumer/operator override ($o = 1.0$) under full automation ($a = 1.0$) recovers both `H` and `G` inclusion above $50.0\%$ of positive-$\Phi$ states in all three rules (`AND`, `XOR`, `MAJ`).

- **H3 (Logic-rule separation of 4-node integration at $(a = 1.0, o = 1.0, \varepsilon = 0.05)$):**  
  At $(a = 1.0, o = 1.0, \varepsilon = 0.05)$, `XOR` achieves $\ge 80.0\%$ unique 4-node $\{H, G, A, R\}$ wins across positive-$\Phi$ states, whereas `AND` and `MAJ` each achieve $< 50.0\%$ unique 4-node wins (fracturing into lower-order subcomplexes).

- **H4 (Main-grid rule ordering and zero-override monotonicity at $\varepsilon = 0.05$):**  
  Across all 25 $(a, o)$ main-grid cells at $\varepsilon = 0.05$, mean clamped 4-node $\Phi_4$ strictly orders $\text{XOR} > \text{AND} > \text{MAJ}$, and along the zero-override slice ($o = 0.0$), `H` inclusion decreases monotonically (non-increasing) from $100.0\%$ at $a = 0.0$ to $0.0\%$ at $a = 1.0$ in all three rules.

- **H5 (Noise monotonicity):**  
  Across all 12 anchor noise curves ($4\text{ corners} \times 3\text{ rules}$) over $\varepsilon \in \{0.01, 0.05, 0.15, 0.30, 0.50\}$, mean maximum clamped $\Phi$ is monotonically non-increasing (within $10^{-9}$ bits) as $\varepsilon$ increases and collapses to $0.000000$ bits at $\varepsilon = 0.50$.

- **H6 (PyPhi 4.0 upstream issues audit):**  
  Running the exact IIT 4.0 sweep and targeted probes against pinned PyPhi `1.2.1.dev1470+gb78d0e342` (with 0 disk edits to `site-packages/pyphi/`) reproduces $\ge 6$ distinct upstream PyPhi 4.0 defects with exact `file:line` references, including negative raw `sia.phi`, node-relabeling asymmetry in raw (or clamped) `sia.phi`, `sbn2sbs -> sbs2sbn` float drift mutating `ExplicitTPM.infer_cm()`, `Network(tpm, cm=None)` runtime/drift penalties and `1e-9` ghost-edge sensitivity, `maximal_complex()` singleton/tie behavior, and API/exception defects (`NullPhiStructure`, `ExplicitTPM.conditionally_independent()`, `StateUnreachableError` pickle doubling, `_cut_matrices(4, symmetric=True)` asymmetry).

---

## 3. Controls (C1–C3) and Integrity Checks

- **C1 (Decoupled null):** All 4 nodes transition independently with $P(X_i' = 1 \mid s) = 0.5$ and $CM = 0$. All 11 multi-node subsystems $\times 16$ states ($176$ exact `sia()` calls) must yield clamped $\Phi = 0.0$.
- **C2 (Node-relabeling invariance):** Reverse node ordering $(H, G, A, R) \to (R, A, G, H)$ across the 4 anchor corners $\times 3$ rules at $\varepsilon = 0.05$. Verify exact TPM isomorphism ($\max |\Delta\text{TPM}| = 0.0$) and measure maximum raw and clamped $|\Delta\Phi|$ across all 11 subsystems $\times 16$ states. Any non-zero clamped or raw discrepancy is logged explicitly as a PyPhi upstream finding.
- **C3 (Maximum-noise collapse):** At $\varepsilon = 0.50$ across all 4 anchor corners $\times 3$ rules, every TPM entry equals $0.5$, $CM = 0$, and all multi-node subsystems yield clamped $\Phi = 0.0$.
- **PyPhi immutability:** Combined SHA-256 across all 77 `site-packages/pyphi/**/*.py` files is recorded before and after execution and must match identically.
