# A rule found after the fact predicted 32 new numbers exactly, and broke on the extreme votes

Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`), η = 0.2, party-side flips ε, whole Φ = maximum over reachable states.
The two-curve rule from `factor_crossover` (post-hoc there) was written down with every predicted ratio before
this run (`hypotheses.md`, commit `f09fb653`). 59 cases (9 rules; 50 with ε > 0); results in
`results/results.json`. Control gate passed.

**Scores: H1, H2, H4 and H5 supported; H3 refuted.** 38 of the 50 predicted ratios were hit to within 1e-9
(absolute errors ≤ 4.1e-15): all 32 for the non-extreme rules and 6 of 18 for the extreme rules.

## Scores

- **H1 SUPPORTED.** 3-of-4 reproduces 2-of-4: ratios 0.999848, 0.996109, 0.967365, 0.934207, 0.738817 and
  0.648000 at ε = 0.1, 0.2, 0.3, 0.34, 0.38 and 0.4 (6 of 6).
- **H2 SUPPORTED.** (1,2,2,2) q3 and (1,1,2,3) q3 follow the same six numbers as 2-of-4 (R = 5). (1,1,2,3) q4
  (R = 8) stays on the factor through ε = 0.4 (0.835052 at 0.4). (1,1,3,3) q4 (R = 6) is on the factor through
  ε = 0.38 (0.876337) and drops to 0.777600 at 0.4, as predicted (24 of 24).
- **H3 REFUTED.** For 1-of-4, OR3 (1-of-3) and AND3 (3-of-3), R = 1 and the rule says the ratio is (1 − ε)^n from
  the smallest ε. It is exactly that at ε = 0.1 and 0.2 (1-of-4: 0.656100, 0.409600; OR3 and AND3: 0.729000,
  0.512000), and well below it from ε = 0.3: 1-of-4 0.171886 against 0.240100 at 0.3, 0.050274 against 0.129600
  at 0.4; OR3 and AND3 0.245551 against 0.343000 at 0.3 and 0.083790 against 0.216000 at 0.4. Also, the factor was
  not what the whole followed anywhere for these rules, as predicted (it is much higher).
- **H4 SUPPORTED.** 4-of-5 gives 0.985748 at ε = 0.3 and 0.696174 at 0.35, the same as 2-of-5.
- **H5 SUPPORTED.** For every rule with a predicted ε* above 0.1 (3-of-4, (1,2,2,2) q3, (1,1,2,3) q3, (1,1,3,3) q4,
  4-of-5), the factor matches exactly at every grid ε below ε* and misses at every one above it
  (`results.json` → `h5_rows`).

## What it means

The rule that was found after the numbers held up on rules it was not fitted to, including weight patterns
(1,2,2,2), (1,1,2,3) and (1,1,3,3) that had never been run under party-side flips: the whole's ratio is the lower
of the factor and R (1 − ε)^n, with R the number of voter groups too small to settle the vote alone.
It does not cover the extreme rules (one voter is enough, or everyone is needed). For those there is a third
regime from about ε = 0.3.

## Post-hoc: the extreme rules' third regime (found after the run)

For 1-of-4, OR3 and AND3 the measured ratio divided by (1 − ε)^n is the same number for all three rules, to
within 6.1e-15, although n is 3 for two of them and 4 for the other: 1.000000 at ε = 0.1 and 0.2, then 0.715893,
0.590701, 0.457680 and 0.387915 at ε = 0.3, 0.34, 0.38 and 0.4 (`results/posthoc.json`). So the extra factor g(ε)
does not depend on the number of voters or on which extreme rule it is. We have not identified g.

## Limits

One η (0.2); one run per case; independent reading errors; ε ≤ 0.4 (and ≤ 0.35 for n = 5); n ≤ 5; R from the
unanimous-settling definition on counting and weighted rules. The two-curve rule is still empirical, not derived.
Cases above ε = 0.4 were not tested here, where `factor_crossover` found a different regime.

## Reproduce

```sh
python org_frontier/studies/factor_branches/run.py --quick       # CI subset, ~10 s
python org_frontier/studies/factor_branches/run.py --write       # full run, ~7 min on 8 cores
python org_frontier/studies/factor_branches/posthoc.py --write   # post-hoc table from results.json
```

An AI assistant working as the open harness around IIT 4.0/PyPhi wrote the script and this report; every
number is printed by `run.py` / `posthoc.py` or stored in `results/`. No human review is claimed.
