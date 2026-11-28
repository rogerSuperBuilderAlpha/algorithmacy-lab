# Abstention costs the whole nothing in 24 of 30 cases; my predicted one-sided factor held in only one rule

Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`), η = 0.2; each party shows "no" instead of copying S with probability a
(abstention). Hypotheses were committed first (`844b5c08`, `hypotheses.md`); 42 cases, six rules, results in
`results/results.json`. Control gate passed. `run.py` was rerun once after scoring to also store the maximizing
state; the ratios did not change.

**Scores: H3 and H4 supported; H1 and H2 refuted.** Only 2 of the 30 predicted ratios (a > 0) were hit, both
(1,1,1,2) q2 at a = 0.1 and 0.2.

## Scores

- **H1 REFUTED.** MAJ3, (1,1,1,2) q3 and (1,1,1,3) q3 were predicted to follow 1/(1 + a^n) (0.999001, 0.992063,
  0.973710, 0.939850, 0.888889 for MAJ3 at a = 0.1 … 0.5). They did not: the measured ratio is 1.000000 at every
  tested a ≤ 0.5 for MAJ3 and (1,1,1,2) q3, and at a ≤ 0.4 for (1,1,1,3) q3 (0.153457 at a = 0.5).
- **H2 REFUTED.** 2-of-4 and (1,1,2,2) q3 were predicted to bend at a = 0.4 (0.648000 and 0.777600). Both stay at
  exactly 1.000000 through a = 0.5. (1,1,1,2) q2 is the one rule that does decline: 0.999900, 0.998403, 0.991965,
  0.975039 and 0.954809 at a = 0.1 … 0.5; the first four are exactly 1/(1 + a^4), but the prediction for a = 0.3
  and 0.4 was the lower curve R (1 − a)^4 (0.960400, 0.518400).
- **H3 SUPPORTED.** At a = 1 whole Φ is 0 for all six rules (nobody ever shows "yes", so S has no edge to any party).
- **H4 SUPPORTED.** For every rule and every a from 0.1 to 0.4, the abstention ratio is at least the two-sided
  flip ratio at ε = a.

## Post-hoc (found after the run, from `results/posthoc.json`)

- The whole-group maximum sits at a state with all parties "yes" in 26 of the 30 points, and the ratio is exactly
  1.000000 in 24 of those. When every party shows "yes", S must have been "yes" (abstainers always show "no"), so
  that state's reading does not depend on a.
- In (1,1,1,2) q2 at a ≤ 0.4 the maximum is at the all-"no" state, and there the ratio is exactly 1/(1 + a^4)
  (4 of 4 points): all-"no" is what the factor′ posterior describes. The only other points where the ratio
  is not 1 are (1,1,1,2) q2 at a = 0.5 (0.954809) and (1,1,1,3) q3 at a = 0.5 (0.153457), both at an all-"yes"
  state with S = 0 where the ratio changes.
- So abstention is an invisible kind of noise for most rules because the best state is the one abstainers cannot
  fake; the one-sided factor 1/(1 + a^n) appears only when the best state is all-"no".

## Limits

One η (0.2); six rules, n ≤ 4; independent abstention; abstainers count as "no" (a different default, abstention
as "yes", is the yes/no mirror of these rules, not run). a grid 0.1 … 0.5 and 1.0 only. The state-based explanation
is post-hoc and untested.

## Reproduce

```sh
python org_frontier/studies/abstention_factor/run.py --quick       # CI subset, ~10 s
python org_frontier/studies/abstention_factor/run.py --write       # full run, ~2 min on 8 cores
python org_frontier/studies/abstention_factor/posthoc.py --write   # post-hoc counts
```

An AI assistant working as the open harness around IIT 4.0/PyPhi wrote the script and this report; every
number is printed by `run.py` / `posthoc.py` or stored in `results/`. No human review is claimed.
