# ergodic_n4_function_classes — findings

**Status: RUN.** No new PyPhi scoring. Inputs: the committed CSVs of seeds 71, 89, 107 and 131 (5,780 triadic forms), copied unchanged from #1504. Hypotheses, class definitions and predicted drops:
[`hypotheses.md`](hypotheses.md), committed before any code. Numbers come from `results/analyze_output.txt` (`--quick`; no timing printed).
Statistic, design and bootstrap as #1504 (within-F4 partial ρ, 13 F4 levels, 2,000 within-cell resamples, numpy seed 11, fixed-effects meta over the four seeds). All intervals are 95%.

## Controls (all PASS)

Gate; CSV counts; attractor count and basin entropy recomputed from spec equal the CSV; fixed points = K − cycles; P2 + L3 = C1; Σ node sensitivities = 8·F4 and Σ in-degrees = Σ out-degrees for every form;
F13 = F9 + F11 + F12 and F9 equals #1491's; class counts sum to 4 for every form; no duplicate specs; per-seed M0, M3, M4 and B5 reproduced exactly; meta N6 (B5 + all node-level features) +0.0426 [+0.0091, +0.0761] reproduced.

## Class composition

Nodes by class over the 5,780 forms (23,120 nodes): CONST 0, COPY 493, ANDL 1,692, ORL 1,628, XORL 742, MAJL 725, OTHER 17,840.
No triadic form has a constant node. Most nodes (77%) fall in OTHER: rules with two or three essential inputs that are neither AND-like, OR-like, XOR-like nor majority-like.

## Results: function-class profile against the remaining link (outcome L3; baseline N6 = +0.0426 [+0.0091, +0.0761])

| Added | Meta partial | Drop | Predicted | Call |
|---|---|---|---|---|
| **C1 class profile (6 counts) on N6** | **+0.0405 [+0.0061, +0.0749]** | +0.0022 [−0.0066, +0.0109] (5%) | +0.006 | NO_EFFECT |
| C2 6 noise columns on N6 | +0.0415 [+0.0065, +0.0765] | +0.0009 [−0.0098, +0.0115] | +0.000 | NO_EFFECT |
| C4 AND-like nodes | +0.0422 [+0.0084, +0.0759] | +0.0001 [−0.0043, +0.0045] | +0.002 | NO_EFFECT |
| C5 OR-like nodes | +0.0418 [+0.0081, +0.0755] | +0.0008 [−0.0037, +0.0052] | +0.002 | NO_EFFECT |
| C6 XOR-like nodes | +0.0426 [+0.0089, +0.0762] | +0.0000 [−0.0041, +0.0042] | +0.003 | NO_EFFECT |
| C7 majority-like nodes | +0.0427 [+0.0091, +0.0764] | −0.0004 [−0.0046, +0.0038] | +0.001 | NO_EFFECT |
| C8 other nodes | +0.0423 [+0.0086, +0.0760] | +0.0007 [−0.0033, +0.0047] | +0.003 | NO_EFFECT |
| C9 class profile on B5 (drop vs B5 +0.0536) | +0.0541 [+0.0213, +0.0869] | −0.0022 [−0.0136, +0.0092] | +0.008 | NO_EFFECT |

C3 (class profile + noise, 12 controls, descriptive): +0.0397 [+0.0035, +0.0759]. C1 against noise: ρ_C2 − ρ_C1 = +0.0014 [−0.0120, +0.0147] → NOT_BEYOND_NOISE.
Final partial after the class profile: **+0.0405 [+0.0061, +0.0749] → REMAINS**.

**Within-F4 correlations (meta):** ρ(Φ, N_ANDL) −0.2063 [−0.2354, −0.1772], ρ(N_ANDL, L3) −0.0452 [−0.0754, −0.0150]; ρ(Φ, N_ORL) −0.1906 [−0.2205, −0.1608], ρ(N_ORL, L3) −0.0290 [−0.0584, +0.0004];
ρ(Φ, N_XORL) −0.0361 [−0.0692, −0.0030], ρ(N_XORL, L3) −0.0179 [−0.0480, +0.0122]; ρ(Φ, N_MAJL) +0.0715 [+0.0423, +0.1007], ρ(N_MAJL, L3) +0.0518 [+0.0224, +0.0812];
ρ(Φ, N_OTHER) +0.1765 [+0.1475, +0.2056], ρ(N_OTHER, L3) +0.0182 [−0.0118, +0.0481]; ρ(Φ, N_COPY) +0.0919 [+0.0614, +0.1225], ρ(N_COPY, L3) +0.0299 [−0.0000, +0.0599].
AND-like and OR-like nodes fall with Φ; OTHER nodes rise with Φ. Only the majority-like count is linked to both Φ and long cycles (+0.07, +0.05), yet adding it changes the partial by −0.0004.

**Reading.** The kind of rule each node computes does not take a measurable part of the remaining link. Every drop's interval includes 0, the largest being +0.0022 for the whole profile, and six noise columns move the partial by +0.0009.
The standard error of the profile drop is about 0.0045, so this design would have detected a drop of roughly +0.009 or more; the profile's drop is well below that. The class counts are related to Φ, but their relation to long cycles is weak,
and part of what they share with Φ is already held fixed by the node-level features and F2, F3, F7 in N6.

## Hypotheses

H1–H10 all TRUE. **10 of 10 true.** Predictions were close in size: profile drop predicted +0.006 (got +0.0022); C9 predicted +0.008 (got −0.0022); final partial predicted about +0.037 (got +0.0405).

## Deviations

None. No amendment was needed.

## Caveats

Four random-form streams, four-node 3-input family only; seed 131 is short of its 1,500 target (completion deferred). The class definitions allow input negation (and output negation for XORL and MAJL) but do not group all rules that differ only by
relabelling; OTHER holds 77% of nodes, so the profile is coarse for most nodes. Class counts sum to 4 and overlap the node-level features, so the controls share variation; these are partial correlations, not causal paths.
K counts attractors including the long cycles (#1487 caveat). Fixed-point shares and basins were not tested, and no seed-71-specific analysis was run.
PyPhi: exact IIT 4.0, pinned at b78d0e342, `/workspace/obgs-venv/bin/python`; the environment uses a stub `graphillion` module (disclosed; it does not affect any Φ value). No new PyPhi scoring; no wall-clock timing printed.
