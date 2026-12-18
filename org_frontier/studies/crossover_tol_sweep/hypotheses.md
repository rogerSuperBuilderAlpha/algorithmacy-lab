# crossover_tol_sweep — hypotheses (committed before any code of this study)

PyPhi pin b78d0e342 (1.2.1.dev1470+gb78d0e342), exact IIT 4.0, built with a **stub graphillion** module (the SET_UNI/BI partitions and every quantity used here do not call it). --jobs 2 at most, no other run of this study at the same time.

## What this study tests

#1546 and #1551 predict the crossover η_c with the Padé [4/4] (order-9 series) and [5/5] (order-11 series) of (g^B − g^A)(δ)/δ, **dropping every real numerator root in (0, 0.8] that lies within 1e-4 (in δ) of a real denominator root in (0, 0.8]** and taking the smallest remaining real root in (0.002, 0.7] (η = (1 − δ)/2). The cutoff 1e-4 was fitted to #1541's data. #1551 found a pair at η_c 0.2410 where a [5/5] zero and pole 2.7e-4 apart were not dropped (T55c wrong, T44c right) and 63 [5/5] zero–pole pairs with gaps up to 9.8e-5. **This study sweeps the cutoff τ ∈ {1e-5, 1e-4, 3e-4, 1e-3}** for both Padés (τ = 0 is the plain prediction) and scores harm and repair on pairs with new (hub, η_c) values only. A **hit** is a prediction (a root exists) within 0.002 of η_c. For a Padé and τ: **harm(τ)** = crossovers the plain prediction hits and the τ-prediction misses; **repair(τ)** = crossovers the plain prediction misses and the τ-prediction hits; hits(τ) = hits(0) + repair(τ) − harm(τ).

## Disclosure

- I wrote #1518 … #1551 (all unmerged, not edited here). The code is a copy of #1551's modules with the module path renamed and a new study.py.
- **What I know and used:** #1546's and #1551's results; the 3e-4 cutoff would drop the zero–pole pair of the one #1551 harm, which is a seen value and therefore not scored. The cutoffs {1e-5, 1e-4, 3e-4, 1e-3} and the hypotheses below were set after #1551.
- **New (hub, η_c) values:** a crossover is *new* if (hub, η_c rounded to 4 digits) is in neither #1546's 1094 values nor #1551's 1013 values (union of 1417 in seen_1546_1551.json). Only new crossovers are scored for harm and repair. The tally of seen and new is reported.
- **Pairs:** the S55 pairs (A, B in the universe of 84 monotone 5-voter rules, canonical masks mask_A < mask_B, d_A, d_B one per class; 39802 pairs in the order (A name, B name, d_A, d_B)) with list index ≡ 2 or 3 (mod 4); #1546 used index ≡ 0 and #1551 index ≡ 1. A smoke test in #1551's study (20 rows of the index ≡ 2 pairs; condition numbers only, no comparison with η_c printed) ran on some of them; I add that disclosure here. Dissenter at 0, both hubs, η from 0.495 to 0.20, rows with G_B = G_A to rounding error excluded (counted).
- The sets are monotone 5-voter rules; many pairs are the same two functions under other labels, so the new crossovers have fewer distinct (hub, η_c) values than rows (reported).
- Code run before this file: nothing on these pairs.

## Test set and quick subset

- **N:** every (pair, hub) with an exact crossover in [0.20, 0.495] and a new (hub, η_c) value, from the pairs above.
- **Quick (CI):** every 80th pair of the list (index ≡ 2 or 3 mod 4); PyPhi at the first new crossover with η_c ∈ [0.22, 0.30) (4 roots). QUICK PASS means controls pass, N non-empty, PyPhi roots found; the verdicts are pinned as printed.
- **PyPhi roots:** the first 2 crossovers of N (list order) with η_c ∈ [0.22, 0.30); both members at η = round(η^{R22}, 2) ∓ 0.01 (8 roots at most; at least 4).

## Hypotheses (SUPPORTED only if it holds at every point of its set; refutations are reported as such)

- **H1 (more cutoff, no fewer hits, [5/5]).** hits(1e-5) ≤ hits(1e-4) ≤ hits(3e-4) for the [5/5] on N.
- **H2 (no harm up to 3e-4, [5/5]).** harm(τ) = 0 on N for τ = 1e-5, 1e-4, 3e-4.
- **H3 (no harm up to 3e-4, [4/4]).** The same for the [4/4].
- **H4 (the cutoff has an upper limit).** harm(1e-3) ≥ 1 on N for at least one of the two Padés.
- **H5 (level).** The [5/5] hits at least 99% of N at τ = 1e-4 and at τ = 3e-4.
- **H6 (3e-4 repairs more than 1e-4).** repair(3e-4) > repair(1e-4) for the [5/5] on N (some zero–pole pair has a gap in (1e-4, 3e-4]).
- **H7 (log-[2/2]).** |η^{R22} − η_c| ≤ 0.002 at every crossover of N.
- **H8 (PyPhi at the crossovers).** At every root found: weakest cut branch A at e* − 1e-6 and branch B (cut out({1})) at e* + 1e-6, both at e*; per-partition φ as derived (≤ 1e-9); |e* − ε_∞(G)| ≤ 1e-4; for each pair, sign(e*_B − e*_A) = −sign(G_B − G_A) at both η, differing between η^{R22} − 0.01 and + 0.01.
- **H9 (sia, descriptive).** sia equals the list-order scan that stops at the first non-positive partition at every cut point; the true minimum is reported next to sia. Not studied.

H2, H3, H6 are reported as **not scored (N)** if N holds no zero–pole pair with a gap ≤ 1e-3 (H2/H3/H6 need at least one such row). Descriptive lines: the zero–pole gaps of all crossovers (new and seen) in the bins (0, 1e-5], (1e-5, 1e-4], (1e-4, 3e-4], (3e-4, 1e-3], and the harm and repair at each τ on all crossovers (seen included).

## Controls (a failure stops the run)

- **C1** TPM builder equals input_tpm at ε = 0 for the PyPhi rules; f > ½, no dummy voter and monotone for every rule used.
- **C2** The derived ordered partition list equals PyPhi's (N = 4, 5, 6).
- **C3** At every exact crossover the exact polynomial form equals the closed-form G within 1e-9 relative.
- **C4** The universe on 5 voters holds 84 classes, the S55 list 39802 pairs, seen_1546_1551.json 1417 values.
- **C5** No scored pair has index = 0 or 1 (mod 4) in the S55 list; at every crossover the τ = 1e-4 prediction equals the plain prediction when no zero–pole pair is within 1e-4 (the cancel rule is a no-op without a coincident pair).

## What would change my mind

- If H2 or H3 fail, the 3e-4 cutoff drops a true root near a pole and 1e-4 is the right size at best.
- If H4 fails, even 1e-3 does not harm and the upper limit is higher.
- If H6 fails (equal repairs), nothing in N has a gap between 1e-4 and 3e-4 and the one #1551 harm is a rare case.
