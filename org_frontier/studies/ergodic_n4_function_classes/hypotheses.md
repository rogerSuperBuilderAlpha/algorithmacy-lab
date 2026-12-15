# ergodic_n4_function_classes — pre-registered hypotheses

Written and committed before any script for this study exists.

## Why

#1504 found that, within F4, Φ's link to cycles of length ≥ 3 (L3) is +0.0426 [+0.0091, +0.0761] after K, basin entropy H, F9, F11, F12, F14, F2, F3, F7 and all node-level features (model N6). The node bias profile was the largest drop there (+0.0134, interval includes 0).
This study asks whether the **kind of rule each node computes** (its function class) explains any of the remaining link.

**No new PyPhi scoring.** The study reads only the committed CSVs of seeds 71, 89, 107 and 131 (copied unchanged from #1504, md5 checked). Φ, attractor count K and basin entropy H are CSV columns; cycle lengths, F4 and every structural feature are recomputed from each spec by the deterministic transition map and the definitions below.
The environment carries exact IIT 4.0 PyPhi pinned at b78d0e342 and the **stub graphillion (disclosed)**; the gate (two PyPhi calls) is kept as an environment check. Seed-131 completion remains deferred. Work dir /workspace/ergo-r22, single process (--jobs 2 limit respected).

## Data, design and statistic (fixed here; same as #1504)

- Triadic forms (Φ > 1e-6): seeds 71 (877), 89 (2,110), 107 (1,800), 131 (993) = 5,780. L3 = cycles of length ≥ 3.
- Within F4: F4 levels with ≥ 100 forms in the pool; (seed, F4) cells with ≥ 30 forms (13 levels; 11 / 13 / 13 / 11 cells; 799 / 2,029 / 1,730 / 917 forms).
- **Partial correlation per seed:** within every cell rank the variables and controls (average ranks), centre, regress the centred ranks of both variables on the centred ranks of the controls (least squares, cell-specific; rank-deficient control sets handled by the minimum-norm solution), keep residuals;
  the seed's value is the Pearson correlation of the residuals pooled over the seed's cells. Bootstrap: 2,000 within-cell resamples, numpy seed 11, one resample feeding every model and seed (paired); per-seed 95% percentile intervals; SE = bootstrap SD.
  **Meta-analysis:** fixed effects over the four seeds, weights 1/SE², CI = estimate ± 1.959964·SE_meta, Cochran Q (df 3). Paired differences are bootstrapped and meta-analyzed the same way.
- **Baseline N6** (as #1504): B5 + node sensitivity profile (3) + in-degree pattern (4) + out-degree pattern (4) + node bias profile (3) + nodes in mutual pairs (1), where B5 = K + H + F9 + F11 + F12 + F14 + F2 + F3 + F7.

## Function classes (exact definitions)

Each node j has a truth table over its three inputs. An input is **essential** for node j if flipping it changes the output for at least one setting of the other inputs. Let k be the number of essential inputs. The class is decided from the table restricted to its essential inputs; inputs that are not essential do not matter.

- **CONST**: k = 0 (output constant 0 or constant 1).
- **COPY**: k = 1 (output equals the essential input, or its negation).
- For k ≥ 2, let the restricted table have w ones out of 2^k rows.
  - **ANDL** (AND-like): w = 1, i.e. the output is 1 for exactly one combination of the essential inputs (AND of the essential inputs, each possibly negated).
  - **ORL** (OR-like): w = 2^k − 1, i.e. the output is 0 for exactly one combination (OR of the essential inputs, each possibly negated).
  - **XORL** (XOR-like): the output equals the parity of all k essential inputs, or its negation. (k = 2: XOR/XNOR; k = 3: parity of three inputs or its negation; w = 2^(k−1).)
  - **MAJL** (majority-like): k = 3 and, after optionally negating each of the three inputs, the output equals the majority of the three inputs or its negation (the minority function).
  - **OTHER**: any other node with k ≥ 2.
- The classes are checked in the order CONST, COPY, ANDL, ORL, XORL, MAJL, OTHER and are disjoint by construction; this is asserted for every node.
- **Profile of a form:** the counts N_CONST, N_COPY, N_ANDL, N_ORL, N_XORL, N_MAJL, N_OTHER (each 0–4, summing to 4). The **class profile** is the first six counts (the seventh is fixed by the sum).
- **Noise calibration:** 6 independent standard-normal columns drawn once with numpy default_rng(2027) for the pooled 5,780 forms in order (seeds 71, 89, 107, 131; CSV order), travelling with their forms in every resample. Six columns match the six profile controls.

## Models and call rules

Outcome L3, Φ as x.
- **C1** N6 + class profile (6 controls). **C2** N6 + 6 noise columns. **C3** N6 + class profile + 6 noise columns (descriptive).
- Single class counts added to N6: **C4** N_ANDL, **C5** N_ORL, **C6** N_XORL, **C7** N_MAJL, **C8** N_OTHER.
- **C9** B5 + class profile (without the node-level features), to see whether the classes add anything beyond B5.
- Drop vs reference = ρ_reference − ρ_model (paired), reference N6 unless stated. **CARRIES** if the meta drop's lower bound > 0; **RAISES** if its upper bound < 0; otherwise NO_EFFECT.
- **BEYOND_NOISE** (C1): paired ρ_C2 − ρ_C1 has meta lower bound > 0. **Final:** C1 REMAINS if its meta partial's lower bound > 0, otherwise ABSORBED.
- Descriptive within F4 (meta): ρ(Φ, x) and ρ(x, L3) for N_ANDL, N_ORL, N_XORL, N_MAJL, N_OTHER, N_COPY.
- Controls reproduced: M0, M3, M4, B5 per seed as #1504, and N6 meta +0.0426 [+0.0091, +0.0761]; node sensitivities sum to 8·F4; class counts sum to 4 for every form.

## Hypotheses and predicted drops (written before the run)

| ID | Model | Predicted drop vs N6 | Hypothesis |
|---|---|---|---|
| H1 | C1 class profile | +0.006 | call is not CARRIES |
| H2 | C2 6 noise columns | +0.000 | not CARRIES |
| H3 | C1 vs C2 | C1 drop minus noise drop about +0.006 | not BEYOND_NOISE |
| H4 | C4 N_ANDL | +0.002 | not CARRIES |
| H5 | C5 N_ORL | +0.002 | not CARRIES |
| H6 | C6 N_XORL | +0.003 | not CARRIES |
| H7 | C7 N_MAJL | +0.001 | not CARRIES |
| H8 | C8 N_OTHER | +0.003 | not CARRIES |
| H9 | C9 B5 + class profile, drop vs B5 | +0.008 | not CARRIES |
| H10 | C1 final partial | about +0.037 | REMAINS |

## Not done

No new stream, no catalog.json, MAP.md or root README change; no wall-clock timing in the CI-checked output. Fixed-point shares and basins are skipped, and there is no seed-71-specific analysis (another study is calibrating seeds).
