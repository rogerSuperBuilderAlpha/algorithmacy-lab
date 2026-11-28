# The two branches of the parity hub's people-noise formula are the values of two specific cuts, and PyPhi picks the smaller; all six hypotheses held

All six pre-registered hypotheses were supported. For a parity hub (hub plus m = n − 1 people, each person's copy of the hub flipped with rate q, state all-ones), the minimum effect partition is always the complete partition with one of two cut matrices. Cut P (the people's outgoing connections cut, the hub's kept) is the minimum below q* = 1 − 2^(1/m − 1); Cut H (the hub's outgoing connections cut, the people's links to the hub kept) is the minimum above it. Valued separately, Cut P is worth a = (1 − q)^m and Cut H is worth F(m, q) = m · a · (1 + log2(1 − q)) on both sides of q*, so `hub_placements`' repair min(a, F) is "the smaller of two cuts' values".

Hypotheses were committed (`b7218a95`, containing two typo corrections made before any run) before any run. Four cells (n = 3 at q = 0.28, 0.31; n = 4 at q = 0.34, 0.39) were inspected once before the hypotheses were written; the cut matrices were read from them and are disclosed in `hypotheses.md`. Exact IIT 4.0 φ, PyPhi pin `b78d0e342`.

## Scores

- **H1 SUPPORTED, 16/16.** n = 3..6 at q* − 0.06, q* − 0.01, q* + 0.01, q* + 0.06: the minimum effect cut matrix is exactly Cut P below and Cut H above.
- **H2 SUPPORTED, 32/32.** The effect value of Cut P equals (1 − q)^m and of Cut H equals F(m, q) in every cell; largest differences 2.5e-16 and 7.8e-16.
- **H3 SUPPORTED, 16/16.** Both cuts have the same normalization factor (0.25, 0.1111, 0.0625, 0.04, 0.0278 for n = 3..7, i.e. 1/(n − 1)²).
- **H4 SUPPORTED, 6/6.** New n = 7 cells at 0.428769 (Cut P, φ 0.034743 = a) and 0.448769 (Cut H, φ 0.023688 = F).
- **H5 SUPPORTED, 18/18.** The cause and system partitions have the same cut matrix as the effect partition.
- **H6 SUPPORTED, 1/1.** At n = 3, q = 0.292893 (the crossing, rounded to six digits) a = 0.500000 and F = 0.500001; PyPhi's φ is 0.500000 and the chosen cut is Cut P.

Examples: n = 4, q = 0.360039: Cut P 0.262096, Cut H 0.279963, minimum 0.262096. q = 0.380039: Cut P 0.238283, Cut H 0.221781, minimum 0.221781.

Source: [results/results.json](results/results.json).

## Run defect (disclosed)

The first run's scoring tested the crossing cell with a tolerance of 1e-9 on a q rounded to six digits, so H6 was not scored and the crossing cell was counted inside H1, H2, H3 and H5 (17, 34, 17 and 19). The tolerance was changed to 1e-6 and the stored results were re-scored without recomputing; no computed value changed.

## Limits

This identifies which cut is the minimum and what each is worth; it does not derive a = (1 − q)^m or F(m, q) from PyPhi's repertoire definitions. Parity hub with people noise at all-ones, n ≤ 7 and one crossing cell. Cut matrices are read in PyPhi's convention and the "row is source" reading is not itself tested.

## Reproduce

```sh
python org_frontier/studies/which_cut_wins/run.py --quick           # CI subset, ~5 s
python org_frontier/studies/which_cut_wins/run.py --write --jobs 4  # full run, ~5 min
python org_frontier/studies/which_cut_wins/run.py --rescore         # re-score stored results
```
