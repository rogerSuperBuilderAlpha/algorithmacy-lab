# The abstention state rule failed its first prospective test: 4 of 16 predictions hit, and all 8 "all-yes" predictions missed

Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`), η = 0.2; each party shows "no" instead of copying S with probability a.
Hypotheses were committed first (`b50db6a6`, `hypotheses.md`). Nine new rules, none in `abstention_factor`. Phase A
(a = 0 only) classified each rule and was committed (`9df76366`) before phase B (a = 0.1 … 0.5) was run. Control gate
passed. Results: `results/phase_a.json`, `results/results.json`.

**Scores: H3 and H4 supported; H0, H1 and H2 refuted.**

## Phase A: which rules the rule could be applied to

The a = 0 maximizing state(s), within 1e-9 of the largest whole Φ:

| rule | whole Φ at a = 0 | class |
|---|---:|---|
| OR3 | 1.041518 | all-no (state S=0, parties 000) |
| 1of4 | 1.110953 | all-no |
| AND3 | 1.041518 | all-yes (state 1111) |
| 4of4 | 1.110953 | all-yes |
| 112q2, 112q3, 3of4, 3of5 | 0.023836, 0.023836, 0.035822, 0.004260 | unscored: tie between an all-yes and a mixed or all-no state |
| 1222q4 | 0.000000 | unscored: whole Φ is 0 at every reachable state, so the ratio is undefined |

Only 4 of the 9 rules could be scored by the rule. **H0 REFUTED:** 4 of the 9 classes I guessed were right (7 needed).
**H4 SUPPORTED:** two rules are all-no (OR3, 1of4), so the all-no prediction was testable.

## Phase B: scored points (a = 0.1 … 0.4; 16 points)

- **H1 REFUTED.** AND3 and 4of4 (all-yes, predicted ratio 1) have ratios 0.729000, 0.512000, 0.343000, 0.216000
  (AND3) and 0.656100, 0.409600, 0.240100, 0.129600 (4of4) at a = 0.1, 0.2, 0.3, 0.4. 0 of 8 hit.
- **H2 REFUTED.** OR3 and 1of4 (all-no) hit 1/(1 + a^n) at a = 0.1 and 0.2 (0.999001, 0.992063 for OR3; 0.999900,
  0.998403 for 1of4) and miss at a = 0.3 and 0.4: OR3 0.892456 and 0.713230 against predicted 0.973710 and
  0.939850; 1of4 0.909188 and 0.739935 against 0.991965 and 0.975039. 4 of 8 hit.
- **H3 SUPPORTED.** At a = 0.5 all four scored rules depart from their prediction (AND3 0.002389, 4of4 0.000208,
  OR3 0.544075, 1of4 0.576080).
- Overall 4 of 16 predicted ratios hit.

## Unscored rules (descriptive, no prediction)

3of5 and 112q2 have ratio exactly 1.000000 at all five a. 3of4 is 1.000000 for a ≤ 0.3, then 0.648000 at 0.4 and
0.107037 at 0.5. 112q3 is 1.000000 at 0.1 and 0.2, then 1.691433, 1.065159 and 0.986258 at 0.3, 0.4, 0.5: abstention
raised the whole group's Φ in two points.

## Post-hoc (found after the run, from `results/posthoc.json`; not pre-registered)

- The two all-yes rules follow the second curve of `factor_crossover`, R (1 − a)^n with R = 1 (only the empty group
  cannot settle the vote), at 8 of 8 points, a = 0.1 … 0.4. 3of4's 0.648000 at a = 0.4 equals 5 (1 − a)^4 with R = 5;
  that is one point.
- 1/(1 + a^n) holds for the all-no rules at 4 of the 10 points (a = 0.1, 0.2 only).
- The state with S = "no" and every party "yes" has exactly the same φ at every a in 45 of 45 (rule, a) points. That
  is the state where `abstention_factor` found the ratio stuck at 1; it is a floor the whole group cannot fall
  below, and rules whose best state is it (or which tie with it) stay at 1.
- So the earlier post-hoc rule was too simple: "all parties yes" does not mean ratio 1. What the old rules had in
  common may be the S = "no" state, not the "yes" parties; this is a hypothesis for a new study.

## Limits

One η (0.2); n ≤ 5; independent abstention counted as "no". Four of nine rules scored. The explanations under
Post-hoc are untested. `abstention_factor`'s rule used the argmax state of a = 0 only.

## Reproduce

```sh
python org_frontier/studies/abstention_prospective/run.py --quick            # CI, ~10 s
python org_frontier/studies/abstention_prospective/run.py --phase A --write  # ~1 min
python org_frontier/studies/abstention_prospective/run.py --phase B --write  # ~1 min
python org_frontier/studies/abstention_prospective/posthoc.py --write
```

An AI assistant working as the open harness around IIT 4.0/PyPhi wrote the script and this report; every number is
printed by `run.py` / `posthoc.py` or stored in `results/`. No human review is claimed.
