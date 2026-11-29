# weighted_step_test: does the table-derived step position carry over to weighted rules?

Written and committed before any Phi was computed for these rules. Status: pre-registered.

## Background
`step_from_tables` derived, then confirmed 5 of 6 prospectively, the up-step position for equal-weight quota rules from the S column of the transition table. Its weighted generalization (this study's `derivation.py`, committed with this file) replaces "g with one party off" by the largest g over all one-party-off states (the least pivotal party). It reproduces the R3/R4 first up-step that earlier studies measured (a retrodiction, not a test) and it did not reproduce R3's second up-step. Nothing here has been computed with PyPhi for these rules. I only printed the table-derived predictions below, and chose the cases for variety (four parties, different weights, both tie and non-tie least-pivotal sets) before computing any Phi.

Setup is the same as before: node S plus four parties, reading noise eta on S's inputs, flip noise eps on each party's copy of S, whole Phi = largest Phi over reachable states, PyPhi pin b78d0e342. Bracket tolerance 1e-6, as before.

## Cases (weights, quota, eta, class, predicted eps*)
- E1: (2,1,1,1) q=3, eta=0.15, ones: 0.4750594 (least-pivotal parties: all three weight-1 parties)
- E2: (2,1,1,1) q=4, eta=0.30, ones: 0.4400000
- F1: (2,2,1,1) q=4, eta=0.15, ones: 0.4543478 (least-pivotal: the two weight-1 parties)
- F2: (3,1,1,1) q=4, eta=0.30, ones: 0.4905759
- Z1: (2,1,1,1) q=4, eta=0.30, zeros: 0.4861538 (exploratory)
- Z2: (2,2,1,1) q=4, eta=0.15, zeros: 0.4930155 (exploratory)

Control (stop as written if it fails): MAJ4 eta=0.25, whole Phi at eps=0.4165 is 0.019033 and at 0.4168 is 0.075863 (to 1e-6).

## Method
For each case compute whole Phi at predicted-1e-4 and predicted+1e-4. If the larger/smaller ratio is above 2.0 (ones) or 1.02 (zeros), bisect to 1e-6 and call it a step bracket. A hypothesis about position holds if the predicted value lies in the bracket within 1e-6. Phi values cached under /workspace/votes_scratch/cache, so a restart resumes.

## Hypotheses (my confidence in brackets)
- H1 (60%): for E1 and E2 the first up-step of the ones class is bracketed at the predicted value.
- H2 (55%): the same for F1 and F2 (F2's step is close to 0.5, F1 has a two-party tie).
- H3 (60%): at all four ones cases the jump factor across the bracket is 4 within 2%, as for equal weights, because the full partition scores n times one input cut.
- H4 (50%): at all four ones cases the minimum-information partition just below the step is a 2-part cut of a single party's outputs, and that party is in the predicted least-pivotal set; just above it has 5 parts.
- H5 (30%, exploratory): for Z1 and Z2 the zeros-class step is bracketed at the predicted value. I expect it to fail for at least one because the same generalization failed to reproduce R3's second step.

## Scoring rule
SUPPORTED only if every case named in the hypothesis meets the stated test. A case with no up-step in its window counts as refuted. Refutations are reported as refuted. Anything seen after the run is labelled post-hoc and not scored.

## Known limits, written first
Four parties only. Only whole Phi's maximum is observed, so a step in a state that does not set the maximum is invisible. I looked into the all-on partition structure of one equal-weight system while deriving the formula; the weighted generalization was written from that look, not from any weighted Phi value.
