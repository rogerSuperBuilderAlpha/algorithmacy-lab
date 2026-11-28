# One formula gives the people-side and coordinator-side numbers at the unanimous state, and it explains the pairing

The formula n · (1 − r)^n · (1 + log2(1 − r)) matched the people-side effect φ in 28 of 28 cells and the coordinator-side cause φ in 28 of 28 cells, so the "pairing" noticed in `unanimous_repertoires` is a consequence of one formula, not a coincidence of two numbers. Three predictions about where the coordinator-side minimum partition changes (H6, H7, H8) were refuted, each by one or two cells, all in the two-party model. Seven hypotheses (H1–H5, H9, H10) were supported in full.

Hypotheses were committed (`acb88ba9`) before any computation. The formulas were read off eight stored rows of `unanimous_repertoires/results/results.json` (disclosed in `hypotheses.md`) and tested on cases that had never been computed. Exact IIT 4.0 φ, PyPhi pin `b78d0e342`, the whole system at the unanimous default state; the numbers are the raw values PyPhi returns.

## The formula

For "any yes" among n people, with error rate r, let a = (1 − r)^n. The unanimous state is all nodes 0.

- People-side effect φ = n · a · (1 + log2(1 − r)).
- Coordinator-side cause φ = the same number.
- People-side cause φ = [a / (a + r^n)] · n · (1 + log2(1 − r)). The extra factor is the chance that the all-0 past, rather than the all-1 past, is what produced the observed all-0 present.
- At r = 0 all three equal n.

## Scores

- **H1 SUPPORTED, 28/28.** People-side effect φ equals the formula; largest difference 1.3e-15.
- **H2 SUPPORTED, 28/28.** People-side cause φ equals the formula; largest difference 2.7e-15.
- **H3 SUPPORTED, 28/28.** Coordinator-side cause φ equals the formula in every cell, including r = 0.4 and 0.45 where the minimum partition is no longer the complete cut; largest difference 6.4e-14.
- **H4 SUPPORTED, 28/28.** Coordinator-side cause φ equals people-side effect φ in every cell (the pairing).
- **H5 SUPPORTED, 42/42.** "All yes" at 1…1 gives the same cause φ and effect φ as "any yes" at 0…0, to 1e-9, for n = 2, 3, 4 and all seven rates in both placements.
- **H6a SUPPORTED, 12/12.** Coordinator-side effect φ equals the formula for r = 0.05, 0.1, 0.2 at n = 2..5.
- **H6b REFUTED, 7/8.** Coordinator-side effect φ is below the formula at r = 0.4 and 0.45 in seven of eight cells. The miss is n = 2, r = 0.4, where it equals the formula (0.189385).
- **H7a REFUTED, 15/16.** For r ≤ 0.2, the coordinator-side minimum partition is the complete cut in 15 of 16 cells. The miss is n = 2 at r = 0, where the minimum partition has two parts ({S,P1} and {P2}).
- **H7b REFUTED, 7/8.** For r = 0.4 and 0.45 the minimum partition has two parts (the coordinator alone versus all people) in seven of eight cells. The miss is n = 2, r = 0.4, which still has three parts.
- **H8 REFUTED, 8/9.** In the nine coordinator-side cells whose minimum partition has two parts, effect φ equals p′ · log2(p′/q′) with p′ = 1 − (1 − r)^n and q′ = 1 − 2^(−n) in eight. The miss is n = 2, r = 0, where p′ = 0 and the formula is undefined.
- **H9 SUPPORTED, 6/6.** With six people at r = 0.1 and 0.3 the people-side effect, people-side cause and coordinator-side cause all equal the formula (people-side effect 2.703962 and 0.342660 respectively; people-side cause 5.087972 and 2.894625). The seven-node runs took about three minutes for four cells.
- **H10 SUPPORTED, 8/8.** At r = 0 both placements give φ = n exactly for n = 2..5.

## Values (any yes, unanimous state)

| n | r | people-side effect = coordinator-side cause | people-side cause | coordinator-side effect | coordinator-side cut |
|---|---:|---:|---:|---:|---|
| 2 | 0.0 | 2.000000 | 2.000000 | 2.000000 | 2 parts |
| 2 | 0.05 | 1.671429 | 1.846883 | 1.671429 | 3 parts |
| 2 | 0.1 | 1.373755 | 1.675311 | 1.373755 | 3 parts |
| 2 | 0.2 | 0.867932 | 1.276371 | 0.867932 | 3 parts |
| 2 | 0.3 | 0.475718 | 0.820204 | 0.475718 | 3 parts |
| 2 | 0.4 | 0.189385 | 0.364201 | 0.189385 | 3 parts |
| 2 | 0.45 | 0.083190 | 0.164732 | -0.073026 | 2 parts |
| 3 | 0.0 | 3.000000 | 3.000000 | 3.000000 | 4 parts |
| 3 | 0.05 | 2.381786 | 2.777593 | 2.381786 | 4 parts |
| 3 | 0.1 | 1.854569 | 2.540506 | 1.854569 | 4 parts |
| 3 | 0.2 | 1.041518 | 2.002920 | 1.041518 | 4 parts |
| 3 | 0.3 | 0.499504 | 1.350011 | 0.499504 | 4 parts |
| 3 | 0.4 | 0.170446 | 0.608737 | -0.124209 | 2 parts |
| 3 | 0.45 | 0.068631 | 0.266530 | -0.058257 | 2 parts |
| 4 | 0.0 | 4.000000 | 4.000000 | 4.000000 | 5 parts |
| 4 | 0.05 | 3.016929 | 3.703969 | 3.016929 | 5 parts |
| 4 | 0.1 | 2.225483 | 3.391471 | 2.225483 | 5 parts |
| 4 | 0.2 | 1.110953 | 2.701734 | 1.110953 | 5 parts |
| 4 | 0.3 | 0.466204 | 1.878340 | 0.466204 | 5 parts |
| 4 | 0.4 | 0.136357 | 0.878589 | -0.093255 | 2 parts |
| 4 | 0.45 | 0.050330 | 0.379811 | -0.041193 | 2 parts |
| 5 | 0.0 | 5.000000 | 5.000000 | 5.000000 | 6 parts |
| 5 | 0.05 | 3.582603 | 4.629995 | 3.582603 | 6 parts |
| 5 | 0.1 | 2.503668 | 4.239913 | 2.503668 | 6 parts |
| 5 | 0.2 | 1.110953 | 3.387052 | 1.110953 | 6 parts |
| 5 | 0.3 | 0.407928 | 2.392542 | -0.182744 | 2 parts |
| 5 | 0.4 | 0.102268 | 1.162134 | -0.065463 | 2 parts |
| 5 | 0.45 | 0.034602 | 0.503069 | -0.027252 | 2 parts |

Source: [results/results.json](results/results.json); six-person cells in [results/results_n6.json](results/results_n6.json).

## Found after the scoring (post-hoc, not pre-registered)

**P1: adding a person.** Because F(n + 1)/F(n) = (n + 1)(1 − r)/n, adding one more person raises the people-side effect φ exactly when r < 1/(n + 1), leaves it unchanged at r = 1/(n + 1), and lowers it above that. I noticed this after the scoring and checked it against the stored grid: the sign matched in 21 of 21 (n, r) pairs for n = 2→3, 3→4, 4→5. At r = 0 each added person adds exactly 1.0. At r = 0.2, going from four to five people changes φ by exactly 0.0 (1.110953 both). This is a property of the formula, checked on cells that were already computed for H1.

**P2: where the coordinator-side cut changes.** The complete cut stops being the minimum partition at a rate that falls as people are added. A scan (exploration, `scan_switch.py`, 108 coordinator-side cells, step 0.01) found the last complete-cut rate and the first two-part rate: n = 2: 0.40 and 0.41; n = 3: 0.35 and 0.36; n = 4: 0.32 and 0.33; n = 5: 0.29 and 0.30. The quantity (1 − r)^n at the switch is not constant (0.348, 0.262, 0.202, 0.168 at the first two-part rate), so a single threshold on that quantity does not explain it. I have no formula for the switch.

## Limits

Binary "any yes" and "all yes" rules with independent errors; the unanimous default state only; n ≤ 5 on the full grid and n = 6 at two rates. The formulas were read off eight stored rows, then confirmed on new cases, but the repertoire values p and q are not derived here from PyPhi's definitions. They are matched to PyPhi's output.

## Reproduce

```sh
python org_frontier/studies/noise_formula/run.py --quick           # CI subset, ~4 s
python org_frontier/studies/noise_formula/run.py --write           # full grid, ~45 s (4 workers)
python org_frontier/studies/noise_formula/run.py --n6 --write      # six people, ~3 min
python org_frontier/studies/noise_formula/scan_switch.py --write   # post-hoc scan, ~40 s
```
