# ergodic_n4_node_structure — pre-registered hypotheses

Written and committed before any script for this study exists.

## Why

#1496 found that, within F4, Φ's link to cycles of length ≥ 3 (L3) is +0.0536 [+0.0219, +0.0852] after K, basin entropy H, F9, F11, F12, F14, F2, F3 and F7 (model B5). Negative 3- and 4-loops did not carry it; they raised it.
This study asks whether **node-level structure** (how sensitive each node is, how many inputs each node uses and how many nodes read it, how biased each node's truth table is, which nodes sit in mutual pairs)
carries any of the remaining link.

**No new PyPhi scoring.** The study reads only the committed CSVs of seeds 71, 89, 107 and 131 (copied unchanged from #1496, md5 checked). Φ, attractor count K and basin entropy H are CSV columns;
cycle lengths, fixed points F6, F4 and every structural feature are recomputed from each spec by the deterministic transition map and the definitions below. The environment carries exact IIT 4.0 PyPhi pinned at b78d0e342
and the **stub graphillion (disclosed)**; the gate (two PyPhi calls) is kept as an environment check. Seed-131 completion remains deferred. Work dir /workspace/ergo-r21, single process (--jobs 2 limit respected).

## Data, design and statistic (fixed here; same as #1496)

- Triadic forms (Φ > 1e-6): seeds 71 (877), 89 (2,110), 107 (1,800), 131 (993) = 5,780. L3 = cycles of length ≥ 3.
- Within F4: F4 levels with ≥ 100 forms in the pool; (seed, F4) cells with ≥ 30 forms (13 levels; 11 / 13 / 13 / 11 cells; 799 / 2,029 / 1,730 / 917 forms).
- **Partial correlation per seed:** within every cell rank the variables and controls (average ranks), centre, regress the centred ranks of both variables on the centred ranks of the controls (least squares, cell-specific; rank-deficient control sets
  are handled by the minimum-norm solution), keep residuals; the seed's value is the Pearson correlation of the residuals pooled over the seed's cells. Bootstrap: 2,000 within-cell resamples, numpy seed 11, one resample feeding every model and seed (paired);
  per-seed 95% percentile intervals; SE = bootstrap SD. **Meta-analysis:** fixed effects over the four seeds, weights 1/SE², CI = estimate ± 1.959964·SE_meta, Cochran Q (df 3). Paired differences are bootstrapped and meta-analyzed the same way.
- **Baseline B5** (as #1496): K + H + F9 + F11 + F12 + F14 + F2 + F3 + F7, outcome L3.

## Node-level features (all recomputed from the spec)

Node j has a three-input truth table. An input is **essential** for node j if flipping it changes the output for at least one setting of the other inputs. Four nodes, so each node has three possible inputs.

- **Node sensitivity** s_j = number of (setting, input) pairs where flipping that input changes node j's output (integer, 0–24; equals 8 × the usual average sensitivity). F4 (as integer 8·F4) = Σ s_j. Sorted descending: s(1) ≥ s(2) ≥ s(3) ≥ s(4).
  **SENS** = (s(1), s(2), s(3)) (s(4) is fixed by F4 inside a cell). **SMAX** = s(1).
- **In-degree** d_j = number of essential inputs of node j. **IN** = the four in-degrees sorted descending. **NIN3** = number of nodes with d_j = 3.
- **Out-degree** o_i = number of nodes for which node i is an essential input. **OUT** = the four out-degrees sorted descending. **NOUT0** = number of unread nodes (o_i = 0). (Σ d = Σ o, so IN and OUT are partly redundant by design.)
- **Node bias** b_j = |ones_j − 4|, where ones_j is the count of 1s in node j's truth table. **BIAS** = (b(1), b(2), b(3)) sorted descending. (F3 = Σ b_j is already in B5.)
- **NMP** = number of nodes that belong to at least one mutual pair (both directions essential, any sign).
- **NOISE15** = 15 independent standard-normal columns drawn once with numpy default_rng(2026) for the pooled 5,780 forms in order (seeds 71, 89, 107, 131; CSV order), travelling with their forms in every resample. It calibrates how much any 15 added controls move the partial in cells this small.

## Models and call rules

Outcome L3, Φ as x, controls = B5 plus: **N1** SENS (3); **N2** IN (4); **N3** OUT (4); **N4** BIAS (3); **N5** NMP (1); **N6** all five groups (15 controls); **N7** NOISE15 (15 controls);
single scalars **S1** SMAX, **S2** NIN3, **S3** NOUT0. Drop = ρ_B5 − ρ_model (paired). **CARRIES** if the meta drop's lower bound > 0; **RAISES** if its upper bound < 0 (the link gets larger); otherwise NO_EFFECT.
**BEYOND_NOISE** (N6 only): paired ρ_N7 − ρ_N6 has meta lower bound > 0. **Final:** N6 REMAINS if its meta partial's lower bound > 0, otherwise ABSORBED.
Descriptive within F4 (meta): ρ(Φ, x) and ρ(x, L3) for SMAX, NIN3, NOUT0, NMP.
Controls reproduced: M0, M3, M4 per seed as #1491, and B5 per seed from #1496 (+0.0942, +0.0448, +0.0490, +0.0490; meta +0.0536).

## Hypotheses and predicted drops (written before the run)

| ID | Model | Predicted drop vs B5 | Hypothesis |
|---|---|---|---|
| H1 | N1 SENS | +0.004 | call is not CARRIES |
| H2 | N2 IN | +0.003 | call is not CARRIES |
| H3 | N3 OUT | +0.002 | call is not CARRIES |
| H4 | N4 BIAS | +0.002 | call is not CARRIES |
| H5 | N5 NMP | +0.001 | call is not CARRIES |
| H6 | N6 all node features | +0.010 | CARRIES |
| H7 | N7 NOISE15 | +0.006 | CARRIES (small-cell overfitting alone moves the partial) |
| H8 | N6 vs N7 | N6 drop minus noise drop about +0.004 | not BEYOND_NOISE |
| H9 | N6 final partial | about +0.044 | REMAINS |
| H10 | S1, S2, S3 | about +0.001 each | none CARRIES |

## Controls (fixed here)

Gate; CSV counts (877 / 2,110 / 1,800 / 993); attractor count and basin entropy recomputed from spec equal the CSV; P2 + L3 = C1; Σ node sensitivities = 8·F4 and Σ in-degrees = Σ out-degrees for every form; no duplicate specs;
M0, M3, M4 and B5 reproduced per seed. Interpretation caveat as before: partial correlations, not causal paths; K counts attractors including the long cycles.

## Not done

No new stream, no catalog.json, MAP.md or root README change; no wall-clock timing in the CI-checked output. A parallel study decomposes seed 71's F4 × fixed-point structure, so fixed-point shares and basins are not tested here.

## Amendment 1 (written after the first run crashed, before any result was seen)

The first run stopped with a division by zero before printing any model result. A diagnostic count of the node features over the 5,780 forms (no correlations computed) showed that **NOUT0 is 0 for every form**:
every triadic form has all four nodes read by some other node, so the scalar S3 and its descriptive correlations D5 and D6 are **not testable and are dropped**. H10 is therefore evaluated on S1 and S2 only
("neither S1 nor S2 is CARRIES"). The same count showed that NMP equals 4 in 5,745 of 5,780 forms and the largest in-degree equals 3 in 5,779, so NMP and IN carry almost no variation; their calls are still reported as
registered. If a variable that is used as x or y of a descriptive model (D-models) is constant in one seed, that seed is left out of that model's meta and the exclusion is printed. Nothing else changes.
