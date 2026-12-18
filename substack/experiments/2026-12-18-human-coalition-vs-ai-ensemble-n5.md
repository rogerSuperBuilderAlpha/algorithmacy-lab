# Tightening the Human Coalition Can Hand the Institution to the AIs — or Expel the Institution Altogether

*Exact IIT 4.0 sweep of a 5-node human pair vs. dual-AI ensemble around a shared institutional outcome (`87` networks, `93,684` exact `sia()` calls).*  
*Study files: [`org_frontier/studies/human_coalition_vs_ai_ensemble_n5/`](../../org_frontier/studies/human_coalition_vs_ai_ensemble_n5/)*

---

Suppose two humans (`H1, H2`) and two AI agents (`A1, A2`) jointly drive a shared institutional outcome (`O`), and `O` feeds back to all four of them. Humans can coordinate tightly with each other (`p_H`), and the two AIs can coordinate tightly with each other (`p_A`), while all cross-coalition influence runs through `O`.

Before running a single calculation, we pre-registered five intuitions:
1. Strong human solidarity (`p_H = 1.0, p_A = 0.0`) should let the human-institution triad `{H1, H2, O}` dominate `{A1, A2, O}`.
2. Symmetric strong coupling on both sides (`p_H = 1.0, p_A = 1.0`) should merge into the full 5-node system under `XOR`, while splitting under `AND` and `MAJ`.
3. Uncoupled baselines should stay near zero, and dual coupling should amplify `XOR` by at least `2x`.
4. Across the 27-cell main grid (`eps = 0.05`), full-system `Phi_5` should order `XOR > AND > MAJ`.
5. Adding noise should monotonically reduce winning `Phi` from `eps = 0.0` to `0.0` at `eps = 0.50`.

**All five substantive hypotheses were refuted by the exact PyPhi 4.0 numbers.**

---

## 1. Human Solidarity Either Expels the Institution or Backfires

At `(p_H = 1.0, p_A = 0.0, eps = 0.05)` — full human coordination facing two uncoupled AIs — the three decision rules behave in three completely different ways:

- **Under `XOR` (parity):** Human inclusion hits `100.0%` (`A = 0.0%`), **but institutional outcome `O` drops to `0.0%`**. The isolated 2-node human pair `{H1, H2}` wins all `8/8` positive states (`0.229849` bits) and shuts `O` out of the winning complex. Meanwhile, the uncoupled AI triad `{A1, A2, O}` (`0.108197` bits) actually outscores `{H1, H2, O}` (`0.095290` bits).
- **Under `AND` (unanimity):** `{H1, H2, O}` (`0.143757` bits) beats `{A1, A2, O}` (`0.047919` bits) by `3.0x`, and human inclusion (`57.1%`) doubles AI inclusion (`28.6%`), yet never reaches `80%` because uncoupled `{A_i, O}` dyads still win states.
- **Under `MAJ` (majority):** **Solidarity backfires.** Locking the two humans into a tight 2-of-3 majority loop collapses `{H1, H2, O}` to `0.000000` bits and drops human inclusion to `26.1%`. The uncoupled AIs stay directly tethered to `O`, pushing AI inclusion to `47.8%` and `{A1, A2, O}` to `0.053235` bits.

By exact coalition-swap symmetry (verified to `0.0` clamped error across `14,976` relabeling checks), every number mirrors identically when the AIs coordinate and the humans do not (`p_H = 0.0, p_A = 1.0`).

---

## 2. Dual Coalitions Fracture — and `AND` Beats `XOR`

When both sides coordinate tightly (`p_H = 1.0, p_A = 1.0, eps = 0.05`):
- **`XOR`** only reaches the full 5-node complex `{H1, H2, A1, A2, O}` in `4/32` states (`12.5%`, `mean Phi_5 = 0.014464` bits — barely `1.05x` the uncoupled baseline `0.013745`).
- **`AND`** wins `0/32` states as a 5-node whole (`mean Phi_5 = 0.076422` bits), fracturing into competing 2-node blocs `{H1, H2}` and `{A1, A2}` (`0.208929` bits each) and pushing `O` down to `14.3%` inclusion.
- **`MAJ`** has `mean Phi_5 = 0.000000` across **every single cell** of the 27-cell main grid, splitting at `(1.0, 1.0)` into competing pairs `{H1, H2}` and `{A1, A2}` (`O` inclusion `36.4%`).

Across all 27 main-grid networks, the rule ordering reverses to **`AND (0.059027) > XOR (0.026400) > MAJ (0.000000)`** bits.

---

## 3. Noise Can Rescue Majority Competition

Ten of twelve corner noise curves decay monotonically to `0.0` at `eps = 0.50`. The two exceptions are both `MAJ` corners:
- `(0.0, 0.0, MAJ)` jumps from `0.000000` bits at `eps = 0.0` to `0.150299` bits at `eps = 0.01`, as 1% noise unlocks deterministic unreachable states.
- `(1.0, 1.0, MAJ)` shows genuine interior stochastic resonance: winning `Phi` dips from `0.051804` (`eps = 0.0`) to `0.048060` (`eps = 0.01`), then **rises to `0.069165` bits at `eps = 0.15`** (and stays `0.066236` at `eps = 0.30`) before collapsing to `0.0` at `eps = 0.50`.

---

## 4. What We Found in PyPhi 4.0 Along the Way

Following our standing rule to audit PyPhi on every run, this `n = 5` sweep reproduced **`9/10`** upstream PyPhi 4.0 defects without touching a single line of PyPhi (`0/77` files modified):
- `6,784 / 63,732` negative raw `sia.phi` values (down to `-4.562211` bits).
- `2,097 / 14,976` raw node-relabeling asymmetries up to `2.121687` bits (`0` clamped).
- `992 / 1,023` (`96.97%`) asymmetric matrices from `_cut_matrices(5, symmetric=True)`.
- `8,652 / 8,652` live `StateUnreachableError`s doubling their error message on pickle round-trip.
- `7 / 16` `maximal_complex()` relabeling flips on symmetric `(1.0, 1.0, MAJ, 0.05)`, plus `2` live `NullPhiStructure` `AttributeError`s, the 2D `conditionally_independent()` broadcast crash, `infer_cm()` adding `4` ghost edges from a `1e-9` perturbation, and `backward_tpm()` ignoring `VALIDATE_SUBSYSTEM_STATES = False`.
