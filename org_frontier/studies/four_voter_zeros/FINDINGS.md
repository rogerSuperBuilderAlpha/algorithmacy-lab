# four_voter_zeros — findings

Exact IIT 4.0 whole-system Φ (`new_big_phi.sia`, state 0…0) and, for every point, every partition of `system_partitions(…, "SET_UNI/BI")` through `evaluate_partition`, PyPhi `1.2.1.dev1470+gb78d0e342` (pin `b78d0e342`), 2 workers, cached on disk (cache not committed). The scan of all 65,536 labellings (H5) uses exact integer arithmetic and no PyPhi.
**Disclosure:** the runs used `/workspace/obgs-venv`, where `graphillion` is a one-file stub; system Φ does not use it. Hypotheses committed first (blob `b0b48db22`, commit `021ce94f8`), before the study code was pushed and before any PyPhi evaluation for this study; not amended. The scan, the class list and the points were made with formula code only. No code was changed after the PyPhi run.
Outputs: `results/quick_output.txt`, `results/run_output.txt` (all 292 rows), `results/results.json`.

**Scores: H1–H7: 7 of 7 SUPPORTED. No hypothesis was refuted.**

## The scan (H5)

Of the 65,536 labelled four-voter tables, 25,988 have f < ½ and no dummy voter. At η = k/100 (k = 1…49), exactly:
- **1,848 tables have a flat cause-side voter set** (1,688 of them at every η; the rest only at isolated η values).
- **The largest signed gain is exactly 0 for 435 tables with σ = 1 and 418 with σ = 0.**
- **993 labelled tables can give Φ = 0** (no positive gain for σ, and a zero gain or a flat set): 575 with σ = 1, 418 with σ = 0. They form **62 classes** under voter relabelling: 28 with both ties, 22 effect side only, 12 cause side only. In every class all labellings have the same ties at the same η (62 of 62), so one representative per class stands for all.
- The other 24,995 tables cannot give Φ = 0 at these η (a gain is positive for each σ, or no tie exists). The four-voter all-or-none table (UNAN4) is not among the 62, as #1550 found. The classes have 2, 4, 6 or 7 ones among the 16 table entries (2, 12, 43 and 5 classes).

## PyPhi on the 62 class representatives (292 points)

Each representative at the (η, σ) pairs the scan listed (146 pairs), each at two (p, q) cells where the hub's effect state is the wanted σ.
- **Φ = 0 at 249 of 249 predicted-zero points, and every one of the 62 classes has measured zeros** (H6). Ties: both sides at 138 points, effect side only at 62, cause side only at 49.
- The 43 other points (σ could not be set to the wanted sign, so a gain is positive) are negative, as predicted: 43 of 43. No point was positive; the points are zero candidates, so there is no positive control at four voters here (see #1547, #1550).
- **Sign matched at 292 of 292 points (H4).** H2: every partition's value equals min(φ_c, φ_e); φ_c is 0 exactly for the flat sets; φ_e is negative or 0 exactly when the gain is positive or exactly 0; and at all 249 points where Φ is not negative no cut in the other direction has a value ≤ 1e-12 (292 of 292). H3: the cause state was the hub at 0 and the lowest-numbered minimiser at 292 of 292. H7: the effect state was (σ, 0…0) and no cause value was below −1e-12 at 292 of 292.

## Sia versus the true minimum (reported, not predicted)

The true minimum is the all-cuts value with ties to the larger Φ. `sia` equals it at 287 of 292 points and differs at 5. All 5 are negative-Φ points with sia above the true minimum (largest gap 0.021). At all 249 zero points sia equals the true minimum (0).

## Tally

**H1 SUPPORTED** (292/292 rows reproduced), **H2 SUPPORTED** (292/292), **H3 SUPPORTED** (292/292), **H4 SUPPORTED** (292/292), **H5 SUPPORTED**, **H6 SUPPORTED** (62 of 62 classes; 249 of 249 zeros), **H7 SUPPORTED** (292/292). 7 of 7 supported, none refuted.

## Caveats

- The scan is exact at η = k/100 only. A tie at another η would not be seen, and the exact η windows of four-voter classes are another study's.
- Only one representative per class was run through PyPhi. That every labelling has the same ties is from the exact scan, not from PyPhi.
- Points are zero candidates chosen from the scan (292 points), so the study shows the tie rule predicts every zero it names; the converse (no zero off the list) rests on the scan plus the rule from #1550, tested with PyPhi at three voters (1,960 points) and not re-tested here at four voters on tables outside the 62.
- Four-voter only; six voters and other overlap items (ε vectors, dummy tables, κ, the fifth-voter threshold, the 770-point σ check) were not touched.
