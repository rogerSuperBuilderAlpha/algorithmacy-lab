# fifth_voter_sign — findings

Exact IIT 4.0, PyPhi pin `b78d0e342` (`1.2.1.dev1470+gb78d0e342`, built with a **stub `graphillion` module**; the `SET_UNI/BI` partitions and every quantity used here do not call it).
Hypotheses committed first (`0436aaea`, before any code). No amendment. Full-run output: `results/run_output.txt`, `results/results.json`. --jobs 2, no other run of this study at the same time; the CI output (`--quick`) has no timings.

**Short answer.** Adding a fifth voter lowers the switch point ε_∞ exactly when G_5 > G_4, where G_n = −n κ_a (the product that sets the threshold in #1528). Three limits say when that happens: at small η a dissenting 0 among 1s always **raises** ε_∞ (G falls by a factor of 8 to 49 at the 16 rows tested), and a dissenting 1 among 0s always **lowers** it; near η = ½ the sign follows whether voter 1 is pivotal in more patterns of the other voters at five than at four voters (28 of 28). In between, a dissenting 0 among 1s changes sign **once**, from "raises" to "lowers", at a crossover η_c (0.4239 for 2of4 → 2of5 at hub 0, 0.3369 at hub 1). The two scoring slips of #1528 are fixed and hold on fresh points (H1: 1840 of 1840, 160 of them 1of2; H2: 344 of 344 families, 27 of them with ε_∞ > 0.499). PyPhi confirms the switch at all 12 roots and the order of the 2of4 and 2of5 roots at all 6 pair comparisons. **Tally: 7 of 8 SUPPORTED (H1, H2, H3, H4, H6, H7, H8), 1 REFUTED (H5, the size of the near-½ limit, not its sign).**

## What was derived (hypotheses.md has the full text)

- **(c1, exact).** ε_∞ is the root of log2(2e) = −G(1 − e), which falls as G rises. So ε_∞(n + 1) < ε_∞(n) ⇔ G_{n+1} > G_n.
- **(c2, small η), symmetric k-of-n.** Dissenting 0 among 1s: G_n ≈ N_{s0}(n) C(n − 1, k − 1) η^{n − k}/(2 ln 2), so the next voter divides G by about η. Dissenting 1 among 0s (k = 2): G_{n+1}/G_n → n N_s(n + 1)/((n − 1) N_s(n)), 3.1515 for s0 = 1 and 1.6 for s0 = 0 from four to five voters.
- **(c3, η → ½).** G_n ≈ (1 − 2η) P_d(n)/ln 2, P_d = number of other-voter patterns in which voter 1 is pivotal. A voter added to the rule lowers ε_∞ iff P_d(n + 1) > P_d(n).
- **(c4).** One sign change over η, raises → lowers, for a dissenting 0 among 1s; always lowers for a dissenting 1 among 0s.

## Test points

19 rules (symmetric 1of2, 1of3, 1of4, 2of4, 1of5, 2of5; weighted n = 3, 4, 5 with f > ½ and no dummy voter, checked in C1). A fresh η grid of 20 values (0.02 … 0.48) none of which was used by #1511, #1518, #1523, #1525 or #1528. 8 pairs 4 → 5 voters. PyPhi: 12 roots × 3 points = 36 cut points, every partition scored (161,226 partitions).

## Results

- **H1 SUPPORTED (corrected n = 2 form).** With the flipped state taken from the dissenter's value, the binomial G_n equals the closed form and #1518's β*/π_y at 1840 of 1840 (rule, η, state, a) combinations, 160 of them 1of2 (max relative difference 3.5e-14). #1528's 16 misses were all 1of2; none remain.
- **H2 SUPPORTED (scan to ½).** At 344 of 344 families the root of A − K is unique and equals ε_∞ within 1e-4 (max difference 9.5e-07); 27 of them have ε_∞ > 0.499 (all at η ≤ 0.18). 4 families with ε_∞ > ½ − 1e-5 were excluded as pre-registered (1of4 at η 0.02: 1; 1of5 at η 0.02: 2; 1of5 at η 0.06: 1). These are fresh points, not the 22 families that #1528 missed.
- **H3 SUPPORTED (c1).** sign(ε_∞(5) − ε_∞(4)) = −sign(G_5 − G_4) at 366 of 366 pair rows (274 skipped because x_d = a or a differs between the members).
- **H4 SUPPORTED (c2).** At η = 0.02 and 0.04, a dissenting 0 among 1s: G_5/G_4 ranges from 0.0204 to 0.1262 at all 16 chain rows (below ½; ε_∞ higher at the next voter). A dissenting 1 among 0s, 2of4 → 2of5: 1.5629 and 1.5310 against the leading-order 1.6 (hub 0), 3.0738 and 2.9977 against 3.1515 (hub 1), all within 25%. 20 of 20 rows.
- **H5 REFUTED (size of the limit; its sign held).** The sign of G_5 − G_4 follows sign(P_d(5) − P_d(4)) at 28 of 28 pair rows (η 0.46 and 0.48). But ln 2·G_n/(1 − 2η) is within 15% of P_d(n) at only **26 of 38** rule rows at η = 0.48. All 12 misses are below P_d: 11 at hub 0 (s0 = 0; deviations −8.5% to −30%: 1of5 0.698 vs 1, 1of4 0.755 vs 1, 1of3 0.817 vs 1, 2of5 3.223 vs 4, w32111q3 6.780 vs 8) and 1 at hub 1 (1of5, 0.844 vs 1). *Cause (post hoc, not tested):* the (1 − 2η) expansion has a correction whose relative size is of the order (1 − 2η)·n/(2^n f_{s0}) (0.2 for 1of5 at hub 0, against the observed −30%), which is large when f_{s0} is small, as for 1of-k at hub 0. Also, **at η = 0.48 only the dissenting 0 among 1s was scored**: for a dissenting 1 among 0s, x_d = a in every row, so no row exists. The pre-registered "both kinds" is therefore not covered near ½.
- **H6 SUPPORTED (c4).** Over the 20 fresh η values sign(G_5 − G_4) has at most one change at all 20 (pair, kind, hub) sequences (14 changes in all), always raises → lowers for a dissenting 0 among 1s. Examples (η rising, − raises, + lowers): 2of4 → 2of5, 0 among 1s, hub 1: `-------------+++++++`; hub 0: `-----------------+++`. 1of4 → 1of5 never changes (P_d is tied, 1 vs 1): all 20 are "raises". A dissenting 1 among 0s lowers at every η where it exists (14 η values; the rest have x_d = a).
- **H7 SUPPORTED (PyPhi at the roots).** At 12 of 12 roots (dissenter = voter 1, others 1e-6) the weakest cut is branch A just below e* and out({1}) just above, both at e*; per-partition φ as derived (max abs error 8.9e-15). The order of the 2of4 and 2of5 roots follows sign(G_5 − G_4) at 6 of 6 comparisons: 2of4 → 2of5, 0 among 1s, hub 0: η 0.42 e* 0.4274 → 0.4285 (raises), η 0.44 0.4378 → 0.4336 (lowers); hub 1: η 0.32 0.3781 → 0.3835 (raises), η 0.34 0.3790 → 0.3780 (lowers); 1 among 0s at η 0.14: hub 0 0.3431 → 0.2770, hub 1 0.1990 → 0.0263 (lowers).
- **H8 SUPPORTED (descriptive).** `sia` equals the list-order scan that stops at the first non-positive partition at 36 of 36 points; it equals the true minimum at **0 of 36**; `sia` − true minimum ranges over [+0.000898, +0.153585]. Not studied.
- **C1, C2 PASS.**

## Disclosures

- No code before the hypotheses commit. One quick run (H5 already refuted there) and one full run; the code was not changed between them.
- **Quick verdict.** The pre-registered quick verdict prints `QUICK FAIL` because H5 is refuted on the quick subset (the same η = 0.48 ratio miss). The CI entry therefore checks every hypothesis line, the exact tally line (`H5 R`) and `QUICK FAIL`, not a pass verdict, so a change in any score breaks CI.
- H5's near-½ coverage gap (no 1-among-0s rows) and the post-hoc cause above come from the printed output and `results.json`, not from a rerun.
- `sia` is reported, not studied. PyPhi was built with a stub `graphillion`. Six voters, dummy tables, f ≤ ½ slopes, the sign change at agreeing states and the hub's next output are not touched.
