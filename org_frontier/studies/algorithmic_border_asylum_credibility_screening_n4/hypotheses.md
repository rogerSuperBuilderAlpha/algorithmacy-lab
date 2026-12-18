# Pre-Registered Hypotheses: Algorithmic Border Asylum Credibility Screening & Appellate Review Triad (n = 4)

- **Study directory:** `org_frontier/studies/algorithmic_border_asylum_credibility_screening_n4/`
- **Date:** 2026-12-18
- **Environment:** `/workspace/obgs-venv/bin/python` (pinned PyPhi `b78d0e342`, 77 `site-packages/pyphi/**/*.py` files verified unmodified by pre/post SHA-256: `54e4f3f404e52b9604cb7c08afd6eacc8c8d975a79bbe2c038d7089e5716d471`). Unused `graphillion` stub present in site-packages and never invoked by exact `sia`.
- **Pre-registration rule:** This file is committed and pushed alone as Commit 1 on branch `study/dec18-asylum-screening-n4` before any PyPhi computation is executed.

## 1. System Architecture (n = 4)

We model a 4-node border asylum credibility-screening and appellate-review network with binary states `{0, 1}`:

- **`0: P` — Applicant** (`0` = consistent / uncontested testimony, `1` = contested / credibility-challenged testimony)
- **`1: O` — Asylum Officer** (`0` = routine credible finding, `1` = adverse credibility / referral posture)
- **`2: A` — Automated Credibility/Risk Screener** (`0` = low risk / no flag, `1` = high-risk automated credibility flag)
- **`3: B` — Appellate Board** (`0` = affirm / no intervention, `1` = active appellate review / remand)

### Parameters
- **Automated screening weight:** `a in {0.0, 0.25, 0.5, 0.75, 1.0}`
- **Appellate/officer review authority:** `r in {0.0, 0.25, 0.5, 0.75, 1.0}`
- **Interaction rules:** `rule in {AND, XOR, MAJ}`
  - 2-input primitive `g2(u, v)`: `AND(u, v) = u & v`, `XOR(u, v) = u ^ v`, `MAJ(u, v) = 0.5 * (u + v)`
  - 3-input primitive `g3(u, v, w)`: `AND(u, v, w) = u & v & w`, `XOR(u, v, w) = u ^ v ^ w`, `MAJ(u, v, w) = 1 if (u + v + w) >= 2 else 0`
- **Channel noise:** `eps = 0.05` on the 75-cell main grid (`5 x 5 x 3`), plus noise sweep `eps in {0.01, 0.05, 0.15, 0.30, 0.50}` and deterministic corners `eps = 0.0` on the 4 institutional anchors `(a, r) in {(0.0, 0.0), (1.0, 0.0), (0.0, 1.0), (1.0, 1.0)}` across all 3 rules (**135 unique networks**, **23,760 exact `pyphi.new_big_phi.sia()` calls** across all 11 multi-node subsystems `x 16` states).

### Bilinear Regime Update Equations
For every node `i`, `P(X_i(t+1) = 1 | s_t) = (1 - 2 * eps) * p_raw_i(s_t) + eps`, where:

- `p_raw_P = (1 - a)(1 - r) * g2(P, O) + (1 - a) * r * g3(P, O, B) + a * r * g2(P, B) + a * (1 - r) * 0.5`
- `p_raw_O = (1 - a)(1 - r) * g2(O, P) + a * (1 - r) * g2(O, A) + (1 - a) * r * g3(O, P, B) + a * r * g3(O, A, B)`
- `p_raw_A = (1 - a) * 0.5 + a * (1 - r) * g2(A, O) + a * r * g3(A, O, P)`
- `p_raw_B = (1 - r) * 0.5 + r * (1 - a) * g3(B, P, O) + r * a * g3(B, P, A)`

The four corners isolate clean institutional topologies:
- `(a = 0, r = 0)`: traditional human interview dyad `{P, O}` (`A, B` decoupled).
- `(a = 1, r = 0)`: full automated screening without appellate review — closed screening loop `{O, A}` (`P, B` decoupled).
- `(a = 0, r = 1)`: human credibility interview with appellate review — triad `{P, O, B}` (`A` decoupled).
- `(a = 1, r = 1)`: full automated screening with appellate review — strongly connected 4-node circuit `{P, O, A, B}`.

### Exact IIT-4.0 Scoring
For each network and each of the 16 binary states `s`, we compute exact `pyphi.new_big_phi.sia(Subsystem(network, s, nodes))` over all 11 multi-node subsystems (`|S| >= 2`) with explicit connectivity matrices (`cm`). We record both raw `sia.phi` and clamped `max(0.0, sia.phi)`. For each state with positive winning clamped `Phi`, we identify the winning subsystem(s) achieving maximum clamped `Phi` (within `1e-9`), tracking unique-winner rates and per-node inclusion rates across positive-`Phi` states (a node counts as included if it appears in any tied winner).

## 2. Pre-Registered Hypotheses (H1–H6)

- **H1 (Automated screening capture & applicant expulsion without review):** At `(a = 1.0, r = 0.0, eps = 0.05)`, the Officer–Screener dyad `{O, A}` uniquely wins `>= 80%` of positive-`Phi` states across all three rules (`AND`, `XOR`, `MAJ`), expelling both Applicant `P` and Appellate Board `B` to `0.0%` inclusion, with `mean clamped Phi_4 = 0.0` bits.
- **H2 (Appellate review recovery of applicant inclusion):** At `(a = 1.0, r = 1.0, eps = 0.05)`, Applicant `P` inclusion recovers to `>= 50%` across all three rules (`AND`, `XOR`, `MAJ`), and `XOR` achieves `>= 80%` unique 4-node `{P, O, A, B}` wins (strictly exceeding `AND` and `MAJ`).
- **H3 (Traditional baseline & appellate triad without automation):** At `(a = 0.0, r = 0.0, eps = 0.05)`, `{P, O}` uniquely wins `100%` of positive-`Phi` states across all three rules (`A = B = 0.0%`); at `(a = 0.0, r = 1.0, eps = 0.05)`, `{P, O, B}` uniquely wins `>= 80%` of positive-`Phi` states across all three rules (`A = 0.0%`).
- **H4 (Synergy ordering & monotonic expulsion along r = 0):** Across the 75-cell main grid (`eps = 0.05`), mean clamped `Phi_4` strictly orders `XOR > AND > MAJ`, and along `r = 0.0`, Applicant `P` inclusion is monotonically non-increasing as `a` increases from `0.0` to `1.0` across all three rules.
- **H5 (Monotonic noise decay to zero):** Across all 4 anchor regimes `(0,0), (1,0), (0,1), (1,1)` and all 3 rules (12 curves), mean winning-complex clamped `Phi` is monotonically non-increasing over `eps in {0.0, 0.01, 0.05, 0.15, 0.30, 0.50}` and equals `0.0` at `eps = 0.50`.
- **H6 (Standing PyPhi 4.0 upstream audit):** Executing the exact sweeps and diagnostic probes against pinned PyPhi `b78d0e342` (with all 77 `pyphi/**/*.py` files verified unmodified on disk) reproduces `>= 6` distinct upstream PyPhi 4.0 defects with exact `file:line` citations and minimal reproducers recorded in `results/pyphi_audit.json`.

## 3. Controls (C1–C3)

- **C1 (Decoupled null control):** A 4-node fully decoupled network (`P = 0.5` everywhere) yields `clamped Phi = 0.0` across all `11 x 16 = 176` subsystem-state pairs.
- **C2 (Node-relabeling invariance):** Reversing node indices `(P, O, A, B) -> (B, A, O, P)` on 6 representative networks (`(a, r) in {(1.0, 1.0), (0.5, 0.5)} x {AND, XOR, MAJ}` at `eps = 0.05`, 96 states) preserves clamped winning-complex `Phi` within `1e-9` and mapped winning node sets; any raw `sia.phi` or tie-break discrepancy under exact TPM permutation is logged as an upstream PyPhi defect.
- **C3 (Maximum-entropy noise collapse):** At `eps = 0.50`, all 4 anchors `x` 3 rules (12 networks, 2,112 exact `sia` calls) yield `clamped Phi = 0.0` everywhere.
