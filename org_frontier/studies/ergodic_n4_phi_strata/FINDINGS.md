# ergodic_n4_phi_strata — findings

**Verdict:** F4 (net sensitivity) keeps its link to the number of cycles when Φ is held exactly fixed, but Φ loses
almost all of its link to cycles when F4 is held fixed. Inside the 8 Φ levels that have at least 100 forms,
the pooled within-level ρ(F4, cycles) is +0.1652 [+0.1202, +0.2100], 82% of the +0.2025 seen on the same
forms without stratifying, and all 8 levels have a positive sign (`SURVIVES`). The same holds for attractor
count (+0.0706 [+0.0246, +0.1172], 59% of the unstratified value, `SURVIVES`) and fails, as predicted, for mean
cycle length (−0.0083 [−0.0596, +0.0441], `ABSORBED`: F4 never predicted it). In the reverse direction, inside
the 10 F4 levels with at least 100 forms, the pooled within-level ρ(Φ, cycles) is +0.0380 [−0.0022, +0.0810], 34%
of the unstratified value on those forms, and its interval includes 0 (`ABSORBED`); Φ still tracks attractor
count (+0.1003 [+0.0607, +0.1404], `SURVIVES`) and mean cycle length (+0.0658 [+0.0210, +0.1114], `SURVIVES`)
at fixed F4. 9 of 10 hypotheses supported (H7 refuted).

Pre-registered strata, statistics and predictions: [`hypotheses.md`](hypotheses.md), commit `b9d0c3ce`, pushed
before any code. Script: [`study.py`](study.py) (commit `4ac63246`). Follows #1464.

## Run

- No new PyPhi scoring. Inputs: `results/seed71_stream.csv` and `results/seed89_stream.csv`, copied unchanged
  from #1464; the 2,987 triadic rows (877 + 2,110) are used. Cycle measures and F4/F9 are computed from each
  form's spec; Φ is the exact PyPhi value in the CSV.
- Environment: PyPhi `1.2.1.dev1470+gb78d0e342` (pinned b78d0e342; used for the gate and 2 spot recomputes).
  **Disclosure:** `graphillion` is a lightweight import stub in this venv (as in earlier runs); no code path
  used here calls it.
- `study.py --quick` runs everything in about 24 s; log in `results/analyze_output.txt`.

## Controls (all PASS)

- Gate: memoryless triadic Φ = 2.000000; sticky dyadic Φ = 0.000000. Spot recompute 2/2.
- 877 + 2,110 = 2,987 triadic forms, no duplicate specs; attractor count and basin entropy recomputed from the
  spec equal the CSV for all 2,987; fixed points + cycles = attractor count for all.
- #1464/#1463 unstratified values reproduced: ρ(F4, cycles) +0.2197, ρ(Φ, cycles) +0.1556, ρ(F4, count)
  +0.1356, ρ(Φ, count) +0.1486, ρ(F4, mean cycle length) +0.0091, ρ(Φ, mean cycle length) +0.0775 (2,382
  cycle-bearing forms), ρ(Φ, F4) +0.5130.

## The strata

The pool has 43 distinct Φ levels; 8 have at least 100 forms (Φ = 0.192645, 0.415037, 0.678072, 0.830075,
1.093109, 1.356144, 1.415037, 1.678072) and cover 2,543 of the 2,987 forms (444 forms in the other 35 levels
are left out). F4 takes 22 distinct values (multiples of 1/8); 10 have at least 100 forms (F4 = 5.000 to
7.250 in steps of 0.25) and cover 2,646 forms (341 left out). All strata also had at least 50 cycle-bearing
forms, so the same strata are used for mean cycle length (2,011 and 2,125 cycle-bearing forms).

## (A) F4 inside Φ levels

Pooled within-level ρ, with the unstratified ρ on the same forms and the survival ratio.

| target | pooled within-level ρ [95%] | unstratified on same forms | ratio | strata with pooled sign | own interval excludes 0 | Cochran Q (df 7) p | call |
|---|---|---|---|---|---|---|---|
| cycles (C1) | +0.1652 [+0.1202, +0.2100] | +0.2025 | 0.816 | 8/8 | 5/8 | 0.1694 | SURVIVES |
| attractor count (K) | +0.0706 [+0.0246, +0.1172] | +0.1203 | 0.587 | 7/8 | 1/8 | 0.8676 | SURVIVES |
| mean cycle length (C3) | −0.0083 [−0.0596, +0.0441] | +0.0101 | n/a | 5/8 | 1/8 | 0.4406 | ABSORBED |

Cycles, level by level (ρ_s, 95%): Φ 0.192645 (n 434) +0.2241 [+0.1352, +0.3121]; 0.415037 (568) +0.1104
[+0.0278, +0.1901]; 0.678072 (167) +0.2965 [+0.1644, +0.4151]; 0.830075 (551) +0.1994 [+0.1190, +0.2778];
1.093109 (332) +0.1618 [+0.0487, +0.2670]; 1.356144 (175) +0.1123 [−0.0315, +0.2537]; 1.415037 (183) +0.1085
[−0.0401, +0.2448]; 1.678072 (133) +0.0243 [−0.1430, +0.2016]. The sign is positive in every level; the
effect is weaker at the three highest-Φ levels, but those intervals are wide and no heterogeneity is
detected (Q p = 0.1694). The ratio for mean cycle length is not reported as a ratio because its unstratified
ρ is about 0.

## (B) Φ inside F4 levels

| target | pooled within-level ρ [95%] | unstratified on same forms | ratio | strata with pooled sign | own interval excludes 0 | Cochran Q (df 9) p | call |
|---|---|---|---|---|---|---|---|
| cycles (C1) | +0.0380 [−0.0022, +0.0810] | +0.1106 | 0.344 | 8/10 | 1/10 | 0.3714 | ABSORBED |
| attractor count (K) | +0.1003 [+0.0607, +0.1404] | +0.1245 | 0.806 | 8/10 | 4/10 | 0.0417 | SURVIVES |
| mean cycle length (C3) | +0.0658 [+0.0210, +0.1114] | +0.0737 | 0.892 | 9/10 | 2/10 | 0.5810 | SURVIVES |

The only heterogeneity signal is for attractor count in the F4 strata (Q p = 0.0417); it is one of six such
tests and is not corrected for that.

## Supplement (descriptive, no hypothesis)

F9 (negative mutual pairs) inside Φ levels for mean cycle length: pooled +0.2033 [+0.1555, +0.2516] against +0.1824
unstratified (ratio 1.115), positive in 8 of 8 levels, 6 of 8 with their own interval above 0, Q p = 0.0526. So
F9's link to cycle length is not Φ's either.

## Hypothesis verdicts

| | statement | result | verdict |
|---|---|---|---|
| H1 | (A) pooled ρ(F4, cycles) lower bound > 0 | +0.1202 | supported |
| H2 | (A) pooled ρ(F4, cycles) ≥ 0.15 | +0.1652 | supported |
| H3 | (A) ≥ 7 of 8 Φ strata positive | 8 of 8 | supported |
| H4 | (A) Cochran p ≥ 0.05 for cycles | 0.1694 | supported |
| H5 | (A) pooled ρ(F4, count) lower bound > 0 | +0.0246 | supported |
| H6 | (A) pooled ρ(F4, mean cycle length) interval includes 0 | [−0.0596, +0.0441] | supported |
| H7 | (B) pooled ρ(Φ, cycles) lower bound > 0 | −0.0022 | **refuted** |
| H8 | (B) pooled ρ(Φ, cycles) ≤ 0.104 | +0.0380 | supported |
| H9 | (B) pooled ρ(Φ, mean cycle length) lower bound > 0 | +0.0210 | supported |
| H10 | (B) pooled ρ(Φ, count) lower bound > 0 | +0.0607 | supported |

Predicted vs observed points: (A) cycles 0.19 → 0.1652; count 0.12 → 0.0706 (at the bottom of the predicted
interval); mean cycle length 0.00 → −0.0083; (B) cycles 0.05 → 0.0380; count 0.09 → 0.1003; mean cycle
length 0.08 → 0.0658. Every point estimate fell inside its predicted interval; the one wrong call was H7, where
the observed interval reaches just below zero (−0.0022).

## What this means

1. **F4's link to cycles is not a stand-in for Φ.** Holding Φ exactly fixed removes only about a fifth of it,
   and the sign is the same in all 8 Φ levels. Rules that are more sensitive, meaning a flip of one input
   changes the output more often, give forms with more cycles whatever their Φ.
2. **Φ's link to cycles is mostly F4 in disguise.** At a fixed F4 the link falls to +0.0380 and its interval
   reaches 0. It is borderline, not proven zero: the lower end is −0.0022.
3. **Φ is not empty at fixed F4.** It keeps a modest, clearly positive link to attractor count (+0.1003) and to
   mean cycle length (+0.0658), the latter being a quantity F4 itself does not predict. What Φ carries about
   cycle length is not explained by sensitivity.
4. Limits: strata are only the common levels (85% and 89% of forms); 22 F4 levels and 43 Φ levels exist.
   Stratified ρ pools many modest per-level ρ (most levels' own intervals include 0 for counts). Association,
   not mechanism; four-node memoryless forms only.

## Reproduce

```
python org_frontier/studies/ergodic_n4_phi_strata/study.py --quick
```
