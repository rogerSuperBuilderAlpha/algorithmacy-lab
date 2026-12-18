# Pre-Registered Hypotheses: Algorithmic Pricing Collusion & Hub-and-Spoke Market Transparency (n = 4)

- **Study path**: `org_frontier/studies/algorithmic_price_collusion_duopoly_n4`
- **Branch**: `study/dec18-price-collusion-n4`
- **Date**: 2026-12-18
- **Status**: Pre-registered prior to running the study experiments
- **Engine**: PyPhi 4.0 (commit `b78d0e342`, `PRECISION = 13`, stub `graphillion` disclosed)

## 1. Market System & Model Specification

We model a 4-node binary pricing ecosystem `(F1, F2, P, C)`:

- **Node 0 — `F1` (Firm 1)**: Firm 1 posted price (`0` = competitive / low, `1` = supra-competitive / high).
- **Node 1 — `F2` (Firm 2)**: Firm 2 posted price (`0` = competitive / low, `1` = supra-competitive / high).
- **Node 2 — `P` (Shared Pricing Algorithm)**: Third-party pricing vendor (hub) that ingests both firms' prices and issues a common price recommendation.
- **Node 3 — `C` (Consumer)**: Consumer participation / demand (`1` = stays and buys, `0` = compares and exits).

Two structural parameters:

- **`h in [0, 1]` — shared-algorithm delegation / hub-and-spoke lock-in**: the weight with which each firm routes its next price through the shared vendor `P` instead of setting its own price.
- **`e in [0, 1]` — consumer comparison / exit elasticity**: the strength of direct `C <-> F1, F2` competitive discipline. As `e` rises, firms increasingly price to consumer participation and the consumer increasingly exits when prices are high.

Let `noisy(p, eps) = (1 - eps) * p + eps * (1 - p)`. Given current state `s = (F1, F2, P, C) in {0, 1}^4` (PyPhi little-endian index `F1 + 2*F2 + 4*P + 8*C`), the state-by-node transition probabilities are:

1. **Firm 1**: `P(F1' = 1 | s) = noisy(h * (1 - e) * P + e * C + (1 - h) * (1 - e) * F1, eps)`.
2. **Firm 2**: `P(F2' = 1 | s) = noisy(h * (1 - e) * P + e * C + (1 - h) * (1 - e) * F2, eps)`.
   (Weights `h(1-e)`, `e`, `(1-h)(1-e)` sum to 1, so each probability is in `[0, 1]`.)
3. **Shared pricing algorithm**: `P(P' = 1 | s) = noisy(R(F1, F2), eps)`, where `R` is one of three pricing rules:
   - `AND` (joint supra-competitive confirmation): `1` iff `F1 = F2 = 1`.
   - `XOR` (price-dispersion signal): `F1 XOR F2`.
   - `MAJ` (at-least-one-high / OR aggregation): `1` iff `F1 + F2 >= 1`.
4. **Consumer**: `P(C' = 1 | s) = noisy(1 - e * (F1 + F2) / 2, eps)`. At `e = 0` the consumer is inelastic (`C' = 1 - eps` regardless of prices) and causally decoupled.

**Main grid**: `h in {0.0, 0.25, 0.5, 0.75, 1.0}` x `e in {0.0, 0.25, 0.5, 0.75, 1.0}` x 3 rules = 75 cells at `eps = 0.05`.

**Noise sweep**: `eps in {0.01, 0.05, 0.15, 0.30, 0.50}` at `(h, e) in {(1.0, 0.0), (0.5, 0.5), (0.5, 0.25), (1.0, 0.5)}` x 3 rules = 60 cells (the `eps = 0.05` cells duplicate main-grid cells and serve as a determinism check).

For every cell we compute exact IIT-4.0 `sia` for all 16 states and all 11 candidate subsets of size `>= 2`. The maximal complex of a state is the subset(s) with the highest `sia.phi`; states whose best value is `<= 1e-12` have no positive complex. Exact ties (within `1e-12`) are recorded as tie sets, never silently dropped. Inclusion of a node is the fraction of positive states in which the node belongs to at least one maximal complex. Rates are over positive states unless stated otherwise.

The connectivity matrix `cm` is always inferred with `ExplicitTPM(tpm).infer_cm()` (never `cm = None`, except in explicit audit probes).

## 2. Explicit Controls

- **C1 (C-decoupled cartel control)**: At `e = 0` for every `h in {0, 0.25, 0.5, 0.75, 1.0}` and all 3 rules (15 cells), the consumer is inelastic. **Pass criterion**: the inferred `cm` has no edges into or out of `C`; `Phi_4 <= 1e-12` on all 16 states; `C` inclusion `== 0%`; and, wherever positive states exist, every maximal complex is contained in `{F1, F2, P}`.
- **C2 (F1 <-> F2 symmetry on untied positive states)**: Swap nodes `0 <-> 1` for every main-grid cell (75 cells). **Pass criterion**: on every state whose maximal complex is positive, the clamped subset `Phi` values of mirrored subsets agree within `1e-9`, and the mirrored winner set maps onto the swapped winner set. Symmetry breaks on negative-`Phi` values or on `maximal_complex()` tie-breaks are logged separately for H6.
- **C3 (high-noise collapse at eps = 0.50)**: At `eps = 0.50`, every TPM entry equals `0.5`. **Pass criterion**: for all 12 noise-sweep cells at `eps = 0.50`, `sia.phi <= 1e-12` for every subset and state (no positive complex).

## 3. Pre-Registered Falsifiable Hypotheses (H1-H6)

- **H1 (Hub-and-spoke lock-in creates an irreducible {F1, F2, P} cartel that expels the consumer)**: At `(h = 1.0, e = 0.0)`, `{F1, F2, P}` is the unique maximal complex on at least `50%` of positive states, and `C` inclusion is `0%`, in all 3 rules.
- **H2 (Critical delegation threshold h*)**: At `e = 0`, define `h*` for each rule as the smallest `h` in the grid at which `{F1, F2, P}` is the unique winner on at least `50%` of positive states. **Prediction**: `h*` exists (is finite within the grid) in all 3 rules, and the `{F1, F2, P}` unique-win rate is non-decreasing in `h` at `e = 0`.
- **H3 (Consumer exit elasticity breaks {F1, F2, P} capture and restores consumer inclusion)**: At `h = 1.0`, raising `e` from `0.0` to `1.0` reduces the `{F1, F2, P}` (unique or tied) win rate by at least `25` percentage points, and raises `C` inclusion to at least `50%`, in all 3 rules. In addition, at `(h = 1.0, e = 1.0)`, 4-node `{F1, F2, P, C}` or consumer-market `{F1, F2, C}` is a maximal complex on at least `50%` of positive states in at least 2 of 3 rules.
- **H4 (Cartel stability differs by rule: XOR > MAJ > AND)**: At `(h = 1.0, e = 0.0)`, the `{F1, F2, P}` unique-win rate and the peak `{F1, F2, P}` `Phi_3` both order `XOR > MAJ > AND`.
- **H5 (Noise decay)**: At `(h, e) = (0.5, 0.5)` and `(0.5, 0.25)`, the mean `Phi` of the best complex over all 16 states decreases monotonically across `eps in {0.01, 0.05, 0.15, 0.30, 0.50}` in all 3 rules, reaching `0` at `eps = 0.50`.
- **H6 (PyPhi 4.0 upstream audit)**: Exact execution across the sweep, controls, and targeted probes surfaces at least 3 distinct reproducible PyPhi 4.0 issues with `file:line` references and minimal reproducers, probing:
  1. `Network(tpm, cm=None)` all-ones default vs inferred `cm` (runtime and spurious edges when `C` or `P` is decoupled).
  2. Negative `sia.phi` prevalence and `F1 <-> F2` symmetry / relabeling breaks.
  3. `maximal_complex()` silent tie-dropping and `NullPhiStructure` returns.
  4. Ghost-edge cost in `infer_edge()` and `PRECISION = 6` vs `13` sensitivity near `h = 1 - 1e-6` or `e = 1e-6`.
  5. System cause/effect state tie-breaking sensitivity.

## 4. Mandatory PyPhi Upstream Audit Rule

Every PyPhi 4.0 bug, edge case, warning, performance bottleneck, tie-breaking quirk, or ergonomics issue encountered is logged with exact `file:line` references, counts, and minimal reproducers in `results/pyphi_audit.json` and `FINDINGS.md`. No file in site-packages `pyphi/` is modified.
