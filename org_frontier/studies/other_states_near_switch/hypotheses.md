# other_states_near_switch: all-off and one missing voter, near the early-jump switches

Written and committed before any new Phi was computed at a new η or for state 11110. Status: pre-registered.

## Background

`early_offset_switch` (#1255) confirmed that on (3,1,1,1), quota 4, the early jump of states 01111 and 10000 gives way to the ones-class place at η ≈ 0.176 and η ≈ 0.210. `joint_cut_00000` (#1211) gave a closed formula for the all-off state, with a jump of 4/3, later than the zeros-class place; it held at η = 0.10, 0.15, 0.20 and 0.40. It has not been tested at the switch neighborhood.

This study tests that all-off formula at two new η, one near each switch, and tests a second starting state, 11110 (the source and the heavy voter on, one light voter off), whose jump place has not been measured.

## Derivation (from the table, no new Φ)

**All-off.** The solver is the already-committed `joint_cut_00000.derivation.predict_00000`. No new formula. A table-only scan of that solver at the new η shows no selectivity switch: the predicted place stays later than the zeros-class place by about 0.007, with jump 4/3.

**State 11110.** The all-on ones-class formula is 2(1 − ε) = g(all) / g′, with g′ the mean of g(all) and g(all minus a light voter). The same ratio written at this state's party pattern 1110 (heavy and two lights on) is r = g(1110) / mean(g(1110), g(1100)), and 2(1 − ε) = r. That place sits about 0.020 earlier than the all-on ones-class place. No selectivity correction is applied; the 01111 correction was about 10^{-5}, much smaller than this 0.020 gap. The 2-part cut of one remaining light voter has normalization 1/4 and the 5-part full partition has normalization 1/16, so the raw-score jump factor is four.

## Cases (new η and one new state; these are the scored tests)

Setup as before: `dummy_party_noise.noisy_tpm`, PyPhi pin b78d0e342, per-state Φ from `new_big_phi.sia`. Starting windows contain the predicted place and not the zeros-class or all-on ones-class place. Bisect to 10^{-6} on the MIP type. Predicted ε* from `derivation.predict_case`:

- Z17: state 00000, η = 0.17, window (0.48455, 0.48655], predicted ε* = 0.4855505640203643. Zeros-class is 0.4782527672691607; ones-class is 0.4951615849018315.
- Z206: state 00000, η = 0.206, window (0.48374, 0.48574], predicted ε* = 0.4847407081579183. Zeros-class is 0.4777737954597137; ones-class is 0.4936266788723128.
- L17: state 11110, η = 0.17, window (0.47395, 0.47595], predicted ε* = 0.4749513152939910. Ones-class is 0.4951615849018315 (the predicted place is earlier by about 0.020).
- L18: state 11110, η = 0.18, window (0.47350, 0.47550], predicted ε* = 0.4745022673288707. Ones-class is 0.4947306363081928 (earlier by about 0.020).

Control (stop as written if it fails): MAJ4 η = 0.25, whole Φ at ε = 0.4165 is 0.019033 and at ε = 0.4168 is 0.075863 (1e-6).

## Hypotheses (confidence)

A predicted place "lies in the bracket" when the tight bracket (lo, hi] of width ≤ 10^{-6} satisfies lo − 10^{-7} ≤ ε* ≤ hi + 10^{-7}.

- H1 (85%): Z17 has an up-step in its window with jump factor 4/3 within 2%, the predicted place 0.4855505640203643 lies in the bracket, and neither the zeros-class place nor the ones-class place does.
- H2 (85%): Z206 has an up-step in its window with jump factor 4/3 within 2%, the predicted place 0.4847407081579183 lies in the bracket, and neither the zeros-class place nor the ones-class place does.
- H3 (55%): L17 has an up-step in its window with jump factor 4 within 2%, the predicted place 0.4749513152939910 lies in the bracket, and the ones-class place 0.4951615849018315 does not.
- H4 (55%): L18 has an up-step in its window with jump factor 4 within 2%, the predicted place 0.4745022673288707 lies in the bracket, and the ones-class place 0.4947306363081928 does not.
- H5 (70%): for Z17 and Z206, the partition just below the bracket is a 4-part joint cut of the three weight-1 parties (rows 2, 3 and 4) and just above it is the 5-part full partition; for L17 and L18, just below is a 2-part cut of one remaining light voter (row 2 or 3) and just above is the 5-part full partition.

## Scoring rule

SUPPORTED only if the named test holds. A missing up-step in the starting window counts as refuted for that hypothesis. Post-hoc findings, including any further formula work, are labelled and not scored.

## Limits written first

One rule, two states, four new cases. The all-off solver was already committed in `joint_cut_00000`. The 11110 formula is a table-ratio generalization and has not been measured. I will not search outside each case's starting window before scoring.
