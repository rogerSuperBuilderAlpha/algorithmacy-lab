# four_voter_ties — findings

Exact IIT 4.0 whole-system Φ (`new_big_phi.sia`, state 0000) and, for every point, every partition of `system_partitions(…, "SET_UNI/BI")` through `evaluate_partition`, PyPhi `1.2.1.dev1470+gb78d0e342` (pin `b78d0e342`), 2 workers, cached on disk (cache not committed). The polynomial and scan checks (H5) use exact integer arithmetic and no PyPhi.
**Disclosure:** the runs used `/workspace/obgs-venv`, where `graphillion` is a one-file stub; system Φ does not use it. Hypotheses committed first (commit `7a4670b75`), before the study code was pushed and before any PyPhi evaluation for this study; not amended. The polynomials, the scan and the points were made with formula code only. No code was changed after the PyPhi run.
Outputs: `results/quick_output.txt`, `results/run_output.txt` (all 175 rows), `results/results.json`.

**Scores: H1–H7: 5 of 7 SUPPORTED. H2 and H3 were REFUTED, each at 1 of 175 points (the same point; explained below), with no effect on any Φ.**

## The explanation (H5, exact, no PyPhi)

Every tie is a value of η where an integer polynomial in η vanishes: the gain of a voter set, or the difference of T between neighbouring states. Over all 25,988 tables (f < ½, no dummy voter) there are **3,186 distinct such polynomials**, 1 identically 0. Their rational roots in (0, ½) are **exactly 1/6, 1/5, 1/4, 1/3, 3/8, 2/5 and 5/12**. So an isolated tie can only sit at one of these η, and only 1/5, 1/4 and 2/5 are on the 0.01 grid.
- An exact integer scan at all 244 rationals a/b < ½ with b ≤ 40 finds isolated zero candidates (no positive gain; a zero gain or a flat voter; no structural tie) **only at 1/6, 1/4, 1/3 and 2/5**: 24 tables / 2 classes at 1/6; 155 / 15 at 1/4; 774 / 53 at 1/3; 48 / 5 at 2/5.
- **The 20 accidental classes of #1554 are the 15 classes at η = 1/4 and the 5 at η = 2/5** (203 tables = 155 + 48). They sit there because those are the only grid points that are roots of a tie polynomial and also have no positive gain.
- At 1/5, 3/8 and 5/12 a zero gain or a flat voter does occur (48, 24 and 36 tables), but always with a positive gain elsewhere, so Φ < 0 there and never 0.
- **The 0.01 grid hid 55 more classes:** 2 at η = 1/6 and 53 at η = 1/3, none among the 62. With them, tables with an isolated tie fall into **75 classes**, and the number of classes that can give Φ = 0 (structural 33, η-limited 9, isolated 75) rises from 62 to 117 among rational η with denominator up to 40.

## PyPhi (175 points)

- **Φ = 0 at all 94 predicted zeros (H6 supported):** 20 of 20 accidental-class representatives at η = 1/4 or 2/5, 19 of 19 relabelled copies, and 55 of 55 representatives of the new classes at η = 1/6 (2) and 1/3 (53). Largest |Φ| at a zero point 5.9e-17.
- **No zero anywhere else:** the same 75 representatives at a nearby η (0.17, 0.26, 0.34, 0.41) give 42 negative and 33 positive (none zero); the 6 root-only points (1/5, 3/8, 5/12) are all negative. Smallest positive Φ 8.4e-5; negative Φ ranges from −0.028 to −1.5e-4.
- **Sign matched at 175 of 175 points (H4).** H7: the effect state was (σ, 0000) and no cause value was below −1e-12 at 175 of 175.
- **H3 refuted at 1 of 175 points, and with it H2(b).** At 59 points the lowest value of T is shared exactly by two or more states; PyPhi took the lowest-numbered one at 58 of them. At one (table 0100001110010101, p = 0.05, q = 0.3, η = 1/3) three states 0, 2 and 4 tie, and PyPhi took state 4, so the flat sets I computed at state 0 do not match the cut values it reports. Φ was exactly 0 there anyway (tie-new). Same pattern as #1554's 2 of 216: when the lowest T is an exact tie, PyPhi's choice follows float rounding. H2(a), (c) and (d) held at all 175.

## Sia versus the true minimum (reported, not predicted)

The true minimum is the all-cuts value with ties to the larger Φ/E. `sia` equals it at 167 of 175 points and differs at 8, all negative-Φ points (3 of the 75 near-off, 5 of the 6 root-only). At 7 of the 8 `sia`'s Φ is above the minimum; at 1 it is lower in raw Φ (−0.0181 against −0.0146; the minimum is chosen by Φ/E). At all 94 zero points `sia` equals the true minimum (0).

## Tally

**H1 SUPPORTED** (175/175 rows reproduced), **H2 REFUTED** (174/175), **H3 REFUTED** (174/175), **H4 SUPPORTED** (175/175), **H5 SUPPORTED**, **H6 SUPPORTED** (94/94 zeros, none elsewhere), **H7 SUPPORTED** (175/175). 5 of 7 supported, 2 refuted (one point).

## Caveats

- Only rational η are covered. A tie polynomial can also have an irrational root in (0, ½); that would not show in exact integer arithmetic and was not tested.
- The scan covers all rationals a/b < ½ with b ≤ 40; the rational-root list says no other rational can tie, but this is checked by exact computation over the tables, not proved by hand.
- The PyPhi points (175) are a sample, not every class at every η. η = 1/3 and 1/6 reach PyPhi as floats, so the ties hold to float rounding (about 1e-16).
- 4 of the intended root-only entries were dropped (no cell gives the wanted σ), and one class has a symmetric table (19 relabelled copies, not 20).
- Four voters only. Five and six voters were not tested; the other overlap items (ε vectors, dummy tables, κ, the fifth-voter threshold, the 770-point σ check, the four-voter η windows) were not touched.
