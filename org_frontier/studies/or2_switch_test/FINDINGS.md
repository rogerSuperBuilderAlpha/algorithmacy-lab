# The 1/x line fails at two voters: no switch up to x = 0.408, and the post-hoc switch is at 0.409062, not 0.4022 to 0.4024

Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`), OR_n groups (S plus n parties, any one yes is enough), reading noise x, no flip noise. Hypotheses committed first (`e7894acdf9cc4c8ba3c0fba57d8891e5377c189b`).
Results: `results/results.json` (pre-registered grid), `results/posthoc.json` (post-hoc). Control gate passed.

**Scores: H4 supported; H1, H3, H7 refuted; H2, H5, H6 not tested (no switch on the grid).**

- **H1 REFUTED.** Predicted first switched grid point 0.403 for n = 2. On the whole pre-registered grid x = 0.398 … 0.408 the quiet state is still the strongest (quiet Φ 0.194129 at 0.398, 0.170794 at 0.408; target 0.060027 → 0.055410).
- **H2 NOT TESTED.** It needed a switch on the grid.
- **H3 REFUTED.** The gap s2 − s3 must be at least 0.408 − 0.358 = 0.050 (the pre-registered box was 0.040 to 0.048).
- **H4 SUPPORTED.** The gap is at least 0.050, above s3 − s4 = 0.037, so the gaps keep shrinking as parties are added.
- **H5, H6 NOT TESTED.** No switch on either grid.
- **H7 REFUTED.** n = 1 has no switch on 0.455 … 0.467. A single party leaves all four states exactly tied at every grid point (for example 0.0677588335761998 at x = 0.455), so the idea of a quiet state losing to a target state does not apply.

## Post-hoc (after seeing results.json; not scored)

- My grid stopped at 0.408; the true n = 2 switch is just above: the quiet state's Φ is 0.168514 at x = 0.409 and −0.132572 at x = 0.4095. Bisection puts the switch between **0.4090622 and 0.4090623** (0.0068 above the line's prediction).
- Bisection for n = 3 gives 0.357990 (between 0.3579893 and 0.3579902), inside the earlier (0.357, 0.358].
- Steps of 1/x per added voter: n = 2 → 3: 0.3488; n = 3 → 4: 0.3220; 4 → 5: 0.3094; 5 → 6: 0.3067 (the last three use the 0.001 grid points of `switch_point_fine`, so they carry about ±0.007, ±0.009, ±0.012 of grid error). The steps shrink instead of staying near 0.3145 to 0.3150, so the straight line is not a law.
- At n = 2 the picture is mirror-symmetric around x = 0.5: quiet Φ at 0.51 equals target Φ at 0.49 (0.007092 in both), and above 0.5 the quiet state is the strongest again. I have no explanation.
- Scan above the switch (n = 2, step 0.02 from 0.43): quiet Φ is negative up to 0.49 and positive from 0.51.

## Limits

Two voters only; the n = 2 switch is located by bisection of one yes/no test, not derived; no closed form for any switch.

## Reproduce

```sh
python org_frontier/studies/or2_switch_test/run.py --quick
python org_frontier/studies/or2_switch_test/run.py --write
python -m org_frontier.studies.or2_switch_test.posthoc --write
```

Scoring note: the first printed scores marked H2, H5 and H6 as refuted because the code had no "not tested" case; I changed the scoring block after seeing that no switch existed on the grid. No computed number changed.
An AI assistant working as the open harness around IIT 4.0/PyPhi wrote the script and this report; every number is printed by `run.py`/`posthoc.py` or stored in `results/`. No human review is claimed.
