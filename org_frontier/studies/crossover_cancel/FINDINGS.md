# crossover_cancel — findings

Exact IIT 4.0, PyPhi pin `b78d0e342` (`1.2.1.dev1470+gb78d0e342`, built with a **stub `graphillion` module**; the `SET_UNI/BI` partitions and every quantity used here do not call it).
Hypotheses committed first (`7c305223`, before any code); not amended. Full-run output: `results/run_output.txt`, `results/results.json`. --jobs 2, no other run of this study at the same time; the CI output (`--quick`) has no timings.

**Short answer.** The rule "drop every [4/4] numerator root within 1e-4 of a denominator root" (T44c) **harms nothing** and **repairs 60 of the 81 cancelled-root misses within 0.002** (70 within 0.004; the largest remaining error is 0.0125), on 2515 crossovers of pairs no earlier study used. It repairs 50 of the 51 such misses at η_c ≥ 0.30 but only 10 of 30 below 0.30, where the [4/4] truncation error itself is larger than 0.002. Plain [4/4] is within 0.002 at 2299 of 2515 crossovers, T44c at 2359. Of the 8 hypotheses, **4 are supported (H1, H5, H7, H8) and 4 are refuted (H2, H3, H4, H6)**: the repair is real but weaker than the 24-of-26 I fitted on #1541's data, and the zero–pole gap is not always below 1e-5.

## Test sets

The "B on n + 1 voters" universe is exhausted (see `hypotheses.md`); non-monotone rules and six voters were not usable or are off-limits. The sets are pairs of monotone rules (f > ½, no dummy voter) from the universes of #1541 (2, 9, 84 classes at n = 3, 4, 5) that are **the same size, or 3 vs 5 voters** (no earlier study compared such pairs). Dissenter at 0, both hubs, η from 0.495 to 0.20:
- **S55** (5 vs 5): every 4th of 39802 pairs = 9951 pairs, **2270 crossovers**.
- **S35** (3 vs 5): all 852 pairs, **224 crossovers**.
- **S44** (4 vs 4): all 142 pairs, **21 crossovers**. **S33**: 2 pairs, 0 crossovers.
- 10947 pairs, 21894 (pair, hub) rows, **2515 crossovers** (1985 below 0.40; η_c from 0.2004 to 0.4904); 1 row has two sign changes. **They are not independent: 1094 distinct (hub, η_c) values** (1336 distinct (A, B) rule pairs).
- **180 (pair, hub) rows were removed (deviation 1 below):** G_B and G_A agree to rounding error (max |G_B − G_A| ≤ 1e-10 on the whole grid) for two different rules, so there is no crossover to predict.

## Results

- **H1 SUPPORTED (no harm).** Every crossover that plain [4/4] hits (within 0.002) is hit by T44c: 2299 of 2299.
- **H2 REFUTED.** T44c is within 0.004 of η_c at 70 of the 81 doublet misses (largest error 0.0125). My 0.004 was set from #1541, where the worst was 0.0032.
- **H3 REFUTED.** T44c is within 0.002 at 60 of 81 (74%; the registered bar was 80%; #1541 had 24 of 26, 92%).
- **H4 REFUTED.** The numerator and denominator roots differ by less than 1e-5 at 64 of the 81 doublet misses; the other 17 have gaps from 1.1e-5 to 5.1e-5. The 91 doublet rows in all (a zero–pole pair within 1e-4, miss or not; the other 10 are not misses) have gaps up to 7.8e-5, so the 1e-4 cutoff is close to the largest gap seen. #1541's 6.3e-6 was not a law.
- **H5 SUPPORTED.** log-[2/2] within 0.002 at 2515 of 2515 crossovers (largest 0.000222, 99th percentile 0.000042, median 0.0000002). On S55 the largest is 0.000222, S35 0.000089, S44 0.000003.
- **H6 REFUTED.** The sign of G_B^{[2/2]} − G_A^{[2/2]} equals the exact sign at 1,292,436 of 1,292,438 grid points (21894 rows). The 2 misses are the same two functions (hub 1, two (d_A, d_B) labels) at η = 0.375: exact G_B − G_A = +2.2e-6, form −5.2e-8, both within 2.2e-6 of zero.
- **H7 SUPPORTED (PyPhi).** At 16 of 16 roots (4 pairs: 2 of S55 at η_c about 0.33, 1 of S35, 1 of S44; η = round(η_c^{R22}, 2) ∓ 0.01) the weakest cut is branch A just below e* and out({1}) just above, both at e*; per-partition φ as derived (max abs error 3.1e-15, 250,512 partitions); e* equals ε_∞(G) within 1e-4 (printed values differ by at most 1e-6); sign(e*_B − e*_A) = −sign(G_B − G_A) at all 8 comparisons and flips at 4 of 4 pairs.
- **H8 SUPPORTED (descriptive).** `sia` equals the list-order scan at 48 of 48 points; it equals the true minimum at **24 of 48**; sia − true minimum ranges over [−3e-16, +0.013352]. Not studied.
- **C1–C5 PASS.**

## Where T44c still misses (descriptive)

- Plain [4/4] misses 216 of 2515 (78 distinct (hub, η_c) values) by kind: **doublet 81 (34)**, near-pole 2, no pole 107, other 26. T44c misses 156 (53 distinct): doublet 21, near-pole 2, no pole 107, other 26. The rule changes only the doublet misses. Padé [5/3] of the same coefficients is within 0.002 at 154 of the 216 plain misses and 94 of the 156 T44c misses (2335 of 2515 overall, fewer than T44c's 2359).
- **The misses are a low-noise problem.** 146 of the 216 plain misses have η_c < 0.25. At η_c ≥ 0.30 plain [4/4] misses 53 of 1508 crossovers, **T44c 3 of 1508** (one doublet at 0.3398, one near-pole at 0.3518, one other at 0.3211). Between 0.20 and 0.25 plain misses 146 of 546 and T44c 139.
- The 21 doublet misses T44c does not repair (η_c from 0.2077 to 0.3398; errors 0.0022 to 0.0125): the root that remains after the cancelled one is itself a truncation error of the order-9 series.
- S35 and S44 have no doublet row. All doublet rows are at 5 vs 5 voters.

## Disclosures and deviations

- **Deviation 1 (not foreseen in hypotheses.md).** Different rules can have the same G for the whole η range (180 (pair, hub) rows of the sampled sets). The first quick run counted their rounding-noise sign changes as crossovers (7 of 158 had no [4/4], and [2/2] had no root). I added the rule "max |G_B − G_A| ≤ 1e-10 on the grid: not a crossover, counted and reported" before the full run. The feasibility counts in `hypotheses.md` item 5 include such rows, so they overstate the crossovers. No hypothesis, tolerance or set was changed.
- **Deviation 2.** hypotheses.md says QUICK PASS requires every hypothesis to hold on the quick subset. It prints the verdicts instead, and CI pins them: on the quick subset (158 → 151 crossovers) H4 is already refuted and H2, H3, H6 hold, which differs from the full run (H2, H3, H6 refuted).
- A singular [4/4] system (identical G) is handled as "no prediction"; after deviation 1 there are 0 such rows in the full run.
- The rule's tolerance (1e-4) and the cutoffs of H2–H4 were fitted to #1541's data; the 81 doublet misses here are the fresh test. #1541's data is not used to score anything.
- The sets use rules on 3, 4 and 5 voters only, monotone, f > ½, no dummy voter, dissenter at 0, η in [0.20, 0.495]. Non-monotone rules and the dissenter at 1 were not usable (see hypotheses.md); six voters, dummy tables, f ≤ ½ slopes, the sign change at agreeing states, the hub's next output and voter-set tables are not touched. `sia` is reported next to the true minimum, not studied. PyPhi was built with a stub `graphillion`.
