# ergodic_n4_placebo_spread — findings

**Status: RUN.** No new PyPhi scoring. Inputs: the committed CSVs of seeds 71, 89, 107 and 131 (5,780 triadic forms), copied unchanged from #1529. Hypotheses, draw construction, re-scoring rule and predicted values:
[hypotheses.md](hypotheses.md), committed before any code. Numbers come from `results/analyze_output.txt` (`--quick`, which runs the gate, controls and all analyses; no timing printed). Two runs gave identical output.
Design and statistic as #1529 (within-F4 partial ρ, 13 F4 levels, 2,000 within-cell resamples, numpy seed 11, fixed-effects meta over the four seeds). All intervals are 95%.

## What was asked

#1529 built **one** matched placebo per length feature (L3 plus noise, tuned to the real feature's within-F4 correlation with L3) and held that draw fixed in its bootstrap. At nearly the same target correlation the MAXLEN and MLEN placebos removed +0.0247 and −0.0066,
so one draw is noisy. This round repeats the matched placebo over **200 draws per feature**, point estimates only, and re-scores #1529's calls against the spread. It also checks whether the gap between the longest-attractor-bin model K2 and the continuous MAXLEN control X1 comes from pooling lengths 7 to 12 in one top bin.

## Controls (all PASS)

Gate; CSV counts; attractor count and basin entropy recomputed from spec equal the CSV; fixed points = K − cycles; P2 + L3 = C1; Σ node sensitivities = 8·F4; F13 = F9 + F11 + F12; length-list checks; no duplicate specs; per-seed M0, M3, M4, B5 reproduced;
#1529's single draw (default_rng(2030)) rebuilt with all four calibrations at target; meta P1 +0.0458 [+0.0087, +0.0828], X1–X4 partials (+0.0104, +0.0154, +0.0143, +0.0270), K2 +0.0421 and the four #1529 placebo partials (+0.0209, +0.0517, +0.0341, +0.0441) reproduced; 0 of 800 draws failed calibration.

**Fixed meta weights** (share of total): seed 71 0.0975, seed 89 0.4408, seed 107 0.3275, seed 131 0.1341 — the inverse squared bootstrap SEs of P1, used for every model and draw. With these weights the real-feature drops vs P1 are MAXLEN +0.0358, MLEN +0.0305, NDLC +0.0305, NDL +0.0188
(with #1529's per-model weights: +0.0355, +0.0300, +0.0308, +0.0192). #1529's single-draw placebo drops with fixed weights: +0.0248, −0.0062, +0.0117, +0.0020.

## Spread of the mechanical drop (200 draws per feature)

| Feature | Mean | SD | 2.5–97.5 pct | Min, max | Real drop | Placebo percentile | Draws ≥ real | Call |
|---|---|---|---|---|---|---|---|---|
| MAXLEN | +0.0183 | 0.0153 | [−0.0106, +0.0466] | −0.0296, +0.0627 | +0.0358 | 0.865 | 27 of 200 | WITHIN_SPREAD |
| MLEN | +0.0181 | 0.0153 | [−0.0108, +0.0464] | −0.0293, +0.0624 | +0.0305 | 0.805 | 39 of 200 | WITHIN_SPREAD |
| NDLC | +0.0084 | 0.0110 | [−0.0131, +0.0294] | −0.0236, +0.0402 | +0.0305 | **0.980** | 4 of 200 | **BEYOND_SPREAD** |
| NDL | +0.0018 | 0.0049 | [−0.0084, +0.0115] | −0.0128, +0.0148 | +0.0188 | **1.000** | 0 of 200 | **BEYOND_SPREAD** |

Monte-Carlo p = (1 + draws ≥ real) / 201: MAXLEN 0.1393, MLEN 0.1990, NDLC 0.0249, NDL 0.0050.

**Re-score of #1529:** MAXLEN MECHANICAL_ONLY → WITHIN_SPREAD, CONFIRMED; MLEN MECHANICAL_ONLY → WITHIN_SPREAD, CONFIRMED; NDLC MECHANICAL_ONLY → BEYOND_SPREAD, **CHANGED**; NDL BEYOND_MECHANICAL → BEYOND_SPREAD, CONFIRMED. 3 of 4 confirmed.
NDL's marginal call is settled by the spread: no placebo draw of 200 reached its real drop (largest placebo drop +0.0148 against +0.0188). NDLC, which #1529 called mechanical only because a single draw's paired interval included 0, is beyond the spread, but only just (percentile 0.980, p 0.0249).

## Top-bin check

| Model | Fixed-weight partial | Bootstrap meta |
|---|---|---|
| X1 P1 + continuous MAXLEN | +0.0100 | +0.0104 [−0.0275, +0.0483] |
| K2 P1 + bins 2..6, 7+ | +0.0423 | +0.0421 [+0.0023, +0.0820] |
| K4 P1 + bins 2..7, 8+ | +0.0415 | +0.0415 [+0.0016, +0.0815] |
| K3 P1 + exact lengths 2..12 | +0.0412 | +0.0413 [+0.0013, +0.0814] |

Midpoint between X1 and K2: +0.0261; K3 is +0.0412 → **NOT_POOLING**. Splitting the top bin, even into every exact length, barely moves the stratified partial (+0.0423 → +0.0412). The gap between the binned and the continuous MAXLEN control is therefore not caused by pooling the top bin:
a set of bin dummies removes only differences between length groups, while the continuous rank control removes the trend within and across lengths.

## Hypotheses

H1 TRUE (SD MAXLEN 0.0153); H2 TRUE (SD MLEN 0.0153); H3 TRUE (SD NDLC 0.0110 < 0.0153); H4 TRUE (SD NDL 0.0049 < 0.0110); H5 TRUE (means +0.0183, +0.0181);
H6 TRUE (MAXLEN WITHIN_SPREAD); H7 TRUE (MLEN WITHIN_SPREAD); H8 **FALSE** (NDLC is BEYOND_SPREAD, predicted WITHIN_SPREAD); H9 TRUE (NDL BEYOND_SPREAD); H10 **FALSE** (3 of 4 #1529 calls confirmed, NDLC changed); H11 **FALSE** (K3 NOT_POOLING). **8 of 11 true.**

## Deviations

None in procedure. The fixed weights make the real drops differ from #1529's published drops by at most 0.0005; the re-scoring uses the fixed-weight real drops as pre-registered. The first launch of the run did not start (empty log, no process); it was relaunched and completed.

## Caveats

Four random-form streams, four-node 3-input family only. The spread is over placebo draws only; it does not include sampling uncertainty of the forms, so a BEYOND_SPREAD call says the real drop is unusual among mechanical draws, not that it is precisely estimated.
NDLC's percentile 0.980 is close to the 0.975 threshold. The draws share the same forms, so they are not independent of the real drop's sampling error. Partial correlations, not causal paths. Fixed-point shares, basins, transient length, seed-71-specific analysis and seed 137 were not used.
PyPhi: exact IIT 4.0, pinned at b78d0e342, `/workspace/obgs-venv/bin/python`; the environment uses a stub `graphillion` (disclosed; it does not affect any Φ value). No new PyPhi scoring; no wall-clock timing printed.
