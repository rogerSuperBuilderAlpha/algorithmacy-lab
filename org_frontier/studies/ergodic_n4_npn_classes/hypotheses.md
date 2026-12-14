# ergodic_n4_npn_classes — pre-registered hypotheses

Written and committed before any script for this study exists.

## Why

#1508 sorted each node's rule into CONST, COPY, AND-like, OR-like, XOR-like, majority-like or OTHER, and the class profile removed only +0.0022 [−0.0066, +0.0109] of the remaining within-F4 link between Φ and cycles of length ≥ 3.
OTHER held 77% of nodes (17,840 of 23,120). This study splits OTHER (and the other classes) by the **full NPN class** and asks whether the finer profile explains the remaining +0.0405.

**No new PyPhi scoring.** The study reads only the committed CSVs of seeds 71, 89, 107 and 131 (copied unchanged from #1508, md5 checked). Φ, attractor count K and basin entropy H are CSV columns; cycle lengths, F4 and every structural feature are recomputed from each spec.
The environment carries exact IIT 4.0 PyPhi pinned at b78d0e342 and the **stub graphillion (disclosed)**; the gate (two PyPhi calls) is kept as an environment check. Work dir /workspace/ergo-r23, single process (--jobs 2 limit respected).

## Data, design and statistic (fixed here; same as #1508)

- Triadic forms (Φ > 1e-6): seeds 71 (877), 89 (2,110), 107 (1,800), 131 (993) = 5,780. L3 = cycles of length ≥ 3.
- Within F4: F4 levels with ≥ 100 forms in the pool; (seed, F4) cells with ≥ 30 forms (13 levels; 11 / 13 / 13 / 11 cells; 799 / 2,029 / 1,730 / 917 forms).
- **Partial correlation per seed:** within every cell rank the variables and controls (average ranks), centre, regress the centred ranks of both variables on the centred ranks of the controls (least squares, cell-specific; rank-deficient control sets handled by the minimum-norm solution), keep residuals;
  the seed's value is the Pearson correlation of the residuals pooled over the seed's cells. Bootstrap: 2,000 within-cell resamples, numpy seed 11, one resample feeding every model and seed (paired); per-seed 95% percentile intervals; SE = bootstrap SD.
  **Meta-analysis:** fixed effects over the four seeds, weights 1/SE², CI = estimate ± 1.959964·SE_meta, Cochran Q (df 3). Paired differences are bootstrapped and meta-analyzed the same way.
- **Baseline C1** (as #1508): N6 + coarse class profile (N_CONST, N_COPY, N_ANDL, N_ORL, N_XORL, N_MAJL), where N6 = B5 + 15 node-level controls and B5 = K + H + F9 + F11 + F12 + F14 + F2 + F3 + F7. Meta C1 +0.0405 [+0.0061, +0.0749].

## NPN classes (exact definition)

Each node has a three-input truth table. An input is **essential** if flipping it changes the output for at least one setting of the other inputs. Let k be the number of essential inputs.
The node's rule restricted to its k essential inputs is a Boolean function of k variables (2^k rows). Two such functions are **NPN-equivalent** if one is obtained from the other by permuting the k inputs, negating any of the k inputs, and optionally negating the output.
The **NPN class** of a node is the canonical representative of its equivalence class: among all functions obtained by those operations, the one whose truth-table integer (bit y of the integer = output at input pattern y, with the essential inputs numbered in increasing node order) is smallest; the class is labelled by the pair (k, representative).
There are 14 NPN classes over all 256 tables. A diagnostic count of nodes per class over the 5,780 triadic forms (no correlation computed) found 13 classes present; the constant class (0, 0) does not occur:
(1,1) COPY; (2,1) 2-input AND/OR-like; (2,6) 2-input XOR; (3,1) 3-input AND/OR-like; (3,6); (3,7); (3,22); (3,23) majority-like; (3,24); (3,25); (3,27); (3,30); (3,105) 3-input parity.
**Profile of a form:** the 13 counts Q_(k,rep), each 0–4, summing to 4. The **NPN profile** is the first 12 counts in the order listed (the last is fixed by the sum).
Control: the coarse classes of #1508 are unions of NPN classes (checked for every node): AND-like and OR-like together = (2,1) + (3,1); XOR-like = (2,6) + (3,105); majority-like = (3,23); COPY = (1,1); OTHER = the remaining seven classes.
- **Noise calibration:** 12 independent standard-normal columns drawn once with numpy default_rng(2028) for the pooled 5,780 forms in order (seeds 71, 89, 107, 131; CSV order), travelling with their forms in every resample. Twelve columns match the twelve profile controls.

## Models and call rules

Outcome L3, Φ as x.
- **P1** C1 + NPN profile (12 controls). **P2** C1 + 12 noise columns. **P3** N6 + NPN profile (without the coarse profile).
- **P4–P10**: C1 + the count of one of the seven OTHER classes, one model each, in the order (3,6), (3,7), (3,22), (3,24), (3,25), (3,27), (3,30). The seven OTHER classes are exactly these seven (found by mapping every one of the 256 tables to its coarse class and its NPN class).
- Drop vs reference = ρ_reference − ρ_model (paired), reference C1 unless stated. **CARRIES** if the meta drop's lower bound > 0; **RAISES** if its upper bound < 0; otherwise NO_EFFECT.
- **BEYOND_NOISE** (P1): paired ρ_P2 − ρ_P1 has meta lower bound > 0. **Final:** P1 REMAINS if its meta partial's lower bound > 0, otherwise ABSORBED.
- Descriptive within F4 (meta): ρ(Φ, Q) and ρ(Q, L3) for each of the seven OTHER classes.
- Controls reproduced: M0, M3, M4, B5 per seed as before; N6 meta +0.0426 [+0.0091, +0.0761]; C1 meta +0.0405 [+0.0061, +0.0749]; node sensitivities sum to 8·F4; NPN counts sum to 4 for every form.

## Hypotheses and predicted drops (written before the run)

| ID | Model | Predicted drop vs C1 | Hypothesis |
|---|---|---|---|
| H1 | P1 NPN profile | +0.004 | call is not CARRIES |
| H2 | P2 12 noise columns | +0.001 | not CARRIES |
| H3 | P1 vs P2 | P1 drop minus noise drop about +0.003 | not BEYOND_NOISE |
| H4 | P3 N6 + NPN profile, drop vs N6 | +0.005 | not CARRIES |
| H5 | each of the seven OTHER class counts | between −0.003 and +0.003 | none CARRIES |
| H6 | P1 final partial | about +0.037 | REMAINS |

## Not done

No new stream, no catalog.json, MAP.md or root README change; no wall-clock timing in the CI-checked output. Fixed-point shares, basins and transient length are skipped, and there is no seed-71-specific analysis.
