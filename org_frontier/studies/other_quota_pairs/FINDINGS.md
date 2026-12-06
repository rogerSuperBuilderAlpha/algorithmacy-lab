# Quota (3,2) is exactly (3,1); the highest whole Φ among the other pairs is 0.067877, for "or" at e = 0 with quota (1,2) or (1,3)

Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`), every reachable subset in every reachable state, r = 0.1, 7 new quota pairs × "and"/"or" × e ∈ {0.0, 0.1, 0.5, 0.9} (56 cells). Hypotheses committed first (`ab34891cfdf8bec7a2e40c0d4157c8f1a6b93447`).
Results: `results/results.json`. Control gate passed: the 16 old-pair cells ((3,1), (2,1)) match the stored values to 1e-6.
Disclosure: I had read the stored (3,1) and (2,1) values before writing the predictions. After the full run I filled in the `--quick` cases; no result number is affected.

**Scores: H1, H2, H3, H4, H6 supported; H5 refuted.**

## Whole Φ

| readers | (q_c, q_t) | e = 0.0 | 0.1 | 0.5 | 0.9 |
|---|---|---:|---:|---:|---:|
| and | (3,2) | 0 | 0.000486 | 0.000737 | 0.000825 |
| and | (1,2) = (1,3) | 0 | 0 | 0 | 0.008816 |
| and | (2,3) | 0 | 0 | 0 | 0.025461 |
| and | (1,1) | 0 | 0 | 0 | 0.008816 |
| and | (2,2) | 0 | 0 | 0 | 0.025461 |
| and | (3,3) | 0 | 0 | 0 | 0 |
| or | (3,2) | 0.005782 | 0.005782 | 0.000723 | 0.000489 |
| or | (1,2) | 0.067877 | 0.049482 | 0.009333 | 0.005780 |
| or | (1,3) | 0.067877 | 0.049482 | 0.007694 | 0.006604 |
| or | (2,3) | 0.025461 | 0.025427 | 0.021852 | 0.006521 |
| or | (1,1) | 0.067877 | 0.049482 | 0 | 0 |
| or | (2,2) | 0.022626 | 0.022626 | 0 | 0 |
| or | (3,3) | 0.000826 | 0.000826 | 0 | 0 |

- **H1 SUPPORTED.** "Or" at e = 0.0 is positive for (1,1) 0.067877, (2,2) 0.022626 and (3,3) 0.000826.
- **H2 SUPPORTED.** "And" at e = 0.0 is 0 for all 7 new pairs.
- **H3 SUPPORTED.** (3,2) "or" at e = 0.0 is 0.005782, inside 0.003 to 0.03.
- **H4 SUPPORTED.** The largest whole Φ over the 56 new cells is 0.067877 (below 0.2).
- **H5 REFUTED.** "Or" at e = 0.9 is positive for 4 of the 7 new pairs ((3,2), (1,2), (1,3), (2,3)); predicted at least 5. The three equal pairs are 0.
- **H6 SUPPORTED.** (3,2) "or" is positive at all four e.

## Post-hoc (after seeing results.json; not scored)

- **(3,2) equals (3,1) in all 8 cells, exactly** (largest difference 0.0): both readers, all four e.
- **(1,3) equals (1,2)** in all four "and" cells and for "or" at e = 0.0 and 0.1 (0.067877, 0.049482); they differ at e = 0.5 (0.009333 vs 0.007694) and 0.9 (0.005780 vs 0.006604).
- **"Or" with equal quotas is 0 at e = 0.5 and 0.9**, for all three equal pairs.
- **"And" (2,2) and (2,3) are 0 up to e = 0.5 and 0.025461 at e = 0.9**, the same value as "and" (2,1) at e = 0.9. "And" (1,1), (1,2), (1,3) are all 0.008816 at 0.9.
- I did not test why any of these coincidences hold.

## Limits

r = 0.1 only, four e values, no bisection. (3,2) matching (3,1) is shown for these cells, not proved. Nothing here explains the matches.

## Reproduce

`python org_frontier/studies/other_quota_pairs/run.py --quick`, then `run.py --write`.
