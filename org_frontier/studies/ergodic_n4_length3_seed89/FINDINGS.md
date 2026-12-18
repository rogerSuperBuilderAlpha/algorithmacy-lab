# ergodic_n4_length3_seed89 — findings

**Status: RUN.** No new PyPhi scoring. Inputs: the committed CSVs of seeds 71, 89, 107 and 131 (5,780 triadic forms), copied unchanged from #1479.
Hypotheses: [`hypotheses.md`](hypotheses.md), committed before any code. Numbers come from `results/analyze_output.txt` (`--quick`, about a minute;
no timing is printed).

## Controls (all PASS)

Gate; CSV counts (877 / 2,110 / 1,800 / 993); attractor count and basin entropy recomputed from spec equal the CSV, count − cycles = fixed points and
P2 + L3 = cycles for all 5,780 forms; no duplicate specs across the seeds; #1479's per-seed within-F4 ρ(Φ, cycles) reproduced (71 +0.0865, 89 +0.0229,
107 +0.0616, 131 +0.1148). Design: 13 F4 levels with ≥ 100 forms in the four-seed pool; (seed, F4) cells with ≥ 30 forms: seed 71, 11 cells / 799 forms;
89, 13 / 2,029; 107, 13 / 1,730; 131, 11 / 917.

## Per-seed within-F4 links (95% bootstrap intervals, 2,000 within-cell resamples, numpy seed 11)

| Seed | ρ(Φ, all cycles) | ρ(Φ, length-2 cycles) | ρ(Φ, length ≥ 3 cycles) | Split S = length ≥ 3 − length 2 |
|---|---|---|---|---|
| 71 | +0.0865 [+0.0059, +0.1676] | −0.0182 [−0.0977, +0.0603] | +0.1070 [+0.0263, +0.1816] | +0.1252 [−0.0060, +0.2563] |
| 89 | +0.0229 [−0.0272, +0.0704] | −0.0369 [−0.0838, +0.0100] | +0.0559 [+0.0059, +0.1038] | +0.0928 [+0.0087, +0.1716] |
| 107 | +0.0616 [+0.0053, +0.1149] | −0.0177 [−0.0723, +0.0360] | +0.0833 [+0.0296, +0.1343] | +0.1011 [+0.0113, +0.1913] |
| 131 | +0.1148 [+0.0389, +0.1869] | +0.0594 [−0.0103, +0.1322] | +0.0617 [−0.0104, +0.1316] | +0.0023 [−0.1221, +0.1148] |
| Others (71+107+131 pooled cells) | +0.0709 | −0.0075 | +0.0826 | |

## Is seed 89 lower beyond chance? (gap D = others − seed 89; one-sided permutation of seed labels, 2,000 permutations)

| Outcome | D | 95% bootstrap interval | Permutations ≥ observed | p | Call |
|---|---|---|---|---|---|
| T1 length ≥ 3 cycles | +0.0268 | [−0.0410, +0.0917] | 418 | 0.2094 | NOT_DETECTED |
| T2 length-2 cycles | +0.0294 | [−0.0365, +0.0939] | 379 | 0.1899 | NOT_DETECTED |
| T0 all cycles (reference) | +0.0480 | [−0.0197, +0.1128] | 151 | 0.0760 | NOT_DETECTED |
| T3 E = D(length ≥ 3) − D(length 2) | −0.0026 | [−0.1122, +0.1057] | 1,040 | 0.5202 | NOT_SPECIFIC |

**Reading.** Seed 89's lower link is not specific to cycles of length ≥ 3. Against the three other seeds the length-≥3 gap is only +0.027 (p = 0.21) and
the length-2 gap is +0.029 (p = 0.19); they are the same size (E ≈ 0). The earlier impression from #1479 that most of the gap sat in length ≥ 3 came from
comparing seed 89 with seeds 71 and 107 only (+0.039 vs +0.019); adding seed 131, whose length-2 link is positive, removes it. With all four seeds the
gap for all cycles is +0.048 (p = 0.076), still above the 0.05 line and not split by cycle length.

## Heterogeneity and the length-2 versus length-≥3 split

- **Heterogeneity across the four seeds (Cochran Q, df 3):** length ≥ 3: Q = 1.415, p = 0.7019, HOMOGENEOUS; length 2: Q = 4.916, p = 0.1781, HOMOGENEOUS.
- **Does the split replicate?** S = +0.1252, +0.0928, +0.1011 and +0.0023 for seeds 71, 89, 107, 131: positive in all four. Fixed-effects meta
  S = **+0.0841 [+0.0341, +0.1341]**, Cochran Q = 2.411, p = 0.4915 → **REPLICATES** by the pre-registered rule. **Caveat:** seed 131's S is +0.0023 with an
  interval of [−0.1221, +0.1148]; it passes only because it is above 0, and the call rests mostly on seeds 71, 89 and 107.
- **Length ≥ 3 link overall (fixed-effects meta):** **+0.0732 [+0.0431, +0.1033]**, POSITIVE. Length-2 link: −0.0119 [−0.0415, +0.0176], includes 0.

So Φ's within-F4 link to cycles runs through cycles of length ≥ 3; for length-2 cycles it is about zero.

## Hypotheses

H1 TRUE (p = 0.21); H2 TRUE (p = 0.19); H3 FALSE (D_L3 +0.0268 is not larger than D_P2 +0.0294); H4 TRUE; H5 TRUE (Q p = 0.70); H6 TRUE; H7 TRUE.
**6 of 7 true.** Predictions that missed: D_L3 predicted +0.045 (got +0.027), permutation p predicted about 0.08 (got 0.21); E predicted +0.025 (got −0.003).

## Caveats

Four random-form streams, four-node 3-input family only; seed 131 is short of its 1,500 target. The permutation test is one-sided (seed 89 lower) as
pre-registered. PyPhi: exact IIT 4.0, pinned at commit b78d0e342, run with /workspace/obgs-venv/bin/python. **Disclosure:** the environment uses a stub `graphillion` module (PyPhi imports it but the code paths used here never call it); it does not affect any Φ value. **No new PyPhi scoring:** Φ is read from the committed CSVs; only the gate (two PyPhi calls) runs. Attractors, cycle lengths and F4 are recomputed from each spec by the deterministic transition map.
