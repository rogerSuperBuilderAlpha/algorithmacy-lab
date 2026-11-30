# all_off_f1_and_five: the all-off jump of (2,2,1,1) and of (2,2,2,1,1) sits at the usual zeros-class place

Written and committed before any Phi was computed for the all-off state of (2,2,1,1) or of (2,2,2,1,1). Status: pre-registered.

## Background

The all-on states of F1, (2,2,1,1) quota 4, and of (2,2,2,1,1) quota 4, jumped later than the usual ones-class place, from a joint cut of the two light voters to the full split (`f1_joint_cut` #1244, jump 2; `five_party_two_light_joint` #1251, jump 5/2). The all-off state of a different four-party rule, (3,1,1,1) quota 4, also jumped later than the zeros-class place, from a joint cut of the three light voters (`joint_cut_00000` #1211, jump 4/3). This study tests the all-off states of the two rules whose all-on jump was later, to see whether they too jump later than the usual place.

## Derivation (from the table, no new Φ)

For the all-off state, a joint outgoing cut of k parties has uncut/cut ratio r = (1 − g(off)) / (1 − mean g over the configurations in which the uncut parties stay off). The crossing with the full split is at 2(1 − ε) = r^{1/k}, with raw-score jump n/k, where n is the number of parties.

For both rules, the joint cut of the two light voters has k = 2 and a predicted place earlier than the zeros-class place (by about 0.006 to 0.012 at the η below). A table-only comparison of normalized scores (selectivity cancels if both cuts share it) says that at the zeros-class place the full split is already cheaper than that two-light joint cut. The one-light outgoing cut has k = 1 and lands exactly on the zeros-class place, with jump 4 for F1 (n = 4) and jump 5 for (2,2,2,1,1) (n = 5). So the last crossing, and the observed jump, should be the usual zeros-class place, not a later joint-cut place. Those score comparisons are not scored.

## Cases (new states; these are the scored tests)

Setup: `dummy_party_noise.noisy_tpm`, PyPhi pin b78d0e342, per-state Φ of the all-off state from `new_big_phi.sia`. Starting windows contain the zeros-class place and not the ones-class place or the two-light joint-cut place. Bisect to 10^{-6} on the MIP type. Predicted ε* is the zeros-class place from `derivation.predict_case`.

- F15: (2,2,1,1), quota 4, state 00000, η = 0.15, window (0.49202, 0.49402], predicted ε* = 0.4930155210643016. Ones-class is 0.4543478260869566; the two-light joint-cut place is earlier than zeros-class, also outside the window.
- F30: (2,2,1,1), quota 4, state 00000, η = 0.30, window (0.48412, 0.48612], predicted ε* = 0.4851239669421488. Ones-class is 0.4538461538461538, outside the window.
- G20: (2,2,2,1,1), quota 4, state 000000, η = 0.20, window (0.48607, 0.48707], predicted ε* = 0.4865671641791045. Ones-class is 0.4876712328767124, outside the window.
- G30: (2,2,2,1,1), quota 4, state 000000, η = 0.30, window (0.48057, 0.48257], predicted ε* = 0.4815699658703071. Ones-class is 0.4844380403458212, outside the window.

Control (stop as written if it fails): MAJ4 η = 0.25, whole Φ at ε = 0.4165 is 0.019033 and at ε = 0.4168 is 0.075863 (1e-6).

## Hypotheses (confidence)

A predicted place "lies in the bracket" when the tight bracket (lo, hi] of width ≤ 10^{-6} satisfies lo − 10^{-7} ≤ ε* ≤ hi + 10^{-7}.

- H1 (65%): F15 has an up-step in its window with jump factor 4 within 2%, the predicted place 0.4930155210643016 lies in the bracket, and the ones-class place does not.
- H2 (65%): F30 has an up-step in its window with jump factor 4 within 2%, the predicted place 0.4851239669421488 lies in the bracket, and the ones-class place does not.
- H3 (60%): G20 has an up-step in its window with jump factor 5 within 2%, the predicted place 0.4865671641791045 lies in the bracket, and the ones-class place does not.
- H4 (65%): G30 has an up-step in its window with jump factor 5 within 2%, the predicted place 0.4815699658703071 lies in the bracket, and the ones-class place does not.
- H5 (65%): for F15 and F30, the partition just below the bracket is a 2-part cut of one light voter (row 3 or 4) and just above is the 5-part full partition; for G20 and G30, just below is a 2-part cut of one light voter (row 4 or 5) and just above is the 6-part full partition.

## Scoring rule

SUPPORTED only if the named test holds. A missing up-step in the starting window counts as refuted for that hypothesis. Post-hoc findings are labelled and not scored.

## Limits written first

Two rules, one state each (all-off), four cases. I will not search outside each case's starting window before scoring. Other non-all-off states of these rules are left to the backlog.
