# weak_interactions — findings

Exact IIT 4.0 whole-system Φ (`new_big_phi.sia`, state 0…0) and, for every point, every partition of `system_partitions(…, "SET_UNI/BI")` through `evaluate_partition`, PyPhi `1.2.1.dev1470+gb78d0e342` (pin `b78d0e342`), 2 workers, cached on disk (cache not committed). The formula checks (H4) use no PyPhi.
**Disclosure:** the runs used `/workspace/obgs-venv`, where `graphillion` is a one-file stub; system Φ does not use it. Hypotheses committed first (blob `7da036003`, commit `2e12e427c`), before the study code was pushed and before any PyPhi evaluation; not amended. The proofs, the exhaustive scans and the choice of tables and points were made with formula code only, before registering. Two edits to the study code came after the first full run: a JSON-serialisation fix (the first run printed all results and then failed to write `results.json`; the cached rerun gave identical numbers) and a short post-hoc report on the zero points (labelled "post hoc" in the output; it is not one of the registered hypotheses).
Outputs: `results/quick_output.txt`, `results/run_output.txt` (all 932 rows), `results/results.json`.

**Scores: H1–H7: 6 of 7 SUPPORTED. H6 was REFUTED** (826 of 866 points; the 40 failures are all Φ exactly 0 where I predicted Φ > 0, explained below). H1, H2, H3, H4, H5, H7 hold with no exceptions.

## The answer

**An interaction toward σ is too weak to make Φ negative exactly when no group of voters moves the hub's reading toward σ.** For a voter set K, cutting it changes the hub's chance of reading 1 by (1 − 2p)(ψ(½ on K, η elsewhere) − ψ(η, …, η)), where ψ(θ_1…θ_n) is the chance the table outputs 1 when voter i says 1 with chance θ_i. Signed toward σ, call it G_K. Then:
- **Φ < 0 iff some G_K > 0.** At 932 of 932 points the PyPhi sign agreed (H3a), and at every class (K, ∅) too (H3b, 932 of 932 points).
- Equivalent geometric form: **Φ is not negative iff the all-η corner is the highest point (σ = 1) or lowest point (σ = 0) of ψ on the box [η, ½]^n.** It does not depend on p or q once σ is known. H2: the direct gains equalled this form to 1e-40 at 932 of 932 points.
- In the Walsh form of #1538: for every K, Σ_{∅≠S⊆K} u^{|S|} sΔ_S ≤ 0, with u = ½ − η. The weight u^{|S|} < 2^{−|S|} is why larger groups count for less.
- Two voters (a = sΔ_0, b = sΔ_1, c = sΔ_01 > 0): not negative iff a ≤ 0, b ≤ 0 and u·c ≤ −(a + b).

**Two-voter NOR (σ = 1)** is the simplest case: the singles give G_j/(1 − 2p) = −(1 − η)u and the pair gives −u(1 + u), both negative at every η. The pair's interaction toward σ uses u/(2(1 − η)) = u/(1 + 2u) < ¼ of the room the two singles leave (limit ¼ as η → 0; largest on the grid η = j/1000 is 0.249750). PyPhi: 22 of 22 points with σ = 1 are positive (Φ from 0.0050 to 0.0335); the 2 points with σ = 0 are negative (−0.0258, −0.0273), as the sign flip predicts.

**Exactly which tables, by direction.** A table is *increasing* if every voter's 1 can only push the table's output up, *decreasing* if only down, *mixed* if some voters do each, *non-unate* if some voter does both.
- **Increasing tables: Φ > 0 at every (p, q, η), and σ is forced to 0.** ψ(η…η) < f, so the hub's output is below its average F and the effect state is 0; the corner is the box minimum. 156 of 156 PyPhi points (7 tables, n = 3, 4, 5) are positive with σ = 0, although 104 of them have an interaction toward σ = 0.
- **Decreasing tables: Φ > 0 iff σ = 1.** 134 of 134 points with σ = 1 are positive; 18 of 18 with σ = 0 are negative (152 points, 7 tables). σ = 1 iff ρ_t(η) = (τ0 − f)/(½ − f) exceeds ρθ(p, q) (#1544).
- **Mixed tables: Φ < 0 for either σ, always.** Take K = the voters that push up (σ = 1) or down (σ = 0). 184 of 184 points are negative.
- **Non-unate tables: the corner test decides, and it depends on η.** 440 points (18 tables): 206 negative, 194 positive, 40 zero. In 17 (table, p-q cell, σ) combinations the sign changes with η.
- **Single-minterm tables** (the table says 1 for one input pattern a): not negative only for a = 0…0 with σ = 1 (NOR) and a = 1…1 with σ = 0 (AND). Exact check over n = 2…5, every a, both σ, η = k/100: 5880 of 5880.
- **NOR on n voters, σ = 1:** G_K/(1 − 2p) = (1 − η)^{n−k}(2^{−k} − (1 − η)^k) < 0 for every K of size k (exact, n = 2…5).
- **"At least 4 of 5" (#1540's K4):** an increasing table, so σ = 0 and Φ > 0 at every (p, q, η); 12 of 12 points positive (Φ from 1.3e-5 to 8.6e-4). Same for x0 x3 x4 (x1 ∨ x2) (ANDOR5, 12 of 12 positive, 4.6e-6 to 3.5e-4) and at-most-1-of-5 (decreasing, σ = 1, 12 of 12 positive). The model fits all three.

**Interaction counts.** 866 of 932 points have some interaction toward σ. 394 of them have a voter set that moves the reading toward σ: all 394 are negative. 472 do not (call these weak): 432 are positive, **40 are exactly 0**.

## Where H6 failed: two kinds of exact zero (40 points)

- **24 points, table 00011000** (σ = 0; the hub says 1 only when voters 0 and 1 agree and voter 2 disagrees with them): the slope of ψ in θ_0 is θ_1 − θ_2, which is exactly 0 at the all-η corner, so cutting voter 0 (or voter 1) alone changes nothing: the largest gain is exactly 0 and Φ is exactly 0 (24 of 24). The sharp statement is: Φ > 0 needs every G_K < 0, strictly.
- **16 points, UNAN3 = 10000001** (σ = 1; the hub says 1 when the voters all say 0 or all say 1): every gain is strictly negative (the largest gain at each of the 16 points is between −0.406 and −0.049) yet Φ is exactly 0. At the point I inspected (p = 0.05, q = 0.3, η = 0.1), cutting voter 1 alone or voter 2 alone has a cause-side value of exactly 0 (effect side 0.183). That is a cause-side zero, outside the effect-side criterion, as with UNAN in #1540. The four-voter version (UNAN4, 28 points) does not show it: 21 positive with σ = 1, 7 negative with σ = 0. I did not derive why.
- Post hoc, the sharpened rule (largest gain > 1e-9: negative; exactly 0: Φ = 0; below −1e-9: positive) matches at 916 of 932 points; the 16 exceptions are the UNAN3 points.

## Sia versus the true minimum (reported, not predicted)

The true minimum is the all-cuts value with ties to the larger Φ (the rule of #1538–#1544). `sia` equals it at 783 of 932 points and differs at 149. All 149 are negative-Φ points. By category: mixed tables differ at 86 of 184 points, non-unate at 63 of 440, increasing and decreasing at 0 of 308. By size: n = 2 none, n = 3 118, n = 4 25, n = 5 6. At the 149, sia is above the true minimum at 146 and below it at 3; the largest gap is 0.061. At every positive point (484) and every zero point (40), sia equals the true minimum.

## Numbers by group

| group | points | negative | positive | zero | sia = minimum |
|---|---:|---:|---:|---:|---:|
| increasing | 156 | 0 | 156 | 0 | 156 |
| decreasing | 152 | 18 | 134 | 0 | 152 |
| mixed | 184 | 184 | 0 | 0 | 98 |
| non-unate | 440 | 206 | 194 | 40 | 377 |
| all | 932 | 408 | 484 | 40 | 783 |
| n = 2 | 24 | 2 | 22 | 0 | 24 |
| n = 3 | 624 | 335 | 249 | 40 | 506 |
| n = 4 | 224 | 56 | 168 | 0 | 199 |
| n = 5 | 60 | 15 | 45 | 0 | 54 |

Formula checks (H4, no PyPhi): all labelled non-dummy tables with f < ½: n = 3: 80 (4 increasing, 4 decreasing, 24 mixed, 48 non-unate); n = 4: 25,988 (49, 49, 686, 25,204); for η = k/100, k = 1…49: increasing tables have τ0 < f and no moving set for σ = 0 but one at every η for σ = 1; decreasing the mirror; mixed tables have a moving set for both σ. All held.

## Tally

**H1 SUPPORTED** (932/932 rows reproduced), **H2 SUPPORTED** (932/932), **H3 SUPPORTED** (932/932 and 932/932), **H4 SUPPORTED**, **H5 SUPPORTED** (492/492), **H6 REFUTED** (826/866; the 40 failures are exact zeros), **H7 SUPPORTED** (932/932). 6 of 7 supported, 1 refuted.

## Caveats

- Points are a sample (932 PyPhi points); the unate and minterm statements are proved for all tables and checked exactly, but the non-unate rows are only the 18 tables listed, so no general rule for non-unate tables is claimed beyond the corner test.
- The 24 exact-zero-gain points and the 16 UNAN3 points are where Φ is 0 rather than positive; the claim "weak means positive" is therefore false as registered.
- σ is predicted with #1544's ρ_t versus ρθ rule; σ-reachability of the 770 four-voter-only points of #1538 belongs to another study and is not touched here.
- No timing run; `--quick` took 54 s with the PyPhi cache filled.
- Not in scope and not touched: reliability vectors ε, dummy tables, six voters, κ, the fifth-voter threshold.
