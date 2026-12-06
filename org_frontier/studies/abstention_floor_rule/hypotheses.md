# The floor state and the abstention ratio: a prospective test on 14 new rules

Fixed before any computation in this study (committed before `run.py` exists).

## Gap

`abstention_prospective` (each party shows "no" instead of copying the coordinator S with probability a) refuted the simple
rule "all parties yes ⇒ ratio 1", and found only after its run (post-hoc) that:
- the state with S = "no" and every party "yes" (the **floor state**, 0 1…1) has exactly the same φ at every a (45 of 45
  points in `abstention_prospective`), so a rule whose strongest state at a = 0 is the floor state cannot fall below it;
- the two all-yes rules with S = "yes" in their strongest state (AND3, 4of4) followed (1 − a)^n (8 of 8 points);
- the two all-no rules followed 1/(1 + a^n) at a = 0.1 and 0.2 only (4 of 8).
Its backlog item 1 asks to test the floor-state explanation prospectively. Those findings were fitted to 15 + 14 rules in
three earlier studies. This study tests them on rules that are not in any of them.

## What I saw while choosing this design (disclosed)

I read the three earlier abstention studies' write-ups and result files (`abstention_factor`, `abstention_prospective`,
`abstention_state_rule`) before writing this. I computed no Φ for any rule below. The rule list was produced by a
duplicate check (below), not by looking at Φ.

## Model

As in `abstention_prospective`: probe-464 input TPM at η = 0.2, each party column multiplied by (1 − a); whole Φ = largest
raw φ of the full group over reachable states (IIT 4.0, PyPhi pin `b78d0e342`); ratio = whole Φ(a) / whole Φ(0).
n = number of parties. Grid a = 0, 0.1, 0.2, 0.3, 0.4, 0.5; a = 0.5 is reported but not part of the point predictions
unless stated.

## New rules: deduplicated

Weights and quota; a rule is new only if its on/off truth table, after trying every ordering of the parties, differs from
every rule in `abstention_factor` (6), `abstention_prospective` (9) and `abstention_state_rule` (14), and from every other
rule below, and no party is a dummy. `run.py --quick` prints this check. 14 rules:

- n = 4: (1,1,1,2) q4, (1,1,1,3) q4, (1,1,2,2) q5, (1,1,2,3) q3, (1,2,2,3) q4, (1,2,2,3) q5.
- n = 5: (1,1,1,1,1) q5 (AND5), (1,1,1,1,2) q3, (1,1,1,1,2) q5, (1,1,1,2,2) q3, (1,1,1,2,2) q5, (1,1,1,2,2) q6,
  (1,1,2,2,2) q4, (1,1,2,2,2) q7.
(No new three-party rule exists: all 3-party non-dummy rules with weights up to 4 are already covered.)

## Two phases

1. Phase A computes only a = 0 for each rule: its strongest state(s) (within 1e-9 of the maximum) and its class. Its output
   is committed before phase B is run.
2. Phase B computes a = 0.1 … 0.5 for every rule and scores the points below.

Classes, from the a = 0 strongest states: **floor-only** (the only strongest state is 0 1…1), **floor-tie** (the floor
state is one of several strongest states), **yes-S1** (the only strongest state is 1 1…1), **all-no** (every strongest state
has every party "no"), **other** (anything else).

## Predictions

- **H1 (floor constancy).** For every new rule and every a = 0.1 … 0.5, the φ of the floor state equals its φ at a = 0 to
  1e-9 (absolute), wherever the floor state is reachable at both values of a.
- **H2 (floor can't fall).** For every floor-only or floor-tie rule, ratio ≥ 1 − 1e-9 at a = 0.1 … 0.5.
- **H3 (floor-only stays at 1).** For every floor-only rule, ratio = 1 to 1e-9 at a = 0.1 … 0.4.
- **H4 (yes-S1).** For every yes-S1 rule, ratio = (1 − a)^n to 1e-9 at a = 0.1 … 0.4.
- **H5 (all-no).** For every all-no rule, ratio = 1/(1 + a^n) to 1e-9 at a = 0.1 and 0.2, and the measured ratio is at least
  1e-9 below that formula at a = 0.3 and 0.4.
- **H6 (guess, scored first).** At least 8 of the 14 rules fall in floor-only, yes-S1 or all-no (the classes with a
  point prediction).

Any explanation of ties, of "other" rules, or of why the floor state is constant is not part of the predictions; if
looked into afterwards it will be labelled post-hoc.
