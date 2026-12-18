# Pre-Registered Hypotheses: Algorithmic Sovereign Debt Credit Rating & Bond Market Triad (n = 4)

**Study directory:** `org_frontier/studies/algorithmic_sovereign_debt_credit_rating_n4/`  
**Branch:** `study/dec18-sovereign-rating-n4`  
**Pre-registration date:** 2026-12-18 (committed before any PyPhi experiment execution)  
**Instrument:** Exact IIT 4.0 via pinned PyPhi `b78d0e342` (`pyphi.new_big_phi.sia()`), evaluating all 11 multi-node subsystems (`size >= 2`) across all 16 binary states per network.

## 1. System Definition (n = 4)

We model sovereign debt credit rating and bond market coordination as a 4-node binary dynamical system with ordered nodes `(M, N, A, I)` = indices `(0, 1, 2, 3)`:

- **`M` (Finance Ministry):** Sovereign fiscal authority (`1` = fiscal consolidation / policy adjustment; `0` = status quo).
- **`N` (Rating Analyst):** Human sovereign credit committee analyst (`1` = downgrade / negative watch; `0` = affirm / stable).
- **`A` (Quantitative Risk Model):** Algorithmic sovereign scoring and macro-fiscal risk engine (`1` = model stress / downgrade trigger; `0` = model affirm).
- **`I` (Institutional Bond Investor):** Sovereign bond market repricing (`1` = spread widening / risk-off; `0` = spread compression / risk-on).

## 2. Parameter Space & Causal Wiring

We sweep two continuous institutional parameters over `{0.0, 0.25, 0.50, 0.75, 1.0}`:
- **Model automation `a`:** Shifts bond market pricing and rating signals from the human analyst committee to the quantitative risk model, closing the algorithmic-market feedback loop `A <-> I`.
- **Sovereign-analyst committee dialogue / override `d`:** Opens governance feedback from the Finance Ministry and Rating Analyst back into market pricing and quantitative model updates.

Across three aggregation rules `R in {AND, XOR, MAJ}` (where 2-input `MAJ(x, y, self)` uses the node's own state as a status-quo tie-breaker: `1` iff `x + y + self >= 2`, and 1-input gates are identity):

| Corner `(a, d)` | Institutional Regime | `M` update | `N` update | `A` update | `I` update | Active SCC |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `(0.0, 0.0)` | Manual committee | `N` | `M` | `M` (sink) | `N` (sink) | `{M, N}` |
| `(1.0, 0.0)` | Full automation, no override | `I` (sink) | `A` (sink) | `I` | `A` | `{A, I}` |
| `(0.0, 1.0)` | Manual committee + market dialogue | `R(N, I)` | `R(M, I)` | `M` (sink) | `R(M, N)` | `{M, N, I}` |
| `(1.0, 1.0)` | Full automation + committee override | `R(N, I)` | `R(M, A)` | `R(N, I)` | `R(M, A)` | `{M, N, A, I}` |

For any `(a, d) in [0, 1]^2`, each node's noiseless activation probability is the bilinear blend of the four corners:
`p(s) = (1-a)(1-d)p_00(s) + a(1-d)p_10(s) + (1-a)d p_01(s) + a d p_11(s)`,
followed by symmetric channel noise `eps`:
`P(node = 1 | s) = (1 - eps) * p(s) + eps * (1 - p(s))`.

**Sweep design:**
1. **Main grid:** `5 (a) x 5 (d) x 3 (R) = 75` cells at `eps = 0.05`.
2. **Noise sweeps:** `eps in {0.01, 0.05, 0.15, 0.30, 0.50}` on the 4 anchor corners `(0.0, 0.0), (1.0, 0.0), (0.0, 1.0), (1.0, 1.0)` x `{AND, XOR, MAJ}` (12 curves; 48 additional unique cells outside `eps = 0.05`).
3. **Deterministic corners:** `eps = 0.0` on the 4 anchor corners x `{AND, XOR, MAJ}` (12 cells, evaluating reachable states via `pyphi.validate.state_reachable` / catching `StateUnreachableError`).

Total unique networks in sweep: `75 + 48 + 12 = 135` cells (plus controls C1–C3 and targeted PyPhi 4.0 upstream audit probes).

## 3. Falsifiable Hypotheses (H1–H6)

- **H1 (Automation Expulsion of Ministry & Analyst):** At `(a = 1.0, d = 0.0, eps = 0.05)`, the algorithmic-market dyad `{A, I}` uniquely wins the maximal complex (clamped `Phi = max(0.0, sia.phi)`, strict tie margin `1e-12`) in `100.0%` (`16/16`) of states across all three rules (`AND`, `XOR`, `MAJ`), expelling both `M` and `N` to `0.0%` inclusion with `mean clamped Phi_4 = 0.0` bits.
- **H2 (Committee Dialogue & Override Recovery):** At `(a = 1.0, d = 1.0, eps = 0.05)`, restoring full sovereign-analyst dialogue and committee override recovers both `M` and `N` to `>= 50.0%` complex inclusion (among positive-`Phi` states) across all three rules (`AND`, `XOR`, `MAJ`).
- **H3 (Rule-Dependent 4-Node Integration vs. Fracture):** At `(a = 1.0, d = 1.0, eps = 0.05)`, `XOR` achieves `>= 50.0%` unique 4-node `{M, N, A, I}` complex wins (among positive-`Phi` states) and strictly higher `mean clamped Phi_4` than both `AND` and `MAJ`, whereas `AND` and `MAJ` fracture into smaller sub-complexes (`< 50.0%` unique 4-node wins).
- **H4 (Global Rule Ordering & Manual-Triad Baseline):** Across the 75-cell main grid (`eps = 0.05`), mean clamped 4-node `Phi_4` strictly orders `XOR > AND > MAJ`. In addition, at `(a = 0.0, d = 0.0, eps = 0.05)`, `{M, N}` uniquely wins `100.0%` (`16/16`) of states across all three rules, and at `(a = 0.0, d = 1.0, eps = 0.05)`, `XOR` forms the 3-node sovereign-analyst-market triad `{M, N, I}` in `100.0%` of positive-`Phi` states.
- **H5 (Monotonic Noise Decay):** Across all 12 noise-sweep curves (`4 corners x 3 rules`, `eps in {0.01, 0.05, 0.15, 0.30, 0.50}`), mean maximum-subsystem clamped `Phi` decays monotonically (non-increasing within `1e-12` tolerance) to `0.0` at `eps = 0.50`. Any non-monotonic noise-assisted peak (stochastic resonance) refutes H5.
- **H6 (PyPhi 4.0 Upstream Audit):** Running the exact `sia()` sweep and targeted PyPhi 4.0 audit against pinned PyPhi `b78d0e342` (without modifying `site-packages/pyphi/` on disk) reproduces `>= 6` distinct upstream PyPhi 4.0 defects with exact `file:line` references in `results/pyphi_audit.json`.

## 4. Controls (C1–C3)

- **C1 (Decoupled Null):** A 4-node decoupled network (`cm = 0`, uniform `P(node=1) = 0.5`) yields `max clamped Phi = 0.0` bits across all `11 x 16 = 176` subsystem-state evaluations.
- **C2 (Node-Relabeling Invariance):** Reversing node labels `(M, N, A, I) -> (I, A, N, M)` on anchor cells `(0.0, 1.0)` and `(1.0, 1.0)` across `{AND, XOR, MAJ}` at `eps = 0.05` preserves exact TPM isomorphism (`max |Delta TPM| = 0.0`). Both raw `sia.phi` and clamped `max(0, sia.phi)` discrepancies under exact relabeling are logged; any non-zero discrepancy is reported as an upstream PyPhi 4.0 invariance defect.
- **C3 (Noise Collapse at `eps = 0.50`):** At `eps = 0.50`, all 12 anchor cells (`12 x 11 x 16 = 2,112` evaluations) collapse to `max clamped Phi = 0.0` bits.
