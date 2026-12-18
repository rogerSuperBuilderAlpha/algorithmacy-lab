# ergodic_n4_same_sign_loops — pre-registered hypotheses

Written and committed before any script for this study exists.

## Why

#1491 found that within F4, Φ's link to cycles of length ≥ 3 (L3) is carried partly by F9 (negative mutual pairs), while **same-sign mutual pairs** (PMP: both edges +, MMP: both edges −)
rise with Φ (ρ +0.0836, +0.1009) but fall with long cycles (ρ −0.1134, −0.1346), so controlling for them makes the Φ–L3 link larger. After K, basin entropy H, F9, F2, F3 and F7 a link of
+0.0397 [+0.0085, +0.0709] remains. This study asks two questions in one: (a) why do same-sign pairs run against long cycles (are they tied to fixed points?), and (b) do negative 3-loops
(F11) and negative 4-loops (F12) from #1464 carry the remaining +0.040?

**No new PyPhi scoring.** The study reads only the committed CSVs of seeds 71, 89, 107 and 131 (copied unchanged from #1491, md5 checked). Φ, attractor count K and basin entropy H are CSV
columns; cycle lengths, fixed points F6 = K − C1, F4 and every structural feature are recomputed from each spec by the deterministic transition map and the sign definitions below. The
environment carries exact IIT 4.0 PyPhi pinned at b78d0e342 and the **stub graphillion (disclosed)**; the gate (two PyPhi calls) is kept as an environment check. Seed-131 completion remains
deferred. Work dir /workspace/ergo-r20, single process (--jobs 2 limit respected).

## Data, design and statistic (fixed here; same as #1491)

- Triadic forms (Φ > 1e-6): seeds 71 (877), 89 (2,110), 107 (1,800), 131 (993) = 5,780. L3 = cycles of length ≥ 3; C1 = cycles of length ≥ 2; F6 = fixed points = K − C1.
- Within F4: F4 levels with ≥ 100 forms in the four-seed pool; (seed, F4) cells with ≥ 30 forms (13 levels; 11 / 13 / 13 / 11 cells).
- **Partial correlation per seed:** within every cell rank the two variables and the controls (average ranks), centre, regress the centred ranks of both variables on the centred ranks of
  the controls (least squares, cell-specific coefficients), keep residuals; the seed's value is the Pearson correlation of the residuals pooled over that seed's cells. With no controls it is
  the within-F4 Spearman correlation. Bootstrap: 2,000 within-cell resamples, numpy seed 11, one resample feeding every model and seed (paired); per-seed percentile 95% intervals; SE = bootstrap SD.
  **Meta-analysis:** fixed effects over the four seeds, weights 1/SE², CI = estimate ± 1.959964·SE_meta, Cochran Q (df 3). A paired difference between two models is bootstrapped and meta-analyzed the same way.
- **Edge signs and loops (as in #1464 and #1491):** the sign of the edge "node b reads node a" is None (no effect), +1, −1 or 0 (mixed). A directed loop counts only if every edge is present and
  non-mixed; it is **negative** if the product of its signs is −1 and **positive** if +1. Loops are enumerated as in #1464: 6 two-node loops, 8 directed three-node loops, 6 directed four-node loops.
  F9 = negative two-node loops, **F11** = negative three-node loops, **F12** = negative four-node loops, F13 = F9 + F11 + F12, F14 = all positive loops (every length).
  **PMP / MMP** = two-node loops with both edges + / both edges −; **SSP = PMP + MMP** (same-sign pairs). **P3L / P4L** = positive three- / four-node loops (F14 = SSP + P3L + P4L).
  F2, F3, F7 as in #1491. The recomputed F9, F11, F12, F13 and F14 will be checked offline against #1464's `features()` for all 5,780 forms and the result reported in FINDINGS.

## Part (a): why same-sign pairs run against long cycles

Idea: same-sign pairs are positive two-node loops, which hold states still (fixed points); a form that has more fixed points has fewer long cycles, so the negative link would be carried by fixed points.

- Models (x, y | controls): **A0** SSP, L3; **A1** SSP, F6; **A2** PMP, F6; **A3** MMP, F6; **A0p** PMP, L3; **A0m** MMP, L3; **A4** SSP, L3 | F6; **A5** Φ, F6; **A6** Φ, F6 | SSP; **A7** F6, L3.
- **Call 1 (fixed-point link):** FIXED_POINT_LINK if the meta ρ(SSP, F6) (A1) has lower bound > 0, otherwise NO_LINK.
- **Call 2 (does F6 explain the negative link?):** S = ρ_A4 − ρ_A0 (paired; positive = closer to 0). If the meta S lower bound ≤ 0: NOT_EXPLAINED. Otherwise FULLY_EXPLAINED if the meta ρ_A4 interval includes 0,
  REVERSED if the meta ρ_A4 lower bound > 0, and PARTLY_EXPLAINED if its upper bound < 0.
- **Call 3 (do same-sign pairs carry Φ's fixed-point link?):** drop D = ρ_A5 − ρ_A6; CARRIES if the meta lower bound > 0, otherwise NOT_CARRY (reported only when meta ρ_A5 > 0).

## Part (b): negative 3- and 4-loops against the remaining +0.040

Outcome L3, controls built on **M4 = K + H + F9** (meta +0.0464 [+0.0159, +0.0769] in #1491). Models: **B1** M4 + F11; **B2** M4 + F12; **B3** M4 + F11 + F12; **B4** M4 + F14 (all positive loops);
**B5** (final) K + H + F9 + F11 + F12 + F14 + F2 + F3 + F7. Drop vs M4 = ρ_M4 − ρ_model. CARRIES if the meta drop's lower bound > 0, otherwise NOT_CARRY. B5: REMAINS if the meta lower bound > 0, ABSORBED otherwise.
Descriptive within F4 (meta): ρ(Φ, F11), ρ(F11, L3), ρ(Φ, F12), ρ(F12, L3). Controls reproduced: M0, M3, M4 per seed from #1491.

## Hypotheses

- **H1:** FIXED_POINT_LINK (ρ(SSP, F6) lower bound > 0).
- **H2:** meta ρ(SSP, L3) has upper bound < 0 (the negative link reproduces).
- **H3:** Controlling F6 gives S with lower bound > 0 (the link shrinks).
- **H4:** The explanation call is PARTLY_EXPLAINED.
- **H5:** Call 3 is CARRIES (same-sign pairs carry part of Φ's fixed-point link).
- **H6:** B1 (negative 3-loops) CARRIES.
- **H7:** B2 (negative 4-loops) is NOT_CARRY.
- **H8:** B5 is REMAINS.
- **H9:** Meta ρ(F11, L3) has lower bound > 0.

## Predictions (written before the run)

| Item | Predicted |
|---|---|
| ρ(SSP, F6) | about +0.15, FIXED_POINT_LINK |
| ρ(SSP, L3) | about −0.14 (A0), −0.11 PMP, −0.13 MMP (reproduces #1491) |
| A4 ρ(SSP, L3 given F6) | about −0.08: PARTLY_EXPLAINED |
| A5, A6 | ρ(Φ, F6) about +0.03; drop given SSP about +0.01 |
| B1 (F11) | drop about +0.01, CARRIES |
| B2 (F12) | drop about 0, NOT_CARRY |
| B5 | about +0.03, REMAINS |

## Controls (fixed here)

Gate; CSV counts (877 / 2,110 / 1,800 / 993); attractor count and basin entropy recomputed from spec equal the CSV; P2 + L3 = C1; F13 = F9 + F11 + F12 and F14 = SSP + P3L + P4L for all forms; loop features
equal #1464's (offline, reported); #1491's per-seed M0, M3, M4 reproduced (M0 +0.1070 / +0.0559 / +0.0833 / +0.0617; M3 +0.1099 / +0.0592 / +0.0842 / +0.0558; M4 +0.0869 / +0.0253 / +0.0566 / +0.0388) and
the PMP/MMP vs L3 meta ρ (−0.1134, −0.1346). Interpretation caveat as before: these are partial correlations, not causal paths; K counts attractors including the long cycles.

## Not done

No new stream, no catalog.json, MAP.md or root README change; no wall-clock timing in the CI-checked output. Another study covers ρ(F4, F6) across seeds; this one does not.
