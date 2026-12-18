# crossover_tol_high — hypotheses (committed before any code of this study ran on its pairs)

PyPhi pin b78d0e342 (1.2.1.dev1470+gb78d0e342), exact IIT 4.0, built with a **stub graphillion** module (the SET_UNI/BI partitions and every quantity used here do not call it). --jobs 2 at most, no other run of this study at the same time.

## What this study tests

The cancel rule predicts the crossover η_c with the Padé [4/4] (order-9 series) or [5/5] (order-11 series) of (g^B − g^A)(δ)/δ, **dropping every real numerator root in (0, 0.8] that lies within τ (in δ) of a real denominator root in (0, 0.8]** and taking the smallest remaining real root in (0.002, 0.7] (η = (1 − δ)/2). τ = 0 is the plain prediction. #1546 and #1551 used τ = 1e-4. A sweep of τ up to 1e-3 (study `crossover_tol_sweep`, branch `study/dec14-cancel-tol-sweep`, **unpublished, no PR; its numbers are quoted from that branch's local run only**) found harm 0 for τ in {1e-5, 1e-4, 3e-4, 1e-3} on 502 crossovers with new (hub, η_c) values, and 4466 crossovers in all. **This study sweeps τ ∈ {1e-3, 3e-3, 1e-2, 3e-2, 1e-1}** to find where the rule starts to harm. A **hit** is a prediction (a root exists) within 0.002 of η_c. For a Padé and τ: **harm(τ)** = crossovers the plain prediction hits and the τ-prediction misses; **repair(τ)** = crossovers the plain prediction misses and the τ-prediction hits; hits(τ) = hits(0) + repair(τ) − harm(τ).

## Disclosure

- I wrote #1518 … #1551 and the unpublished sweep above (none edited here). The code is a copy of that sweep's modules with the module path renamed and a new study.py.
- **What I know and used:** harm was 0 up to 1e-3 and the [5/5] zero–pole gaps of all 4466 crossovers of that sweep were [107, 18, 13, 14] in (0, 1e-5], (1e-5, 1e-4], (1e-4, 3e-4], (3e-4, 1e-3]. The τ values and the hypotheses below were set after seeing those numbers and before any code ran on the pairs below.
- **Pairs (fresh as pairs):** every S55 pair is used up by #1546, #1551 and the sweep (list index 0, 1, 2–3 mod 4). This study uses the **unnested pairs with A on fewer voters than B**: A on 4 voters and B on 5 (4579 pairs), A on 3 and B on 5 (765), A on 4 and B on 4 (324); 5668 pairs in all, no voter j with B restricted to y_j = 0 equal to A, d one voter per symmetry class of each, both hubs, dissenter at 0, η from 0.495 to 0.20, rows with G_B = G_A to rounding error excluded (counted). Rules: monotone, f > ½, no dummy voter. A few of these pairs may have been scanned before (#1546's misses held rows of S35 and S44); the new-value filter handles that.
- **New (hub, η_c) values:** a crossover is *new* if (hub, η_c to 4 digits) is in none of: #1546's 1094 values, #1551's 1013 values, the sweep's 1360 distinct values (union of 1734 in seen_prior.json). Only new crossovers are scored for harm and repair; the tally of seen and new is reported.
- The sets are monotone rules on 3, 4 and 5 voters; many pairs are the same two functions under other labels, so the new crossovers have fewer distinct (hub, η_c) values than rows (reported).
- Code run before this file: nothing on these pairs (the pair counts above come from the pair builder only).

## Test set and quick subset

- **N:** every (pair, hub) with an exact crossover in [0.20, 0.495] and a new (hub, η_c) value, from the pairs above.
- **Quick (CI):** every 25th pair of the sorted list (A name, B name, d_A, d_B); PyPhi at the first new crossover with η_c ∈ [0.22, 0.30) (4 roots). QUICK PASS means controls pass, N non-empty, PyPhi roots found; the verdicts are pinned as printed.
- **PyPhi roots:** the first 2 crossovers of N (list order) with η_c ∈ [0.22, 0.30); both members at η = round(η^{R22}, 2) ∓ 0.01 (8 roots at most; at least 4). sia is reported next to the true minimum, not studied.

## Hypotheses (SUPPORTED only if it holds at every point of its set; refutations are reported as such)

- **H1 (replication, no harm at 1e-3).** harm(1e-3) = 0 on N for the [4/4] and for the [5/5].
- **H2 (the rule starts to harm).** harm(τ) ≥ 1 on N at some τ ≤ 1e-1 for at least one of the two Padés.
- **H3 (onset for the [5/5] by 1e-2).** harm(1e-2) ≥ 1 on N for the [5/5].
- **H4 (harm does not shrink).** For each Padé, harm(τ) is non-decreasing over τ = 1e-3, 3e-3, 1e-2, 3e-2, 1e-1.
- **H5 (the largest cutoff costs 2%).** harm(1e-1) ≥ 0.02 · |N| for the [5/5].
- **H6 (best cutoff is not the largest).** The [5/5] hits at τ = 1e-1 and at τ = 3e-2 are both below the largest hits among τ ∈ {1e-3, 3e-3, 1e-2}.
- **H7 (log-[2/2]).** |η^{R22} − η_c| ≤ 0.002 at every crossover of N.
- **H8 (PyPhi at the crossovers).** At every root found: weakest cut branch A at e* − 1e-6 and branch B (cut out({1})) at e* + 1e-6, both at e*; per-partition φ as derived (≤ 1e-9); |e* − ε_∞(G)| ≤ 1e-4; for each pair, sign(e*_B − e*_A) = −sign(G_B − G_A) at both η, differing between η^{R22} − 0.01 and + 0.01.
- **H9 (sia, descriptive).** sia equals the list-order scan that stops at the first non-positive partition at every cut point; the true minimum is reported next to sia. Not studied.

H1 is **not scored (N)** if N holds no zero–pole pair within 1e-3, and H2–H5 are **not scored (N)** if N holds no zero–pole pair within 1e-1 for the Padé concerned. Descriptive lines: the zero–pole gaps of all crossovers (new and seen) in the bins (0, 1e-3], (1e-3, 3e-3], (3e-3, 1e-2], (1e-2, 3e-2], (3e-2, 1e-1]; the harm and repair at each τ on all crossovers (seen included); and, for each harm, the pair, η_c, the zero–pole gap and the prediction.

## Controls (a failure stops the run)

- **C1** TPM builder equals input_tpm at ε = 0 for the PyPhi rules; f > ½, no dummy voter and monotone for every rule used.
- **C2** The derived ordered partition list equals PyPhi's (N = 4, 5, 6).
- **C3** At every exact crossover the exact polynomial form equals the closed-form G within 1e-9 relative.
- **C4** The unnested pair lists hold 4579, 765 and 324 pairs; seen_prior.json holds 1734 values.
- **C5** For every τ and both Padés, at every crossover where no zero–pole pair lies within τ, the τ-prediction equals the plain prediction (the cancel rule is a no-op without a nearby pair).

## What would change my mind

- If H1 fails, the harm starts at or below 1e-3 on these pairs and the sweep's 0 of 4466 was specific to S55.
- If H2 fails, no cutoff up to 1e-1 harms and the cancel rule can be made as wide as 0.1 on this kind of pair.
- If H6 fails, the largest cutoff is also the best and the sweep should go higher.
