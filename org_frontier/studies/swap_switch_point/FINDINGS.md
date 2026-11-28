# The quiet state stops being strongest at x = 0.360, 0.325, 0.295 and 0.270 for 3, 4, 5 and 6 voters, with the gaps shrinking by exactly 0.005 each time

**Correction (added later, 2026-11-28).** The switch points above are the first 0.005 grid points at which the quiet state is not strongest, so each true switch lies in the 0.005 interval just below. `switch_point_fine` located them to 0.001 (OR3 0.358, OR4 0.321, OR5 0.292, OR6 0.268; gaps 0.037, 0.029, 0.024; see `org_frontier/studies/switch_point_fine/FINDINGS.md`). The title's "gaps shrinking by exactly 0.005" was an artefact of the coarse grid and is refuted there (H3 of `switch_point_fine`).

Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`). Hypotheses committed first (`6feeb104a70a40892da8d8e0175081bdbe393143`). OR_n groups, reading noise x, no flip noise (`dummy_party_noise.noisy_tpm(w, 1, x, 0)`).
Grid step 0.005. n = 3, 4, 5: six points each with every reachable state; n = 6: 13 points (0.240 … 0.300) with two states per point (quiet = all nodes 0; target = S 0, all parties 1), because a full run takes hours.
Switch point = first x at which the quiet state is not a strongest state (n = 6: first x at which the target state's Φ exceeds the quiet state's). Control gate passed.
Disclosure: before writing the hypotheses I timed OR6 at x = 0.26 (quiet 0.557248362602857, target 0.000411447537291608), so I knew n = 6 had not switched by 0.26; the n = 6 box was set after that.
Results: `results/results.json`, `results/posthoc.json`.

**Scores: H2, H3, H4, H5, H6 supported; H1 refuted.**

- **H1 REFUTED (2 of 3 in their boxes).** OR3 0.360 (box 0.355 to 0.370, in), OR5 0.295 (box 0.280 to 0.295, in at the edge), OR4 **0.325** (box 0.305 to 0.320, out): the quiet state is still strongest at 0.320 and not at 0.325, which is the same point the 0.025 grid had already given.
- **H2 SUPPORTED.** OR6 switches at 0.270 (box 0.265 to 0.285).
- **H3 SUPPORTED.** Switch points 0.360 > 0.325 > 0.295 > 0.270; gaps 0.035 > 0.030 > 0.025.
- **H4 SUPPORTED (4 of 4).** The sign change happens inside one 0.005 step. Quiet-state Φ just before and at the switch: OR3 0.295737 → −0.181471; OR4 0.379397 → −0.192221; OR5 0.456372 → −0.190158; OR6 0.525783 → −0.181624.
- **H5 SUPPORTED (18 of 18).** For n = 3, 4, 5 the quiet state is strongest at every grid point below the switch and the target state is strongest at every point from the switch on.
- **H6 SUPPORTED (3 of 3).** The two-state switch points equal the full-run ones for n = 3, 4, 5.

## Post-hoc (found after seeing results.json; not pre-registered). `posthoc.py`

- The gaps between successive switch points are 0.035 (3 to 4), 0.030 (4 to 5), 0.025 (5 to 6): each is exactly 0.005 smaller than the last (second differences 0.005, 0.005). With a 0.005 grid this is consistent with a smooth curve but has only one independent check, so I do not claim a formula. If the pattern continued, n = 7 would switch at 0.250, which I have not run (OR7 needs hours per point).
- The quiet state's Φ at the switch is close to −0.18 to −0.19 for all four n (−0.1815, −0.1922, −0.1902, −0.1816). I do not know why it is negative.

## Limits

OR_n only, equal weights, no flip noise; n = 6 uses two states instead of all 128, so "the target state is strongest beyond the switch" is not checked at n = 6. Resolution 0.005.

## Reproduce

```sh
python org_frontier/studies/swap_switch_point/run.py --quick
python org_frontier/studies/swap_switch_point/run.py --write
python org_frontier/studies/swap_switch_point/posthoc.py --write
```

An AI assistant working as the open harness around IIT 4.0/PyPhi wrote the script and this report; every number is
printed by `run.py` / `posthoc.py` or stored in `results/`. No human review is claimed.
