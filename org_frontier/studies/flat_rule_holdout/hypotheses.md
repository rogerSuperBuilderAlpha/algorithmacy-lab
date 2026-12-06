# Hypotheses: a prospective test of which rules stay flat under abstention and forced-yes (committed before phase 2)

## What is being tested

`mirror_one_sided_noise` found that whole Φ of five of its eleven four-party rules (A, A′, E, E′, G) does not move at all with the one-sided noise strength a, under either abstention
(a party shows "no" instead of copying S with probability a) or forced-yes (it shows "yes"), while C moves under one noise only and B, D (and mirrors) under both.
Reading the stored results of that study (no new run), I fitted a classification on its 11 rules. The first four-party attempt at a holdout turned out to be impossible: of 16 candidate four-party weighted rules,
13 were, as functions, copies (up to relabelling of parties) of rules used before, and the 3 genuinely new ones all have whole Φ = 0. So this holdout uses five parties.
Whole Φ = largest Φ over reachable states (IIT 4.0, PyPhi pin `b78d0e342`); model and noise as in `mirror_one_sided_noise` (`input_tpm` at reading noise η = 0.2; abstention multiplies each party's "yes" column by 1 − a; forced-yes maps it to column·(1 − a) + a).
State strings are S followed by the parties, e.g. 011111 = S off, all five parties on.

## The classification (fitted on 11 rules, so only a fit until tested)

Let T be the set of states that tie for strongest (relative 1e-9) at a = 0. Under abstention, whole Φ is flat in a iff 011111 ∈ T or both 100000 and 111111 ∈ T.
Under forced-yes it is flat iff 100000 ∈ T or both 000000 and 011111 ∈ T. On the 11 old rules this matched 22 of 22 flags (A: tie 00000+01111; A′: 10000+11111; B: 11111; B′: 00000; C: 10000; C′: 01111; D: 11111; D′: 00000; E: 10000+11111; E′: 00000+01111; G: all four).
Tie sets there are four-party strings; the five-party version above is the same rule.

## What I already saw (disclosed)

All of the above, and phase 1 of this study: the a = 0 tie sets of the 12 new five-party rules below (no noise, a = 0 only; saved in `results/phase1.json`), from which the flags are predicted. I did not see any a > 0 number for these rules.
The 12 rules are a random draw (`random.seed(20261128)`, `random.sample`) from the 67 five-party threshold functions (weights 1 to 4, quota 2 to sum − 1) that are not, up to relabelling, among the earlier rules; I did not choose them by Φ or by predicted flag.
Four of them (R1, R2, R5, R9) have whole Φ = 0 at a = 0, which makes them trivially "flat" if it stays 0; they are scored separately in H6 but are also counted in H1 to H4.

## Rules and predicted flags (flat under abstention, flat under forced-yes)

R1 (1,2,2,4,4) q6, R2 (1,1,1,4,4) q4, R4 (1,1,1,1,3) q3, R5 (1,2,2,2,2) q6, R6 (1,1,2,2,4) q6, R7 (1,1,2,2,4) q5, R8 (1,1,2,2,4) q4, R9 (1,1,3,3,3) q9, R10 (1,2,2,3,4) q8, R12 (1,1,1,1,4) q4: **flat under both.**
R3 (1,1,1,3,4) q4 (tie set 000000 only) and R11 (1,2,2,2,3) q7 (tie set 111111 only): **flat under neither.**
Test at a = 0.3 only (a single strength, because a five-party case costs about 8 CPU-minutes), both noise types, η = 0.2.

## Predictions

- **H1.** For all 12 rules, "whole Φ at a = 0.3 under abstention equals its a = 0 value (relative 1e-6)" matches the predicted abstention flag. Predicted: 12 of 12.
- **H2.** The same for forced-yes. Predicted: 12 of 12.
- **H3.** At least 22 of the 24 flags match. (Implied by H1 and H2; it is the threshold in case of a miss.)
- **H4.** The set of rules flat under both is exactly {R1, R2, R4, R5, R6, R7, R8, R9, R10, R12}.
- **H5.** For R3 and R11, whole Φ at a = 0.3 is below its a = 0 value (relative 1e-6) under both noise types. Predicted: 4 of 4 falls.
- **H6.** For the zero-Φ rules (R1, R2, R5, R9) whole Φ stays 0 (below 1e-9) at a = 0.3 under both noise types. Predicted: 8 of 8.

## Scoring rules

Computed by `run.py --write` into `results/results.json`; each hypothesis supported or refuted. Post-hoc findings after phase 2 are labelled post-hoc and not scored.
