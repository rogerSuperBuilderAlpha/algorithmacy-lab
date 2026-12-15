# weight_tie_selectivity_derivation — hypotheses (fixed before study.py exists)

Date: 13 Dec 2026. Follows #1473 (weight_tie_swap_closed_form), where the two fixed-state Φ formulas of the
(2,1,1) q2/q3 swap were matched to PyPhi's printed values, not derived. Backlog item 1 of #1473.

## Method (fixed now)

A derivation module written from the IIT 4.0 definitions, with **no PyPhi call and no fitted constant**:

- TPM from the rule: S' = f(observed x), each party observed through an independent flip with probability η;
  parties copy S. Every probability is held as an exact polynomial in η with rational coefficients.
- Cause side, current state s: forward probability p(s | c) for each candidate cause state c; selectivity
  p(s | c) / Σ_c' p(s | c') (uniform prior); unconstrained p(s) = mean over c of p(s | c); specified cause
  state c* = argmax of selectivity · log2(p(s | c)/p(s)).
- Effect side: forward probability p(e | s) for each effect state e; selectivity = p(e | s); unconstrained
  p(e) = mean over s of p(e | s); specified effect state e* = argmax of p(e | s) · log2(p(e | s)/p(e)).
- Cut-unconstrained (partitioned) probability: for a system partition, every cut connection's input is
  replaced by the uniform average over its two values (causal marginalization, node by node).
- φ_side(cut) = selectivity · log2(p / p_cut); Φ for the state = min over cause/effect at the weakest cut.
  Which cut is weakest is taken from PyPhi's normalized ranking (the normalization is not re-derived);
  the cut matrices come from PyPhi's partition enumeration.

## Predictions

- **H1 (selectivity factors).** For (2,1,1), Σ_c p(s | c) is a constant polynomial equal to the number of
  observed input patterns whose commit equals the current S: 3 when S = 0 and 5 when S = 1 for q2 (5 and 3
  for q3). So the selectivities are p/3 and p/5 exactly.
- **H2 (formulas).** The derivation reproduces #1473's formulas symbol for symbol:
  Φ_A = (1−η)²(1+η)/3 · log2[2(1−η²)/(2−η)], Φ_B = (1−η)(1+η−η²)/5 · log2[4(1−η)(1+η−η²)/(4−3η)],
  i.e. identical polynomial coefficients for p, p_cut and the selectivity denominator.
- **H3 (every cut).** For each of the four (2,1,1) cases (q2, q3 × 0000, 1000), the derived φ_cause and
  φ_effect at every system partition equal PyPhi's evaluate_partition values to within 1e-12, at every
  check η (at least 12 values in [0.02, 0.48]).
- **H4 (four-party formulas).** For (2,1,1,1) q2, the same code gives Φ(00000) and Φ(10000) that match PyPhi
  sia to within 1e-12 at every check η (at least 9 values in [0.05, 0.45]), with selectivity denominators
  4 (S = 0) and 12 (S = 1).
- **H5 (no swap).** Using the derived formulas, Φ(00000) − Φ(10000) > 0 at every η on a 0.001 grid over
  [0.05, 0.40], evaluated exactly (rational polynomials, double-precision logs).
- **H6 (tie at 0.45).** At η = 0.45 both four-party states bind on the effect side, and the binding φ_effect
  is the same expression for both states because it depends only on the parties' current state (0000 in
  both); its value is −0.091047020 to 9 decimals.

## Controls

- **C1.** PyPhi's Φ at η = 0.10 matches #1452/#1473 (q2: 0000 0.017671800, 1000 0.016637715).
- **C2.** The derived TPM equals `input_tpm` (the probe's TPM builder) to 1e-15 at the check η.

## Call rules

Each hypothesis is SUPPORTED or REFUTED by its exact criterion. A failed control stops the run. If a
derivation step does not match PyPhi, the report says so plainly and does not substitute fitted values.
