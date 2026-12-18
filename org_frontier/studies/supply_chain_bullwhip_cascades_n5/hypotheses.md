# Pre-Registered Hypotheses: Multi-Tier Supply Chain & Algorithmic Inventory Amplification (n = 5)

**Study**: `org_frontier/studies/supply_chain_bullwhip_cascades_n5`
**Date**: 2026-12-18
**Branch**: `study/dec18-supply-chain-bullwhip-n5` (off `contrib`)
**Instrument**: Exact IIT 4.0 via PyPhi 4.0 (commit `b78d0e342`, `PRECISION = 13`, stub `graphillion` disclosed; no modifications to PyPhi on disk).

---

## 1. System Definition

We model a 5-node binary supply chain with an algorithmic demand-forecast platform:

- `0: C` — **Consumer** (`0` = normal demand, `1` = demand surge / stock-out pressure)
- `1: R` — **Retailer** (`0` = baseline order, `1` = surge order)
- `2: D` — **Distributor** (`0` = baseline order, `1` = surge order)
- `3: M` — **Manufacturer** (`0` = baseline production, `1` = surge capacity / backlog)
- `4: F` — **Shared Demand-Forecast Platform** (`0` = normal forecast, `1` = surge alert)

### 1.1 Coordination Topologies (4)

1. **`Serial_Chain`** (no `F` coupling): Bidirectional 4-tier serial supply chain `C <-> R <-> D <-> M` (orders flow `C -> R -> D -> M`, fulfillment/backlog feedback flows `M -> D -> R -> C`). Platform `F` is completely decoupled ($P(F'=1 \mid s) = 0.5$, no incoming or outgoing edges).
2. **`Platform_Broadcast`** (`F` observes `C` and broadcasts to `R, D, M`): Base chain `C <-> R <-> D <-> M` plus `C -> F` and `F -> {R, D, M}` with forecast coupling strength $\beta \in \{0.0, 0.25, 0.5, 0.75, 1.0\}$.
3. **`Closed_Loop_Platform`** (`F` integrates `C, R, D, M` bidirectionally): Base chain `C <-> R <-> D <-> M` plus bidirectional edges `F <-> C`, `F <-> R`, `F <-> D`, `F <-> M` with coupling strength $\beta$.
4. **`Bypass_Direct`** (`C <-> M` direct shortcut + `F`): `Platform_Broadcast` plus a direct consumer-to-manufacturer disintermediation shortcut `C <-> M`.

### 1.2 Bullwhip Logic Rules & Transition Probability Matrix

For any non-empty binary input tuple $x = (x_1, \dots, x_k)$:
- If $k = 1$: $g(x_1) = x_1$.
- If $k \ge 2$:
  - **`AND`** (strict consensus / dampened ordering): $g(x) = \mathbb{I}(\sum x_j = k)$.
  - **`MAJ`** (inclusive threshold / bullwhip over-reaction): $g(x) = \mathbb{I}(\sum x_j \ge \lceil k/2 \rceil)$ (equals `OR` at $k=2$, 2-of-3 at $k=3$, 2-of-4 at $k=4$).
  - **`XOR`** (discrepancy / mismatch amplification): $g(x) = (\sum x_j) \bmod 2$.

With channel noise $\varepsilon \in \{0.05, 0.15\}$, define $\text{noisy}(b, \varepsilon) = 1 - \varepsilon$ if $b=1$ else $\varepsilon$.
For each operational tier $i \in \{C, R, D, M\}$:
- $p_{\text{local}}(i \mid s) = \text{noisy}(g(s_{N_{\text{local}}(i)}), \varepsilon)$.
- If tier $i$ receives an edge from `F`, $p_{\text{plat}}(i \mid s) = \text{noisy}(g(s_{N_{\text{local}}(i) \cup \{F\}}), \varepsilon)$, and
  $$P(i' = 1 \mid s) = (1 - \beta)\,p_{\text{local}}(i \mid s) + \beta\,p_{\text{plat}}(i \mid s).$$
- For `F`: $0.5$ in `Serial_Chain`; $\text{noisy}(s_C, \varepsilon)$ in `Platform_Broadcast` and `Bypass_Direct`; $\text{noisy}(g(s_C, s_R, s_D, s_M), \varepsilon)$ in `Closed_Loop_Platform`.

### 1.3 Evaluation Design

1. **Full parameter grid (96 cells)**: 4 topologies $\times$ 5 $\beta \in \{0.0, 0.25, 0.5, 0.75, 1.0\}$ (with `Serial_Chain` invariant to $\beta$, evaluated once per `(rule, eps)` and replicated across $\beta$ for tabular comparison, yielding 78 unique networks) $\times$ 3 rules (`AND`, `XOR`, `MAJ`) $\times$ 2 noise levels ($\varepsilon \in \{0.05, 0.15\}$), evaluated on **8 canonical bullwhip probe states**:
   - `(0,0,0,0,0)` all-calm equilibrium
   - `(1,1,1,1,1)` synchronized full-chain surge
   - `(1,0,0,0,0)` consumer demand shock
   - `(1,1,0,0,1)` downstream surge + platform alert (bullwhip wave front)
   - `(0,0,1,1,0)` upstream backlog after consumer calms (bullwhip tail)
   - `(1,0,1,0,1)` alternating bullwhip oscillation A
   - `(0,1,0,1,0)` alternating bullwhip oscillation B (bit-dual of A)
   - `(0,0,0,0,1)` false-positive platform alert (algorithmic phantom shock)
2. **Complete 32-state reference census (12 networks $\times$ 32 states = 384 states)**: All 4 topologies $\times$ 3 rules at $(\beta = 1.0, \varepsilon = 0.05)$, evaluating exact $\Phi_5$ and exact subset complex census (all 26 subsets of size $k \in \{2, 3, 4, 5\}$) to determine winning complex membership, unique 5-node survival, and middle-tier `{R, D}` vs. shortcut `{C, M}` capture.
3. **Explicit Controls**:
   - **C1 (Decoupled `F`)**: At $\beta = 0.0$ across all 3 platform topologies and in `Serial_Chain`, `F` has zero outgoing causal effect and exact $\Phi_5 = 0.0$ on 100% of evaluated states.
   - **C2 (Open Serial Chain DAG)**: A one-way serial chain `C -> R -> D -> M` without fulfillment feedback (`M -> D -> R -> C`) and without `F` coupling yields exact $\Phi_k = 0.0$ for all subsets of size $k \in \{2, 3, 4, 5\}$ across all 32 states and all 3 rules.
   - **C3 (Node-Relabeling Invariance on Positive States)**: Permuting node indices $(C, R, D, M, F) \mapsto (F, M, D, R, C)$ preserves $\Phi_5$ to within $\le 10^{-12}$ on 100% of positive-$\Phi_5$ states tested.

---

## 2. Pre-Registered Hypotheses (H1–H6)

- **H1 (Monotonic Platform Coupling Gain)**: Across the 9 `(platform_topology, rule)` pairs at $\varepsilon = 0.05$ on the 8 canonical bullwhip states, mean positive 5-node integration $\bar{\Phi}_5^+ = \text{mean}(\max(0, \Phi_5))$ increases monotonically with $\beta \in \{0.0, 0.25, 0.5, 0.75, 1.0\}$ (within $10^{-9}$ tolerance) and attains its maximum at $\beta = 1.0$ in at least 7 of 9 pairs.
- **H2 (Closed-Loop Platform Dominance)**: On the complete 32-state reference slice ($\beta = 1.0, \varepsilon = 0.05$), `Closed_Loop_Platform` achieves strictly higher mean $\bar{\Phi}_5^+$ AND a strictly higher rate of unique 5-node winning complexes than both `Platform_Broadcast` and `Bypass_Direct` in all 3 rules (`AND`, `XOR`, `MAJ`).
- **H3 (Direct Bypass Disintermediation Effect)**: On the 32-state reference slice ($\beta = 1.0, \varepsilon = 0.05$), adding the direct `C <-> M` shortcut (`Bypass_Direct` vs. `Platform_Broadcast`) increases mean $\bar{\Phi}_5^+$ by at least 20% across rules combined, while reducing middle-tier `{R, D}` inclusion among sub-5-node winning complexes.
- **H4 (Bullwhip Rule Hierarchy)**: Across all coupled grid cells ($\beta > 0$, both noise levels, 8 canonical states), mean $\bar{\Phi}_5^+$ and positive-$\Phi_5$ state fraction strictly follow the ordering `XOR > MAJ > AND`.
- **H5 (Noise Attenuation & Monotone Fragility)**: Increasing noise from $\varepsilon = 0.05$ to $\varepsilon = 0.15$ across all coupled grid cells ($\beta > 0$) reduces overall mean $\bar{\Phi}_5^+$ by more than 40%, and both monotone rules (`AND`, `MAJ`) suffer a strictly larger percentage drop in $\bar{\Phi}_5^+$ than `XOR`.
- **H6 (PyPhi 4.0 Upstream Audit at n = 5)**: Running the exact `n = 5` study surfaces at least 3 concrete, reproducible PyPhi 4.0 upstream defects/ergonomics issues with exact source file and line references:
  1. `Network(tpm, cm=None)` all-ones default bypassing `is_strong()` at $\beta = 0$ / `Serial_Chain`, causing $\ge 5\times$ slowdown and/or spurious negative `sia.phi`;
  2. Negative `sia.phi` values occurring on coupled `n = 5` states and breaking node-relabeling invariance (while positive-$\Phi_5$ states remain invariant to $\le 10^{-12}$);
  3. `maximal_complex()` silent tie-dropping / `NullPhiStructure` return without `.node_indices`, and/or `beta = 1e-6` ghost-edge slowdown from exact `!=` in `infer_edge()`.
