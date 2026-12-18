# When Auto-Replenishment AI Takes Over a Supply Chain, Token Human Overrides Do Nothing

**Study:** [`org_frontier/studies/algorithmic_supply_chain_inventory_bullwhip_n4/`](../../org_frontier/studies/algorithmic_supply_chain_inventory_bullwhip_n4/)  
**Date:** 2026-12-18  
**Method:** Exact Integrated Information Theory (IIT 4.0) via PyPhi (`b78d0e342`) across 147 supply-chain regimes (**28,929 exact `sia()` calls**).

---

## The Question

Retail supply chains are wiring point-of-sale demand directly into upstream factory schedules through demand-forecasting and auto-replenishment AI. When that loop closes, what happens to the Regional Distributor who used to buffer orders and dampen bullwhip swings? And if management adds a "manual override" button for the distributor, how much authority does that button actually need before the human distributor rejoins the real decision-making core?

We modeled a four-actor supply chain—Upstream Supplier (`S`), Regional Distributor (`D`), Auto-Replenishment AI (`A`), and Retail Buyer (`B`)—and swept two levers from `0.0` to `1.0`:
1. **Auto-replenishment autonomy ($a$):** how much ordering flows through the automated `B <-> A <-> S` loop instead of the legacy distributor chain.
2. **Manual distributor override ($m$):** how strongly the distributor can counter-steer the AI forecast and supplier schedule.

We tested three coordination rules: conservative consensus (`AND`), discrepancy-amplifying bullwhip parity (`XOR`), and three-input majority with inventory persistence (`MAJ`).

---

## Three Main Findings

### 1. Full Auto-Replenishment Doesn't Just Sideline the Distributor—Under `AND` and `MAJ`, It Shrinks the Core to a Two-Node Dyad
We predicted (H1) that turning on full auto-replenishment with no distributor override ($a = 1.0, m = 0.0, \varepsilon = 0.05$) would exclude the distributor `D` and hand `100%` of positive states to the automated triad `{S, A, B}`.

**H1 was refuted.** Distributor `D` did drop to `0.0%` inclusion across all three rules. Under bullwhip-sensitive `XOR`, `{S, A, B}` did win `100.0%` (8/8) of positive states. But under `AND` and `MAJ`, `{S, A, B}` won only `14.29%` (2/14) and `0.0%` (0/12) of positive states. Instead, the winning complex collapsed to the two-node **`{A, B}` dyad** (AI + Retail Buyer), expelling the Upstream Supplier `S` from the dominant core as well.

### 2. Weak Manual Overrides Are Pure Theater
At full auto-replenishment ($a = 1.0, \varepsilon = 0.05$), giving the distributor a `25%` override weight ($m = 0.25$) produced **`0.0%` distributor inclusion** across all three rules. Only when override authority crossed `75%` ($m = 0.75$) did the distributor reliably re-enter the winning complex (`57.14%` `AND`, `66.67%` `XOR`, `54.55%` `MAJ`), reaching **`84.62%` (`AND`), `100.0%` (`XOR`), and `66.67%` (`MAJ`)** at full override ($m = 1.0$, supporting H2).

Even at full override, however, only `XOR` knitted all four actors into a single 4-node complex `{S, D, A, B}` (`100.0%` of positive states, mean $\Phi_4^+ = 0.436225$ bits; `1.000000` bits without noise—supporting H3). Under `AND` and `MAJ`, full override yielded `0.0%` unique 4-node wins: the real locus of coordination simply shifted to the **`{D, A}` dyad** where the human distributor and the AI negotiate the forecast.

### 3. Bullwhip Sensitivity (`XOR`) Drives the Highest Whole-System Integration—and Noise Erodes It Cleanly
Across the 75-cell main grid ($\varepsilon = 0.05$), mean whole-system integration strictly ordered **`XOR` (0.069137 bits) > `AND` (0.037084 bits) > `MAJ` (0.001026 bits)** (supporting H4). All six noise curves across $\varepsilon \in \{0.01, 0.05, 0.15, 0.30, 0.50\}$ decayed monotonically to `0.0` at $\varepsilon = 0.50$ (supporting H5).

---

## Bonus Discovery: Our Relabeling Control Caught a Critical PyPhi 4.0 Bug

As part of our standing rule to audit PyPhi itself after every experiment, we ran 11 diagnostic probes and reproduced **10 upstream PyPhi 4.0 issues** (supporting H6, logged in [`results/pyphi_audit.json`](../../org_frontier/studies/algorithmic_supply_chain_inventory_bullwhip_n4/results/pyphi_audit.json)).

The sharpest find came directly from our `C2` node-relabeling control: while whole-system 4-node $\Phi_4^+$ stayed invariant to `2.22e-16` across all 192 states, on two states of `MAJ` at $(a=1.0, m=1.0, \varepsilon=0.05)$, **renumbering the nodes flipped subsystem `{A, B}` from `-0.281769` bits (not a complex) to `+0.387447` bits (a positive winning complex)**—a `0.669216`-bit jump purely from node order. The cause: two specified effect states tie identically at $II_e = 0.835714475$, and `new_big_phi.sia()` evaluates only the lexicographically first tied state.

We also reproduced `4,454` negative `sia.phi` calls (`18.04%`, min `-1.539244`), a `21.9x` slowdown and `0.896`-bit drift from `cm=None`, a `21.8x` slowdown from a single `1e-9` ghost edge in `infer_cm()`, `170` false edges across `58/75` networks after an `sbn2sbs -> sbs2sbn` round-trip, `45/192` 1-node singletons and `20/192` relabeling flips in `maximal_complex()`, and live `StateUnreachableError` message duplication across multiprocessing workers.
