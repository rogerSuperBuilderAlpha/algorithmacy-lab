# The OR switch for 4, 5 and 6 voters is at 0.320830, 0.291648 and in (0.2679, 0.2680]; the steps of 1/x keep shrinking

Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`), OR_n = S plus n parties, any one yes is enough, reading noise x (`noisy_tpm((1,)*n, 1, x, 0)`). Hypotheses committed first (`3bdb096a031bede0a7f00fcff1f6209861ae9831`).
Results: `results/results.json` (pre-registered grids), `results/posthoc.json` (post-hoc). Control gate passed.
Disclosure: before the hypotheses I had seen the 0.001 brackets from `switch_point_fine` and the n = 2, 3 bisections from `or2_switch_test`; I computed no Φ for n = 4, 5, 6 inside the intervals tested. After the full run I changed the `--quick` branch (OR3 → OR4 at 0.3208, 0.3209); no result number is affected.

**Scores: H2, H3, H4, H5, H6, H7 supported; H1 refuted.**

- **H1 REFUTED.** The first switched OR4 grid point is 0.3209, not in [0.3203, 0.3207]. The quiet state is still strongest at 0.3208 (Φ 0.376169) and is gone at 0.3209 (quiet −0.198306, target 0.008564).
- **H2 SUPPORTED (3 of 3).** Quiet Φ just before the switch is 0.376169 (n = 4), 0.448349 (n = 5), 0.508189 (n = 6); at the switch it is −0.198306, −0.195132, −0.184697.
- **H3 SUPPORTED.** With the first switched grid points 0.3209, 0.2917, 0.2680 and s2 = 0.409062, s3 = 0.357990, the steps of 1/x are 0.348757 (2→3), 0.322861 (3→4), 0.311944 (4→5), 0.303164 (5→6): strictly decreasing.
- **H4 SUPPORTED.** The 5→6 step is 0.303164 (box 0.295 to 0.315).
- **H5 SUPPORTED.** The full-state run at the n = 4 bracket agrees with the two-state call: quiet strongest at 0.3208, not at 0.3209 (target state 01111 is strongest there, Φ 0.008564).
- **H6 SUPPORTED.** No return: for n = 4, 5, 6 the target beats the quiet state at every grid point from the first switched point up and not below.
- **H7 SUPPORTED.** The first point is not switched and the last is switched, for n = 4, 5, 6.

## Post-hoc (after seeing results.json; not scored)

- **OR4 switch** is in (0.3208297, 0.3208305]; **OR5 switch** in (0.2916477, 0.2916484] (bisection to 10⁻⁶ using quiet vs target). OR6 only to the grid: in (0.2679, 0.2680].
- **Steps of 1/x from the bisected values:** 0.348758 (2→3), 0.323537 (3→4), 0.311875 (4→5). Still strictly decreasing. The grid-level 3→4 value (0.322861) was 0.0007 low because the grid upper end rounds the switch up.
- **Ratio of successive steps:** 0.928 (3→4 over 2→3), 0.964 (4→5 over 3→4). The ratio rises, so the steps are not shrinking by a fixed factor; I did not fit a law.

## Limits

n = 6 is known only to 0.0001. Two-state calls (quiet, target) except at the n = 4 bracket. One rule family, flip noise 0. Nothing here explains why the quiet state collapses.

## Reproduce

`python org_frontier/studies/or_switch_fine4/run.py --quick`, then `run.py --write` and `posthoc.py --write`.
