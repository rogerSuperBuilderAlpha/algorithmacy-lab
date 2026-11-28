# Abstention: the "S = no, every party yes" state (second prospective test)

Fixed before any computation in this study (committed before `run.py` existed).

## Gap

`abstention_prospective` (4 of 16 predictions hit) left a post-hoc finding that was never tested: in 45 of 45 points the
state with the coordinator S = "no" and every party "yes" (call its φ **f**) has exactly the same φ at every
abstention rate a, and rules whose best state at a = 0 is that state, or ties with it, stayed at ratio 1. The same
data showed that the all-yes rules (best state S = "yes", every party "yes") follow the curve R (1 − a)^n. The
findings were read off 15 rules (six in `abstention_factor`, nine in `abstention_prospective`). This study tests them
on 14 rules that are in neither study.

## Setup (same model as the two earlier studies)

η = 0.2; each party shows "no" instead of copying S with probability a (probe-464 input table, each party column
multiplied by 1 − a); exact IIT 4.0 whole Φ = the maximum over reachable states of the full group's raw φ (PyPhi pin
`b78d0e342`). Ratio = whole Φ(a) / whole Φ(0). R = number of voter groups too small to settle the vote alone (same
definition as `abstention_factor`). Tolerance 1e-9. a = 0.1, 0.2, 0.3, 0.4, 0.5 against a = 0.

New rules (weights, quota): n = 3: (1,1,3) q1, (1,1,3) q3, (1,1,3) q4, (1,2,2) q3, (1,2,2) q4; n = 4: (1,1,2,3) q4,
(1,1,2,3) q5, (1,1,3,3) q4, (1,2,2,2) q3, (1,1,2,2) q2, (1,1,2,2) q4; n = 5: 1of5, 2of5, 4of5.

Each rule is classed from its a = 0 sweep: **tie** if whole Φ(0) − f ≤ 1e-9; **yes** if every maximizing state has S = "yes"
and every party "yes" (and it is not a tie); **no** if every maximizing state has every party "no"; otherwise
**other**. Rules with whole Φ(0) = 0 are set aside. Classes are computed from the data, not predicted.

## Hypotheses

- **H1 (the state is invariant).** For every rule, f(a) = f(0) within 1e-9 at every a = 0.1 … 0.5 where the state is
  reachable. Supported only if every reachable point matches.
- **H2 (floor).** Whole Φ(a) ≥ f(0) − 1e-9 at every rule and every a = 0.1 … 0.5.
- **H3 (a tie stays put).** Every tie rule has ratio 1 within 1e-9 at all five a. Reported as untested if no rule ties.
- **H4 (two values only).** For every yes rule, at each a = 0.1 … 0.4 the ratio is either 1 or R (1 − a)^n (within
  1e-9), nothing else. Supported only if every such point is one of the two.
- **H5 (the floor at a = 0.5).** For every yes rule, whole Φ(0.5) = f(0) within 1e-9 (6 of 6 yes rules in the earlier
  data did this).
- **H6 (all-no rules).** Every no rule has ratio 1/(1 + a^n) within 1e-9 at a = 0.1 and 0.2 (a replication; this held
  for OR3, 1of4 and (1,1,1,2) q2). Reported as untested if no rule is class no.
- **H7 (rarity of ratio above 1).** Ratios above 1 + 1e-9 occur in at most 5% of the (rule, a) points (they are known
  from one earlier rule, 112q3, in 2 of its 5 points).

H1, H2, H3, H5 and the H4 form are descriptions fitted to earlier data; H7 is a rough guess. Exploration runs, if any,
will be disclosed in FINDINGS.md.
