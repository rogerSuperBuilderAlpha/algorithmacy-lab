# four_voter_rules — findings

Exact IIT 4.0 whole-system Φ (`new_big_phi.sia`, state 0000) and, for every point, every partition of `system_partitions(…, "SET_UNI/BI")` through `evaluate_partition`, PyPhi `1.2.1.dev1470+gb78d0e342` (pin `b78d0e342`), 2 workers, cached on disk (cache not committed). The scan of all 65,536 labellings (H5) uses exact integer arithmetic and no PyPhi.
**Disclosure:** the runs used `/workspace/obgs-venv`, where `graphillion` is a one-file stub; system Φ does not use it. Hypotheses committed first (commit `88f1bf0d2`), before the study code was pushed and before any PyPhi evaluation for this study; not amended. The rule, the class split and the points were made with formula code only. No code was changed after the PyPhi run.
Outputs: `results/quick_output.txt`, `results/run_output.txt` (all 216 rows), `results/results.json`.

**Scores: H1–H7: 6 of 7 SUPPORTED. H3 was REFUTED at 2 of 216 points** (explained below; it does not touch any Φ value).

## The rule (H5, exact scan of all 65,536 tables, no PyPhi)

Of the 65,536 labelled four-voter tables, 25,988 have f < ½ and no dummy voter. At η = k/100 (k = 1…49), exactly:
- **Effect side.** 1,440 tables have a *balanced voter* (for each count of ones among the other three voters, the table has as many ones with that voter at 1 as at 0). The largest signed gain is exactly 0 at every η for exactly the tables with a balanced voter and no positive gain at any η: **288 tables with σ = 1 and 288 with σ = 0**, equal as sets.
- **Cause side.** **1,688 tables have a flat voter set at every η, exactly the *profile-flat* tables**: the lowest state with the smallest distance profile has a neighbour with the same profile. (160 more tables have a flat set at a single η only.)
- **Both.** Structural zero candidates at every η: **346 tables with σ = 1 and 288 with σ = 0**, equal to "no positive gain at any η, and a balanced voter or profile-flat".
- **The 62 classes split into 33 structural, 9 η-limited and 20 accidental.** The 33 structural classes (every labelling agrees): 20 have both ties, 7 effect side only, 6 cause side only; 19 are for σ = 1 and 14 for σ = 0. The 9 η-limited classes have a structural tie but a positive gain at part of the η range, so they zero only where no gain is positive. The 20 accidental classes have no structural tie: their zeros are isolated ties.
- **Per (table, η, sign) point:** 35,422 zero candidates are explained by the rule, 0 are predicted but absent. 203 are accidental, at 203 tables, and all lie at **η = 0.25 (155) and η = 0.40 (48)**. The study locates these ties; it does not explain them.

## PyPhi (216 points)

- **Φ = 0 at all 128 predicted zeros** in the four groups that the rule (or the exact gains) say can zero: 66 of 66 points from the 33 structural classes at off-grid η (such as 0.137 and 0.263), 33 of 33 relabelled copies, 9 of 9 η-limited points where no gain is positive, 20 of 20 accidental ties at η = 0.25 or 0.40.
- **No zero where none was predicted:** 60 random tables outside the 62 classes give 46 negative and 14 positive, none zero; the 8 η-limited points with a positive gain are all negative; the 20 accidental classes at a neighbouring η give 13 negative and 7 positive, none zero. Largest |Φ| at a zero point 8.5e-17; smallest positive Φ 8.5e-5; negative Φ ranges down to −0.025.
- **The structural rule matches the measured sign at 196 of 196 points where it makes a claim** (H6). The 20 accidental-tie points are the only ones where it makes no claim; all 20 were zero, as the exact gains predicted.
- **Sign matched at 216 of 216 points (H4).** H2: every partition's value equals min(φ_c, φ_e); φ_c is 0 exactly for the flat sets; φ_e is negative or 0 exactly when the gain is positive or exactly 0; at all points where Φ is not negative no cut in the other direction has a value ≤ 1e-12 (216 of 216). H7: the effect state was (σ, 0000) and no cause value was below −1e-12 at 216 of 216.
- **H3 refuted at 2 of 216 points.** At 119 points the lowest value of T is shared by two or more states exactly. PyPhi took the lowest-numbered one at 117 of them. At 2 (tables 1010000101000000 and 0000010100011000, p = 0.05, q = 0.3, η = 0.263) it took another one of the tied states (14 instead of 12; 2 instead of 0). Both are structural tables where the tie is the cause-side zero itself, and Φ was exactly 0 at both, as predicted. So the tie-breaking is not "lowest number" in general; it follows how PyPhi's floating-point values round. The code and the prediction did not use this choice for Φ.

## Sia versus the true minimum (reported, not predicted)

The true minimum is the all-cuts value with ties to the larger Φ/E. `sia` equals it at 197 of 216 points and differs at 19, all negative-Φ points (16 random outside tables, 3 η-limited points with a positive gain). At 18 of the 19, `sia`'s Φ is above the minimum; at 1 it is lower in raw Φ (−0.0139 against −0.0097; the minimum is chosen by Φ/E). At all 128 zero points `sia` equals the true minimum (0).

## Tally

**H1 SUPPORTED** (216/216 rows reproduced), **H2 SUPPORTED** (216/216), **H3 REFUTED** (214/216), **H4 SUPPORTED** (216/216), **H5 SUPPORTED**, **H6 SUPPORTED** (196/196; 128/128 zeros), **H7 SUPPORTED** (216/216). 6 of 7 supported, 1 refuted.

## Caveats

- The rule is exact for the η = k/100 scan; the PyPhi points at off-grid η are a sample of 216 points, not a proof for every η. That the rule is true for all η and why the balanced and profile conditions are the right ones is not proved here.
- The accidental ties at η = 0.25 and 0.40 are located, not explained.
- Four voters only. Five and six voters were deferred and not tested; the other overlap items (ε vectors, dummy tables, κ, the fifth-voter threshold, the 770-point σ check, the four-voter η windows) were not touched.
- For 23 random outside points the wanted σ could not be set in any cell, so the other sign's cell was used; one η-limited-out entry was dropped. The σ choice only selects (p, q).
