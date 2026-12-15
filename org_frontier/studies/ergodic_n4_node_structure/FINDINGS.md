# ergodic_n4_node_structure — findings

**Status: RUN.** No new PyPhi scoring. Inputs: the committed CSVs of seeds 71, 89, 107 and 131 (5,780 triadic forms), copied unchanged from #1496. Hypotheses and predicted drops:
[`hypotheses.md`](hypotheses.md), committed before any code (plus one amendment, below). Numbers come from `results/analyze_output.txt` (`--quick`, a few minutes on a quiet box; no timing printed).
Statistic, design and bootstrap as #1496 (within-F4 partial ρ, 13 F4 levels, 2,000 within-cell resamples, numpy seed 11, fixed-effects meta over the four seeds). All intervals are 95%.

## Controls (all PASS)

Gate; CSV counts; attractor count and basin entropy recomputed from spec equal the CSV; fixed points = K − cycles; P2 + L3 = C1; Σ node sensitivities = 8·F4 and Σ in-degrees = Σ out-degrees for every form;
F13 = F9 + F11 + F12 and F9 equals #1491's; no duplicate specs; per-seed M0, M3, M4 and B5 reproduced exactly (B5: +0.0942, +0.0448, +0.0490, +0.0490); meta B5 +0.0536 [+0.0219, +0.0852] reproduced.

## Amendment 1 (disclosed deviation)

The first run crashed (division by zero) before printing any result. A diagnostic count of the node features found that **NOUT0 (unread nodes) is 0 for every one of the 5,780 forms** (every triadic form has all four nodes read), so the registered scalar
S3 and its descriptive correlations D5, D6 are not testable and were dropped before any result was seen; H10 is evaluated on S1 and S2 only. The same count showed NMP = 4 in 5,745 of 5,780 forms and the largest in-degree = 3 in 5,779,
so NMP and the in-degree group carry almost no variation. Amendment committed to `hypotheses.md` before the second run.

## Results: node-level structure against the remaining link (outcome L3; baseline B5 = +0.0536 [+0.0219, +0.0852])

| Added to B5 | Meta partial | Drop vs B5 | Predicted | Call |
|---|---|---|---|---|
| N1 sensitivity profile (3 controls) | +0.0497 [+0.0175, +0.0819] | +0.0025 [−0.0100, +0.0150] | +0.004 | NO_EFFECT |
| N2 in-degree pattern (4) | +0.0479 [+0.0158, +0.0801] | +0.0051 [−0.0023, +0.0125] | +0.003 | NO_EFFECT |
| N3 out-degree pattern (4) | +0.0527 [+0.0205, +0.0849] | +0.0012 [−0.0070, +0.0093] | +0.002 | NO_EFFECT |
| N4 node bias profile (3) | +0.0381 [+0.0063, +0.0699] | +0.0134 [−0.0032, +0.0301] (25%) | +0.002 | NO_EFFECT |
| N5 nodes in mutual pairs (1) | +0.0528 [+0.0211, +0.0844] | +0.0003 [−0.0016, +0.0021] | +0.001 | NO_EFFECT |
| **N6 all node-level features (15)** | **+0.0426 [+0.0091, +0.0761]** | +0.0079 [−0.0136, +0.0295] (15%) | +0.010 | NO_EFFECT |
| N7 15 noise columns (calibration) | +0.0530 [+0.0181, +0.0878] | −0.0010 [−0.0175, +0.0154] | +0.006 | NO_EFFECT |
| S1 max node sensitivity | +0.0477 [+0.0161, +0.0793] | +0.0049 [−0.0036, +0.0133] | +0.001 | NO_EFFECT |
| S2 nodes with all three inputs | +0.0508 [+0.0189, +0.0827] | +0.0032 [−0.0030, +0.0093] | +0.001 | NO_EFFECT |

N6 against noise: ρ_N7 − ρ_N6 = +0.0081 [−0.0180, +0.0343] → NOT_BEYOND_NOISE. Final partial after all node-level features: **+0.0426 [+0.0091, +0.0761] → REMAINS**.

**Within-F4 correlations (meta):** ρ(Φ, SMAX) −0.2141 [−0.2422, −0.1859], ρ(SMAX, L3) −0.0355 [−0.0649, −0.0060]; ρ(Φ, NIN3) −0.0658 [−0.0960, −0.0355], ρ(NIN3, L3) +0.0134 [−0.0164, +0.0432];
ρ(Φ, NMP) −0.0346 [−0.0583, −0.0108], ρ(NMP, L3) −0.0412 [−0.0623, −0.0200].

**Reading.** None of the node-level groups takes a measurable part of the remaining link. The largest drop is the node bias profile (+0.0134, 25% of B5) but its interval includes 0, as does every other drop,
and the 15 noise columns move the partial by −0.0010, so piling on controls in these small cells costs essentially nothing, and the all-features drop of +0.0079 is not distinguishable from zero or from noise. With 15 controls
the standard error of the drop is about 0.011, so this study cannot rule out a true drop below about +0.02. Node-level measures that vary with Φ (max node sensitivity falls with Φ, ρ −0.21, within F4) have little link to long cycles themselves.

## Hypotheses

H1 TRUE; H2 TRUE; H3 TRUE; H4 TRUE; H5 TRUE; H6 **FALSE** (all node features: +0.0079, interval includes 0, predicted CARRIES); H7 **FALSE** (noise: −0.0010, predicted +0.006); H8 TRUE; H9 TRUE; H10 TRUE (S1, S2 only). **8 of 10 true.**
Predictions that missed in size: bias profile predicted +0.002 (got +0.0134); noise predicted +0.006 (got −0.0010); in-degree predicted +0.003 (got +0.0051).

## Caveats

Four random-form streams, four-node 3-input family only; seed 131 is short of its 1,500 target (completion deferred). Features within each group overlap (sorted degree vectors; in- and out-degree sums are equal), and the sorted vectors use ranks with many ties,
so the controls share variation; partial correlations, not causal paths. K counts attractors including the long cycles (#1487 caveat). NMP and the largest in-degree are almost constant, so those controls cannot do much. The
amendment (NOUT0) was written after a crash but before any result. Results are about drops measured against B5; a drop below ≈ +0.02 would not be detected here.
PyPhi: exact IIT 4.0, pinned at b78d0e342, `/workspace/obgs-venv/bin/python`; the environment uses a stub `graphillion` module (disclosed; it does not affect any Φ value). No new PyPhi scoring; no wall-clock timing printed.
