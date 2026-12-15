# ergodic_n4_npn_classes — findings

**Status: RUN.** No new PyPhi scoring. Inputs: the committed CSVs of seeds 71, 89, 107 and 131 (5,780 triadic forms), copied unchanged from #1508. Hypotheses, NPN definition and predicted drops:
[`hypotheses.md`](hypotheses.md), committed before any code. Numbers come from `results/analyze_output.txt` (`--quick`; no timing printed).
Statistic, design and bootstrap as #1508 (within-F4 partial ρ, 13 F4 levels, 2,000 within-cell resamples, numpy seed 11, fixed-effects meta over the four seeds). All intervals are 95%.

## Controls (all PASS)

Gate; CSV counts; attractor count and basin entropy recomputed from spec equal the CSV; fixed points = K − cycles; P2 + L3 = C1; Σ node sensitivities = 8·F4 and Σ in-degrees = Σ out-degrees for every form;
F13 = F9 + F11 + F12 and F9 equals #1491's; class counts and NPN counts sum to 4 for every form and every node falls in one of the 13 listed NPN classes; the coarse classes of #1508 are unions of NPN classes as pre-registered;
no duplicate specs; per-seed M0, M3, M4 and B5 reproduced exactly; meta N6 +0.0426 [+0.0091, +0.0761] and meta C1 +0.0405 [+0.0061, +0.0749] reproduced.

## NPN classes

Nodes by NPN class (k, representative) over the 5,780 forms (23,120 nodes): (1,1) COPY 493; (2,1) 2,010; (2,6) 535; (3,1) 1,310; (3,6) 2,199; (3,7) 4,326; (3,22) 1,545; (3,23) majority-like 725; (3,24) 745;
(3,25) 4,488; (3,27) 2,263; (3,30) 2,274; (3,105) parity 207. The seven OTHER classes of #1508 are (3,6), (3,7), (3,22), (3,24), (3,25), (3,27), (3,30).

## Results: NPN profile against the remaining link (outcome L3; baseline C1 = +0.0405 [+0.0061, +0.0749])

| Added | Meta partial | Drop | Predicted | Call |
|---|---|---|---|---|
| **P1 NPN profile (12 counts) on C1** | **+0.0458 [+0.0087, +0.0828]** | −0.0060 [−0.0206, +0.0086] | +0.004 | NO_EFFECT |
| P2 12 noise columns on C1 | +0.0395 [+0.0014, +0.0775] | +0.0030 [−0.0134, +0.0194] | +0.001 | NO_EFFECT |
| P4 OTHER (3,6) | +0.0413 [+0.0065, +0.0760] | −0.0006 [−0.0053, +0.0041] | ≈ 0 | NO_EFFECT |
| P5 OTHER (3,7) | +0.0402 [+0.0056, +0.0747] | +0.0006 [−0.0035, +0.0047] | ≈ 0 | NO_EFFECT |
| P6 OTHER (3,22) | +0.0407 [+0.0058, +0.0756] | −0.0009 [−0.0054, +0.0037] | ≈ 0 | NO_EFFECT |
| P7 OTHER (3,24) | +0.0413 [+0.0067, +0.0760] | −0.0007 [−0.0051, +0.0036] | ≈ 0 | NO_EFFECT |
| P8 OTHER (3,25) | +0.0410 [+0.0061, +0.0758] | −0.0007 [−0.0058, +0.0045] | ≈ 0 | NO_EFFECT |
| P9 OTHER (3,27) | +0.0378 [+0.0031, +0.0724] | +0.0026 [−0.0019, +0.0070] | ≈ 0 | NO_EFFECT |
| P10 OTHER (3,30) | +0.0418 [+0.0069, +0.0766] | −0.0007 [−0.0051, +0.0037] | ≈ 0 | NO_EFFECT |
| P3 NPN profile on N6 (drop vs N6 +0.0426) | +0.0449 [+0.0084, +0.0814] | −0.0030 [−0.0181, +0.0120] | +0.005 | NO_EFFECT |

P1 against noise: ρ_P2 − ρ_P1 = −0.0087 [−0.0304, +0.0129] → NOT_BEYOND_NOISE. Final partial after the NPN profile: **+0.0458 [+0.0087, +0.0828] → REMAINS**.

**Within-F4 correlations for the seven OTHER classes (meta):**
ρ(Φ, Q) / ρ(Q, L3): (3,6) −0.1859 [−0.2131, −0.1586] / −0.0126 [−0.0426, +0.0175]; (3,7) +0.2960 [+0.2685, +0.3234] / +0.0299 [+0.0004, +0.0594];
(3,22) −0.1419 [−0.1722, −0.1116] / −0.0424 [−0.0720, −0.0127]; (3,24) −0.0874 [−0.1124, −0.0624] / +0.0002 [−0.0296, +0.0300];
(3,25) +0.0503 [+0.0198, +0.0809] / +0.0073 [−0.0231, +0.0378]; (3,27) +0.1344 [+0.1047, +0.1641] / +0.0163 [−0.0135, +0.0461];
(3,30) −0.0604 [−0.0928, −0.0280] / +0.0103 [−0.0196, +0.0402].

**Reading.** Splitting OTHER into its seven NPN classes does not take a measurable part of the remaining link. The full NPN profile changes the partial by −0.0060 (it gets slightly larger), twelve noise columns change it by +0.0030,
and each OTHER class on its own changes it by at most 0.0026; every interval includes 0. Several OTHER classes are clearly related to Φ (for example (3,7), ρ +0.2960), but their links to long cycles are weak, so they cannot carry the Φ–long-cycle link.
The standard error of the profile drop is about 0.0075, so a true drop above roughly +0.015 would have been detected.

## Hypotheses

H1–H6 all TRUE. **6 of 6 true.** Predictions that missed in size: P1 drop predicted +0.004 (got −0.0060); P3 drop predicted +0.005 (got −0.0030); final partial predicted about +0.037 (got +0.0458).

## Deviations

None. The hypotheses file lists the seven OTHER classes explicitly; an earlier draft of the same file said "eight" in one note, corrected before the file was committed.

## Caveats

Four random-form streams, four-node 3-input family only. The NPN profile has 12 controls in cells of modest size, so its drop is estimated with a wider interval than single counts. NPN counts sum to 4 and overlap the coarse classes and node-level features,
so the controls share variation; these are partial correlations, not causal paths. K counts attractors including the long cycles (#1487 caveat). Fixed-point shares, basins and transient length were not tested, and no seed-71-specific analysis was run.
PyPhi: exact IIT 4.0, pinned at b78d0e342, `/workspace/obgs-venv/bin/python`; the environment uses a stub `graphillion` module (disclosed; it does not affect any Φ value). No new PyPhi scoring; no wall-clock timing printed.
