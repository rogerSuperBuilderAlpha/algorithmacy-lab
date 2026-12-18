# Pre-Registered Hypotheses: Algorithmic Tax Audit Selection & Compliance Triad (n = 4)

- **Study directory:** `org_frontier/studies/algorithmic_tax_audit_selection_n4/`
- **Date:** 2026-12-18
- **Environment:** `/workspace/obgs-venv/bin/python` (pinned PyPhi `b78d0e342`, 77 `site-packages/pyphi/**/*.py` files verified unmodified by pre/post SHA-256: `54e4f3f404e52b9604cb7c08afd6eacc8c8d975a79bbe2c038d7089e5716d471`). Unused `graphillion` stub present in site-packages and never invoked by exact `sia`.
- **Pre-registration rule:** This file is committed and pushed alone as Commit 1 on branch `study/dec18-tax-audit-n4` before any PyPhi computation is executed.

## 1. System Architecture (n = 4)

We model a 4-node institutional tax compliance and audit-selection network with binary states `{0, 1}`:

- **`0: T` — Taxpayer** (`0` = routine filing / non-contested, `1` = flagged / contested compliance posture)
- **`1: E` — Revenue Auditor** (`0` = routine clearance, `1` = active examination / deficiency assessment)
- **`2: A` — Risk-Scoring Selection Engine** (`0` = low risk / no flag, `1` = high-risk automated audit trigger)
- **`3: O` — Independent Appeals Officer** (`0` = sustain / no intervention, `1` = active appeals override / redetermination)

### Parameters
- **Automated selection weight:** `a in {0.0, 0.25, 0.5, 0.75, 1.0}`
- **Appeals override weight:** `r in {0.0, 0.25, 0.5, 0.75, 1.0}`
- **Interaction rules:** `rule in {AND, XOR, MAJ}`
  - 2-input primitive `g2(u, v)`: `AND(u, v) = u & v`, `XOR(u, v) = u ^ v`, `MAJ(u, v) = 0.5 * (u + v)`
  - 3-input primitive `g3(u, v, w)`: `AND(u, v, w) = u & v & w`, `XOR(u, v, w) = u ^ v ^ w`, `MAJ(u, v, w) = 1 if (u + v + w) >= 2 else 0`
- **Channel noise:** `eps = 0.05` on the 75-cell main grid (`5 x 5 x 3`), plus noise sweep `eps in {0.01, 0.05, 0.15, 0.30, 0.50}` and deterministic corners `eps = 0.0` on the 4 institutional anchors `(a, r) in {(0.0, 0.0), (1.0, 0.0), (0.0, 1.0), (1.0, 1.0)}` across all 3 rules (**135 unique networks**, **23,760 exact `pyphi.new_big_phi.sia()` calls** across all 11 multi-node subsystems `x 16` states).

### Bilinear Regime Update Equations
For every node `i`, `P(X_i(t+1) = 1 | s_t) = (1 - 2 * eps) * p_raw_i(s_t) + eps`, where:

- `p_raw_T = (1 - a)(1 - r) * g2(T, E) + (1 - a) * r * g3(T, E, O) + a * r * g2(T, O) + a * (1 - r) * 0.5`
- `p_raw_E = (1 - a)(1 - r) * g2(E, T) + a * (1 - r) * g2(E, A) + (1 - a) * r * g3(E, T, O) + a * r * g3(E, A, O)`
- `p_raw_A = (1 - a) * 0.5 + a * (1 - r) * g2(A, E) + a * r * g3(A, E, T)`
- `p_raw_O = (1 - r) * 0.5 + r * (1 - a) * g3(O, T, E) + r * a * g3(O, T, A)`

Notice that the four corners isolate clean institutional topologies:
- `(a = 0, r = 0)`: traditional human audit dyad `{T, E}` (`A, O` decoupled).
- `(a = 1, r = 0)`: full algorithmic selection without appeals — closed enforcement loop `{E, A}` (`T, O` decoupled).
- `(a = 0, r = 1)`: human examination with independent appeals — triad `{T, E, O}` (`A` decoupled).
- `(a = 1, r = 1)`: full algorithmic selection with independent appeals override — strongly connected 4-node circuit `{T, E, A, O}`.

### Exact IIT-4.0 Scoring
For each network and each of the 16 binary states `s`, we compute exact `pyphi.new_big_phi.sia(Subsystem(network, s, nodes))` over all 11 multi-node subsystems (`|S| >= 2`) with explicit connectivity matrices (`cm`). We record both raw `sia.phi` and clamped `max(0.0, sia.phi)`. For each state with positive winning clamped `Phi`, we identify the winning subsystem(s) achieving maximum clamped `Phi` (within `1e-9`), tracking unique-winner rates and per-node inclusion rates across positive-`Phi` states.

## 2. Pre-Registered Hypotheses (H1–H6)

- **H1 (Algorithmic capture & taxpayer expulsion without appeals):** At `(a = 1.0, r = 0.0, eps = 0.05)`, the Auditor–Engine dyad `{E, A}` uniquely wins `>= 80%` of positive-`Phi` states across all three rules (`AND`, `XOR`, `MAJ`), expelling both Taxpayer `T` and Appeals Officer `O` to `0.0%` inclusion, with `mean clamped Phi_4 = 0.0` bits.
- **H2 (Appeals override recovery of taxpayer inclusion):** At `(a = 1.0, r = 1.0, eps = 0.05)`, Taxpayer `T` inclusion recovers to `>= 50%` across all three rules (`AND`, `XOR`, `MAJ`), and `XOR` achieves `>= 80%` unique 4-node `{T, E, A, O}` wins (strictly exceeding `AND` and `MAJ`).
- **H3 (Traditional baseline & appeals triad without automation):** At `(a = 0.0, r = 0.0, eps = 0.05)`, `{T, E}` uniquely wins `100%` of positive-`Phi` states across all three rules (`A = O = 0.0%`); at `(a = 0.0, r = 1.0, eps = 0.05)`, `{T, E, O}` uniquely wins `>= 80%` of positive-`Phi` states across all three rules (`A = 0.0%`).
- **H4 (Synergy ordering & monotonic expulsion along r = 0):** Across the 75-cell main grid (`eps = 0.05`), mean clamped `Phi_4` strictly orders `XOR > AND > MAJ`, and along `r = 0.0`, Taxpayer `T` inclusion is monotonically non-increasing as `a` increases from `0.0` to `1.0` across all three rules.
- **H5 (Monotonic noise decay to zero):** Across all 4 anchor regimes `(0,0), (1,0), (0,1), (1,1)` and all 3 rules (12 curves), mean winning-complex clamped `Phi` is monotonically non-increasing over `eps in {0.0, 0.01, 0.05, 0.15, 0.30, 0.50}` and equals `0.0` at `eps = 0.50`.
- **H6 (Standing PyPhi 4.0 upstream audit):** Executing the exact sweeps and diagnostic probes against pinned PyPhi `b78d0e342` (with all 77 `pyphi/**/*.py` files verified unmodified on disk) reproduces `>= 6` distinct upstream PyPhi 4.0 defects with exact `file:line` citations and minimal reproducers recorded in `results/pyphi_audit.json`.

## 3. Controls (C1–C3)

- **C1 (Decoupled null control):** A 4-node fully decoupled network (`P = 0.5` everywhere) yields `clamped Phi = 0.0` across all `11 x 16 = 176` subsystem-state pairs.
- **C2 (Node-relabeling invariance):** Reversing node indices `(T, E, A, O) -> (O, A, E, T)` on 6 representative networks (`(a, r) in {(1.0, 1.0), (0.5, 0.5)} x {AND, XOR, MAJ}` at `eps = 0.05`, 96 states) preserves clamped winning-complex `Phi` within `1e-9` and mapped winning node sets; any raw `sia.phi` or tie-break discrepancy under exact TPM permutation is logged as an upstream PyPhi defect.
- **C3 (Maximum-entropy noise collapse):** At `eps = 0.50`, all 4 anchors `x` 3 rules (12 networks, 2,112 exact `sia` calls) yield `clamped Phi = 0.0` everywhere.
