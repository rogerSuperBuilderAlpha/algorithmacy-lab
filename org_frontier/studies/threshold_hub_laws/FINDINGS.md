# The two-cut formula does not carry over to majority and "any yes" hubs: whole φ is zero in all 94 cells, though each named cut has exactly the predicted value

Five of six pre-registered hypotheses were refuted; one (H3) was supported. The effect-side generalisation (effect φ = min(V_P, V_H), with the fraction r of people states that make the hub say yes replacing 2^(−m)) predicted a positive φ in every cell. PyPhi found effect φ = 0 (system φ at most 2.1e-17) in all 94 cells. The values of the two named cuts, evaluated separately, were exactly as predicted; they are simply not the minimum.

Hypotheses and every predicted number were committed (`41af6192`) before any run. Exact IIT 4.0 φ, PyPhi pin `b78d0e342`; k-of-m threshold hubs (hub says yes iff at least k of its m people said yes), with commit noise p and people noise q. 94 cells: nine rules (m, k) ∈ {(3,1), (3,2), (4,1), (4,2), (4,3), (5,1), (5,2), (5,3), (5,4)}, p ∈ {0.05, 0.15}, q ∈ {0.02, 0.10, 0.25, 0.40}, plus 22 crossing cells.

## Scores

- **H1 REFUTED, 0/94.** Effect φ is 0 in every cell; the prediction was positive (for example (3,1), p = 0.05, q = 0.02: predicted 0.162588, observed 0).
- **H2 REFUTED, 0/22.** At q* ± 0.01 the minimum effect cut was never the predicted named cut.
- **H3 SUPPORTED, 44/44.** In the 22 crossing cells, Cut P's effect value equals V_P and Cut H's equals V_H, to 1e-6. So the two cuts' values generalise; their role as the minimum does not.
- **H4 REFUTED, 19/94.** Cause φ equals min(V_P, V_H)/D in 19 cells: 9 of 12 for 3-of-2 and 10 of 12 for 5-of-3 (both have r = 1/2), and none for the other seven rules (0 of 10, 8, 12, 12, 8, 8, 12 for 3-of-1, 4-of-1, 4-of-2, 4-of-3, 5-of-1, 5-of-2, 5-of-4).
- **H5 REFUTED, 0/94.** System φ is the smaller of cause and effect, so it is 0 wherever effect φ is.
- **H6 REFUTED, 0/94.** The effect state is all-ones in 94/94 cells, but the cause state is not: it was never all-ones.

Run note: the two `--quick` cells ran once after the hypotheses were pushed and before the full run. After the full run I ran two control cells with the same hub builder, as a defect check: the 2-of-2 hub at p = 0.10, q = 0.10 gave effect 1.155438 and cause 1.174225, equal to the stored `two_noises_conjunctive` values, so the builder is not the cause of the zeros. A 3-of-3 control gave 1.423688 / 1.218911.

## Post-hoc description (looked at after the misses; not tested)

- **P1.** The minimum effect cut is a cut of one person's outgoing links (person 1 only) in all 68 cells with k ≥ 2, and a cut of two to four nodes' outgoing links in the 26 "any yes" cells. A cut of one person costs nothing at the all-ones state when the other people alone still reach the threshold, which is the case when k < m. This is my reading of the pattern, not a test.
- **P2.** The specified cause state is the hub on plus exactly k people on (the first k people on, the rest off) in 94/94 cells, for example [1, 1, 1, 0] for 3-of-2. Cause φ is positive in all 68 cells with k ≥ 2 and zero in all 26 "any yes" cells.
- **P3.** Where the cause formula missed, the ratio observed/predicted did not change with q at p = 0.05: for 4-of-2 it is 1.8284 at q = 0.02, 0.25 and 0.40 (cause 0.082215, 0.081212, 0.068654); for 4-of-3 it is 0.6092 at q = 0.02 and 0.25 and 0.8801 at q = 0.40. No explanation yet.

## Limits

Threshold hubs with m ≤ 5, p ∈ {0.05, 0.15}, q ≤ 0.49. The all-ones specified state; for k < m it leaves the hub with spare support. Nothing here says the same cuts fail for any other specified state of those hubs.

Source: [results/results.json](results/results.json).

## Reproduce

```sh
python org_frontier/studies/threshold_hub_laws/run.py --quick           # CI subset, ~2 s
python org_frontier/studies/threshold_hub_laws/run.py --write --jobs 4  # full run, ~5 s
python org_frontier/studies/threshold_hub_laws/run.py --rescore         # re-score stored results
```
