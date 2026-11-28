# The swap law fails exactly where the strongest state of the reading-noise-only group changes, and a different form fits all 27 cases

Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`). Hypotheses committed first (`3d4c403c`, `hypotheses.md`) with the disclosure that I had
printed per-state Φ for OR3, AND3, OR4 and OR5 at a handful of noise values before choosing the design. 62 cases, no
exploration runs after the commit, control gate passed. Results: `results/results.json`, `results/posthoc.json`.
W(η, ε) is the whole Φ (largest Φ of the whole group over reachable states); "quiet state" is every node 0 for OR_n.

**Scores: H1 REFUTED, H1b SUPPORTED, H2 SUPPORTED, H3 SUPPORTED, H4 REFUTED, H5 SUPPORTED.**

- **H1 REFUTED (1 of 3 exact).** Smallest reading noise at which the quiet state stops being the strongest state of W(x, 0):
  OR3 0.375 (predicted 0.400, one step early), OR4 0.325 (predicted 0.325, exact), OR5 0.300 (predicted 0.275, one step
  late). Grid step 0.025. At that point the whole Φ drops sharply: OR3 0.311846 at x = 0.35 to 0.025598 at x = 0.375; OR4
  0.466204 at 0.30 to 0.008693 at 0.325; OR5 0.536868 at 0.275 to 0.002339 at 0.30.
- **H1b SUPPORTED (3 of 3).** Above the switch point the strongest state is S = 0 with all parties 1 at every larger scan value
  (OR3 to 0.475, OR4 to 0.475, OR5 to 0.350) and never returns to the quiet state.
- **H2 SUPPORTED (27 of 27).** With ε above η, the swap law is a hit exactly when ε is below the measured switch point,
  at all three η values (0.025, 0.10, 0.20). Hits: OR3 3 of 12 (ε = 0.30 only), OR4 3 of 12 (ε = 0.30 only), OR5 1 of 3 (ε = 0.25).
  My guessed switch points would have given 6, 3 and 1; the OR3 count differs because its switch point is 0.375, not 0.400.
- **H3 SUPPORTED (27 of 27).** The quiet state is the strongest state of W(η, ε) in every case, hits and misses alike.
- **H4 REFUTED.** The measured whole Φ is at least the law value in 27 of 27 cases (the floor holds), but "more than 4 times at
  every miss" fails: OR3 at ε = 0.475 gives ratio 3.743 (3 cases, one per η). Other ratios at misses: OR3 9.211 (ε = 0.375)
  and 5.841 (0.425); OR4 20.592, 10.583, 5.526; OR5 174.398 (ε = 0.30), 67.544 (0.35). For each rule and ε the ratio is the same at all
  three η values.
- **H5 SUPPORTED (8 of 8).** AND3 and AND4 give whole Φ identical to OR3 and OR4 to 1e-9 relative, with the bit-flipped strongest state.

## Post-hoc (found after seeing results.json; not pre-registered)

`posthoc.py` was written after I saw that the ratio at a miss did not depend on η. It tests whole Φ = (1 − η)^n · W(0, ε), the
same form with the roles of the two noises reversed (W(0, ε): no reading noise, party flip rate ε, computed as its own run).
- It matches the measured whole Φ at 27 of 27 cases (OR3 12, OR4 12, OR5 3), to 1e-9 relative; the swap law matched 7 of 27.
- It also matches the five misses of `noise_swap` (OR3 and AND3 at (0.15, 0.45), OR4 and AND4 and OR5 at (0.05, 0.35)):
  0.042148287, 0.220133967 and 0.169915906.
- So for ε > η the reading noise costs (1 − η)^n and the party flips set the starting Φ; for ε ≤ η it is the other way round.
  Both forms agree while the quiet state is the strongest state of the reading-noise-only group (ε below the switch point).

## Limits

Three vote sizes, equal weights, symmetric party flips, noise grid with step 0.025. The post-hoc form is a description tested on
the cases already in hand plus five earlier ones, with no fresh holdout. I do not know why the quiet state's Φ at large
reading noise goes negative (−0.16 for OR3 at 0.375), or why the switch point sits between 0.35 and 0.375 for n = 3, 0.30 and 0.325 for n = 4, and 0.275 and 0.30 for n = 5.
Non-extreme votes were not tested.

## Reproduce

```sh
python org_frontier/studies/swap_state_switch/run.py --quick
python org_frontier/studies/swap_state_switch/run.py --write
python org_frontier/studies/swap_state_switch/posthoc.py --write
```

An AI assistant working as the open harness around IIT 4.0/PyPhi wrote the script and this report; every number is
printed by `run.py` / `posthoc.py` or stored in `results/`. No human review is claimed.
