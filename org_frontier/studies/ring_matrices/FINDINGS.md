# Findings: the 13 cut matrices of the ring's tied grouping

Hypotheses fixed in [hypotheses.md](hypotheses.md) and committed (963d7e76, branch `study/nov28-topo-batch8`) before the 13 matrices of any
ring grouping were scored on their own. All numbers from `run.py --write` (results/results.json), PyPhi IIT 4.0 (pin `b78d0e342`), PHI_EPS = 1e-9.
Control passed: k = 3, 13 partitions, 2 at the lowest normalized φ 0.625.

Disclosure: the full run was done twice. The first run printed the six hypothesis results below and the 13-row tables; looking at them I
saw the crossover described in "Post hoc", so I added a `post_hoc_by_raw_phi` summary to the script (hypotheses and scoring unchanged) and
reran. The results in the repo are from the second run; the first run's output is kept in [results/first_run_output.txt](results/first_run_output.txt).

## Hypotheses

- H1 (13 different cut matrices at every k): **SUPPORTED**.
- H2 (raw φ takes at least 3 distinct values): **SUPPORTED**, always exactly four: 4, 5, 6, 7.
- H3 (tied matrices alone at the lowest normalized φ, runner-up more than 0.001 above): **SUPPORTED**; gaps 0.0417, 0.0070, 0.0042, 0.0084.
- H4 (the k = 6 tied matrix has the k = 5 form, P1's row n − 1 ones, P2's row n − 2, every other row 2): **SUPPORTED** (row sums 6, 5, 2, 2, 2, 2, 2).
  This extends a form I had already seen at k = 5, so it is a carry-over, not an independent discovery.
- H5 (the two tied matrices at k = 3, 4 are exchanged by swapping P1 and P2): **REFUTED**. Their row sums are (1, k, 2, ..) and
  (k, k, 1, ..): in one P2 cuts everything and P1 cuts one connection; in the other P1 and P2 both cut everything.
- H6 (neither tied matrix at k = 3, 4 has the k = 5 form): **SUPPORTED** (a consistency check; the counts 8 and 11 differ from 9 and 13).

| k | n | matrices by raw φ 4 / 5 / 6 / 7 | tied | lowest normalized φ | runner-up |
|---:|---:|---|---:|---:|---:|
| 3 | 4 | 2 / 6 / 3 / 2 | 2 | 0.625000 | 0.666667 |
| 4 | 5 | 2 / 6 / 3 / 2 | 2 | 0.454545 | 0.461538 |
| 5 | 6 | 2 / 6 / 3 / 2 | 1 | 0.352941 | 0.357143 |
| 6 | 7 | 2 / 6 / 3 / 2 | 1 | 0.285714 | 0.294118 |

## Post hoc (not pre-registered; found in the first run's output, then added to the script)

The most connections a matrix of each raw φ cuts, with how many matrices reach that count:

| raw φ | most pairs cut at n = 4, 5, 6, 7 | matrices at the most |
|---:|---|---:|
| 4 | 6, 8, 10, 12 (2n − 2) | 2 |
| 5 | 8, 11, 14, 17 (3n − 4) | 2 |
| 6 | 9, 13, 17, 21 (4n − 7) | 1 |
| 7 | 10, 14, 18, 22 (4n − 6) | 2 |

Normalized φ is raw φ over pairs cut, so each raw φ's best case is raw φ divided by its most pairs. The best for raw φ 5 is
5/(3n − 4) = 0.625, 0.4545, 0.3571, 0.2941 and for raw φ 6 is 6/(4n − 7) = 0.6667, 0.4615, 0.3529, 0.2857. Raw φ 5 wins at n = 4, 5 (k = 3, 4)
with its two best-case matrices tied; raw φ 6 wins at n = 6, 7 (k = 5, 6) with its single best-case matrix. The two expressions cross where
5(4n − 7) = 6(3n − 4), n = 5.5, between k = 4 and k = 5. That accounts for the reported φ stepping from 5 to 6, for the tied counts
2, 2, 1, 1 and for the cut counts 8, 11, 17, 21 (3n − 4 twice, then 4n − 7 twice).

Untested consequence: if the four raw φ values and these two linear counts persist, every k ≥ 5 would give a single tied matrix with
reported φ 6 and 4n − 7 pairs (25 at k = 7). I did not run k = 7 and make no claim beyond k = 6. I also did not explain why the
raw φ is only ever 4, 5, 6 or 7, or why the pair counts are linear in n.

## Not tested

k = 7 (about 600 000 partitions to enumerate; the 13-matrix evaluation itself is cheap); why raw φ takes only four values.
