# When AI runs ten times faster than human oversight, the human pair drops out of the system

*Exact IIT 4.0 results from `org_frontier/studies/asymmetric_clock_timescale_n4/` (135 networks, 26,064 exact `sia()` calls).*

In most organizations adopting AI, the human side and the machine side do not run on the same clock. An automated router or agent updates every second; human review and oversight update once a day or once a week. On an org chart, both sides are still wired into the same loop. The question is whether they still form one integrated system.

We tested this directly on a symmetric four-node loop `(H, A, R, O)`—two human/oversight nodes `{H, O}` sharing update rate `u_H`, and two AI/router nodes `{A, R}` sharing update rate `u_A`—across three decision rules (`AND`, `XOR`, and majority vote `MAJ`). Each node updates by its rule with probability `u_i` and holds its previous state with probability `1 - u_i`. We swept all 25 clock combinations `(u_H, u_A) in {0.10, 0.25, 0.50, 0.75, 1.00}^2` at 5% channel noise, plus a six-point noise sweep on the four corners, running exact IIT 4.0 `sia()` across all 16 states and all 11 candidate complexes of size 2 to 4.

## What happened

1. **Fast AI expels slow humans from the winning complex (H2 supported).**
   When the AI pair updates every step (`u_A = 1.0`) and the human pair updates 10% of the time (`u_H = 0.1`), the four-node whole `{H, A, R, O}` never wins a single state (`0/48` across all three rules). Human/oversight inclusion collapses to `0.0%` under `XOR`, `12.5%` under `MAJ`, and `18.75%` under `AND`. The fast AI pair `{A, R}` wins **23 states** while the slow human pair `{H, O}` wins **1**—and under `XOR`, `{A, R}` captures all `16/16` states cleanly.

2. **Majority voting hits a hard clock-speed cliff.**
   When both clocks run at full speed (`u_H = u_A = 1.0`), `MAJ` is by far the strongest integrator (`0.364185` bits at `eps = 0.05`, `0.500000` at `eps = 0.0`). But the moment *either* clock slows to `0.25` or `0.10`, whole-system `Φ_4` for `MAJ` drops to **exact `0.000000`** across all 16 states. Slowing one side does not merely dilute majority integration; it extinguishes it.

3. **Matched clocks beat one-sided acceleration on `AND`, while `XOR` actually prefers slight asymmetry (H1 & H4 refuted).**
   On `AND`, matched intermediate clocks `(0.50, 0.50)` (`0.045489` bits) beat speeding up AI alone to `(0.50, 1.00)` (`0.039702` bits). Even more surprisingly, `XOR` does *not* peak at full synchrony `(1.0, 1.0)` (`0.115111` bits): it peaks at `(1.0, 0.75)` and `(0.75, 1.0)` (`0.122868` bits, `+6.7%`), because slight state persistence on one side bridges the two parity sublattices of the 4-ring.

4. **Clock-swap symmetry and noise decay hold cleanly (H3 & H5 supported).**
   Swapping human and AI speeds produces identical clamped `Φ_4` across all `30/30` off-diagonal pairs (`max diff = 5.55e-17`), and all `12/12` corner trajectories decay monotonically to exact `0.000000` at `eps = 0.50` (C1 null pass).

5. **PyPhi 4.0 audit (H6 supported, C3 pass).**
   With `0/77` PyPhi files modified, the run reproduced `5/7` tracked upstream PyPhi 4.0 defects—including `8,825` unclamped negative raw `sia.phi` values (min `-1.000388`), `754/2,208` raw relabeling asymmetries (`0/2,208` after clamping), `642` `StateUnreachableError` exceptions at `eps = 0.0`, pickle message doubling on `StateUnreachableError`, and dead code at `pyphi/new_big_phi/__init__.py:350-352`.

**Takeaway:** Keeping humans "in the loop" on paper is not enough if their decision clock runs an order of magnitude slower than the AI loop. Under exact IIT 4.0, timescale mismatch alone turns a four-node human-AI ring into an autonomous two-node AI complex with the human pair causally excluded.
