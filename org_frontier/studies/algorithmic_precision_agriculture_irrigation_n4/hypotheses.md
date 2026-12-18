# Pre-Registered Hypotheses: Algorithmic Precision Agriculture & Autonomous Irrigation Triad (n = 4)

**Study directory:** `org_frontier/studies/algorithmic_precision_agriculture_irrigation_n4/`  
**Branch:** `study/dec18-ag-irrigation-n4`  
**Date:** 2026-12-18  
**Pre-registration rule:** This document is committed and pushed before any PyPhi simulation or audit code is executed.

---

## 1. Research Question & System Model

In precision agriculture, autonomous soil-moisture sensors and automated valve controllers (`A`) increasingly mediate between a Farmer (`F`), an Agronomist (`G`), and a shared Water Cooperative (`W`). We model this 4-node socio-technical coordination system as a discrete-time binary Markov network on nodes:

- **`F` (index 0):** Farmer (field operator)
- **`G` (index 1):** Agronomist (crop and soil advisor)
- **`A` (index 2):** Autonomous Sensor/Irrigation AI (telemetry + automated valve controller)
- **`W` (index 3):** Water Cooperative (shared canal/aquifer allocation authority)

### Control Parameters

- **Autonomous irrigation level** $a \in \{0.0, 0.25, 0.50, 0.75, 1.0\}$: shifts irrigation scheduling and water allocation from human-cooperative coordination (`a = 0.0`) to automated sensor-cooperative control (`a = 1.0`).
- **Farmer/agronomist manual override** $o \in \{0.0, 0.25, 0.50, 0.75, 1.0\}$: restores active human-in-the-loop override and agronomic prescription into both `A` and `W` when `a > 0`.
- **Integration rule** $R \in \{\text{AND}, \text{XOR}, \text{MAJ}\}$:
  - For 2-input manual gates $R_2(x, y; s_i)$: `AND` is $x \land y$, `XOR` is $x \oplus y$, and `MAJ` is self-tie-breaking majority $\mathbb{I}[x + y + s_i \ge 2]$.
  - For 3-input full-override gates $R_3(x, y, z)$: `AND` is $x \land y \land z$, `XOR` is $(x + y + z) \bmod 2$, and `MAJ` is exact 3-input majority $\mathbb{I}[x + y + z \ge 2]$ (tie-free).
- **Channel noise** $\varepsilon$: for each node $i$, $P(X_i' = 1 \mid s) = (1 - 2\varepsilon)\,f_i(s; a, o, R) + \varepsilon$, with explicit binary connectivity matrix `cm` encoding exact non-zero causal dependencies.

### State-by-Node Transition Functions

$$
\begin{aligned}
f_F(s) &= (1 - a)\,R_2(G, W; s_F) + a(1 - o)\,s_A + a o\,R_3(G, A, W) \\
f_G(s) &= (1 - a)\,R_2(F, W; s_G) + a(1 - o)\,s_A + a o\,R_3(F, A, W) \\
f_A(s) &= (1 - a)\cdot 0.5 + a(1 - o)\,s_W + a o\,R_3(F, G, W) \\
f_W(s) &= (1 - a)\,R_2(F, G; s_W) + a(1 - o)\,s_A + a o\,R_3(F, G, A)
\end{aligned}
$$

### Sweep Design

1. **Main grid (75 cells):** $a \in \{0.0, 0.25, 0.50, 0.75, 1.0\} \times o \in \{0.0, 0.25, 0.50, 0.75, 1.0\} \times \{\text{AND}, \text{XOR}, \text{MAJ}\}$ at $\varepsilon = 0.05$.
2. **Noise sweeps (9 curves $\times$ 5 levels):** $\varepsilon \in \{0.01, 0.05, 0.15, 0.30, 0.50\}$ at anchor corners $(a, o) \in \{(0.0, 0.0), (1.0, 0.0), (1.0, 1.0)\}$ across all three rules.
3. **Deterministic corners (9 cells):** $\varepsilon = 0.0$ at $(0.0, 0.0)$, $(1.0, 0.0)$, $(1.0, 1.0)$ across all three rules (evaluating all reachable states).

For every reachable state of every network, we evaluate all 11 multi-node subsystems ($|S| \ge 2$) using exact `pyphi.new_big_phi.sia()`, clamping negative raw `sia.phi` to `0.0` for physical complex selection while logging raw values for the PyPhi audit.

---

## 2. Falsifiable Hypotheses (H1–H6)

- **H1 (Automation Expulsion):** At $(a = 1.0, o = 0.0, \varepsilon = 0.05)$, the automated dyad `{A, W}` uniquely wins 100.0% (16/16 states) of maximal complexes across all three rules (`AND`, `XOR`, `MAJ`), expelling Farmer `F` and Agronomist `G` to 0.0% inclusion and reducing 4-node `mean Phi_4` to `0.000000` bits.
- **H2 (Manual Override Recovery):** At $(a = 1.0, o = 1.0, \varepsilon = 0.05)$, restoring full farmer/agronomist override recovers both `F` and `G` to $\ge 50.0\%$ winning-complex inclusion among positive-$\Phi$ states across all three rules (`AND`, `XOR`, `MAJ`).
- **H3 (Rule Separation in 4-Node Integration):** At $(a = 1.0, o = 1.0, \varepsilon = 0.05)$, `XOR` achieves $\ge 80.0\%$ unique 4-node `{F, G, A, W}` winning complexes (among positive-$\Phi$ states) with strictly higher `mean Phi_4` than both `AND` and `MAJ`, while `AND` and `MAJ` achieve $< 50.0\%$ unique 4-node wins.
- **H4 (Main-Grid Rule Ordering & Manual Baseline):** Across the 75-cell main grid ($\varepsilon = 0.05$), mean clamped 4-node $\Phi_4$ strictly orders `XOR > AND > MAJ`, and across all 15 manual cells ($a = 0.0$), AI `A` has 0.0% winning-complex inclusion.
- **H5 (Monotonic Noise Decay):** Across all 9 anchor noise curves ($(0.0, 0.0)$, $(1.0, 0.0)$, $(1.0, 1.0)$ $\times$ `{AND, XOR, MAJ}`), mean winning-complex `max Phi` decreases monotonically (non-increasing) across $\varepsilon \in \{0.01, 0.05, 0.15, 0.30, 0.50\}$ and reaches `0.000000` bits at $\varepsilon = 0.50$.
- **H6 (PyPhi 4.0 Upstream Defect Audit):** Running exact IIT 4.0 sweeps and targeted probes on pinned PyPhi `b78d0e342` without modifying `site-packages/pyphi/` on disk reproduces at least 6 distinct upstream PyPhi 4.0 defects with exact `file:line` references, spanning negative raw `sia.phi`, node-relabeling invariance breaks under exact TPM isomorphism, `sbn2sbs -> sbs2sbn` float drift mutating `ExplicitTPM.infer_cm()`, `Network(tpm, cm=None)` performance/drift issues, `NullPhiStructure` / `conditionally_independent()` / `StateUnreachableError` pickle defects, and `_cut_matrices(4, symmetric=True)` / `maximal_complex()` issues.

---

## 3. Controls (C1–C3)

- **C1 (Decoupled Null Control):** A 4-node completely decoupled network ($f_i = 0.5$, zero connectivity matrix) produces clamped $\Phi = 0.000000$ bits across all 16 states $\times$ 11 multi-node subsystems (176 `sia()` calls).
- **C2 (Node-Relabeling Invariance Control):** Reversing node order `(F, G, A, W) -> (W, A, G, F)` on the 9 anchor cells ($(0.0, 0.0)$, $(1.0, 0.0)$, $(1.0, 1.0)$ $\times$ `{AND, XOR, MAJ}` at $\varepsilon = 0.05$) preserves exact TPM isomorphism (max error `0.0`). We verify whether clamped $\Phi$ is invariant to `1e-12` and record any raw or clamped `sia.phi` relabeling asymmetries as upstream PyPhi defects.
- **C3 (Maximum-Noise Collapse Control):** At $\varepsilon = 0.50$, all 9 anchor networks collapse to clamped $\Phi = 0.000000$ bits across all 16 states $\times$ 11 multi-node subsystems (1,584 `sia()` calls).
