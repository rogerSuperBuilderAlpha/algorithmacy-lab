# The weakest seam changes exactly when the coordinator-on state overtakes the all-off state, and the formula predicted it at six and seven people

All nine hypotheses were supported. The coordinator-side switch from the complete cut to a two-part cut is a change in which state PyPhi specifies for the effect. The rate at which it happens, r*(n), is the root of ii0 = ii1 below. The pre-registered roots were 0.409062, 0.357989, 0.320830, 0.291648 for n = 2..5 and 0.267997 and 0.248445 for n = 6, 7. The new cells at n = 6 (0.26 below, 0.27 above) and n = 7 (0.24 below, 0.25 above) switched on exactly the predicted side.

Hypotheses were committed (`7b577f9e`) before any computation. The formula was generalised from one inspection of two PyPhi states (n = 3, r = 0.35 and 0.36), disclosed in `hypotheses.md`. H1–H3 and H8 re-score cells whose partition pattern an earlier scan had already seen; they check the formula against that stored behaviour and are not independent new discoveries. H4–H7 use cells that were never computed. Exact IIT 4.0 φ, PyPhi pin `b78d0e342`, "any yes" rule, state all nodes 0.

## Formula

With a = (1 − r)^n:

- ii0(n, r) = a · log2(a · 2^(n+1)), the intrinsic information of the all-off effect state.
- ii1(n, r) = (1 − a) · log2(2(1 − a) / (1 − 2^(−n))), the intrinsic information of "coordinator on, everyone else off".
- The specified effect state is whichever is larger. The minimum partition has two parts exactly when it is "coordinator on".

## Scores

- **H1 SUPPORTED, 108/108.** The specified effect state is all-off below r*(n) and "coordinator on" above it (n = 2..5, r = 0.20 to 0.46, step 0.01).
- **H2 SUPPORTED, 108/108.** The specified state's intrinsic information equals max(ii0, ii1); largest difference 4.0e-15.
- **H3 SUPPORTED, 108/108.** The minimum partition has two parts exactly when the state is "coordinator on", otherwise n + 1 parts.
- **H4 SUPPORTED, 2/2.** n = 6: r = 0.26 gives 7 parts and all-off; r = 0.27 gives 2 parts and "coordinator on".
- **H5 SUPPORTED, 2/2.** n = 7: r = 0.24 gives 8 parts and all-off; r = 0.25 gives 2 parts and "coordinator on". (The four n = 6 and 7 cells were stored in `results_big.json`; they took about 30 minutes on a busy machine.)
- **H6 SUPPORTED, 50/50.** In every cell where the state is "coordinator on" (48 in the scan, plus n = 6 at 0.27 and n = 7 at 0.25), effect φ equals p′ · log2(p′/q′) with p′ = 1 − (1 − r)^n, q′ = 1 − 2^(−n).
- **H7 SUPPORTED, 4/4.** With people-side noise at r = 0.49, the specified effect state is all-off and effect φ equals n · (1 − r)^n · (1 + log2(1 − r)): 0.014862, 0.011369, 0.007731, 0.004929 for n = 2..5.
- **H8 SUPPORTED, 108 + 48.** Coordinator-side cause φ equals the `noise_formula` formula in 108 of 108 cells (8a), and system φ equals effect φ in all 48 "coordinator on" cells (8b).

## Switch rates

| n | predicted r* | last all-off rate on the grid | first "coordinator on" rate |
|---:|---:|---:|---:|
| 2 | 0.409062 | 0.40 | 0.41 |
| 3 | 0.357989 | 0.35 | 0.36 |
| 4 | 0.320830 | 0.32 | 0.33 |
| 5 | 0.291648 | 0.29 | 0.30 |
| 6 | 0.267997 | 0.26 (new) | 0.27 (new) |
| 7 | 0.248445 | 0.24 (new) | 0.25 (new) |

New cells, coordinator-side noise: n = 6, r = 0.26: effect φ 0.557248, cause φ 0.557248, parts 7; r = 0.27: effect φ −0.181624, cause φ 0.495742, parts 2. n = 7, r = 0.24: effect φ 0.619272, cause φ 0.619272, parts 8; r = 0.25: effect φ −0.169305, cause φ 0.546581, parts 2. Source: [results/results.json](results/results.json), [results/results_big.json](results/results_big.json).

## What it means

Past r*(n), the coordinator-on state is the one PyPhi specifies going forward, and in that state the forward value is negative, so the pairing from `noise_formula` (the system φ equals the people-side effect value) ends there. Cause φ is untouched by the switch.

## Limits

"Any yes" only, the all-off state only, two candidate effect states. The rates for n = 8 and above are predicted (0.232016 for n = 8) but not computed. The formula matches PyPhi's reported intrinsic information; the unconstrained values 2^(−(n+1)) and (1 − 2^(−n))/2 are read from PyPhi's output rather than derived from its definitions.

## Reproduce

```sh
python org_frontier/studies/switch_law/run.py --quick          # CI subset, ~7 s
python org_frontier/studies/switch_law/run.py --write          # scan, ~1 min with 3 workers
python org_frontier/studies/switch_law/run.py --big --write    # n = 6, 7 cells, ~30 min on a busy machine
```
