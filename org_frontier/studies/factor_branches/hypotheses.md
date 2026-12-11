# Does the two-curve rule hold on rules it was not fitted to?

Fixed before this study's computation (committed before `run.py` existed).

## Gap

`factor_crossover` found, **after** seeing its numbers (post-hoc), that for eight rules at ε ≤ 0.4 the ratio
Φ(η, ε) / Φ(η, 0) equals the lower of two curves: the factor 1 / (1 + (ε/(1 − ε))^n) and R (1 − ε)^n, where R
is the counting-law number (groups of parties, including the empty group, too small to settle the vote alone:
weight < q and weight < W − q + 1). It matched 54 of 55 points there. A rule found after the fact fitted to the same
numbers it describes has not been tested. This study writes its predictions down first for rules that were not in
that run.

## Values already seen (disclosed)

- 2-of-4 ratios at η = 0.2 and 0.05 (`factor_crossover/results/results.json`); 3-of-4 is its yes/no mirror and
  `majority_factor_split` found identical values at ε = 0.3 and 0.4. 2-of-5 ratios at ε = 0.3 (0.985748) and 0.35
  (0.696174); 4-of-5 is its mirror.
- Nothing has been computed for (1,2,2,2) q3, (1,1,2,3) q3 and q4, (1,1,3,3) q4, or the extreme rules 1-of-4, OR3
  (1-of-3) and AND3 (3-of-3) under party-side flips. (`quorum_ratio_law` and `party_noise_factor` fitted a sixty-point
  formula that excluded extreme rules.)

## Model

Same as `factor_crossover`: probe 464 `input_tpm` at η = 0.2 (parties copy S), then party-side flips ε via
`noisy_tpm`; whole Φ = maximum over reachable states of the full group's raw φ (IIT 4.0, PyPhi pin `b78d0e342`).
Φ(η, 0) is measured in this study for every rule. A point is *predicted* if
|Φ(η, ε) / Φ(η, 0) − P| ≤ 1e-9, where P is the "predicted ratio" below, computed with R from the counting-law
definition above and ordinary floating-point arithmetic. ε grid for n ≤ 4: 0.1, 0.2, 0.3, 0.34, 0.38, 0.4; for n = 5:
0.3, 0.35. Quotas 1 to W; complements (q and W − q + 1) give the same rule, so only one of each pair is run.

## Predictions

| rule | weights | quota | n | R | predicted ε* | ε | factor | R(1−ε)^n | predicted ratio | curve | claim |
|---|---|---:|---:|---:|---|---:|---:|---:|---:|---|---|
| 3of4 | 1,1,1,1 | 3 | 4 | 5 | 0.3432 | 0.1 | 0.999848 | 3.280500 | 0.999848 | factor | H1 |
| 3of4 | 1,1,1,1 | 3 | 4 | 5 | 0.3432 | 0.2 | 0.996109 | 2.048000 | 0.996109 | factor | H1 |
| 3of4 | 1,1,1,1 | 3 | 4 | 5 | 0.3432 | 0.3 | 0.967365 | 1.200500 | 0.967365 | factor | H1 |
| 3of4 | 1,1,1,1 | 3 | 4 | 5 | 0.3432 | 0.34 | 0.934207 | 0.948737 | 0.934207 | factor | H1 |
| 3of4 | 1,1,1,1 | 3 | 4 | 5 | 0.3432 | 0.38 | 0.876337 | 0.738817 | 0.738817 | counting | H1 |
| 3of4 | 1,1,1,1 | 3 | 4 | 5 | 0.3432 | 0.4 | 0.835052 | 0.648000 | 0.648000 | counting | H1 |
| 1222q3 | 1,2,2,2 | 3 | 4 | 5 | 0.3432 | 0.1 | 0.999848 | 3.280500 | 0.999848 | factor | H2 |
| 1222q3 | 1,2,2,2 | 3 | 4 | 5 | 0.3432 | 0.2 | 0.996109 | 2.048000 | 0.996109 | factor | H2 |
| 1222q3 | 1,2,2,2 | 3 | 4 | 5 | 0.3432 | 0.3 | 0.967365 | 1.200500 | 0.967365 | factor | H2 |
| 1222q3 | 1,2,2,2 | 3 | 4 | 5 | 0.3432 | 0.34 | 0.934207 | 0.948737 | 0.934207 | factor | H2 |
| 1222q3 | 1,2,2,2 | 3 | 4 | 5 | 0.3432 | 0.38 | 0.876337 | 0.738817 | 0.738817 | counting | H2 |
| 1222q3 | 1,2,2,2 | 3 | 4 | 5 | 0.3432 | 0.4 | 0.835052 | 0.648000 | 0.648000 | counting | H2 |
| 1123q3 | 1,1,2,3 | 3 | 4 | 5 | 0.3432 | 0.1 | 0.999848 | 3.280500 | 0.999848 | factor | H2 |
| 1123q3 | 1,1,2,3 | 3 | 4 | 5 | 0.3432 | 0.2 | 0.996109 | 2.048000 | 0.996109 | factor | H2 |
| 1123q3 | 1,1,2,3 | 3 | 4 | 5 | 0.3432 | 0.3 | 0.967365 | 1.200500 | 0.967365 | factor | H2 |
| 1123q3 | 1,1,2,3 | 3 | 4 | 5 | 0.3432 | 0.34 | 0.934207 | 0.948737 | 0.934207 | factor | H2 |
| 1123q3 | 1,1,2,3 | 3 | 4 | 5 | 0.3432 | 0.38 | 0.876337 | 0.738817 | 0.738817 | counting | H2 |
| 1123q3 | 1,1,2,3 | 3 | 4 | 5 | 0.3432 | 0.4 | 0.835052 | 0.648000 | 0.648000 | counting | H2 |
| 1123q4 | 1,1,2,3 | 4 | 4 | 8 | never (factor alone through 0.4) | 0.1 | 0.999848 | 5.248800 | 0.999848 | factor | H2 |
| 1123q4 | 1,1,2,3 | 4 | 4 | 8 | never (factor alone through 0.4) | 0.2 | 0.996109 | 3.276800 | 0.996109 | factor | H2 |
| 1123q4 | 1,1,2,3 | 4 | 4 | 8 | never (factor alone through 0.4) | 0.3 | 0.967365 | 1.920800 | 0.967365 | factor | H2 |
| 1123q4 | 1,1,2,3 | 4 | 4 | 8 | never (factor alone through 0.4) | 0.34 | 0.934207 | 1.517979 | 0.934207 | factor | H2 |
| 1123q4 | 1,1,2,3 | 4 | 4 | 8 | never (factor alone through 0.4) | 0.38 | 0.876337 | 1.182107 | 0.876337 | factor | H2 |
| 1123q4 | 1,1,2,3 | 4 | 4 | 8 | never (factor alone through 0.4) | 0.4 | 0.835052 | 1.036800 | 0.835052 | factor | H2 |
| 1133q4 | 1,1,3,3 | 4 | 4 | 6 | 0.3827 | 0.1 | 0.999848 | 3.936600 | 0.999848 | factor | H2 |
| 1133q4 | 1,1,3,3 | 4 | 4 | 6 | 0.3827 | 0.2 | 0.996109 | 2.457600 | 0.996109 | factor | H2 |
| 1133q4 | 1,1,3,3 | 4 | 4 | 6 | 0.3827 | 0.3 | 0.967365 | 1.440600 | 0.967365 | factor | H2 |
| 1133q4 | 1,1,3,3 | 4 | 4 | 6 | 0.3827 | 0.34 | 0.934207 | 1.138484 | 0.934207 | factor | H2 |
| 1133q4 | 1,1,3,3 | 4 | 4 | 6 | 0.3827 | 0.38 | 0.876337 | 0.886580 | 0.876337 | factor | H2 |
| 1133q4 | 1,1,3,3 | 4 | 4 | 6 | 0.3827 | 0.4 | 0.835052 | 0.777600 | 0.777600 | counting | H2 |
| 1of4 | 1,1,1,1 | 1 | 4 | 1 | 0 (second curve from the first ε > 0) | 0.1 | 0.999848 | 0.656100 | 0.656100 | counting | H3 |
| 1of4 | 1,1,1,1 | 1 | 4 | 1 | 0 (second curve from the first ε > 0) | 0.2 | 0.996109 | 0.409600 | 0.409600 | counting | H3 |
| 1of4 | 1,1,1,1 | 1 | 4 | 1 | 0 (second curve from the first ε > 0) | 0.3 | 0.967365 | 0.240100 | 0.240100 | counting | H3 |
| 1of4 | 1,1,1,1 | 1 | 4 | 1 | 0 (second curve from the first ε > 0) | 0.34 | 0.934207 | 0.189747 | 0.189747 | counting | H3 |
| 1of4 | 1,1,1,1 | 1 | 4 | 1 | 0 (second curve from the first ε > 0) | 0.38 | 0.876337 | 0.147763 | 0.147763 | counting | H3 |
| 1of4 | 1,1,1,1 | 1 | 4 | 1 | 0 (second curve from the first ε > 0) | 0.4 | 0.835052 | 0.129600 | 0.129600 | counting | H3 |
| OR3 | 1,1,1 | 1 | 3 | 1 | 0 (second curve from the first ε > 0) | 0.1 | 0.998630 | 0.729000 | 0.729000 | counting | H3 |
| OR3 | 1,1,1 | 1 | 3 | 1 | 0 (second curve from the first ε > 0) | 0.2 | 0.984615 | 0.512000 | 0.512000 | counting | H3 |
| OR3 | 1,1,1 | 1 | 3 | 1 | 0 (second curve from the first ε > 0) | 0.3 | 0.927027 | 0.343000 | 0.343000 | counting | H3 |
| OR3 | 1,1,1 | 1 | 3 | 1 | 0 (second curve from the first ε > 0) | 0.34 | 0.879731 | 0.287496 | 0.287496 | counting | H3 |
| OR3 | 1,1,1 | 1 | 3 | 1 | 0 (second curve from the first ε > 0) | 0.38 | 0.812851 | 0.238328 | 0.238328 | counting | H3 |
| OR3 | 1,1,1 | 1 | 3 | 1 | 0 (second curve from the first ε > 0) | 0.4 | 0.771429 | 0.216000 | 0.216000 | counting | H3 |
| AND3 | 1,1,1 | 3 | 3 | 1 | 0 (second curve from the first ε > 0) | 0.1 | 0.998630 | 0.729000 | 0.729000 | counting | H3 |
| AND3 | 1,1,1 | 3 | 3 | 1 | 0 (second curve from the first ε > 0) | 0.2 | 0.984615 | 0.512000 | 0.512000 | counting | H3 |
| AND3 | 1,1,1 | 3 | 3 | 1 | 0 (second curve from the first ε > 0) | 0.3 | 0.927027 | 0.343000 | 0.343000 | counting | H3 |
| AND3 | 1,1,1 | 3 | 3 | 1 | 0 (second curve from the first ε > 0) | 0.34 | 0.879731 | 0.287496 | 0.287496 | counting | H3 |
| AND3 | 1,1,1 | 3 | 3 | 1 | 0 (second curve from the first ε > 0) | 0.38 | 0.812851 | 0.238328 | 0.238328 | counting | H3 |
| AND3 | 1,1,1 | 3 | 3 | 1 | 0 (second curve from the first ε > 0) | 0.4 | 0.771429 | 0.216000 | 0.216000 | counting | H3 |
| 4of5 | 1,1,1,1,1 | 4 | 5 | 6 | 0.3033 | 0.3 | 0.985748 | 1.008420 | 0.985748 | factor | H4 |
| 4of5 | 1,1,1,1,1 | 4 | 5 | 6 | 0.3033 | 0.35 | 0.956694 | 0.696174 | 0.696174 | counting | H4 |

"Curve" says which of the two values is lower (and so which the rule says the whole follows). For the extreme rules
R = 1 and the second curve (1 − ε)^n is below the factor at every ε > 0, so the factor is predicted to fail from the
smallest ε on.

## Outcomes

- H1 (mirror control): all 6 points of 3-of-4 are predicted.
- H2 (weighted, not fitted): all 24 points of (1,2,2,2) q3, (1,1,2,3) q3, (1,1,2,3) q4 and (1,1,3,3) q4 are predicted.
  In particular (1,1,2,3) q4 follows the factor alone through ε = 0.4 and (1,1,3,3) q4 switches to the second curve
  between ε = 0.38 and 0.4.
- H3 (extreme rules): all 18 points of 1-of-4, OR3 and AND3 are predicted, i.e. the ratio is (1 − ε)^n from ε = 0.1
  on and the factor fails at every one of them.
- H4 (n = 5 mirror): both points of 4-of-5 are predicted (0.985748 and 0.696174).
- H5 (crossover): for every rule with a predicted ε* above 0.1, the factor matches (relative error ≤ 1e-10) at every
  grid ε below ε* and misses at every grid ε above it.
