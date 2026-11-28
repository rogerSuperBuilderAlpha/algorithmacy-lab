# Hypotheses: where exactly does the quiet state stop being the strongest state? (written before any Φ was computed for the new grid points)

## What is being tested

`swap_state_switch` found that for OR_n voting groups with reading noise x and no flip noise, the quiet state (every node 0) is the strongest
state of the whole group up to a switch point and not beyond it, with the switch point only bracketed on a 0.025 grid: OR3 between 0.350 and
0.375, OR4 between 0.300 and 0.325, OR5 between 0.275 and 0.300. Beyond it the strongest state is S = 0 with every party 1 (the "target"
state), and the quiet state's Φ is negative (OR3 0.311846 at 0.350 and −0.159611 at 0.375). This study pins the switch down to 0.005 and adds n = 6.
Whole Φ = largest Φ of the whole group over reachable states (IIT 4.0, PyPhi pin `b78d0e342`); noise model `dummy_party_noise.noisy_tpm(w, 1, x, 0)`.

## What I saw while choosing this design (disclosed)

I re-read `swap_state_switch/results/results.json` (quiet-state and target-state Φ at every 0.025 grid point for n = 3, 4, 5). To size the n = 6
run I timed two single states for OR6 at x = 0.26: quiet state Φ 0.557248362602857 (positive), target state Φ 0.000411447537291608; each took about 150 seconds.
So I know n = 6 has not switched by 0.26. No other new Φ has been computed. The predicted intervals below were set by hand from the 0.025 brackets (a smooth guess of
switch(n) = 0.1625 + 0.6 / n for n = 3, 4, 5, then moved above 0.26 for n = 6 after the timing run); they are not fitted to any new data.

## Grid

OR3: x = 0.350, 0.355, …, 0.375 (6 points). OR4: 0.300 … 0.325 (6). OR5: 0.275 … 0.300 (6). All states of the whole group at each point.
OR6: x = 0.240, 0.245, …, 0.300 (13 points), only two states per point (quiet and target), because a full run would take hours; for n = 3, 4, 5 the two-state
result is also computed from the full run so the two definitions can be compared.
**Switch point** = the first grid x at which the quiet state is not a strongest state (for n = 6: the first x at which the target state's Φ is above the quiet state's Φ).

## Predictions

- **H1 (switch points, n = 3, 4, 5).** OR3 in [0.355, 0.370], OR4 in [0.305, 0.320], OR5 in [0.280, 0.295]. All three must hold.
- **H2 (n = 6).** The OR6 switch point is in [0.265, 0.285].
- **H3 (order).** The switch point falls with n (n = 3 > 4 > 5 > 6), and the gaps shrink: (x3 − x4) > (x4 − x5) > (x5 − x6).
- **H4 (a jump, not a slope).** For every n = 3 … 6 the quiet state's Φ is above 0.1 at the last grid point before the switch and below 0 at the first point at or after it. That is, the sign change happens inside one 0.005 step.
- **H5 (no return).** For n = 3, 4, 5, the quiet state is a strongest state at every grid point below the switch, and from the switch point on the target state is the strongest state at every grid point (6 of 6 grid points are consistent per n, 18 in all).
- **H6 (two-state shortcut).** For n = 3, 4, 5 the two-state switch point (target Φ above quiet Φ) equals the full-run switch point at every n.

Refuted predictions will be reported as refuted. Anything noticed in the results afterwards will be labelled post-hoc.
