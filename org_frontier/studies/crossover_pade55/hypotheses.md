# crossover_pade55 — hypotheses (committed before any code of this study)

PyPhi pin b78d0e342 (1.2.1.dev1470+gb78d0e342), exact IIT 4.0, built with a **stub graphillion** module (the SET_UNI/BI partitions and every quantity used here do not call it). --jobs 2 at most, no other run of this study at the same time.

## What this study tests

#1546 tested the rule "drop every Padé [4/4] numerator root within 1e-4 of a denominator root" (T44c) for the crossover η_c of G_B = G_A: it harmed nothing, repaired 60 of 81 cancelled-root misses, and left 156 misses of 2515 crossovers (107 with no pole, 26 other, 21 doublet, 2 near-pole), 146 of the 216 plain misses lying below η_c = 0.25. The order-9 series is the limit there. **This study tests the same rule with the Padé [5/5] of the order-11 series (T55c)**: the numerator of the Padé [5/5] of (g^B − g^A)(δ)/δ from g_1 … g_11, with every real numerator root in (0, 0.8] that lies within 1e-4 (in δ) of a real denominator root in (0, 0.8] dropped; the prediction is the smallest remaining real root in (0.002, 0.7]; η^{pred} = (1 − δ^{pred})/2. **T55** is the same without dropping any root. T44c is #1546's rule (order-9 series). A **miss** is no root or |η^{pred} − η_c| > 0.002.

## Disclosure

- I wrote #1518 … #1546 (all unmerged, not edited here). The code is a copy of #1546's modules (cuts, derive, expand, lib, nhl, pairs, rules) with the module path renamed, plus a new study.py. The series order is 11 instead of 9 (expand.series already takes the order).
- **What I know from #1546** (and used here): the 156 T44c misses (listed in misses_1546.json as (A name, B name, d_A, d_B, hub), with the 1094 distinct (hub, η_c) values of #1546's 2515 crossovers in seen_1546.json). Of the 156: 107 no pole, 26 other, 21 doublet, 2 near-pole; 53 distinct (hub, η_c); Padé [5/3] of the same nine coefficients is within 0.002 at 94 of them. No [5/5] value, no [6/4] value, and no order-11 coefficient of any pair of the sets below had been computed before this file.
- **Code run before this file (not scored):** the exact-crossover scan was not run on the fresh set. A smoke test on 20 (pair, hub) rows from pairs of S55 with list index ≡ 2 (mod 4), which are in neither test set below: order-11 series, the Hankel matrix of the [5/5] system (condition number median 5e3, largest 1.1e5, so double precision is adequate), and that a [5/5] numerator root in (0.002, 0.7] exists; no comparison with the exact crossover was printed.
- **Not foreseen in #1546's file, now registered:** two different rules can have the same G for the whole η range (180 (pair, hub) rows of #1546's sets); a (pair, hub) row with max |G_B − G_A| ≤ 1e-10 on the grid has no crossover and is excluded and counted.
- #1546's quick subset printed verdicts that differ from the full run; CI pins the printed verdicts of this study's quick subset, so QUICK PASS means "controls pass, every set non-empty, PyPhi roots found", not "every hypothesis holds".
- The tolerances and bars below were set knowing the above.

## Definitions (as #1546 unless stated)

State: voter d at 0 against the others at 1, a = 1; δ := 1 − 2η; both hubs; G from the closed form. Crossover: first sign change of G_B − G_A as η decreases from 0.495 to 0.20 on the grid 0.495 … 0.200, bisected. Rules: monotone truth tables with f > ½ and no dummy voter, 5 voters (universe of 84 classes). Predictions: T44, T44c (order 9), T55, T55c (order 11), T53 (Padé [5/3] of the first nine coefficients), R22 (log-[2/2]).

## Test sets (fixed here)

- **Set M (the 156 misses of #1546).** The 156 (A, B, d_A, d_B, hub) rows of misses_1546.json (148 of S55, 7 of S35, 1 of S44), rescanned with the order-11 series. Not fresh: they are the rows where T44c failed. Control: each row's η_c equals #1546's within 1e-9.
- **Set F (fresh pairs).** The 39802 pairs of S55 (A and B in the universe on 5 voters, canonical masks mask_A < mask_B, d_A, d_B one per symmetry class) in the order (A name, B name, d_A, d_B); the pairs with list index ≡ 1 (mod 4) (indices 1, 5, 9, …; #1546 used index ≡ 0 (mod 4)); both hubs; every (pair, hub) with an exact crossover in [0.20, 0.495], identical-G rows excluded. Many F rows are the same pair of functions as rows of #1546 under other labels; the number of F crossovers whose (hub, η_c rounded to 4 digits) is in seen_1546.json is reported.
- **Quick (CI) subset:** every 6th row of M; every 80th pair of F; PyPhi at the first F crossover with η_c ∈ [0.22, 0.30) (4 roots).
- **PyPhi roots (dissenter = voter 1, others 1e-6; the rule re-ordered so that d is voter 1):** the first 2 crossovers of F (list order) with η_c ∈ [0.22, 0.30); both members at η = round(η^{R22}, 2) − 0.01 and + 0.01 (4 roots each, 8 at most). A family without a unique root is reported and not scored; at least 4 roots must be found.

## Hypotheses (SUPPORTED only if it holds at every point of its set / at the stated fraction; refutations are reported as such)

- **H1 (rescue).** T55c is within 0.002 of η_c at at least 75% of the 156 rows of M.
- **H2 (better, not only different).** On M, |T55c − η_c| < |T44c − η_c| at at least 90% of the rows where both exist.
- **H3 (no harm).** At every crossover of F where T44c is within 0.002, T55c is within 0.002.
- **H4 (gain below 0.25).** On F, among the crossovers with η_c < 0.25, T55c misses at most half as many as T44c, and T55c is within 0.002 at more crossovers of F overall than T44c.
- **H5 (level).** T55c is within 0.002 at at least 98% of the crossovers of F.
- **H6 (the cancel rule still matters).** On F, plain T55 is within 0.002 at fewer crossovers than T55c.
- **H7 (log-[2/2]).** |η^{R22} − η_c| ≤ 0.002 at every crossover of F and M.
- **H8 (PyPhi at the crossovers).** At every root found: weakest cut branch A at e* − 1e-6 and branch B (cut out({1})) at e* + 1e-6, both at e*; per-partition φ as derived (≤ 1e-9); |e* − ε_∞(G)| ≤ 1e-4; for each pair, sign(e*_B − e*_A) = −sign(G_B − G_A) at both η, differing between η^{R22} − 0.01 and + 0.01.
- **H9 (sia, descriptive).** sia equals the list-order scan that stops at the first non-positive partition at every cut point; the true minimum is reported next to sia (sia − true minimum). Not studied.

Descriptive lines (not hypotheses): T55c misses by kind and η_c; the largest errors; T53 on the same rows; the overlap of F with seen_1546.json; condition numbers of the [5/5] systems.

## Controls (a failure stops the run)

- **C1** TPM builder equals input_tpm at ε = 0 for the PyPhi rules; f > ½, no dummy voter and monotone for every rule used.
- **C2** The derived ordered partition list equals PyPhi's (N = 4, 5, 6).
- **C3** At every exact crossover the exact polynomial form equals the closed-form G within 1e-9 relative.
- **C4** The universe on 5 voters holds 84 classes; the S55 list holds 39802 pairs; M holds 156 rows; seen_1546.json holds 1094 values.
- **C5** No pair of F is a pair of #1546's sample (index ≡ 0 mod 4); every M row's η_c equals #1546's within 1e-9.

## What would change my mind

- If H1 or H2 fail, the order-9 → order-11 step does not fix the remaining misses: the limit is the radius of convergence of the series, not its length.
- If H3 fails, a longer series introduces new spurious roots or poles; the failing rows are listed.
- If H6 fails, the cancel rule is not needed at [5/5] (no doublets there), and I say so.
