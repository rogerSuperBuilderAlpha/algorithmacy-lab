# The quorum counting law holds at six voters: ratios 7 and 22 to fourteen digits

Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`), seven nodes (coordinator S plus six voters), probe 464 independent input
noise, voters copy S exactly, every reachable subset in every reachable state. Hypotheses were committed first
(`c23f06ca`, see `hypotheses.md`); four cases, 16 state jobs, 15 to 24 minutes of summed job time per case
(`results/results.json`). Control gate passed.

## Results

| rule | η | whole Φ | top subset φ | top / whole | R (law) | subsets in the top tie set |
|---|---:|---:|---:|---:|---:|---:|
| 2-of-6 | 0.2 | 0.028046 | 0.196320 | 7.0000 | 7 | 21 |
| 3-of-6 | 0.2 | 0.004173 | 0.091806 | 22.0000 | 22 | 21 |
| 4-of-6 | 0.2 | 0.004173 | 0.091806 | 22.0000 | 22 | 21 |
| 3-of-6 | 0.05 | 0.000636 | 0.013983 | 22.0000 | 22 | 41 |

Ratios in full: 6.99999999999999, 21.99999999999999, 21.99999999999995 and 22.000000000000018.

## Scores

- **H1 SUPPORTED.** 2-of-6 at η = 0.2: ratio 7 (relative error 1.4e-15).
- **H2 SUPPORTED.** 3-of-6 at η = 0.2 and 0.05: ratio 22 at both (relative errors 4.8e-16 and 8.1e-16).
- **H3 SUPPORTED.** 4-of-6 at η = 0.2: ratio 22 (relative error 2.3e-15), with whole Φ 0.004172988990227003 against 0.00417298899022698 for
  3-of-6 and top φ 0.09180575778499385 against 0.09180575778499352 (relative differences below 1e-14).
- **H4 SUPPORTED.** The full seven-node group is not among the strongest subsets in any of the four cases.

## What it means

The number of voter groups too small to settle the vote alone predicts how much stronger the coordinator's best small
part is than the whole at six voters, as it did at three, four and five. 22 is nobody, six single voters and fifteen
pairs. The law now spans R = 1, 4, 5, 6, 7, 16 and 22 on equal-weight rules.

## Observed but not predicted

The number of subsets tied for strongest was 21 at η = 0.2 for both 2-of-6 and 3-of-6 (the coordinator with any one
voter, 6, or any two, 15) and 41 at η = 0.05 for 3-of-6 (adding the 20 triples). Tie sets depend on the tie tolerance
(`PHI_EPS`) and are for the tie-aware rechecks to settle; no claim is made here beyond the full group's absence.

## Limits

Six voters only; η = 0.2, and 0.05 for 3-of-6; ε = 0; independent reading errors; voters copy S exactly; four reachable
states per case at ε = 0. The law is empirical; no derivation. The larger-electorate follow-up (weighted, or with
party-side flips) is not run.

## Reproduce

```sh
python org_frontier/studies/six_voter_law/run.py --quick   # CI: prints R for the three rules (no PyPhi), ~5 s
python org_frontier/studies/six_voter_law/run.py --write   # full run: ~20 minutes wall on 8 cores with other load
```

An AI assistant working as the open harness around IIT 4.0/PyPhi wrote the script and this report; every
number is printed by `run.py` or stored in `results/results.json`. No human review is claimed.
