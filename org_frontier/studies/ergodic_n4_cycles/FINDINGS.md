# ergodic_n4_cycles — findings

**Verdict:** Φ's link to attractor count comes **partly from cycles** (`LINK_PARTLY_FROM_CYCLES`): controlling for the
number of cycles cuts ρ(Φ, count) from +0.1486 to +0.0913 [+0.0561, +0.1265] (38.6% removed [27.5%, 53.4%]),
and for basin entropy from +0.1017 to +0.0288 [−0.0079, +0.0648], where it is fully absorbed. Φ tracks the
number of cycles (ρ +0.1556), but that is no better than the best rule feature set: net sensitivity beats it
(Δ_E −0.0641 [−0.0980, −0.0297]); feedback features alone tie (`TIE_UNRESOLVED`). Φ does **not** track the share
of basin entropy held by cycles (ρ −0.0014). 8 of 11 hypotheses supported (H4, H7, H9 refuted; H7 was predicted
to fail).

Pre-registered measures, statistics and predictions: [`hypotheses.md`](hypotheses.md), commit `b540523b`, pushed
before any code. Script: `study.py` (commit `71976763`; a later commit changes only the CSV-entropy comparison
in the recompute control from string equality, which failed on "-0.000000" vs "0.000000", to a 5e-7
tolerance; all results are from that final version). Follows #1463.

## Run

- No new PyPhi scoring. Inputs: `results/seed71_stream.csv` and `results/seed89_stream.csv`, copied unchanged
  from #1463; the 2,987 triadic rows (877 + 2,110) are used. Cycle measures and loop features are computed
  from each form's spec with `find_attractors`.
- Environment: PyPhi `1.2.1.dev1470+gb78d0e342` (pinned b78d0e342; used for the gate and 2 spot recomputes).
  **Disclosure:** `graphillion` is a lightweight import stub in this venv (as in earlier runs); no code path
  used here calls it.
- `study.py --quick` runs everything in about 17 s; log in `results/analyze_output.txt`.

## Controls (all PASS)

- Gate: memoryless triadic Φ = 2.000000; sticky dyadic Φ = 0.000000. Spot recompute 2/2.
- 877 + 2,110 = 2,987 triadic forms, no duplicate specs; attractor count and basin entropy recomputed from the
  spec equal the CSV for all 2,987; fixed points + cycles = attractor count for all 2,987.
- #1463 reproduced: ρ(Φ, entropy) 0.1017, ρ(Φ, count) 0.1486, ρ(Φ, F6) 0.0282, ρ(F9, F6) −0.1667, partial
  ρ(Φ, count | F6) 0.1840, partial ρ(Φ, entropy | F6) 0.1060.
- No feature was degenerate.

## The pool

Cycles (attractors of length ≥ 2) per form: 0 in 605 forms, 1 in 1,891, 2 in 454, 3 in 36, 4 in 1. 2,382 forms
have a cycle (mean cycle length 3.57 among them); 1,927 forms have basin entropy > 0. ρ(fixed points, cycles) =
−0.2898.

## (1) Φ against the cycle measures

95% intervals: 2,000 bootstrap resamples (numpy seed 11) of the forms in each set.

| Measure | set (n) | ρ(Φ, measure) |
|---|---|---|
| C1 n_cycles | all (2,987) | **+0.1556 [+0.1214, +0.1902]** |
| F6 n_fixed_points (reference) | all (2,987) | +0.0282 [−0.0080, +0.0627] |
| C1 − F6 (paired) | all | **+0.1274 [+0.0730, +0.1832]** |
| C3 mean_cycle_length | cycle-bearing (2,382) | **+0.0775 [+0.0380, +0.1168]** |
| C2 cycle_entropy_share | entropy > 0 (1,927) | **−0.0014 [−0.0427, +0.0437]** |
| C4 cycle_basin_mass (supplement) | all | +0.1086 [+0.0734, +0.1441] |

Partials among Φ, C1 and F6: partial ρ(Φ, C1 | F6) = +0.1712 [+0.1361, +0.2056]; partial ρ(Φ, F6 | C1) =
+0.0775 [+0.0406, +0.1135].

## (2) Do cycles carry Φ's link to count and entropy?

| Outcome M | ρ(Φ, M) | ρ(C1, M) | partial ρ(Φ, M \| C1) | share removed = 1 − partial/raw | (for reference) partial ρ(Φ, M \| F6) |
|---|---|---|---|---|---|
| attractor count | +0.1486 [+0.1125, +0.1836] | +0.4327 | **+0.0913 [+0.0561, +0.1265]** | **0.3858 [0.2752, 0.5336]** | +0.1840 [+0.1497, +0.2176] |
| basin entropy | +0.1017 [+0.0644, +0.1369] | +0.4946 | **+0.0288 [−0.0079, +0.0648]** | **0.7166 [0.4966, 1.1177]** | +0.1060 [+0.0701, +0.1399] |

## (3) Do F9 or longer negative loops predict cycles better than Φ?

Δ = ρ(Φ, T) − max|ρ(F, T)| (positive = Φ better); best feature re-selected inside each resample. FB = {F9, F11,
F12, F13, F14}; E = all 11 features.

| Target | ρ(Φ, T) | best in FB (|ρ|) | Δ_FB | best in E (|ρ|) | Δ_E |
|---|---|---|---|---|---|
| C1 n_cycles | +0.1556 | F14 positive loops (0.1301 [0.1012, 0.1683]; chosen in 74.0%) | +0.0255 [−0.0192, +0.0632] | **F4 net sensitivity (0.2197 [0.1870, 0.2525]; 99.8%)** | **−0.0641 [−0.0980, −0.0297]** |
| C3 mean_cycle_length | +0.0775 | **F9 (0.1737 [0.1367, 0.2099]; 98.8%)** | **−0.0962 [−0.1552, −0.0351]** | F9 (same) | −0.0962 [−0.1552, −0.0351] |
| C2 cycle_entropy_share | −0.0014 | F12 (0.0525 [0.0311, 0.1049]; 36.1%) | −0.0540 [−0.1197, −0.0148] | F4 (0.1073 [0.0686, 0.1494]; 82.9%) | −0.1088 [−0.1558, −0.0667] |

Per-feature ρ with C1: F2 −0.1742, F3 −0.1695, F4 +0.2197, F7 −0.1518, F8 +0.0612, F9 −0.0659,
F10 +0.0007, F11 −0.1083, F12 −0.1158, F13 −0.0993, F14 −0.1301. Per-feature ρ with C3: F9 +0.1737,
F13 +0.1116, F14 −0.0993, F3 −0.0695, others near 0.
Does Φ add beyond the features? partial ρ(Φ, C1 | best of FB) = +0.1338 [+0.0994, +0.1682]; partial
ρ(Φ, C1 | all features except F13) = +0.0266 [−0.0092, +0.0634]; for C3 the values are +0.1108
[+0.0684, +0.1491] and +0.0633 [+0.0226, +0.1030]; for C2 they are −0.0087 [−0.0547, +0.0315] and −0.0731
[−0.1183, −0.0270].

## (4) Follow-up: do longer loops predict fixed points better than F9?

F9 (negative two-way pairs) has ρ −0.1667 with fixed points (|ρ| 0.1667). The best longer-loop feature is F14
positive loops (ρ +0.1448 [+0.1152, +0.1794] absolute). Δ_long = |ρ(best long)| − |ρ(F9)| = −0.0219
[−0.0699, +0.0298]: no improvement. F11 −0.0065, F12 +0.0069, F13 −0.0910.

## Hypothesis verdicts

| | Hypothesis | Result | Verdict |
|---|---|---|---|
| H1 | ρ(Φ, C1) lower bound > 0 | +0.1556, lower +0.1214 | SUPPORTED |
| H2 | ρ(Φ, C1) − ρ(Φ, F6) lower bound > 0 | +0.1274, lower +0.0730 | SUPPORTED |
| H3 | ρ(Φ, C3) lower bound > 0 | +0.0775, lower +0.0380 | SUPPORTED |
| H4 | ρ(Φ, C2) lower bound > 0 | −0.0014, lower −0.0427 | REFUTED |
| H5 | share removed for count in [0.30, 0.70] | 0.3858 | SUPPORTED |
| H6 | partial ρ(Φ, count \| C1) lower bound > 0 | +0.0913, lower +0.0561 | SUPPORTED |
| H7 | Δ_FB (C1) upper bound < 0 | +0.0255 [−0.0192, +0.0632] | REFUTED (predicted to fail) |
| H8 | Δ_E (C1) upper bound < 0 | −0.0641 [−0.0980, −0.0297] | SUPPORTED |
| H9 | best FB feature for C1 is F11, F12 or F13 | F14 | REFUTED |
| H10 | Δ_long interval includes 0 | −0.0219 [−0.0699, +0.0298] | SUPPORTED |
| H11 | partial ρ(Φ, C1 \| best of FB) lower bound > 0 | +0.1338, lower +0.0994 | SUPPORTED |

Prediction: 9 of 11 correct (wrong on H4 and H9). Predicted ρ(Φ, C1) 0.15 (actual 0.1556); predicted partial
ρ(Φ, count | C1) 0.07 (actual 0.0913); predicted share removed 0.50 (actual 0.386); predicted ρ(Φ, C2) 0.10
(actual −0.0014); predicted best FB feature a negative loop (actual F14, positive loops).

## What this means

1. **Cycles carry about 40% of Φ's link to attractor count and almost all of its link to basin entropy;**
   the rest of the count link remains (0.09). Φ is tied to the number of cycles (0.16), not to fixed points (0.03).
2. **Φ is not special for cycles.** Rule-level net sensitivity predicts the number of cycles better (0.22 vs
   0.16), and once all features are held fixed Φ's link to cycles disappears (+0.0266, interval includes 0).
3. **Negative loops do not predict the number of cycles the textbook way.** They correlate weakly and
   negatively with it (F13 −0.10), but they do predict cycle *length* (F9 +0.17): more negative two-way pairs
   means longer cycles among the forms that have one. Positive loops go with fewer cycles (F14 −0.13) and
   with more fixed points (+0.14).
4. **Longer loops add nothing for fixed points over F9** among negative loops (F11, F12, F13 are all weaker).
5. Φ has no link to the share of basin entropy held by cycles (−0.0014), so the "entropy link" in 1 runs
   through how many cycles a form has, not how the basins are split between cycles and fixed points.
6. Caveats: C2 and C3 are conditional (n = 1,927 and 2,382); the share-removed interval for entropy runs past 1;
   only loops of length ≤ 4 and static edge signs were used.

## Reproduce

```
python org_frontier/studies/ergodic_n4_cycles/study.py --quick
```
