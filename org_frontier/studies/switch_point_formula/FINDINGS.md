# switch_point_formula — findings

Exact IIT 4.0, PyPhi pin `b78d0e342`. The derivation, predictions and hypotheses were committed first
(`7b00f37e`). Results: `results/run_output.txt`, `results/results.json`.

**Run note.** The first launch (in the background) stopped after the scan lines, before the Φ step and
the scores; it printed no hypothesis lines. It was re-run in the foreground to completion. The first
nine output lines of both runs are identical. The scored run is the second one.

**Scores: H1, H2, H3, H4 supported (4 of 4).** C1 passed.

**Formula.** For the all-off state of a k-of-n hub with independent input noise η, let
A_m = P(fewer than k observed yeses | m parties on), A0 its m = 0 value, and Ā = Σ_m C(n, m) A_m / 2^n.
The specified effect state switches from all-off to hub-on where

A0 · log2(2·A0 / Ā) = (1 − A0) · log2(2·(1 − A0) / (1 − Ā)).

For OR hubs (k = 1) this is #1386's η* equation; for 2-of-4/5/6 it gives #1393's bisected points to
6 digits (both known before this study, not counted).

| hub | predicted switch | below (−1e-5) | above (+1e-5) | ii_e PyPhi = formula |
|---|---:|---|---|---:|
| 2-of-7 | 0.362718 | all-off | hub-on | 0.588885989626 |
| 3-of-6 | 0.467229 | all-off | hub-on | 0.506292373248 |
| 3-of-7 | 0.440962 | all-off | hub-on | 0.521816000450 |

- **H1 SUPPORTED.** All three predicted switch points bracket the PyPhi switch to ±1e-5.
- **H2 SUPPORTED.** 2-of-3, 3-of-4, 3-of-5, 4-of-6 and 4-of-7, predicted never to switch below 0.5,
  stay all-off at every scanned η from 0.30 to 0.499.
- **H3 SUPPORTED.** PyPhi's effect-side intrinsic information equals the formula to 12 printed digits.
- **H4 SUPPORTED.** 3-of-6: Φ = 0.000721364 at η_s − 1e-4 and −0.086479509 at η_s + 1e-4, with the
  weakest cut moving from {P1} / rest to {S} / rest.

## What this means

One short equation now predicts, for every symmetric threshold hub tested (OR and k-of-n), whether and
where the all-off state's Φ jumps negative as noise rises. In the tested hubs, a switch below η = 0.5
happens only when the quota is at most about half the group: 2-of-4 to 2-of-7, 3-of-6 and 3-of-7
switch; 2-of-3, 3-of-4, 3-of-5, 4-of-6 and 4-of-7 do not.

## Limits

Symmetric hubs only, n ≤ 7, all-off state. The rule of thumb about the quota share is read off ten
hubs, not derived.
