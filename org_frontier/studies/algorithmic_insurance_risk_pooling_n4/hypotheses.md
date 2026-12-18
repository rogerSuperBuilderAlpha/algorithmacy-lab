# Pre-Registered Hypotheses: Algorithmic Insurance Underwriting, Hyper-Personalization & Risk-Pool Unraveling (n = 4)

**Study**: `org_frontier/studies/algorithmic_insurance_risk_pooling_n4`  
**Branch**: `study/dec18-insurance-pooling-n4`  
**Date**: 2026-12-18  
**Instrument**: Exact IIT 4.0 via pinned PyPhi (`1.2.1.dev1470+gb78d0e342`, `PRECISION = 13`; unused `graphillion` helper replaced by a stub, disclosed in study artifacts).

---

## 1. System Definition

We model a 4-node insurance risk pool with binary nodes `(H, L, U, P)` indexed `(0, 1, 2, 3)`:

- `H` (node 0): **High-Risk Insured** (`0` = out of / priced out of the pool, `1` = covered / contributing)
- `L` (node 1): **Low-Risk Insured** (`0` = out of the pool (e.g. lapse / exit to a personalized offer), `1` = covered / contributing)
- `U` (node 2): **Algorithmic Underwriter** (`0` = community / standard terms, `1` = personalized pricing active / selective terms)
- `P` (node 3): **Shared Risk Pool** (`0` = under-funded / claims pressure, `1` = solvent / paying out)

Claim-shock noise `eps` enters every node through the affine noise map `clip_eps(p) = eps + (1 - 2 * eps) * p`.

### Parameters

- **Algorithmic risk segmentation / hyper-personalization**: `sigma in {0.0, 0.25, 0.5, 0.75, 1.0}` — lets `U` cherry-pick `L` and price `H` out of `P`.
- **Community-rating / solidarity mandate**: `m in {0.0, 0.25, 0.5, 0.75, 1.0}` — enforces joint `{H, L}` pooling through `P`.
- **Claim-shock noise**: `eps in {0.01, 0.05, 0.15, 0.30, 0.50}` (main grid at `eps = 0.05`).
- **Underwriting / payout rule** `f_rule(h, l, p)` over `(H, L, P)`: `AND` (pool pays only if both insureds contribute and the pool is solvent), `XOR` (parity underwriting), `MAJ` (majority: payout if at least 2 of 3 hold).

**Effective mutualization**: `mu = 1 - sigma * (1 - m)`.
- `mu = 1`: pure community rating (`sigma = 0`, or `m = 1`).
- `mu = 0`: full hyper-personalization with no mandate (`sigma = 1, m = 0`).

### Transition Equations (State-by-Node TPM, LOLI order)

For each current state `(h, l, u, p) in {0, 1}^4`:

1. **Algorithmic Underwriter `U`**:
   `P(U' = 1) = clip_eps(f_rule(h, l, p))`
   (`U` always observes both insureds and the pool, including `H` even when it prices `H` out.)
2. **Shared Risk Pool `P`**:
   `contrib = mu * 0.5 * (h + l) + (1 - mu) * l`
   `P(P' = 1) = clip_eps(contrib * (0.5 + 0.5 * u))`
   (At `mu = 1`, `P` pools `H` and `L` equally; at `mu = 0`, `P` is funded only by the cherry-picked `L`.)
3. **High-Risk Insured `H`**:
   `P(H' = 1) = clip_eps(mu * (0.5 * p + 0.5 * u))`
   (At `mu = 0`, `H' = eps` identically: `H` is priced out and has no incoming causal edges.)
4. **Low-Risk Insured `L`**:
   `P(L' = 1) = clip_eps((0.5 * p + 0.5 * u) * (1 - 0.5 * (1 - mu) * h))`
   (Under segmentation, `L` partly exits / is drawn away when it observes the high-risk `H` still in the pool — adverse selection by `L`.)

### Design Size

- Main grid: `5 (sigma) x 5 (m) x 3 (rules) = 75` cells at `eps = 0.05`.
- Noise sweep: `eps in {0.01, 0.05, 0.15, 0.30, 0.50}` at anchors `(sigma, m) in {(0,0), (1,0), (0,1), (1,1), (0.5,0), (0.5,0.5)}` x `3` rules = `90` cells (`18` overlap the main grid).
- Every cell: all `16` states x all `11` multi-node candidate subsystems (`|M| >= 2`) with exact IIT 4.0 `sia`; connectivity `cm = pyphi.tpm.infer_cm(tpm)`. A subset that is not strongly connected contributes `0`.
- Maximal complex per state: the subset(s) attaining `max max(0, phi)` over the 11 subsets, if that value `> 1e-12`; ties are kept and counted for every tied winner ("any" wins) and flagged as ties (not unique wins).
- Controls C1–C3 and PyPhi 4.0 upstream audit probes (H6).

### Metrics

- `H_inclusion`, `L_inclusion`: share of the 16 states where the node is in at least one maximal complex.
- `solidarity_share`: share of positive states where `{H,L,P}` or `{H,L,U,P}` is a maximal complex (any).
- `cherry_share`: share of positive states where `{L,U}` or `{U,P}` is a maximal complex (any).
- `mean_pos_phi_4`: mean over 16 states of `max(0, Phi_4)`.

---

## 2. Explicit Controls (Pre-Registered)

- **C1 (H-excluded unraveling boundary `sigma = 1, m = 0`)**: Across the 3 rules at `eps = 0.05` (48 states), `cm[:, 0]` is identically zero, `H` inclusion is `0.0%`, and no maximal complex contains `H`.
- **C2 (H <-> L symmetry at pure community rating `sigma = 0, m = 1`)**: Across the 3 rules (48 state pairs), the TPM relabeled by swapping `H` and `L` is identical to the original, and every state pair with `Phi_4 > 0` and no `system_state` tie satisfies `|Phi_4(orig) - Phi_4(swap)| <= 1e-12`.
- **C3 (High-noise collapse `eps = 0.50`)**: Across the 18 noise-sweep cells at `eps = 0.50`, `cm` is all zeros, every subset `phi = 0`, and no state has a maximal complex.

---

## 3. Pre-Registered Hypotheses (H1–H6)

- **H1 (Hyper-personalization unravels mutual pooling)**: At `(sigma = 1, m = 0, eps = 0.05)`, `H` inclusion is `0.0%` in all 3 rules, `H` inclusion is strictly lower than at `(sigma = 0, m = 0)` in all 3 rules, and the combined `cherry_share` (`{L,U}` + `{U,P}`) is strictly greater than `solidarity_share` and at least `50%` of positive states in at least 2 of 3 rules.
  - *Falsification*: Refuted if `H` remains included in any rule at `(1, 0)`, or if `{L,U}`/`{U,P}` fail to dominate in at least 2 rules (e.g. if `{L,U,P}` or another subset dominates instead).

- **H2 (Sharp unraveling threshold `sigma*`)**: At `m = 0, eps = 0.05`, define `sigma*` as the smallest grid `sigma` at which `H_inclusion(sigma) <= 0.5 * H_inclusion(0)`. The drop is sharp: the single grid step ending at `sigma*` accounts for at least `60%` of the total drop `H_inclusion(0) - H_inclusion(1)`, in at least 2 of 3 rules.
  - *Falsification*: Refuted if `sigma*` does not exist, or if the drop is spread gradually (largest step `< 60%` of the total) in 2 or more rules.

- **H3 (Community rating preserves solidarity)**: At `m = 1, eps = 0.05`, for every `sigma` and rule, `H` inclusion `>= 50%` and `L` inclusion `>= 50%`, and `solidarity_share >= 50%` in at least 2 of 3 rules at `(sigma = 1, m = 1)`; and at `(sigma = 1)`, `m = 1` raises `H` inclusion above `m = 0` in all 3 rules.
  - *Falsification*: Refuted if `H` or `L` inclusion falls below `50%` anywhere at `m = 1`, or if solidarity complexes fail to reach `50%` in at least 2 rules at `(1, 1)`.

- **H4 (XOR parity underwriting dominance)**: Over mutual-pooling cells (`mu = 1`, i.e. `sigma = 0` or `m = 1`, `eps = 0.05`), `XOR` has strictly higher grand-mean `mean_pos_phi_4` and strictly higher unique 4-node maximal-complex win rate than both `AND` and `MAJ`.
  - *Falsification*: Refuted if `AND` or `MAJ` equals or exceeds `XOR` on either metric.

- **H5 (Noise monotonicity)**: For each rule, at anchors `(sigma, m) in {(0,0), (1,1), (0.5,0.5), (0.5,0)}`, `mean_pos_phi_4` is non-increasing in `eps` across `{0.01, 0.05, 0.15, 0.30, 0.50}` and equals `0` at `eps = 0.50`.
  - *Falsification*: Refuted if any of the 12 rule x anchor sequences increases between consecutive `eps` values.

- **H6 (PyPhi 4.0 upstream audit — standing rule)**: Instrumenting these exact insurance-pool experiments against pinned PyPhi 4.0 (`1.2.1.dev1470+gb78d0e342`) will document at least 3 distinct, reproducible upstream PyPhi issues with exact file/line citations and quantitative measurements, drawn from: (a) `cm=None` default bypassing `is_strong()` at the `H`-excluded boundary, (b) negative `sia.phi` and relabeling-invariance breakdown, (c) `maximal_complex()` silent tie-dropping / `NullPhiStructure` API friction, (d) `infer_edge()` ghost-edge behavior at `sigma = 1 - 1e-6`, (e) `PRECISION = 6` vs `13` sensitivity, and (f) `H <-> L` symmetry breaks.
  - *Falsification*: Refuted if fewer than 3 distinct reproducible issues are documented.
