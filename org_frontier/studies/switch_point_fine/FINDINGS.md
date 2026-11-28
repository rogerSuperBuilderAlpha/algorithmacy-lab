# The switch points to 0.001 are 0.358, 0.321, 0.292 and 0.268 for 3, 4, 5 and 6 voters; the "gaps shrink by 0.005" pattern was a grid artefact

Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`). Hypotheses committed first (`d563b2bbdc1d7b0ed7f3155a3045ab5a4656211f`). OR_n groups, reading noise x, no flip noise.
Four new grid points per n at step 0.001 inside the 0.005 interval from `swap_switch_point` (OR3 0.356 … 0.359, OR4 0.321 … 0.324, OR5 0.291 … 0.294, OR6 0.266 … 0.269); n = 3, 4, 5 with every reachable state, n = 6 with the quiet and target states only.
The interval ends are taken from the earlier study. Control gate passed. Results: `results/results.json`, `results/posthoc.json`.
Disclosure: I had no model for where in a 0.005 step the switch falls; the boxes were a hand-set guess toward each middle. For OR4 the switch is the lowest point on the fine grid (0.321), so it lies in (0.320, 0.321] and is not resolved further.

**Scores: H2, H4, H5, H6 supported; H1 and H3 refuted.**

- **H1 REFUTED (3 of 4 inside).** OR3 0.358 (box 0.357 to 0.359, in), OR5 0.292 (box 0.292 to 0.294, in at the edge), OR6 0.268 (box 0.267 to 0.269, in), OR4 **0.321** (box 0.322 to 0.324, out).
- **H2 SUPPORTED (4 of 4).** The quiet state's Φ is positive above 0.1 right before the switch and negative at it: OR3 0.289421 → −0.184415 (0.357 → 0.358), OR4 0.379397 → −0.198157 (0.320 → 0.321), OR5 0.451345 → −0.194677 (0.291 → 0.292), OR6 0.513599 → −0.184697 (0.267 → 0.268). The drop is still a single 0.001 step.
- **H3 REFUTED.** The gaps between switch points are 0.037, 0.029, 0.024; the second differences are 0.008 and 0.005. The first is outside [0.003, 0.007]. The 0.005-per-step pattern from the 0.005 grid was not real.
- **H4 SUPPORTED.** 0.358 > 0.321 > 0.292 > 0.268, with gaps 0.037 > 0.029 > 0.024.
- **H5 SUPPORTED.** Every new point below an n's switch has the quiet state strongest and every one from the switch on does not (n = 3, 4, 5 full; n = 6 two-state).
- **H6 SUPPORTED.** The two-state switch equals the full-state switch for n = 3 (0.358) and n = 4 (0.321).

## Post-hoc (found after seeing results.json; not scored). `posthoc.py`

- 1/x at the four switch points is 2.7933, 3.1153, 3.4247, 3.7313; it rises by 0.3220, 0.3094 and 0.3067 per added voter. Each switch lies in (x − 0.001, x], so each 1/x is uncertain by about 0.008 to 0.014. A straight line 1/x = b + c·n fits all four intervals, but only for slopes c between 0.3145 and 0.3150. Extending that line gives n = 2 at 0.4022 to 0.4024 and n = 7 at 0.2463 to 0.2464. I did not run either; the line was fitted to these four points, so it is a candidate, not a result.

## Limits

OR_n only, no flip noise, step 0.001; n = 6 uses two states, so "the target state is strongest beyond the switch" is not checked at n = 6; OR4's switch is not resolved below the first fine point.

## Reproduce

```sh
python org_frontier/studies/switch_point_fine/run.py --quick
python org_frontier/studies/switch_point_fine/run.py --write
python org_frontier/studies/switch_point_fine/posthoc.py --write
```

An AI assistant working as the open harness around IIT 4.0/PyPhi wrote the script and this report; every number is printed by `run.py` / `posthoc.py` or stored in `results/`. No human review is claimed.
