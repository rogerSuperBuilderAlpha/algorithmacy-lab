# majority_closed_form — findings

Exact IIT 4.0 Φ, PyPhi pin `b78d0e342`. The formulas, predictions and hypotheses were committed first
(`e93cb0da`). Results: `results/run_output.txt`, `results/results.json`. The scored run was the first
run.

**Scores: H1, H2, H3 supported (3 of 3), as predicted.** C1 passed.

All-off state of k-of-n threshold hubs, independent input noise:

| hub | η | II_e (PyPhi) | II_off (formula) | Φ | F (OR-style formula) | Φ / F | reported cut |
|---|---:|---:|---:|---:|---:|---:|---|
| 2-of-3 | 0.1 | 1.904175429 | 1.904175429 | 0.026980609 | 0.932175429 | 2.9% | {P1} / rest |
| 2-of-3 | 0.2 | 1.650047291 | 1.650047291 | 0.036623716 | 0.754047291 | 4.9% | {P1} / rest |
| 2-of-4 | 0.1 | 2.464564215 | 2.464564215 | 0.029590834 | 1.516864215 | 2.0% | {P1} / rest |
| 2-of-4 | 0.2 | 1.958182523 | 1.958182523 | 0.035822025 | 1.138982523 | 3.1% | {P1} / rest |
| 3-of-4 | 0.1 | 1.529540194 | 1.529540194 | 0.001424197 | 0.533240194 | 0.3% | {P1} / rest |
| 3-of-4 | 0.2 | 1.459962204 | 1.459962204 | 0.003834280 | 0.487162204 | 0.8% | {P1} / rest |

"{P1} / rest" is the 2-part cut that separates party P1 and cuts P1's link into the hub.

- **H1 SUPPORTED.** The specified effect state is all-off in every case, and PyPhi's II_e equals the
  formula to all nine printed digits.
- **H2 SUPPORTED.** Φ is 0.3%–4.9% of F, far below the 50% threshold.
- **H3 SUPPORTED.** The reported cut is never "hub alone". It is always the single-party cut {P1} / rest.

## What this means

- The intrinsic-information part of the OR argument carries over to threshold hubs unchanged.
- The Φ part does not. For OR hubs every cut ties (#1383), so the "hub ignores its inputs" value is
  Φ. For threshold hubs, cutting one party's link costs much less, because one party alone rarely
  decides a k-of-n vote. That single-party cut is the weakest link, and it sets Φ.
- This matches #1368, where the five-party majority's weakest cut was also {P1} / rest. The next
  closed form to try is the effect-side φ of a single-party cut.

## Limits

Three threshold hubs, two noise levels, all-off state only. No closed form for Φ itself yet.
