# joint_cut_00000: a table formula for where state 00000 jumps from a joint cut of the three light voters to the full split

Written and committed before any new Phi was computed at a new ε. Status: pre-registered.

## Background

In `other_state_steps` (#1197) the rule (3,1,1,1), quota 4, state 00000 (everyone off) had no up-step in the zeros-class windows at η = 0.15, 0.30 and 0.40. At all six window ends the MIP was already a 4-part partition {S P1, P2, P3, P4}: a joint cut of the three weight-1 parties, leaving the weight-3 party with the source. Φ was slowly falling through those windows (C15: 0.007145213 → 0.007135672). I have not searched for a step of 00000 outside those windows.

The zeros-class place itself is 0.4790247, 0.4809955 and 0.4892857 at those three η. The ones-class place is later (0.4960177, 0.4905759, 0.4913043). This study derives the joint-cut step from the table and tests it at new ε, including between those two places at η = 0.15 and 0.40, and at two new η.

## Derivation (from the table and from already-measured points; no new ε)

Parties copy S with flip noise ε. S reads the weighted quota with reading noise η and has no self-loop. For this rule, mean_x g(x) = 7/16 at every η, so Σ (1 − g) = 9.

State 00000 specifies cause and effect state 00000. Effect selectivity is (1 − g(off)) (1 − ε)⁴. Cause selectivity is (1 − g(off)) (1 − ε)⁴ / [9 ((1 − ε)⁴ + ε⁴)]. Both sides share the same informativeness. The joint cut of the three weight-1 parties (12 cut connections, normalization 1/12) leaves S hearing only the weight-3 party, whose current bit is off, so S's reading is the mean of g over the 8 party states with that party off. The uncut/cut forward-probability ratio is r = (1 − g(off)) / (1 − g_marg), independent of ε. The 5-part full partition (16 cut connections, normalization 1/16) gives informativeness 4 log2(2(1 − ε)), as in `early_offset_formula`. Cause is the tighter side on both cuts (sel_c < sel_e).

The cheapest-normalized crossing is therefore Φ_full / 16 = Φ_joint / 12, i.e. a raw jump of 4/3, and
2(1 − ε) = r^{1/3}, so ε* = 1 − (1/2) r^{1/3}.

This is `derivation.predict_00000`. It sits between the zeros-class and ones-class places at η = 0.10, 0.15, 0.20 and 0.40. At the already-measured zeros-class window ends, the formula says the joint cut is still cheaper than the full split, which matches the observed MIP. As a derivation check, not a scored test, I also evaluated the 5-part full partition at the already-measured point C15-lo (η = 0.15, ε = 0.478924676851): the measured cause Φ was 0.0145543013, equal to sel_c × 4 log2(2(1 − ε)), and its normalized value was larger than the joint cut's, so the joint cut remained cheapest, as observed.

## Cases (new ε; these are the scored tests)

Setup as before: `dummy_party_noise.noisy_tpm`, PyPhi pin b78d0e342, per-state Φ from `new_big_phi.sia` for state 00000. Starting windows contain the predicted place and, by the formula, a 4-part joint cut on the left and a 5-part full partition on the right. I bisect on the MIP type (4-part vs 5-part) to width ≤ 10⁻⁶; I do not search outside the window before scoring. Predicted ε* from `derivation.predict_00000`:

- C10: η = 0.10, window (0.4877, 0.4907], predicted ε* = 0.4892028708043682. Zeros-class 0.4827751196; ones-class 0.4979899497.
- C15: η = 0.15, window (0.4848, 0.4878], predicted ε* = 0.4863030968875701. Zeros-class 0.4790246769; ones-class 0.4960176991.
- C20: η = 0.20, window (0.4833, 0.4863], predicted ε* = 0.4848286331092143. Zeros-class 0.4777777778; ones-class 0.4938775510.
- C40: η = 0.40, window (0.4903, 0.4911], predicted ε* = 0.4908356630340511. Zeros-class 0.4892857143; ones-class 0.4913043478 (outside this window).

Control (stop as written if it fails): MAJ4 η = 0.25, whole Φ at ε = 0.4165 is 0.019033 and at 0.4168 is 0.075863 (1e-6).

## Hypotheses (confidence)

A predicted place "lies in the bracket" when the tight MIP-change bracket (lo, hi] of width ≤ 10⁻⁶ satisfies lo − 10⁻⁷ ≤ ε* ≤ hi + 10⁻⁷. The jump factor is Φ just above divided by Φ just below.

- H1 (80%): C10 has a MIP-type change in its window, the predicted place 0.4892028708043682 lies in the tight bracket, and the jump factor is 4/3 within 2%.
- H2 (80%): C15 has a MIP-type change in its window, the predicted place 0.4863030968875701 lies in the tight bracket, and the jump factor is 4/3 within 2%.
- H3 (80%): C20 has a MIP-type change in its window, the predicted place 0.4848286331092143 lies in the tight bracket, and the jump factor is 4/3 within 2%.
- H4 (80%): C40 has a MIP-type change in its window, the predicted place 0.4908356630340511 lies in the tight bracket, and the jump factor is 4/3 within 2%.
- H5 (80%): for each of the four cases, the partition just below the bracket is a 4-part joint cut of the three weight-1 parties (rows 2, 3 and 4) and just above it is the 5-part full partition.

## Scoring rule

SUPPORTED only if the named test holds. No MIP-type change in the starting window counts as refuted for that hypothesis. Post-hoc findings are labelled and not scored.

## Limits written first

One rule, one state, four η. The formula was built from the table, from the already-measured zeros-class MIP type and scores, and from one evaluation of the full partition at an already-measured window end; those checks are not scored. I will not search outside each case's starting window before scoring.
