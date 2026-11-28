# The all-yes formula held at 56 of 56 points where all-yes starts strongest and failed (flat) at 13 of 13 where it does not; whole Φ for all-off rules is Φ(0)/(1 + a^n) at 35 of 35 (post-hoc)

Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`). Hypotheses committed first (`453b9e1732acb8083af368f9c2e3465106581d58`). Model as in
`abstention_floor_rule`: each party's "yes" column × (1 − a). Set X: eight new five-party rules at η = 0.1 (0 duplicates of
earlier rules and 0 dummy parties, checked by truth table over all orderings: `run.py --quick`). Set Y: nine earlier rules at η = 0.1 and 0.3.
26 rule/η cases × a = 0 … 0.5 = 156 full sweeps; 104 scored points at a = 0.1 … 0.4. Control gate passed. Disclosure: I re-read the
earlier study's results, including the four misses, before writing the hypotheses; I computed no Φ for these cases first.
Results: `results/sweep.json`, `results/results.json`.

**Scores: H2 and H3 supported; H1, H4, H5 and H6 refuted.**

- **H1 REFUTED (40 of 48).** For rules that are not floor-tie, φ_top(a) = φ_top(0) · min(1, R (1 − a)^n) was predicted at every point.
  The eight misses are all rules where neither the all-yes nor the floor state is a strongest state at a = 0 (class "other"):
  11112q2 at a = 0.3 and 0.4 (top φ 5.7739e-05 at both, formula 4.8521e-05 and 2.2449e-05), and a = 0.4 for 11222q3, 12223q4, and the Y rules
  1122q3, 1133q4, 1123q3, 1223q4 at η = 0.1. In every miss the all-yes φ is exactly unchanged from its a = 0 value; the formula says it should fall.
- **H2 SUPPORTED.** (a) floor-tie points at a = 0.1, 0.2, 0.3: formula hits 42 of 42. (b) at a = 0.4 the all-yes φ is never below the formula (14 of 14) and
  is strictly above it in 5 (11133q3, and 1122q3, 1133q4, 1123q3, 1223q4 at η = 0.3). (c) all-yes φ never rises with a (130 of 130).
  Note: (1,1,3) q3 has whole Φ = 0 everywhere, so 6 of the 42 and 2 of the 14 points are trivial zeros.
- **H3 SUPPORTED (130 of 130).** The floor state's φ at a = 0.1 … 0.5 equals its a = 0 value to 1e-9 in all 26 cases.
- **H4 REFUTED (61 of 62).** Whole Φ = max(formula, floor φ) held everywhere but one point: 11223q6 at η = 0.1, a = 0.2, where whole Φ is 0.005822233 and
  the prediction is 0.004763787. The state "S yes, all parties no" has φ 0.004763787 at a = 0 and 0.1, **0.005822233 at a = 0.2** (higher), then 0.002986275 and 0.001381643 at 0.3 and 0.4.
- **H5 REFUTED (19 of 26).** At a = 0.5 whole Φ equals the floor's φ in all 19 cases where the all-yes or floor state is strongest at a = 0. The seven misses are the seven "other" rules at η = 0.1.
- **H6 REFUTED (5 of 8).** In X, three rules have the all-yes state strongest at a = 0 (11123q5, 11223q6, 12233q8), two have the floor tied (11122q4, 11133q3), three have neither (11112q2, 11222q3, 12223q4).

## Post-hoc (found after seeing results.json; not pre-registered). `posthoc.py`

- Splitting the 104 points by whether the all-yes state is a strongest state at a = 0: **56 of 56 points hit the formula** when it is. When it is not (48 points), 35 hit
  (formula says flat) and the other 13, where the formula says the top state should fall, are all exactly flat (13 of 13). So "min(1, R (1 − a)^n)" is the right law only when the all-yes state starts strongest.
  It is not a clean rule for the others: in `abstention_floor_rule` two rules whose all-yes state was not strongest (1113q4, 1122q5) did fall by the formula, and four stayed flat.
- The seven "other" rules all have the all-off state (S no, every party no) as their only strongest state at a = 0 and at a = 0.5. For them whole Φ(a) = Φ(0) / (1 + a^n) at **35 of 35** points (a = 0.1 … 0.5, tolerance 1e-9 relative),
  e.g. 32/33 = 0.969697 at a = 0.5 for the three five-party rules and 16/17 = 0.941176 for the four-party ones. The same test fails at 0 of 85 points for the other rules. This is the formula that failed as H5 in `abstention_floor_rule`, now fitting a different class.
- 4,504 of the 5,224 stored states have a negative raw φ (nearly all states of the a > 0 sweeps, which have 64 reachable states). Whole Φ takes the maximum over states, so none of the scores above uses a negative value; I did not investigate why PyPhi reports them.

## Limits

η = 0.1 and 0.3 only; the new rules are all five-party (every four-party rule with weights up to 4 was already used). The "all-off" formula is post-hoc on seven rules and untested on a fresh set. The 1/(1 + a^n) fit and the "flat when not led" finding have no explanation.

## Reproduce

```sh
python org_frontier/studies/floor_formula_holdout/run.py --quick
python org_frontier/studies/floor_formula_holdout/run.py --phase sweep --write
python org_frontier/studies/floor_formula_holdout/run.py --phase score --write
python org_frontier/studies/floor_formula_holdout/posthoc.py --write
```

An AI assistant working as the open harness around IIT 4.0/PyPhi wrote the script and this report; every number is
printed by `run.py` / `posthoc.py` or stored in `results/`. No human review is claimed.
