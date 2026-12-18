# ergodic_n4_f9_parts — pre-registered hypotheses

Written and committed before any script for this study exists.

## Why

#1487 found that within F4, Φ's link to cycles of length ≥ 3 (L3) is not carried by the attractor count K or basin entropy H (K + H keeps 101%), but adding
F9 (n_negative_mutual_pairs) removes +0.0267 [+0.0148, +0.0386], about 37% of the link, leaving +0.0464 [+0.0159, +0.0769]. This study asks (1) what **inside** F9 carries
that part (which kinds of mutual pairs, with which signs, and whether it matters which node pair), (2) whether F9 also carries Φ's link to **all** cycles, and
(3) whether the other already-scored features F2, F3 and F7 take up the remaining +0.046.

**No new PyPhi scoring.** The study reads only the committed CSVs of seeds 71, 89, 107 and 131 (copied unchanged from #1487, md5 checked). Φ, attractor count K and
basin entropy H are CSV columns; cycle lengths, F4, F9 and every other structural feature are recomputed from each spec by the deterministic transition map and the
sign definitions below. The environment carries exact IIT 4.0 PyPhi pinned at b78d0e342 and the **stub graphillion (disclosed)**; the gate (two PyPhi calls) is kept as an
environment check. Seed-131 completion remains deferred. Work dir /workspace/ergo-r19, single process (--jobs 2 limit respected).

## Data, design and statistic (fixed here; same as #1487)

- Triadic forms (Φ > 1e-6): seed 71 (877), 89 (2,110), 107 (1,800), 131 (993) = 5,780. L3 = cycles of length ≥ 3; C1 = all cycles (length ≥ 2); P2 = cycles of length 2.
- Within F4: F4 levels with ≥ 100 forms in the four-seed pool; (seed, F4) cells with ≥ 30 forms (13 levels; 11 / 13 / 13 / 11 cells).
- **Partial correlation per seed:** within every cell, rank the outcome, Φ and the controls (average ranks), centre, regress the centred ranks of Φ and of the outcome on the
  centred ranks of the controls (least squares, cell-specific coefficients), keep residuals; the seed's partial ρ is the Pearson correlation of the residuals pooled over
  that seed's cells. Bootstrap: 2,000 within-cell resamples, numpy seed 11, one resample feeding every model and seed (paired); per-seed percentile 95% intervals;
  SE = bootstrap SD. **Meta-analysis:** fixed effects over the four seeds, weights 1/SE², CI = estimate ± 1.959964·SE_meta, Cochran Q (df 3). A model's **drop** relative to a
  reference model = ρ_ref − ρ_model (paired per seed, SE from the paired bootstrap, meta-analyzed the same way).
- **Edge signs (as in F9, #1461–#1477):** for the directed edge "node j reads node i" the sign is None (no effect), +1 (every change of i moves j weakly up), −1 (weakly down) or 0
  (mixed). A **mutual pair** {i, j} has both directed edges present (not None).

## Features inside F9 (all recomputed from the spec)

- **NMP = F9:** mutual pairs with signs (+1, −1) in either order (a negative two-node loop).
- **PMP:** mutual pairs with signs (+1, +1). **MMP:** mutual pairs with signs (−1, −1). **XMP:** mutual pairs with at least one mixed (0) edge.
  F8 = n_mutual_pairs = NMP + PMP + MMP + XMP (identity checked for every form).
- **EPOS, ENEG, EMIX:** the numbers of the 12 possible directed edges with sign +1, −1 and 0.
- **Pair identity N_ij (six indicators):** N_ij = 1 if the pair {i, j} (node indices 0 to 3) is a negative mutual pair, for the six pairs.
- **F2** n_canalizing, **F3** = Σ over nodes |#ones − 4| (integer form of mean bias × 32), **F7** n_unate nodes (definitions as in #1469).

## Models (outcome; controls) and calls

Reference models on L3: **M0** (none), **M3** (K + H), **M4** (K + H + F9). Reproduced from #1487 as controls.

- **Part 1, inside F9 (outcome L3; drop vs M3):**
  - A1 K + H + PMP; A2 K + H + MMP; A3 K + H + XMP; A4 K + H + F8; A5 K + H + PMP + MMP + XMP + F9 (all four types); A6 K + H + EPOS + ENEG + EMIX;
    A7 K + H + the six N_ij.
  - **Per model:** CARRIES if the meta drop's lower bound > 0, otherwise NOT_CARRY.
  - **F9 dominance:** with Δ_F9 = drop of M4 and Δ_all = drop of A5: F9_DOMINANT if Δ_all > 0 and Δ_F9 ≥ 0.75·Δ_all; SHARED if Δ_all > 0 and Δ_F9 < 0.75·Δ_all; NONE if Δ_all ≤ 0.
  - **Pair identity:** drop of A7 relative to M4 (ρ_M4 − ρ_A7): IDENTITY_MATTERS if the lower bound > 0, otherwise COUNT_ONLY.
- **Part 2, all cycles (outcome C1; same cells):** C0 none, C3 K + H, C4 K + H + F9. Drop of C4 vs C3: CARRIES if the lower bound > 0. Also reported for P2.
- **Part 3, F2, F3, F7 (outcome L3; drop vs M4):** B1 M4 + F2; B2 M4 + F3; B3 M4 + F7; B4 M4 + F2 + F3 + F7 (final). Per model CARRIES / NOT_CARRY by the same rule;
  **final partial** (B4): ABSORBED if the meta lower bound ≤ 0, REMAINS otherwise.
- **Descriptive, within F4, meta:** ρ(Φ, F9), ρ(F9, L3), and the same for PMP, MMP and XMP (plain within-cell Spearman, pooled as above).

## Hypotheses

- **H1:** A1 (PMP) is NOT_CARRY.
- **H2:** A2 (MMP) is NOT_CARRY.
- **H3:** A3 (XMP) is NOT_CARRY.
- **H4:** F9 dominance is F9_DOMINANT.
- **H5:** Pair identity is COUNT_ONLY.
- **H6:** C4 CARRIES (F9 also carries Φ's link to all cycles).
- **H7:** B1, B2 and B3 are all NOT_CARRY.
- **H8:** The final partial B4 is REMAINS.
- **H9:** A6 (signed edge counts) CARRIES.
- **H10:** Meta ρ(Φ, F9) and meta ρ(F9, L3) both have lower bound > 0.

## Predictions (written before the run)

| Item | Predicted |
|---|---|
| M0, M3, M4 meta | +0.0732, +0.0742, +0.0464 (controls) |
| PMP, MMP, XMP drops | about 0 each (NOT_CARRY): positive or double-negative loops hold states still, they do not produce long cycles |
| A5 drop vs M3 | about +0.03 to +0.035; F9_DOMINANT |
| A7 minus M4 | about 0 (COUNT_ONLY) |
| A6 | CARRIES (about +0.02) |
| C4 vs C3 | drop about +0.02, CARRIES |
| F2, F3, F7 | drops about 0 (NOT_CARRY); B4 about +0.04, REMAINS |

## Controls (fixed here)

Gate; CSV counts (877 / 2,110 / 1,800 / 993); attractor count and basin entropy recomputed from spec equal the CSV; P2 + L3 = C1; F8 = NMP + PMP + MMP + XMP for all forms; the
F9 recomputation equals #1487's; no duplicate specs; #1487's per-seed M0, M3, M4 reproduced (M0 +0.1070 / +0.0559 / +0.0833 / +0.0617; M3 +0.1099 / +0.0592 / +0.0842 /
+0.0558; M4 +0.0869 / +0.0253 / +0.0566 / +0.0388). Interpretation caveat as in #1487: K counts attractors including long cycles, so controlling for it removes part of L3
mechanically; the calls describe shared variation, not a causal path. Another study covers ρ(F4, F6) across seeds; this one stays on cycles.

## Not done

No new stream, no catalog.json, MAP.md or root README change; no wall-clock timing in the CI-checked output.
