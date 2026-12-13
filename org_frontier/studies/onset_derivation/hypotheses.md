# onset_derivation — hypotheses (fixed before study.py exists)

Date: 13 Dec 2026. Follows #1476 (onset_closed_form), whose corrected onset equation
  p1·[log2(p1/f) + 1] = (1 − p1)·[log2((1 − p1)/(1 − f)) + 1],
  p1 = Σₓ t(x)·η^|x|·(1−η)^(n−|x|),  f = share of 1s in the table,
was found by matching published brackets after the pre-registered "+ n" version failed. #1476 also reported
that just above the onset Φ = p1·log2(p1/f) at the cut {S}/{parties}. This study derives those terms from the
IIT 4.0 definitions with exact polynomials and no PyPhi fitting, extending `derive.py` from #1478. It does not
test new rules (FS-45 does that).

## Method (fixed now)

`derive.py` (copied from #1478, extended): TPM from the rule (S' = t(observed x), each voter read through an
independent flip with probability η; voters copy S); probabilities held as exact polynomials in η with rational
coefficients. From state 0…0:
- forward effect probability p(e | 0…0) for each next state e;
- unconstrained effect probability p_unc(e) = mean over all current states s of p(e | s) (uniform prior, joint);
- effect intrinsic information ii(e) = p(e | 0…0)·log2(p(e | 0…0)/p_unc(e)); specified effect state = argmax;
- cut-unconstrained probability: each cut connection's input replaced by the uniform average over its two values.
For comparison the code also computes the "independent voters" unconstrained probability (product of per-node
averages), which is what the "+ n" version assumed.

The 13 rules: the 12 of #1476's table plus (2,2,1,1,1) q2. #1476's corrected η* values (9 decimals, from its
FINDINGS): 1of2 0.409062235, 1of3 0.357989281, 1of4 0.320830270, 2of4 0.451808471, (2,1,1) q2 0.459929629,
(2,1,1,1) q2 0.426717458, (3,2,1,1) q2 0.395245001, (3,2,1,1) q3 0.442093477, 1of5 0.291647825, 2of5 0.416772830,
(2,1,1,1,1) q2 0.398633733, (2,1,1,1,1) q3 0.469249350, (2,2,1,1,1) q2 0.376718620.

## Predictions

- **H1 (where the +1 comes from).** For every rule, p_unc(0…0) and p_unc(10…0) are constant polynomials equal
  to (1 − f)/2 and f/2, so ii(10…0) = p1·[log2(p1/f) + 1] and ii(0…0) = (1 − p1)·[log2((1 − p1)/(1 − f)) + 1]
  exactly. The voters all copy S, so in the joint unconstrained repertoire "all voters 0 next" has probability
  1/2 (one bit). The independent-voter product gives f·2⁻ⁿ and (1 − f)·2⁻ⁿ (the refuted "+ n").
- **H2 (cut value).** At the cut {S}/{voters} (voter → S connections cut), the derived p_cut(10…0) is the
  constant f and p_cut(0…0) is 1 − f, so φ_effect = p1·log2(p1/f) once 10…0 is specified.
- **H3 (equation reproduced).** The derived equation's first root in (0, 0.5) equals #1476's corrected η* for
  all 13 rules: within 1e-9 of the 9-decimal values above, and within 1e-12 of #1476's own formula re-run in
  this study.
- **H4 (PyPhi term checks).** For all 13 rules at η* − 1e-6, η* + 1e-6, 0.25 and 0.45: PyPhi's specified effect
  state equals the derived argmax, PyPhi's effect intrinsic information equals the derived ii within 1e-12, and
  at η* + 1e-6 PyPhi's evaluate_partition φ_effect at the {S}/{voters} cut equals p1·log2(p1/f) within 1e-12.
- **H5 (derived onset).** For the 8 rules with n ≤ 4, the derived whole-system value (minimum over all system
  partitions, using PyPhi's normalization factors to rank them) is ≥ 0 at η* − 1e-6 and < 0 at η* + 1e-6.
- **H6.** At η*, p1 < f for all 13 rules, so the switch to 10…0 makes φ_effect negative.

## Controls

- **C1.** The derived TPM equals `input_tpm` to 1e-15 for every rule at η = 0.25 and 0.45.
- **C2.** #1476's published upper-end Φ for 1of2 (−0.133212191 at η = 0.409062) is reproduced by the derived formula.

## Call rules

Each hypothesis is SUPPORTED or REFUTED by its exact criterion. A failed control stops the run. If the derived
equation does not reproduce #1476's η*, the discrepancy is reported plainly with the numbers.

## Amendment 1 (before any hypothesis was scored)

The first `--quick` run stopped at C2: the derived value at η = 0.409062 is −0.133212922, not −0.133212191.
The published −0.133212191 belongs to the unrounded upper end of the 1of2 bracket, η = 0.40906249999999994
(#1472/#1476 `EXACT` table); C2 above quoted the rounded η by mistake. C2 now uses η = 0.40906249999999994.
Nothing else changes. No hypothesis had been evaluated when this was written.
