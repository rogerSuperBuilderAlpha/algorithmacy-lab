# crossover_pade55 — findings

Exact IIT 4.0, PyPhi pin `b78d0e342` (`1.2.1.dev1470+gb78d0e342`, built with a **stub `graphillion` module**; the `SET_UNI/BI` partitions and every quantity used here do not call it).
Hypotheses committed first (`518f30f4`, before any code); not amended. Full-run output: `results/run_output.txt`, `results/results.json`. --jobs 2, no other run of this study at the same time; the CI output (`--quick`) has no timings.

**Short answer.** The cancel rule with the Padé [5/5] of the order-11 series (T55c) fixes most of what #1546's rule (T44c) left: it is within 0.002 at **140 of the 156 misses of #1546** (89.7%) and at **2153 of 2165 crossovers of fresh pairs** (99.45%; T44c 2024). Below η_c 0.25, where the [4/4] misses were, T55c misses 12 of 417 against 126 for T44c. Of the 9 hypotheses, **7 are supported (H1, H4–H9) and 2 are refuted (H2, H3)**: T55c is not better than T44c on every row (89.5% against the 90% bar), and it **harms 1 function pair** (2 rows) that T44c got right, because a [5/5] zero and pole 2.7e-4 apart were not cancelled by the 1e-4 rule.

## Test sets

- **M**: the 156 rows (53 distinct (hub, η_c) values) where T44c missed in #1546 (148 of S55, 7 of S35, 1 of S44), rescanned with the order-11 series; each row's η_c equals #1546's (control C5). Not fresh.
- **F** (fresh pairs): the S55 pairs (5 vs 5 voters, monotone, f > ½, no dummy voter) with list index ≡ 1 (mod 4), 9951 pairs, both hubs: **2165 crossovers** (417 below 0.25; 1719 below 0.40; η_c from 0.2005 to 0.4869), 994 distinct (hub, η_c) values. 160 (pair, hub) rows were excluded because G_B = G_A to rounding error (rule from #1546); 1 row has two sign changes.
- **F is fresh as pairs, not as functions:** 1696 of its 2165 crossovers have a (hub, η_c) value that already occurred in #1546 (the same two functions under other labels). **469 crossovers (323 distinct values) are new**; on those T55c is within 0.002 at 467, T55 at 459, T44c at 446, T44 at 431, [5/3] at 441.

## Results

- **H1 SUPPORTED.** T55c within 0.002 at 140 of 156 rows of M (89.7%; bar 75%). The 16 misses are 2 function pairs (hub 0, η_c 0.2007 and 0.2012; errors 0.0068 and 0.0164), both with a pole near the crossover. Padé [5/3] on M: 94 of 156.
- **H2 REFUTED.** |T55c − η_c| < |T44c − η_c| at 137 of the 153 rows of M where both exist (89.5%; bar 90%). The 16 other rows are the same 2 function pairs: T44c was off by 0.0022 and T55c by 0.0068 and 0.0164.
- **H3 REFUTED.** T55c keeps 2022 of the 2024 crossovers of F that T44c hits. The 2 rows are one pair of functions (hub 0, η_c 0.2410): [5/5] has a numerator root at δ = 0.42234 and a denominator root at 0.42261, 2.7e-4 apart, so the 1e-4 rule does not cancel it and T55c = 0.2888 (the true root is the next one; T44c 0.2404).
- **H4 SUPPORTED.** On F below η_c 0.25 T55c misses 12 of 417 (T44c 126); overall T55c is within 0.002 at 2153 and T44c at 2024 of 2165. Above 0.25 T55c misses 0 of 1748 (T44c 15).
- **H5 SUPPORTED.** T55c within 0.002 at 2153 of 2165 (99.45%; bar 98%). The 12 misses are 4 function pairs at η_c 0.2007, 0.2012, 0.2124 and 0.2410 (errors 0.0068, 0.0164, 0.0998 and 0.0478).
- **H6 SUPPORTED.** The cancel rule still matters at [5/5]: plain T55 is within 0.002 at 2119 of 2165, T55c at 2153. 63 crossovers have a [5/5] zero–pole pair within 1e-4 (largest gap 9.8e-5, near the cutoff); 34 of the 46 plain misses are such rows.
- **H7 SUPPORTED.** log-[2/2] within 0.002 at 2321 of 2321 crossovers of F and M (largest error 0.000438).
- **H8 SUPPORTED (PyPhi).** At 8 of 8 roots (2 pairs of F at η_c about 0.27 and 0.30; η = round(η_c^{R22}, 2) ∓ 0.01) the weakest cut is branch A just below e* and out({1}) just above, both at e*; per-partition φ as derived (max abs error 7.1e-15, 189,504 partitions); e* equals ε_∞(G) within 1e-4 (printed values differ by at most 1e-6); sign(e*_B − e*_A) = −sign(G_B − G_A) at 4 of 4 comparisons and flips at 2 of 2 pairs.
- **H9 SUPPORTED (descriptive).** `sia` equals the list-order scan at 24 of 24 points; it equals the true minimum at **0 of 24**; sia − true minimum ranges over [+0.000813, +0.001651]. Not studied.
- **C1–C5 PASS.**

## Descriptive

- Within 0.002 on M: T44 0, T44c 0 (by construction), T55 140, T55c 140, T53 94 of 156. On F: T44 1972, T44c 2024, T55 2119, T55c 2153, T53 2011 of 2165. The [5/5] always had a root (no [5/5] root at 0 rows; singular systems 0).
- T55c misses by kind: M 16 near-pole; F 12 = 8 near-pole + 4 other (a spurious root at 0.2888 and one at 0.3122 for η_c 0.2124). All 28 are below η_c 0.25 (M and F).
- Error of T55c on F: median 7e-8, 99th percentile 7.8e-4, largest 0.0998. The condition number of the [5/5] Hankel system is median 2.2e3, largest 6.9e5 (double precision adequate).
- Order 11 does not repair η_c ≈ 0.2007–0.2012 (δ_c ≈ 0.6): there the miss is next to a pole of [5/5].

## Disclosures and deviations

- **Deviation 1.** Control C5 compares each M row's η_c with #1546's to 1e-7, not 1e-9 as written: #1546's results.json stores η_c rounded to 8 digits (the first quick run failed at 1e-9 for that reason). All 156 rows agree within 1e-7.
- **Deviation 2.** The descriptive line D4b (the 469 new-value crossovers of F) was added after the first quick run and before the full run.
- The quick subset (26 rows of M, 125 pairs of F) prints H1–H9 all supported, the full run H2 and H3 refuted; CI pins the quick verdicts.
- The sets are monotone 5-voter rules, dissenter at 0, η in [0.20, 0.495]. F shares most of its function pairs with #1546 (above). The tolerances and bars were set after seeing #1546's M. Six voters, dummy tables, f ≤ ½ slopes, the sign change at agreeing states, the hub's next output and voter-set tables are not touched. `sia` is reported next to the true minimum, not studied. PyPhi was built with a stub `graphillion`.
