# ergodic_n4_dummy_ladder — findings

**Status: RUN.** No new PyPhi scoring. Inputs: the committed CSVs of seeds 71, 89, 107 and 131 (5,780 triadic forms), copied unchanged from #1548. Hypotheses, controls and call rules: [hypotheses.md](hypotheses.md), committed before any code. Numbers come from `results/analyze_output.txt` (`--quick`, which runs the gate, controls and all analyses; no timing printed; 2 worker processes for the bootstrap).
Design and statistic as #1548 (within-F4 partial ρ, 13 F4 levels, 2,000 within-cell resamples, numpy seed 11, fixed-effects meta over the four seeds). All intervals are 95%.

## Question

#1548: exact-length dummies (K3) leave +0.0413 of the within-F4 Φ–L3 partial, the continuous MAXLEN control (X1) leaves +0.0104, although the dummies contain the continuous rank. Is that because the dummies have many columns (11), because of the few forms with very long attractors, or because of which lengths are split?

## Controls (all PASS)

Gate; CSV counts; attractor recomputation checks; no duplicate specs; per-seed M0, M3, M4, B5 reproduced; meta P1 +0.0458 [+0.0087, +0.0828], X1 +0.0104, K3 +0.0413 and K6 +0.0248 reproduced; the C2 column equals the indicator L3 ≥ 1 for all 5,780 forms; 47 forms have MAXLEN ≥ 9.

## Results (meta partial ρ(Φ, L3), 95% interval)

| Columns | Real bins of MAXLEN | Placebo bins (W0) | Noise bins (permuted labels) |
|---|---|---|---|
| 1 (C2: L3 ≥ 1) | +0.0357 [−0.0026, +0.0741] | +0.0268 [−0.0112, +0.0648] | +0.0467 [+0.0095, +0.0838] |
| 2 (C3) | +0.0386 [−0.0000, +0.0773] | +0.0269 [−0.0116, +0.0655] | not run |
| 3 (C4) | +0.0381 [−0.0011, +0.0772] | +0.0262 [−0.0128, +0.0651] | not run |
| 5 (C6) | +0.0433 [+0.0034, +0.0831] | +0.0216 [−0.0183, +0.0616] | +0.0409 [+0.0021, +0.0797] |
| 11 (C12) | +0.0413 [+0.0013, +0.0814] (K3) | +0.0248 [−0.0158, +0.0654] (K6) | +0.0504 [+0.0107, +0.0900] |

Reference: P1 +0.0458 [+0.0087, +0.0828]; X1 (continuous MAXLEN) +0.0104 [−0.0275, +0.0483].
Rare lengths: LP (lengths 2 to 8 and one indicator for ≥ 9, 8 columns) +0.0415 [+0.0014, +0.0815]. Without the 47 forms of MAXLEN ≥ 9: P1D +0.0427, X1D +0.0136, K3D +0.0417.

Paired differences:

| Comparison | Meta difference |
|---|---|
| K3 − X1 (the gap of #1548) | +0.0289 [−0.0129, +0.0707] |
| K3D − X1D (gap without the 47 forms) | +0.0261 [−0.0159, +0.0681] |
| R2 − X1 (one L3 ≥ 1 column versus the continuous rank) | +0.0251 [−0.0137, +0.0639] |
| R6 − R2 | +0.0067 [−0.0047, +0.0181] |
| R4 − R2 | +0.0027 [−0.0042, +0.0096] |
| K3 − NZ12 | −0.0100 [−0.0596, +0.0396] |
| K3 − K6 | +0.0147 [−0.0403, +0.0697] |
| NZ12 − P1 | +0.0030 [−0.0110, +0.0170] |
| LP − K3 | −0.0000 [−0.0000, +0.0000] |
| P1D − P1 | −0.0021 [−0.0051, +0.0008] |

(The printed "gap K3 − X1 +0.0309" is the difference of the two meta values; the paired meta difference above, +0.0289, is the one with an interval.)

**Reading.**
- **Column count does not explain it.** Noise dummies with the same bin sizes (1, 5 and 11 columns) leave +0.0467, +0.0409 and +0.0504, all within 0.010 of P1 (+0.0458). Many columns by themselves do not lower the link, and they do not raise it.
- **One column is enough.** Real bins already leave +0.0357 with a single column (MAXLEN ≥ 3, which is exactly L3 ≥ 1), and the value stays between +0.0357 and +0.0433 as columns are added. No binned version falls to the continuous value of +0.0104; the lowest real set (C2) is +0.0251 above X1 (interval includes 0).
- **The longest attractors are not the cause.** Pooling lengths ≥ 9 into one column leaves K3 unchanged (+0.0415 against +0.0413; paired difference LP − K3 −0.0000), and removing those 47 forms leaves the gap at +0.0261 (against +0.0289).
- **Placebo bins sit below real bins** in all four schemes with at least 2 columns (and in C2), by 0.009 to 0.022: bins cut from L3 plus noise remove a little more of the link than bins of the real MAXLEN.
- **What is left.** The one-column step in the MAXLEN rank at length 3 leaves more of the link than the one-column linear trend. So the difference between the two controls is the shape of the adjustment (a step at the cycle/no-cycle boundary against a straight line over the length rank), not the number of columns or the rare lengths. This study did not test the shape directly, and no paired difference between a binned set and X1 has an interval that excludes 0.

## Hypotheses

H1 TRUE (C2 column equals L3 ≥ 1 for all forms); H2 TRUE (NZ2 +0.0467, NZ6 +0.0409, NZ12 +0.0504, each within 0.010 of P1 +0.0458); H3 **FALSE** (R6 is within 0.015 of K3 (+0.0433 against +0.0413), but R2 is +0.0251 above X1, not within 0.015: the predicted "one column behaves like the continuous control" fails); H4 TRUE (placebo below real in 4 of 4 schemes C3, C4, C6, C12); H5 TRUE (LP +0.0415 against K3 +0.0413, difference 0.0002, below 0.005); H6 TRUE (gap +0.0309 with, +0.0281 without the 47 forms, difference 0.0028, below 0.010; as meta values); H7 TRUE (|P1D − P1| = 0.0031, below 0.005; as meta values: +0.0427 against +0.0458). **6 of 7 true.**

## Deviations

None in the design. The smoke test of the script (20 resamples, not recorded) was run once to check the code; the recorded run used the specified 2,000. The per-seed values of every control were reproduced exactly.

## Caveats

Four random-form streams, four-node 3-input family only. No binned set differs from the continuous control with an interval that excludes 0; the gap is a point difference of about +0.025 to +0.029. The C2 column is a function of the outcome (L3 ≥ 1), so a control that is partly the outcome's own zero/non-zero split can be expected to behave differently from a trend; this is a property of the control, not a causal finding. Partial correlations, not causal paths. Fixed-point shares, basins, transient length, seed-71-specific analysis and seed 137 were not used.
PyPhi: exact IIT 4.0, pinned at b78d0e342, `/workspace/obgs-venv/bin/python`; the environment uses a stub `graphillion` (disclosed; it does not affect any Φ value). No new PyPhi scoring; no wall-clock timing printed.
