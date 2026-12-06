# Prospective test of the abstention state rule

Fixed before any computation in this study (committed before `run.py` existed).

## Gap

`abstention_factor` (abstention: each party shows "no" instead of copying the coordinator S with probability a)
found, **after** its run and not as a prediction, that the whole-group ratio Φ(η, a) / Φ(η, 0) depends on the state
where Φ(η, 0) is largest: ratio exactly 1 when every party shows "yes" in that state, and exactly 1/(1 + a^n) when
every party shows "no". That rule was fitted to the six rules of that study. It has never been tested on a rule that
was not in the data it came from.

## The rule being tested (stated before it is tested)

For a rule with n parties, find the reachable state(s) with the largest whole Φ at a = 0 (η = 0.2). Call the rule
**all-yes** if every maximizing state (within 1e-9 of the maximum) has all parties "yes", **all-no** if every
maximizing state has all parties "no", **unscored** otherwise (mixed, or a tie between kinds).
- all-yes ⇒ ratio = 1 for a = 0.1, 0.2, 0.3, 0.4.
- all-no ⇒ ratio = 1/(1 + a^n) for a = 0.1, 0.2, 0.3, 0.4.
Ratio = whole Φ(η = 0.2, a) / whole Φ(η = 0.2, 0), whole Φ = maximum over reachable states of the full group's raw
φ (IIT 4.0, PyPhi pin `b78d0e342`), same model as `abstention_factor` (probe-464 input TPM at η = 0.2, each party
column multiplied by 1 − a). A point is hit if |ratio − predicted| ≤ 1e-9.

## New rules (none were in `abstention_factor`)

| rule | weights | quota | n | nodes |
|---|---|---:|---:|---:|
| OR3 | 1,1,1 | 1 | 3 | 4 |
| AND3 | 1,1,1 | 3 | 3 | 4 |
| 112q2 | 1,1,2 | 2 | 3 | 4 |
| 112q3 | 1,1,2 | 3 | 3 | 4 |
| 1of4 | 1,1,1,1 | 1 | 4 | 5 |
| 3of4 | 1,1,1,1 | 3 | 4 | 5 |
| 4of4 | 1,1,1,1 | 4 | 4 | 5 |
| 1222q4 | 1,2,2,2 | 4 | 4 | 5 |
| 3of5 | 1,1,1,1,1 | 3 | 5 | 6 |

Grid a = 0, 0.1, 0.2, 0.3, 0.4, 0.5. (a = 0.5 is not part of the rule; see H3.)

## Two phases

1. Phase A computes only the a = 0 maximizing state(s) for each rule and classifies the rule. Its output is committed
   with its class before phase B starts. (The a = 0 values were not looked at before this file was committed.)
2. Phase B computes a = 0.1 … 0.5 and scores the points against the formulas below.

Values of 1/(1 + a^n), the prediction for all-no rules:

| n | a | 1/(1 + a^n) |
|---:|---:|---:|
| 3 | 0.1 | 0.999001 |
| 3 | 0.2 | 0.992063 |
| 3 | 0.3 | 0.973710 |
| 3 | 0.4 | 0.939850 |
| 3 | 0.5 | 0.888889 |
| 4 | 0.1 | 0.999900 |
| 4 | 0.2 | 0.998403 |
| 4 | 0.3 | 0.991965 |
| 4 | 0.4 | 0.975039 |
| 4 | 0.5 | 0.941176 |
| 5 | 0.1 | 0.999990 |
| 5 | 0.2 | 0.999680 |
| 5 | 0.3 | 0.997576 |
| 5 | 0.4 | 0.989864 |
| 5 | 0.5 | 0.969697 |

## Outcomes

- **H0 (my guess of the class, scored first).** Rules with quota equal to the total weight (AND3, 112q3, 4of4, 1222q4)
  are all-yes; rules with quota 1 (OR3, 1of4) are all-no; the rest (112q2, 3of4, 3of5) are all-yes. Guess only; it
  is not the rule being tested. H0 is supported if at least 7 of the 9 classes are right.
- **H1.** Every all-yes rule has ratio 1 (within 1e-9) at all four of a = 0.1 … 0.4.
- **H2.** Every all-no rule has ratio 1/(1 + a^n) (within 1e-9) at all four of a = 0.1 … 0.4.
- **H3 (beyond the rule).** At a = 0.5 at least one scored rule departs from its H1/H2 prediction by more than 1e-9
  (`abstention_factor` saw this for (1,1,1,3) q3 and (1,1,1,2) q2).
- **H4 (the all-no case exists).** At least one of the nine rules is classed all-no (otherwise H2 is vacuous and is
  reported as untested).
