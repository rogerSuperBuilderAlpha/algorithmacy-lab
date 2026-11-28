# The floor state never moved with abstention (70 of 70) and kept whole Φ from falling in 25 of 25; the all-yes formula I expected failed 16 of 20

Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`), η = 0.2; each party shows "no" instead of copying S with probability a. Hypotheses
committed first (`864935c4`); phase A (a = 0 classes) committed as `fdfab1b8` before phase B (a = 0.1 … 0.5) was run. 14 new rules,
none a duplicate of any rule in the three earlier abstention studies (checked by truth table over all orderings of the
parties; 0 duplicates, 0 dummy parties). Control gate passed. Disclosure: before writing the hypotheses I read the earlier
studies' write-ups and results; I computed no Φ for the new rules. Results: `results/phase_a.json`, `results/results.json`.

**Scores: H1 and H2 supported; H4, H5 and H6 refuted; H3 untestable.**

## Phase A (a = 0 classes)

yes-S1 (strongest state S yes, all parties yes): 1112q4, 5of5, 11112q5, 11122q6, 11222q7. floor-tie: 1113q4, 1123q3, 1223q4,
11112q3, 11122q3. all-no: 1122q5 (strongest state S = yes, all parties no). other: 1223q5, 11122q5, 11222q4. floor-only: none.
**H6 REFUTED:** 6 of 14 rules fall in a class with a point prediction (needed 8).

## Phase B

- **H1 SUPPORTED (70 of 70).** The φ of the floor state (S no, all parties yes) is identical to its a = 0 value, to 1e-9, at every
  one of the 14 rules and a = 0.1 … 0.5.
- **H2 SUPPORTED (25 of 25).** The five floor-tie rules have ratio exactly 1.000000 at all five values of a, including a = 0.5.
- **H3 UNTESTABLE.** No new rule has the floor state as its only strongest state.
- **H4 REFUTED (4 of 20).** yes-S1 predicted ratio (1 − a)^n. 5of5 hits at a = 0.1 … 0.4 (0.590490, 0.327680, 0.168070, 0.077760).
  The other four yes-S1 rules hit 0 of 16: each is flat at 1.000000 first, then falls, e.g. 1112q4 gives 1.000000, 1.000000, 0.960400,
  0.518400 where (1 − a)^4 would be 0.6561, 0.4096, 0.2401, 0.1296.
- **H5 REFUTED (0 of 2 hits, 2 of 2 below).** The one all-no rule, 1122q5, has ratio 0.840552 at both a = 0.1 and 0.2 (the formula says 0.999900 and
  0.998403); at a = 0.3 and 0.4 it is 0.605449 and 0.326807 against 0.991965 and 0.975039, below as predicted.

## Post-hoc (found after seeing results.json; not pre-registered)

I saw that the all-yes state's φ stayed exactly flat and then fell with a, with ratios such as 0.9604 / 0.2401 = 4 and 0.67228 / 0.16807 = 4.
`posthoc.py` tests φ_top(a) = φ_top(0) · min(1, R (1 − a)^n), where φ_top is the φ of the all-yes state and R is the number of groups of parties that cannot
settle the vote, computed by the `law` function already in `abstention_factor` (not fitted here).
- It hits 52 of 56 points (14 rules, a = 0.1 … 0.4). All four misses are floor-tie rules at a = 0.4 (1123q3, 1223q4, 11112q3, 11122q3),
  where the all-yes state is not the strongest state and stayed flat instead of falling.
- Whole Φ = max(that formula, floor φ) at 52 of 52 points where the all-yes or floor state is a strongest state at a = 0 (13 rules; 32 of
  these points are not trivially the floor).
- At a = 0.5 the whole Φ equals the floor state's φ in 14 of 14 rules.
- R values: 5of5 1; 11222q7 3; 1122q5 3; 1112q4 4; 11122q6 4; 11112q5 5; 1223q5 7; 11122q5 9; 11222q4 13.
  So the old "ratio 1" and "(1 − a)^n" findings are two ends of one curve: flat while R (1 − a)^n ≥ 1, then falling as R (1 − a)^n. With R = 1 it falls from the start.

## Limits

One η (0.2), n = 4 and 5, no three-party rules (all are in earlier studies). The post-hoc form has no fresh holdout, and the four
misses show it does not cover floor-tie rules at a = 0.4. Only one all-no rule was scored, so H5 rests on a single rule.

## Reproduce

```sh
python org_frontier/studies/abstention_floor_rule/run.py --quick
python org_frontier/studies/abstention_floor_rule/run.py --phase A --write
python org_frontier/studies/abstention_floor_rule/run.py --phase B --write
python org_frontier/studies/abstention_floor_rule/posthoc.py --write
```

An AI assistant working as the open harness around IIT 4.0/PyPhi wrote the script and this report; every number is
printed by `run.py` / `posthoc.py` or stored in `results/`. No human review is claimed.
