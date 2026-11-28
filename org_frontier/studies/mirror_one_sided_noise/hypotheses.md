# The mirror of a vote under one-sided noise: abstention and its mirror image

Fixed before any computation in this study (committed before `run.py` exists).

## Gap

`veto_mirror` (five parties) and `weighted_ratio_law` (four parties) found that a weighted vote (w, q) and its mirror,
the complement-quota vote (w, W − q + 1), give identical numbers under symmetric input noise: "yes" and "no" are the same game
with labels swapped. Its backlog item 3 asks whether this also holds when the noise is one-sided. Abstention
(each party shows "no" instead of copying S with probability a) treats "yes" and "no" differently.

## Reasoning before any run (disclosed)

Swapping every node's yes and no turns a rule into its mirror, and turns "abstain to no with probability a" into
"forced to yes with probability a" (party column p becomes p(1 − a) + a). So I expect no symmetry between a rule and its mirror
under the same one-sided noise, but an exact symmetry between a rule under abstention and its mirror under forced-yes.
I have not computed anything for these rules, but I have read the earlier abstention studies, whose stored values
include 1of4 under abstention (the mirror of 4of4, which is rule D below).

## Model

As in `abstention_floor_rule`: probe-464 input TPM at η = 0.2; abstention multiplies each party column by (1 − a); forced-yes
maps each party column p to p(1 − a) + a. Whole Φ = largest raw φ of the full group over reachable states (IIT 4.0, PyPhi pin
`b78d0e342`). n = 4 parties (five nodes). a = 0.1, 0.2, 0.3 (a = 0 once per rule as a reference). Relative tolerance 1e-6 unless stated.

## Rules (weights, quota → mirror quota W − q + 1)

- A (3,1,1,1) q4: P1 and any one other → mirror q3 (P1 or all three others).
- B (2,1,1,1) q4: P1 and at least two others → mirror q2.
- C (2,2,1,1) q5 → mirror q2.
- D (1,1,1,1) q4 (all four) → mirror q1 (any one of four).
- E (2,2,1,1) q4 → mirror q3.
- G (2,1,1,1) q3: its own mirror (W = 5, 5 − 3 + 1 = 3).
Eleven distinct rules (A–E and their mirrors, plus G). Several coincide with rules in earlier abstention studies
(for example (2,2,1,1) q5, (1,1,1,2) q4); I make no claim that these rules are new, the forced-yes side is new.

## Predictions

- **H1 (exact mirror map).** For each of the six pairs (A–E with their mirror, and G with itself), whole Φ of the rule under
  abstention at a equals whole Φ of its mirror under forced-yes at a, and whole Φ of the rule under forced-yes equals that of the
  mirror under abstention, at a = 0.1, 0.2, 0.3: 36 comparisons, all must hold.
- **H2 (no symmetry under the same noise).** For the five pairs with a distinct mirror, whole Φ under abstention differs
  between the rule and its mirror (relative difference above 1e-6) in at least 10 of the 15 (pair, a) cases. A guess.
- **H3 (self-mirror).** For G, whole Φ under abstention equals whole Φ under forced-yes at all three a.
- **H4 (ceiling constancy, the mirror image of the floor).** Under forced-yes, the φ of the state "S yes, every party no"
  equals its value at a = 0 to 1e-9 (absolute) for every rule and a = 0.1, 0.2, 0.3 where the state is reachable at both.
- **H5 (not a symmetry of the rule).** Under abstention, the φ of the state "S yes, every party no" is not constant
  (differs from its a = 0 value by more than 1e-9) for at least 5 of the 11 rules at some a.
- **H6 (cross-check with stored values).** AND4 (rule D) under forced-yes has whole-Φ ratios (to a = 0) of 0.999900, 0.998403 and 0.909188 at
  a = 0.1, 0.2, 0.3, the values stored in `abstention_prospective` for 1of4 under abstention (to 1e-6).

Any explanation of H2's or H5's pattern is not part of the predictions; if looked into afterwards it will be labelled post-hoc.
