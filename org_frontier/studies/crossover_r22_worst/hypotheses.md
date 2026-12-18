# crossover_r22_worst — hypotheses (committed before any code of this study ran on its pairs)

PyPhi pin b78d0e342 (1.2.1.dev1470+gb78d0e342), exact IIT 4.0, built with a **stub graphillion** module (the SET_UNI/BI partitions and every quantity used here do not call it). --jobs 2 at most, no other run of this study at the same time.

## What this study tests

The log-[2/2] formula (`R22`) predicts the crossover η_c from the exact polynomial form of G with ln(1 + z) replaced by its Padé [2/2], z(6 + z)/(6 + 4z), where z = (P_a(x^d) − P_a(x))/(2 P_a(x)) at the member's own state (expand.log_form). It was within 0.002 of η_c at every crossover of four earlier sets (2,515, 2,321, 502 and 737 crossovers; largest errors 0.000438, 0.000826 and below; scanned on η ∈ [0.20, 0.495]; two of those sets are unpublished branch numbers, quoted from local runs). **This study looks for where it is worst.** Error = |η^{R22} − η_c| with η^{R22} the root of the R22 form difference nearest to η_c.

The formula's only approximation is ln(1 + z) ≈ z(6 + z)/(6 + 4z), which is exact to O(z^5) and has its own pole at z = −1.5 while ln(1 + z) is singular at z = −1. **Prediction: the error peaks where |z| at the crossover is large** (G large, 1 + z near 0), and at the **low edge of η** (small η_c, large δ). The scan is extended **below the earlier edge: η from 0.495 to 0.10** (δ up to 0.8) and **every sign change** of G_B − G_A is scored, not only the first.

## Disclosure

- I wrote #1518 … #1555; the code is a copy of #1555's modules with the module path renamed and a new study.py. I know the earlier largest errors and that #1555's quick run printed 0.000594 at 4-vs-5 pairs; I did not look at any per-crossover error against η_c or z before writing this file.
- **Pairs.** All S55 pairs were scanned for crossovers on [0.20, 0.495] before; they are fresh here only for the new window η ∈ [0.10, 0.20) and for crossovers after the first. This study scans: the S55 list (84 monotone 5-voter rule classes, f > ½, no dummy; mask_A < mask_B; d one per class; 39802 pairs sorted by (A name, B name, d_A, d_B)) at list index ≡ 0 (mod 2 × STRIDE) and the unnested 4-vs-5 pairs (4579) at every STRIDE-th pair, both hubs. **STRIDE = 1 if the time allows, else a larger integer fixed from a timing run on 40 pairs and printed; no other change after the first run.** Dissenter at 0; rows with G_B = G_A to rounding error excluded (counted).
- Code run before this file: nothing on these pairs (a timing check on 40 pairs may be run after this file is pushed).
- The sets are monotone rules on 4 and 5 voters. Six voters, dummy tables, f ≤ ½ slopes, the sign change at agreeing states, the hub's next output and voter-set tables are not touched. sia is reported next to the true minimum, not studied.

## Test set

- **N:** every crossover (every sign change of G_B − G_A on the 80-point grid η = 0.495 − 0.005k, refined by bisection) of the pairs above; windows W1 = η_c ∈ [0.20, 0.495], W2 = η_c ∈ [0.10, 0.20).
- **Quick (CI):** every 40th pair of the scanned list; PyPhi at the worst crossover (2 roots).
- **PyPhi roots:** the worst crossover of N and the worst of W1, both from distinct (hub, η_c) values, each with the pair at η = round(η^{R22}, 2) ∓ 0.01 (both members; at most 8 roots).

## Hypotheses (SUPPORTED only if it holds as stated; refutations are reported as such)

- **H1 (low edge).** The mean error of the crossovers with η_c < 0.25 exceeds that of those with η_c ≥ 0.25 (within W1), and the mean error in W2 exceeds the mean error in [0.20, 0.25).
- **H2 (large z).** Over N the Spearman rank correlation of the error with max(|z_A|, |z_B|) at the crossover is above 0.5, and the 20 largest errors all have max |z| above the median of N.
- **H3 (the formula breaks below 0.20).** The largest error in W2 exceeds 0.002.
- **H4 (replication on W1).** The largest error in W1 is at most 0.002.
- **H5 (first root).** At the first crossover of at least 99% of the (pair, hub) rows, the first root of the R22 form difference above δ = 0 is the root nearest to η_c.
- **H6 (later crossovers).** Every crossover after the first of its row in W1 has error at most 0.002.
- **H7 (PyPhi at the worst cases).** At every root found: weakest cut branch A at e* − 1e-6 and branch B (cut out({1})) at e* + 1e-6, both at e*; per-partition φ as derived (≤ 1e-9); |e* − ε_∞(G)| ≤ 1e-4; for each pair, sign(e*_B − e*_A) = −sign(G_B − G_A) at both η, differing between η^{R22} − 0.01 and + 0.01.
- **H8 (sia, descriptive).** sia equals the list-order scan that stops at the first non-positive partition at every cut point; the true minimum is reported next to sia. Not studied.

H1–H2 are **not scored (N)** if N has fewer than 50 crossovers in W2 (H1 second clause) or fewer than 100 in all. Descriptive lines: the largest error and the number of crossovers by window and by 0.05 bins of η_c; the 20 largest errors (pair, hub, η_c, error, max |z|); the largest error in each bin of max |z|.

## Controls (a failure stops the run)

- **C1** TPM builder equals input_tpm at ε = 0 for the PyPhi rules; f > ½, no dummy voter and monotone for every rule used.
- **C2** The derived ordered partition list equals PyPhi's (N = 4, 5, 6).
- **C3** At every exact crossover the exact polynomial form equals the closed-form G within 1e-9 relative (A and B).
- **C4** The S55 list holds 39802 pairs and the unnested 4-vs-5 list 4579; the number of pairs scanned is printed.
- **C5** At every crossover the R22 form difference has a root within the search window (δ_c ± 0.06), or the crossover is reported as "no root" and counted as an error of 0.06.

## What would change my mind

- If H3 fails, the formula is within 0.002 even at η = 0.10 and the series window was never the limit.
- If H2 fails, |z| at the crossover does not predict the error and the cause of the worst cases is something else (the pole of the Padé at z = −1.5 would be the next place to look).
