# exact_zeros — findings

Exact IIT 4.0 whole-system Φ (`new_big_phi.sia`, state 0…0) and, for every point, every partition of `system_partitions(…, "SET_UNI/BI")` through `evaluate_partition`, PyPhi `1.2.1.dev1470+gb78d0e342` (pin `b78d0e342`), 2 workers, cached on disk (cache not committed). The exhaustive scans (H5, H6 formula part) use no PyPhi.
**Disclosure:** the runs used `/workspace/obgs-venv`, where `graphillion` is a one-file stub; system Φ does not use it. Hypotheses committed first (blob `5c97653b3`, commit `e930ef9c8`), before the study code was pushed and before any PyPhi evaluation for this study; not amended. The explanations, scans and choice of points were made with formula code only. The only PyPhi output seen earlier was #1547's cache. One short post-hoc report was added to the code after the first full run (labelled "post hoc" in the output); the second run reused the cache and gave identical numbers.
Outputs: `results/quick_output.txt`, `results/run_output.txt` (all 1,960 rows), `results/results.json`.

**Scores: H1–H7: 6 of 7 SUPPORTED. H2 was REFUTED** (part (d) only; see below). H1, H3, H4, H5, H6, H7 hold with no exceptions.

## The three explanations

**1. The zero-slope tie (table 00011000, and its relabellings 00100100 and 01000010).** The table's output chance has slope θ1 − θ2 in voter 0 and θ0 − θ2 in voter 1; both are exactly 0 at the all-η corner. So the pushes of voters 0 and 1 are exactly 0 at every η (exact check at η = k/100, k = 1…49: True; voter 2's push is not 0). With σ = 0 (forced: τ(000) = η(1 − η) < f) every other gain is negative, so the largest gain is exactly 0 and φ_e = 0 for the cuts of voter 0 alone and voter 1 alone. The same two voters are also flat on the cause side (T is unchanged at the cause state 000 when voter 0 or voter 1 is averaged), so the zero has two independent reasons. PyPhi: Φ = 0 at 72 of 72 points (24 per labelling), all σ = 0, with sia equal to it.

**2. The UNAN3 cause-side zero (table 10000001, σ = 1).** The cause state is the hub at 0 and the voters at the lowest-numbered state that minimises T. For the all-or-none table with three voters, every mixed state (one or two voters at 1) gives the same hub chance η(1 − η), below the all-0 and all-1 states, so all six tie and the cause state is 100. Averaging voter 1 or voter 2 alone moves it to another tied state, so T does not change and φ_c = 0 exactly (flat sets {1} and {2}, at every η, p, q). With σ = 1 every gain is negative, so φ_e > 0 and the cut's value min(φ_c, φ_e) is 0. PyPhi: Φ = 0 at 16 of 16 points with σ = 1; the 8 points with σ = 0 are negative (the effect side is negative there).

**3. Why UNAN4 has none; and the general rule.** With four voters the states with two voters at 1 are the unique minimum: τ_1 − τ_2 = η(1 − η)(1 − 2η)² > 0, so every single-voter flip from the cause state raises T and no voter set is flat. The all-or-none table on n voters has a flat direction exactly when n is odd (the minimum is tied between (n − 1)/2 and (n + 1)/2 voters at 1, and flipping a 0 voter moves between them); when n is even the minimum is unique. Exact scan: flat at every η for n = 3 and n = 5, at no η for n = 4. PyPhi: UNAN4 has 28 points, none zero (17 positive with σ = 1, 11 negative with σ = 0); UNAN5 has 12, with 8 at σ = 1 zero and 4 at σ = 0 negative. Six voters were not run (out of scope), so the odd/even rule is tested at n = 3, 4, 5 only.

## The scan of all 80 labelled three-voter tables

Exact arithmetic at η = k/100 (k = 1…49), both σ: **exactly four of the 80 tables can give Φ = 0, at every η: 00011000, 00100100, 01000010 (σ = 0; both sides tie) and 10000001 (σ = 1; cause side only).** For the other 76 tables no gain is exactly 0 and no voter set is flat. PyPhi on all 80 tables (1,920 points, 3 (p, q) cells × 8 new η values): 1,242 negative, 590 positive, 88 zero; every zero is on those four tables (72 + 16), and the prediction matched at 1,920 of 1,920 (H4, with UNAN4 and UNAN5: 1,960 of 1,960; 1,257 negative, 607 positive, 96 zero).

So the rule that was refuted in #1547 ("weak means positive") becomes: **Φ is positive iff every gain is strictly negative and no voter set is flat at the cause state; Φ is exactly 0 iff no gain is positive and either some gain is exactly 0 or some voter set is flat; Φ is negative iff some gain is positive.**

## What held, and where H2 failed

- **H2(a):** every partition's value equals min(φ_c, φ_e) (all partitions at all points). **H2(b):** for the classes (K, ∅), φ_c ≥ −1e-12 and φ_c is 0 exactly for the flat sets K. **H2(c):** φ_e < −1e-9 iff G_K > 1e-9, and φ_e is 0 exactly when G_K is exactly 0. All held at 1,960 of 1,960 points.
- **H2(d) failed at 48 points.** I predicted no partition cutting voters in the other direction has a value ≤ 1e-12. That was too strong: at 48 points in the (0.02, 0.46) cell (σ = 0, three-voter tables) one to six such partitions have a value between −0.0103 and −0.00027. All 48 points have negative Φ anyway (the negative classes (K, ∅) are already there). Post hoc: no such partition has a value within 1e-12 of 0 at any point, and at the 703 points where Φ is not negative none is below −1e-12. So it does not change any zero or positive result.
- **H3:** PyPhi's cause state was the hub at 0 and the lowest-numbered minimiser of T at 1,960 of 1,960 points. **H4:** 1,960 of 1,960. **H7:** the effect state was (σ, 0…0) and no cause value was below −1e-12 at 1,960 of 1,960.

## Sia versus the true minimum (reported, not predicted)

The true minimum is the all-cuts value with ties to the larger Φ (the rule of #1538–#1547). `sia` equals it at 1,563 of 1,960 points and differs at 397. All 397 are negative-Φ points on three-voter tables (397 of 1,242 negative three-voter points), and in all 397 sia is above the true minimum (largest gap 0.047). At all 96 zero points, all 607 positive points, and all UNAN4 and UNAN5 points sia equals the true minimum.

## Tally

**H1 SUPPORTED** (1,960/1,960 rows reproduced), **H2 REFUTED** ((a)–(c) held everywhere; (d) failed at 48 negative-Φ points), **H3 SUPPORTED**, **H4 SUPPORTED**, **H5 SUPPORTED**, **H6 SUPPORTED**, **H7 SUPPORTED**. 6 of 7 supported, 1 refuted.

## Caveats

- Six voters were not run, so "zero exactly when n is odd" for all-or-none tables is tested at n = 3, 4, 5 only. The scan covers only the 80 three-voter tables; four-voter tables other than UNAN4 were not scanned for zeros.
- The cause-state tie rule (lowest-numbered minimiser of T) was tested (H3) at these points, and matters only where T ties; ties are exactly what creates the flat sets.
- "Zero" means |Φ| ≤ 1e-9; at every zero point the value was exactly 0.0.
- The scan is exact at η = k/100; an isolated tie at another η would not be seen, but none appeared at any of the 49 values for any of the 80 tables beyond the four structural cases.
- Not in scope and not touched: reliability vectors ε, dummy tables, six voters, κ, the fifth-voter threshold, the 770-point σ check, and the exact η windows for four-voter classes.
