# crossover_r22_worst — findings

Exact IIT 4.0, PyPhi pin `b78d0e342` (`1.2.1.dev1470+gb78d0e342`, built with a **stub `graphillion` module**; the `SET_UNI/BI` partitions and every quantity used here do not call it).
Hypotheses committed first (`b9ffef24`, before any code ran on these pairs); not amended. Full-run output: `results/run_output.txt`, `results/results.json` (the 200 largest errors). --jobs 2, no other run of this study at the same time; the CI output (`--quick`) has no timings.

**Short answer.** The log-[2/2] formula is worst, at **0.000826**, at one crossover of 3681 and stays within 0.002 at all of them, also below η = 0.20, down to 0.10. The error is not at the edges of η; it is largest where |z| at the crossover is largest (about 0.25, all of them pairs with the 4-voter rule n4[4+123]), at η_c between 0.24 and 0.30. Of the 8 hypotheses, **6 are supported (H2, H4, H5, H6, H7, H8) and 2 are refuted (H1, H3)**.

## Test set

- **Pairs:** S55 list index ≡ 0 (mod 4) (9951 pairs, the S55 pairs with 5 vs 5 voters, monotone, f > ½, no dummy) and every second unnested 4-vs-5 pair (2290 pairs): **12241 pairs, both hubs** (STRIDE = 2, fixed from a 40-pair timing run before the first run; the full list would be 24480). Dissenter at 0, η from 0.495 down to 0.10, every sign change of G_B − G_A. 176 (pair, hub) rows with G_B = G_A to rounding error are not scored.
- **3681 crossovers:** 2797 with η_c ∈ [0.20, 0.495] (W1) and 884 with η_c ∈ [0.10, 0.20) (W2). Only 4 are not the first crossover of their row. The S55 pairs were scanned on [0.20, 0.495] in earlier studies; here they are fresh for W2 and for later crossovers.
- **Error** = |η^{R22} − η_c|, with η^{R22} the root of the R22 form difference nearest to η_c (search window δ_c ± 0.06; no crossover lacks a root).

## Results

- **H1 REFUTED.** Mean error: η_c ∈ [0.20, 0.25) 9.0e-6 (594 crossovers) against [0.25, 0.495] 3.0e-6 (2203), as predicted; but [0.10, 0.20) 4.0e-6 (884) is below [0.20, 0.25), so the error does not keep rising toward the low edge.
- **H2 SUPPORTED.** Spearman correlation of the error with max(|z_A|, |z_B|) over 3681 crossovers is 0.796 (bar 0.5), and the 20 largest errors all have max |z| above the median (0.0432). Max |z| is at most about 0.26 at every crossover here (3562 below 0.1; 119 in [0.1, 0.3); none above 0.3).
- **H3 REFUTED.** The largest error in W2 is 0.000180 (884 crossovers), far below 0.002.
- **H4 SUPPORTED.** The largest error in W1 is 0.000826 (2797 crossovers), at most 0.002: it equals the largest error of the earlier set.
- **H5 SUPPORTED.** The first root of the R22 form difference is the root nearest η_c at 3677 of 3677 first crossovers.
- **H6 SUPPORTED.** The one later crossover in W1 has error 0.000013 (only 1 of the 4 later crossovers lies in W1).
- **H7 SUPPORTED (PyPhi).** At 4 of 4 roots (the worst crossover, η_c 0.2599 hub 1, which is also the worst of W1; η = round(η^{R22}, 2) ∓ 0.01) the weakest cut is branch A just below e* and out({1}) just above, both at e*; per-partition φ as derived (max abs error 9.3e-15, 53,742 partitions); e* equals ε_∞(G) within 1e-4; sign(e*_B − e*_A) = −sign(G_B − G_A) and it flips across the predicted crossover at 1 of 1 pairs. Only one pair was checked because the worst overall and the worst of W1 are the same crossover.
- **H8 SUPPORTED (descriptive).** `sia` equals the list-order scan that stops at the first non-positive partition at 12 of 12 points; it equals the true minimum at **0 of 12**; sia − true minimum ranges over [+0.004329, +0.141337] (largest next to the worst case). Not studied.
- **C1–C5 PASS.**

## Where it is worst (descriptive)

- By η_c in bins of 0.05 from 0.10: crossovers [343, 541, 594, 551, 525, 547, 456, 124]; largest error [8e-5, 1.8e-4, 5.9e-4, 8.3e-4, 2.2e-4, 8e-5, 1.3e-5, 1.1e-5]. The peak is in [0.25, 0.30), and the error is smallest at both ends.
- By max |z| (bins 0, 0.1, 0.3, 1, 3, ∞): crossovers [3562, 119, 0, 0, 0]; largest error [1.26e-4, 8.26e-4]. Of the 20 largest errors (0.000176 to 0.000826), 14 are at η_c 0.2382 to 0.2721 with max |z| about 0.255 and the 4-voter rule n4[4+123] (hub 0 and 1; the same function pairs appear under several labels), one is at η_c 0.3042 with max |z| 0.103 (0.000222), and 5 are in W2 (η_c 0.1579 and 0.1802, max |z| 0.21 to 0.23; 0.000176 to 0.000180).
- All 3681 crossovers are within 0.002 of the exact one (largest 0.000826).

## Disclosures and deviations

- **Deviation 1 (code bug, found after the first full run, fixed, full run repeated).** The first full run printed 6 crossovers with no R22 root within δ_c ± 0.06 (counted as error 0.06): H1 and H4 were refuted and the Spearman correlation was 0.804. The cause was my root test in `near_root`: it required |f| at the bisection point not to exceed the smaller of the two grid values, and at 3 values (hub 1, η_c 0.3189, 0.3045 and 0.2671) the exact root sits on a grid point to 1e-15, where that test failed. A direct check at two of them showed the R22 difference crossing zero cleanly. I changed the test to |f| ≤ 1e-3 · max(|a|, |b|) and treated an exact zero on a grid point as a root, then reran the full run and the quick run. The numbers above are from the second run; none of the hypotheses was changed. The first run's outputs were not kept in the branch.
- The quick subset (every 40th pair, 612 pairs) is pinned by CI as printed; its verdicts may differ from the full run.
- I wrote #1518 … #1555; the code is a copy of #1555's modules with the module path renamed and a new study.py. I knew the earlier largest errors (0.000826 among them) when I wrote the hypotheses, and #1555's quick run printed 0.000594 on 4-vs-5 pairs; the full run finds 0.000826 again at the same crossover family.
- Only part of the pair list was scanned (STRIDE = 2); the worst case could lie in the unscanned half. The 3-vs-5 and 4-vs-4 sets and six voters are not scanned. Dummy tables, f ≤ ½ slopes, the sign change at agreeing states, the hub's next output and voter-set tables are not touched. `sia` is reported next to the true minimum, not studied. PyPhi was built with a stub `graphillion`.
