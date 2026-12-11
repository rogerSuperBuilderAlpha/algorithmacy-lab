# The noise factor stops at a rule-specific noise level; past it, the whole follows R(1−ε)^n (post-hoc)

Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`), probe 464 input noise η, party-side flips ε, whole Φ = maximum over
reachable states of the full group's φ. Hypotheses were committed first (`f14df059`, see `hypotheses.md`);
89 cases, results in `results/results.json`. Control gate passed.

**Pre-registered scores:** H1 supported, H2 supported, H6 supported; **H3, H4 and H5 refuted.**
**Post-hoc (found after the run, not pre-registered):** at every ε ≤ 0.4 but one point, the measured
Φ(η, ε) / Φ(η, 0) equals min(factor, R·(1 − ε)^n), with factor = 1/(1 + (ε/(1 − ε))^n) and R the counting-law
number (groups of parties too small to settle the vote alone). That is 54 of 55 points to within 1e-9, with no
fitted constant.

## Scores

- **H1 SUPPORTED.** At ε = 0.5 whole Φ is 0 for all 9 rule-and-η series, while the factor says half of Φ(η, 0).
- **H2 SUPPORTED.** For every rule and η, over ε ≤ 0.48, the factor matches on an initial run of the grid and
  never again after its first miss. (`results.json` → `h2_flags`.)
- **H3 REFUTED** (2-of-4 follows candidate A, 5(1 − ε)^4, but only up to ε = 0.44, and only at η = 0.05).
  At η = 0.05 the factor matches at ε = 0.1, 0.2, 0.3, 0.34 and the ratio equals 5(1 − ε)^4 at 0.36, 0.38, 0.4
  and 0.44 (0.838861, 0.738817, 0.648000, 0.491725), as predicted, and candidate B (3(1 − ε)^3) is wrong at 0.34
  and 0.36. But the 0.48 prediction (0.365581) failed at both η (measured 0.899293 at η = 0.05, 0.378445 at
  η = 0.2), and at η = 0.2, ε = 0.44 the ratio was 1.470843 rather than 0.491725.
- **H4 REFUTED.** MAJ3 matched the factor through ε = 0.4 but missed at 0.44 (ratio 2.020123 against
  0.673374). (1,1,1,2) q3 matched through 0.44 and missed at 0.48 (1.650798 against 0.579366). (1,1,1,3) q3 and
  3-of-5 matched everywhere predicted.
- **H5 REFUTED.** 2-of-5 matched at ε = 0.3 and missed at 0.4 with ratio 2.3328 (> 1) as predicted, but at
  ε = 0.45 the ratio was 0.789289, not above 1.
- **H6 SUPPORTED.** (1,1,2,2) q3 matches through ε = 0.38 and misses from 0.4, with ratio 0.7776 at ε = 0.4,
  not 0.648. (That 0.7776 is 6 × 0.6^4; see the post-hoc finding.)

## The post-hoc finding

The 0.648 that `majority_factor_split` noticed for 2-of-4 is 5 × 0.6^4, and 5 is the counting-law R for 2-of-4
(nobody plus four singles). The (1,1,2,2) q3 ratio, 0.7776, is 6 × 0.6^4, and 6 is its R. (1,1,1,2) q2 has
R = 4 and its ratio is 4 × (1 − ε)^4 at every ε from 0.3 to 0.4 (0.960400, 0.758989, 0.671089, 0.591053,
0.518400). 2-of-5 has R = 6 and its ratio at ε = 0.35 is 6 × 0.65^5 = 0.696174. So there are two exact curves,
and the whole follows the lower one:

| quantity | formula |
|---|---|
| factor branch | 1 / (1 + (ε/(1 − ε))^n) |
| counting branch | R × (1 − ε)^n |

Each rule's crossover ε* solves R((1 − ε)^n + ε^n) = 1 (`results/posthoc.json`):

| rule | n | R | ε* | factor holds through (measured) |
|---|---:|---:|---:|---|
| (1,1,1,2) q2 | 4 | 4 | 0.2986 | 0.2 |
| 2-of-5 | 5 | 6 | 0.3033 | 0.3 |
| 2-of-4 | 4 | 5 | 0.3432 | 0.34 |
| (1,1,2,2) q3 | 4 | 6 | 0.3827 | 0.38 |
| (1,1,1,3) q3 | 4 | 7 | 0.4230 | 0.48 (unpredicted: see below) |
| MAJ3, (1,1,1,2) q3, 3-of-5 | 3, 4, 5 | 4, 8, 16 | none | MAJ3 to 0.4; (1,1,1,2) q3 to 0.44; 3-of-5 to 0.45 |

So the earlier question has a numerical answer: the factor holds when R((1 − ε)^n + ε^n) ≥ 1, that is when many
small groups (large R) keep the second curve above the factor. 2-of-4 and (1,1,2,2) q3 cross below 0.4;
MAJ3, 3-of-5 and (1,1,1,2) q3 never do.

## Limits

- The two-curve rule is post-hoc: it was written after seeing these 89 numbers. It fits 54 of 55 points at
  ε ≤ 0.4 and only 4 of 16 above 0.4 (`posthoc.json`); the one miss at ε ≤ 0.4 is 2-of-5 at ε = 0.4
  (measured 2.332800, which is 30 × 0.6^5, against 0.466560 from the rule).
- Above ε ≈ 0.44 a different regime takes over: whole Φ rises above Φ(η, 0) for MAJ3, 2-of-4, (1,1,1,2) q2
  at η = 0.2, depends on η (2-of-4 at ε = 0.48: 0.899293 at η = 0.05 against 0.378445 at η = 0.2), and is not
  described here.
- (1,1,1,3) q3 follows the factor at 0.44 and 0.48 although the rule predicts it should cross at 0.423.
- Eight rules, one or two η, n ≤ 5; independent reading errors; parties copy S then flip independently.
- Φ(η, 0) is measured here for each rule and η; the 9 series are 6 four-or-fewer-party rules at η = 0.2, 2-of-4 also at η = 0.05, and two five-party rules at η = 0.2.

## Reproduce

```sh
python org_frontier/studies/factor_crossover/run.py --quick      # CI subset, ~15 s
python org_frontier/studies/factor_crossover/run.py --write      # full run, ~10 min on 8 cores
python org_frontier/studies/factor_crossover/posthoc.py --write  # post-hoc table from results.json
```

An AI assistant working as the open harness around IIT 4.0/PyPhi wrote the script and this report; every
number is printed by `run.py` / `posthoc.py` or stored in `results/`. No human review is claimed.
