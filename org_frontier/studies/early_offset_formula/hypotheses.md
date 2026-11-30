# early_offset_formula: a table formula for why states 01111 and 10000 sometimes jump early

Written and committed before any new Phi was computed at a new η. Status: pre-registered.

## Background

In `other_state_steps` (#1197) and `gap_step_10000` (#1202), the rule (3,1,1,1), quota 4, had a clean jump of four from a 2-part cut of one weight-1 party to the 5-part full partition, but the place of the jump was not always the ones-class table position ε* = g(all minus a weight-1 party) / (g(all) + g(all minus a weight-1 party)):

- At η = 0.15, state 01111 (source off, every voter on) jumped at (0.4959693, 0.4959700], about 4.8 × 10⁻⁵ earlier than the ones-class place 0.4960177.
- At η = 0.15, state 10000 (source on, every voter off) jumped at (0.4959085, 0.4959090], about 1.09 × 10⁻⁴ earlier than the same ones-class place.
- At η = 0.30 and η = 0.40, both states jumped at the ones-class place (within 10⁻⁶). State 11111 (everyone on) did so at all three η.

Those already-computed Φ values, together with the transition table and PyPhi's IIT 4.0 split rule (no new experimental states or η), give a closed formula. This study tests that formula at new η. Recovery of the already-measured places is disclosed below and is not scored.

## Derivation (from the table, no new Φ)

Parties copy S with flip noise ε. S reads the weighted quota of the parties with reading noise η and has no self-loop. For this rule, the mean of g over the 16 party configurations is exactly 7/16 at every η, so Σ g = 7 and Σ (1 − g) = 9.

The score of a cut is the minimum of a cause piece and an effect piece. Each piece is a selectivity times log2 of the ratio of an uncut forward probability to a cut forward probability, taken at the state the uncut system specifies. The 5-part full partition has normalization 1/16; the 2-part cut of one party's outputs has normalization 1/4. The cheapest-normalized crossing is therefore where the raw scores satisfy Φ_full = 4 Φ_out, which is why the jump factor is four.

On the full partition, every party's next bit is 1/2 (S is no longer heard), so the informativeness on both sides is 4 log2(2(1 − ε)). The single-party output cut leaves the parties still copying S and only changes S's reading.

**State 01111.** The specified cause and effect state is 10000. Effect selectivity is g(all) (1 − ε)⁴. Cause selectivity is (1 − g(off)) (1 − ε)⁴ / [9 ((1 − ε)⁴ + ε⁴)]. The single-party cut is effect-limited, with informativeness log2(g(all)/g′) and g′ = (g(all) + g(all minus a weight-1 party))/2. If cause selectivity is below effect selectivity, the crossing solves 2(1 − ε) = (g(all)/g′)^{sel_e / sel_c}; otherwise it is the ones-class place 2(1 − ε) = g(all)/g′.

**State 10000.** The specified cause and effect state is 01111. Effect selectivity is (1 − g(off)) (1 − ε)⁴. Cause selectivity is g(all) (1 − ε)⁴ / [7 ((1 − ε)⁴ + ε⁴)]. The single-party cut is cause-limited, with informativeness log2(g(all)/g′) (the ones-class ratio, not the zeros-class ratio). If the full partition is effect-limited (sel_e ≤ sel_c), the crossing solves 2(1 − ε) = (g(all)/g′)^{sel_c / sel_e}; otherwise it is the ones-class place.

The solver is `derivation.py` (table only). It recovers the already-measured places, not scored: for 01111 at η = 0.15 it returns 0.4959698468, inside (0.4959693, 0.4959700]; for 10000 at η = 0.15 it returns 0.4959088670, inside (0.4959085, 0.4959090]; at η = 0.30 and 0.40 it returns the ones-class place for both states.

## Cases (new η; these are the scored tests)

Setup as before: `dummy_party_noise.noisy_tpm`, PyPhi pin b78d0e342, per-state Φ from `new_big_phi.sia`. Starting windows include both the predicted place and the ones-class place. Bisect to 10⁻⁶ on the geometric-mean level when the window ratio is above 2.0. Predicted ε* from `derivation.predict_01111` / `predict_10000`:

- A10: state 01111, η = 0.10, window (0.4975, 0.4983], predicted ε* = 0.4979098404540364. Ones-class is 0.4979899497487437 (early by about 8.01 × 10⁻⁵).
- A20: state 01111, η = 0.20, window (0.4934, 0.4943], predicted ε* = 0.4938775510204080, equal to the ones-class place 0.4938775510204081 (difference is floating-point noise).
- B10: state 10000, η = 0.10, window (0.4975, 0.4983], predicted ε* = 0.4978770461777547. Ones-class is 0.4979899497487437 (early by about 1.13 × 10⁻⁴).
- B20: state 10000, η = 0.20, window (0.4934, 0.4943], predicted ε* = 0.4938519570878740. Ones-class is 0.4938775510204081 (early by about 2.56 × 10⁻⁵).

Control (stop as written if it fails): MAJ4 η = 0.25, whole Φ at ε = 0.4165 is 0.019033 and at 0.4168 is 0.075863 (1e-6).

## Hypotheses (confidence)

A predicted place "lies in the bracket" when the tight bracket (lo, hi] of width ≤ 10⁻⁶ satisfies lo − 10⁻⁷ ≤ ε* ≤ hi + 10⁻⁷.

- H1 (85%): A10 has an up-step in its window with jump factor 4 within 2%, the predicted place 0.4979098404540364 lies in the bracket, and the ones-class place 0.4979899497487437 does not.
- H2 (85%): A20 has an up-step in its window with jump factor 4 within 2%, and the predicted place 0.4938775510204080 (the ones-class place) lies in the bracket.
- H3 (85%): B10 has an up-step in its window with jump factor 4 within 2%, the predicted place 0.4978770461777547 lies in the bracket, and the ones-class place 0.4979899497487437 does not.
- H4 (85%): B20 has an up-step in its window with jump factor 4 within 2%, the predicted place 0.4938519570878740 lies in the bracket, and the ones-class place 0.4938775510204081 does not.
- H5 (80%): for each of the four cases, the partition just below the bracket is a 2-part cut of one weight-1 party's outputs (rows 2, 3 or 4) and just above it is the 5-part full partition.

## Scoring rule

SUPPORTED only if the named test holds. A missing up-step in the starting window counts as refuted for that hypothesis. Post-hoc findings, including any further formula work, are labelled and not scored.

## Limits written first

One rule, two states, two new η. The formula was built from already-computed Φ at η = 0.15, 0.30 and 0.40 and from the table; those recoveries are not scored. I will not search outside each case's starting window before scoring.
