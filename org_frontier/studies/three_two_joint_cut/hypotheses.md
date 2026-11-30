# three_two_joint_cut: the all-on joint-cut formula for (3,2,1,1,1), quota 5

Written and committed before any Phi was computed for this rule. Status: pre-registered.

## Background

`five_party_joint_cut` (#1234) and `five_party_two_light_joint` (#1251) found that in two five-voter all-on states, a joint cut of several light voters stays cheapest past the ones-class place, and the later crossing with the full split has a closed table formula. The nearby rule (3,2,1,1,1), quota 5, was listed as the next case: a table-only scan puts its three-light joint-cut place later than the ones-class place, but only by about 0.001. This rule has not been measured.

## Derivation (from the table, no Φ)

Parties copy S with flip noise ε. S reads the weighted quota of the parties with reading noise η and has no self-loop. The 6-part full partition has 25 ones in the cut matrix (normalization 1/25). A 4-part joint cut of the three weight-1 parties has 15 ones (normalization 1/15). The cheapest-normalized crossing is where the raw scores satisfy Φ_full = (25/15) Φ_joint, so the jump factor is 5/3.

On the full partition the informativeness is 5 log2(2(1 − ε)). On the joint cut, S still hears the weight-3 and weight-2 parties. The uncut/cut forward-probability ratio is r = g(all) / g_marg, with g_marg the mean of g over the 8 party states in which those two heavier parties are on. The crossing solves 2(1 − ε) = r^{1/3}, i.e. ε* = 1 − (1/2) r^{1/3}.

A table-only comparison of normalized scores (no sia) says that at the ones-class place this joint cut is already cheaper than the 2-part single-light cut and the full split, so the observed jump should be the later joint-cut crossing, not the ones-class place. Those score comparisons are not scored.

The solver is `derivation.py` (table only).

## Cases (these are the scored tests)

Setup: `dummy_party_noise.noisy_tpm`, PyPhi pin b78d0e342, per-state Φ of state 111111 from `new_big_phi.sia`. Starting windows contain the predicted place and not the ones-class place. Bisect to 10^{-6} on the MIP type (4-part vs 6-part). Predicted ε* from `derivation.predict_allon`:

- A10: η = 0.10, window (0.48152, 0.48352], predicted ε* = 0.4820221210009733. Ones-class is 0.4807860262008734 (later by about 0.00124).
- A15: η = 0.15, window (0.47603, 0.47753], predicted ε* = 0.4765265369798449. Ones-class is 0.4751287332646756 (later by about 0.00140).
- A20: η = 0.20, window (0.47274, 0.47474], predicted ε* = 0.4732413779116161. Ones-class is 0.4718750000000000 (later by about 0.00137).
- A30: η = 0.30, window (0.47268, 0.47368], predicted ε* = 0.4731823936092416. Ones-class is 0.4722419928825623 (later by about 0.00094).

Control (stop as written if it fails): MAJ4 η = 0.25, whole Φ at ε = 0.4165 is 0.019033 and at ε = 0.4168 is 0.075863 (1e-6).

## Hypotheses (confidence)

A predicted place "lies in the bracket" when the tight bracket (lo, hi] of width ≤ 10^{-6} satisfies lo − 10^{-7} ≤ ε* ≤ hi + 10^{-7}.

- H1 (60%): A10 has an up-step in its window with jump factor 5/3 within 2%, the predicted place 0.4820221210009733 lies in the bracket, and the ones-class place 0.4807860262008734 does not.
- H2 (60%): A15 has an up-step in its window with jump factor 5/3 within 2%, the predicted place 0.4765265369798449 lies in the bracket, and the ones-class place 0.4751287332646756 does not.
- H3 (60%): A20 has an up-step in its window with jump factor 5/3 within 2%, the predicted place 0.4732413779116161 lies in the bracket, and the ones-class place 0.4718750000000000 does not.
- H4 (60%): A30 has an up-step in its window with jump factor 5/3 within 2%, the predicted place 0.4731823936092416 lies in the bracket, and the ones-class place 0.4722419928825623 does not.
- H5 (60%): for each of the four cases, the partition just below the bracket is a 4-part joint cut of the three light voters (rows 3, 4 and 5) and just above it is the 6-part full partition.

## Scoring rule

SUPPORTED only if the named test holds. A missing up-step in the starting window counts as refuted for that hypothesis. Post-hoc findings, including any further formula work, are labelled and not scored.

## Limits written first

One rule, one state, four η. This rule had not been measured. I will not search outside each case's starting window before scoring. η = 0.40 is left to the backlog: the two places sit only about 0.0003 apart.
