# Pre-Registered Hypotheses: Regulatory Capture & Compliance Theater (n = 4)

**Study ID:** `regulatory_sandbox_compliance_trap_n4`  
**Branch:** `study/dec18-regulatory-capture-n4`  
**Date:** 2026-12-18  
**Instrument:** Exact IIT 4.0 via PyPhi 4.0 (`1.2.1.dev1470+gb78d0e342`; `graphillion` stub disclosed; `SHORTCIRCUIT_SIA = True`, `PARALLEL = False` inside workers, max `--jobs 2`).  
**Pre-registration rule:** This file is committed and pushed to GitHub **before** any experiment code is executed.

---

## 1. Research Question

When a regulator `R` oversees an algorithmic platform `P` mediating between a worker `W` and a customer `C`, which institutional feedback architectures integrate `R` into a genuine 4-node accountability complex `{R, P, W, C}`, which reduce oversight to compliance theater (`R` excluded), and which collapse into a worker- and customer-excluding regulatory-capture dyad `{R, P}`?

---

## 2. Formal Model (`n = 4`, binary nodes `R, P, W, C`)

- **Nodes (ordered `0..3`):** `0 = R` (Regulator), `1 = P` (Algorithmic Platform), `2 = W` (Worker), `3 = C` (Customer). Each node takes binary state `{0, 1}` (16 global states; 11 candidate subsets of size `>= 2`).
- **Base Boolean aggregation rules `g_rule`:**
  - `AND(x)`: `1` iff all inputs equal `1`, else `0`.
  - `MAJ(x)`: `1` if `sum(x) > m/2`, `0` if `sum(x) < m/2`, and `0.5` on exact ties (`m = 2`, `sum(x) = 1`).
  - `XOR(x)`: `sum(x) mod 2`.
- **Symmetric channel noise `eta_eps(p)`:** `eta_eps(p) = (1 - eps) * p + eps * (1 - p)` with baseline `eps = 0.05`.
- **Market nodes `W, C` (identical across all 4 architectures, preserving exact `W <-> C` symmetry):**
  - `P(W' = 1 | s) = eta_eps(g_rule(P, C))`
  - `P(C' = 1 | s) = eta_eps(g_rule(P, W))`
- **Four Regulatory Architectures** parameterized by enforcement/reporting weight `r in [0, 1]` and capture/lobbying weight `k in [0, 1]`:
  1. **`ExPost_Transparency`** (`P -> R` reporting only; no binding `R -> P` sanction):
     - `P(R' = 1 | s) = eta_eps((1 - r) * R + r * P)`
     - `P(P' = 1 | s) = eta_eps(g_rule(W, C))`
  2. **`Bilateral_Rulemaking`** (`R <-> P` binding enforcement; no direct `W, C -> R` channel):
     - `P(R' = 1 | s) = eta_eps(g_rule(R, P))`
     - `P(P' = 1 | s) = eta_eps((1 - r) * g_rule(W, C) + r * R)`
  3. **`Whistleblower_Oversight`** (`R <-> P` binding enforcement + direct `W, C -> R` grievance/whistleblower channel):
     - `P(R' = 1 | s) = eta_eps(g_rule(P, W, C))`
     - `P(P' = 1 | s) = eta_eps((1 - r) * g_rule(W, C) + r * R)`
  4. **`Revolving_Door_Capture`** (`R <-> P` binding enforcement where `P` shapes/captures `R`'s decision rule with weight `k`):
     - `P(R' = 1 | s) = eta_eps((1 - k) * g_rule(P, W, C) + k * P)`
     - `P(P' = 1 | s) = eta_eps((1 - r) * g_rule(W, C) + r * R)`

### Experimental Design Grid
1. **Main Enforcement Sweep (`eps = 0.05`):** `{ExPost_Transparency, Bilateral_Rulemaking, Whistleblower_Oversight}` × `{AND, MAJ, XOR}` × `r in {0.0, 0.125, 0.25, 0.375, 0.50, 0.625, 0.75, 0.875, 1.0}` (81 networks).
2. **Capture × Enforcement Grid (`eps = 0.05`):** `Revolving_Door_Capture` × `{AND, MAJ, XOR}` × `r in {0.0, 0.25, 0.50, 0.75, 1.0}` × `k in {0.0, 0.25, 0.50, 0.75, 1.0}` (75 networks).
3. **Noise Sensitivity Sweep (`r = 0.50`, `k = 0.50`):** all 4 architectures × `{AND, MAJ, XOR}` × `eps in {0.02, 0.05, 0.10, 0.20, 0.35}` plus `eps = 0.50` null boundary (60 + 4 networks; 52 non-overlapping).

For every network and every global state `s in {0, 1}^4`, we compute exact IIT 4.0 `sia()` over all 11 candidate subsets of size `>= 2` using explicit structural connectivity matrices `cm`, and record maximal complexes (preserving ties within `1e-9`), whole-system `Phi_4({R, P, W, C})`, node inclusion rates, and complex win-share distributions.

---

## 3. Pre-Registered Falsifiable Hypotheses

- **H1 (Compliance Theater / Ex-Post Transparency Exclusion):** In `ExPost_Transparency`, Regulator `R` is excluded from the maximal complex on **0.0%** of positive-`Phi` states across all rules (`AND`, `MAJ`, `XOR`) and all reporting weights `r in [0, 1]`, and mean maximal-complex `Phi_4` is invariant to `r` (max deviation `<= 1e-9` across `r`).
- **H2 (Bilateral Rulemaking Capture Dyad):** In `Bilateral_Rulemaking` at high enforcement (`r >= 0.75`, `eps = 0.05`, pooled across `AND, MAJ, XOR`), the worker- and customer-excluding `{R, P}` dyad wins the maximal complex on **>= 50.0%** of positive-`Phi` states, driving joint `{W, C}` inclusion below **50.0%**.
- **H3 (Whistleblower Oversight Restores 4-Node Accountability):** At moderate-to-high enforcement (`r in {0.50, 0.75}`, `eps = 0.05`, pooled across rules), `Whistleblower_Oversight` increases the 4-node `{R, P, W, C}` maximal-complex win rate by at least **+20.0 percentage points** over `Bilateral_Rulemaking`, and yields strictly higher mean whole-system `Phi_4({R, P, W, C})` than `Bilateral_Rulemaking` on at least **75.0%** of matched `(rule, r > 0)` cells.
- **H4 (Revolving-Door Capture Threshold):** In `Revolving_Door_Capture` at `r = 0.75` (`eps = 0.05`, pooled across rules), increasing capture weight `k` from `0.0` to `1.0` monotonically decreases the 4-node `{R, P, W, C}` win rate and causes the `{R, P}` dyad to surpass `{R, P, W, C}` as the modal complex at or before `k* <= 0.50`.
- **H5 (Rule Asymmetry — Nonlinear `XOR` vs Monotone `AND`/`MAJ`):** Across `Whistleblower_Oversight` (`r in (0, 1)`, `eps = 0.05`), nonlinear `XOR` achieves strictly higher pooled mean whole-system `Phi_4({R, P, W, C})` than both `AND` and `MAJ` by at least **+0.10 bits**.
- **H6 (Noise Attenuation):** Increasing noise `eps` from `0.02` to `0.35` (at `r = 0.50`, `k = 0.50`) reduces mean maximal-complex `Phi_4` monotonically in at least **10 / 12** `(architecture, rule)` series, with at least a **75.0%** reduction from `eps = 0.02` to `eps = 0.35` in every series.

---

## 4. Controls

- **C1 (Zero-Sanction Sink Exclusion):** At `r = 0.0` in `Bilateral_Rulemaking`, `Whistleblower_Oversight`, and `Revolving_Door_Capture` (and all `r` in `ExPost_Transparency`), `R` has zero outgoing edges and must have **0.0%** inclusion in positive-`Phi` maximal complexes.
- **C2 (Exact `W <-> C` Permutation Symmetry):** Swapping `W <-> C` is an exact automorphism of every TPM. On all positive-`Phi` states across sampled configurations, `|Phi_4(s) - Phi_4(perm(s))| <= 1e-9`. Any symmetry violation on `Phi <= 0` or `Phi > 0` is logged to `results/pyphi_audit.json`.
- **C3 (Boundary Identity `Revolving_Door_Capture(r, k=0) == Whistleblower_Oversight(r)`):** TPM `max_abs_diff == 0.0` and exact `Phi_4` `max_abs_diff <= 1e-12` across all `(rule, r)` pairs.
- **C4 (Independent Coin-Flip Null Boundary `eps = 0.50`):** At `eps = 0.50`, all 11 subsets across all 4 architectures yield `Phi_4 <= 1e-12`.

---

## 5. Mandatory PyPhi 4.0 Upstream Audit Plan

Every experimental run will actively inspect and log PyPhi 4.0 issues into `results/pyphi_audit.json` with exact file/line references and minimal reproducers:
1. Negative `sia.phi < -1e-12` occurrences and magnitudes.
2. Exact `W <-> C` symmetry breaks on `Phi <= 0` and `Phi > 0`.
3. `system_state` tie occurrences and any `sia.phi` spread across tied `(cause, effect)` pairs.
4. `maximal_complex()` silent tie drops when multiple complexes tie on `Phi_4`.
5. `cm = None` (default all-ones CM) wall-time slowdown on `ExPost_Transparency` (where `R` is structurally a sink).
6. `pyphi.tpm.infer_cm()` spurious edges on floating-point TPMs.
