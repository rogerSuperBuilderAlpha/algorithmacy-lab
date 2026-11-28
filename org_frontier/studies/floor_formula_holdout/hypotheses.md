# Hypotheses: fresh holdout for the abstention formula (written before any Φ was computed for these cases)

## What is being tested

`abstention_floor_rule` found, after seeing its results, that the all-yes state's φ follows
φ_top(a) = φ_top(0) · min(1, R · (1 − a)^n), where a is the abstention probability, n the number of parties and R the number of
groups of parties that cannot settle the vote (`abstention_factor.law`). It also found that whole Φ = max(that formula, floor φ),
where the floor state is "S no, every party yes", and that the floor state's φ never moves with a. That study had no fresh
holdout, and four floor-tie rules at a = 0.4 missed. This study is that holdout: new rules, new η.

## What I saw while choosing this design (disclosed)

I re-read `abstention_floor_rule/FINDINGS.md`, `posthoc.json` and `results/phase_a.json` (including the φ of the four misses at
a = 0.4). I computed no Φ for any case below. Rules were chosen by position in a deduplicated list, not by any Φ value.

## Cases

Same model as `abstention_floor_rule` (probe-464 input TPM, each party's "yes" column multiplied by (1 − a); whole Φ = largest
raw φ of the full group over reachable states; IIT 4.0, PyPhi pin `b78d0e342`). Grid a = 0, 0.1, 0.2, 0.3, 0.4, 0.5.

- **Set X: eight new five-party rules at η = 0.1.** Not equal, under any reordering of the parties, to any rule in the four
  earlier abstention studies. Weights and quota: (1,1,1,1,2) q2; (1,1,1,2,2) q4; (1,1,1,2,3) q5; (1,1,1,3,3) q3; (1,1,2,2,2) q3;
  (1,1,2,2,3) q6; (1,2,2,2,3) q4; (1,2,2,3,3) q8. (Every four-party rule with weights up to 4 is already covered by earlier
  studies, so new rules have to be five-party.)
- **Set Y: nine rules from the earlier studies at two new η, 0.1 and 0.3** (the earlier studies used 0.2 only): MAJ3,
  (1,1,3) q3, (1,1,1,2) q3, (1,1,2,2) q3, (1,1,2,3) q4, (1,1,3,3) q4, 3-of-4, and the floor-tie rules (1,1,2,3) q3 and (1,2,2,3) q4.

Points scored: a = 0.1 … 0.4 (four per rule and η): 32 in X, 72 in Y, 104 in all. a = 0.5 is scored only in H5.
A rule is "floor-tie" if the floor state is one of the strongest states at a = 0 (the earlier studies' class name); otherwise
"other" for this study's purposes. The class is read from this study's own a = 0 run.

## Predictions

- **H1 (formula for the all-yes state, non-floor-tie rules).** At every point of a rule that is not floor-tie, φ_top(a) equals
  φ_top(0) · min(1, R (1 − a)^n) to relative 1e-9. Predicted: 100% of those points hit (no misses).
- **H2 (floor-tie rules).** (a) At a = 0.1, 0.2, 0.3 the formula hits at every floor-tie point (flat, as before). (b) At a = 0.4 the
  all-yes φ is never below the formula, and is strictly above it for at least one floor-tie rule/η (the earlier four misses were all
  "flat instead of falling"). (c) The all-yes φ never rises with a, at any rule/η.
- **H3 (floor never moves).** The floor state's φ at a = 0.1 … 0.5 equals its a = 0 value to 1e-9 at every rule and η (X and Y).
- **H4 (whole Φ).** Whole Φ(a) = max(formula, floor φ) at every point a = 0.1 … 0.4 of every rule where the all-yes or floor state
  is a strongest state at a = 0 — all of them for a ≤ 0.3, and at a = 0.4 for every rule that is not a floor-tie rule.
- **H5 (a = 0.5).** At a = 0.5 whole Φ equals the floor state's φ in every rule/η (X and Y).
- **H6 (X is not special).** In set X at least 6 of the 8 new rules have the all-yes state as a strongest state at a = 0 or the floor
  state as one (that is, the same two states keep deciding whole Φ on new five-party rules).

Refuted predictions will be reported as refuted. Anything noticed in the results afterwards will be labelled post-hoc.
