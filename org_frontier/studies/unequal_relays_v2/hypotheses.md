# Two relays with different flip rates, second pre-registration

Fixed before this study's computation (Nov 28, 2026).

## History (disclosure)

An earlier `unequal_relays` existed. Its hypotheses were committed at `aca6ce15` (branch `study/nov28-relay-chains`), it **was run, and I saw
its outputs**: eight two-relay cases, one-relay Φ1 at q = 0.05, 0.1, 0.2, 0.3, hypotheses H1, H2 and H5 refuted and H3, H4 supported,
and a relation found after that run, Φ2(q1, q2) = (1 − min q) × Φ1(max q), true in all 8 cases to 4e-16. It was never registered or merged.
It imported code from `three_relays`, whose own check later failed; `relay_control_diagnosis` showed that failure was a wrong expected
value for three relays, not a code bug, and that the two-relay code matches `delay_quorum`. This study does not re-score that run.
It tests the post-hoc relation on rates the earlier run never used (that run's own backlog item 1), with controls taken only from
stored results of merged studies (no expectation extended from other cases).

## Model

Chain S → B1 → B2 → three parties (six nodes), B1 flips with q1, B2 with q2, parties copy B2 (`three_relays.run.relay_tpm`).
Cells: OR3 r = 0, OR3 r = 0.1, MAJ3 r = 0.1. Rate pairs (q1, q2) = (0.15, 0.4), (0.4, 0.15), (0.02, 0.45), (0.45, 0.02) in all three cells
(12 two-relay cases). One-relay whole Φ, Φ1(q), at q = 0.02, 0.15, 0.4, 0.45 in each cell (12 cases) as inputs to the relation.
Whole Φ = largest full-group φ over reachable states; subsets are not computed.

## Controls (a gate; the run stops as written otherwise; all from stored merged results)

- C1: one relay at q = 0.1 and 0.2 in all three cells reproduces `noisy_relay` to 1e-6 (OR3 r = 0: 0.763197, 0.542458; OR3 r = 0.1:
  0.556371, 0.395452; MAJ3 r = 0.1: 0.024283, 0.021584).
- C2: two relays at equal rates (0.1, 0.1) in OR3 r = 0 reproduces `two_relays` (0.686877).
- C3: two relays at (0, 0) in all three cells reproduce `delay_quorum` d = 2 (OR3 r = 0: 1.0; OR3 r = 0.1: 0.729; MAJ3 r = 0.1: 0.026981) to 1e-6.

## Outcomes (threshold 1e-6 unless stated)

- H1: the relation Φ2(q1, q2) = (1 − min q) × Φ1(max q), with Φ1 computed in this run, holds in all 12 cases.
- H2: swapping the two rates gives the same whole Φ to 1e-9 in all 6 pairs of cases.
- H3: MAJ3 r = 0.1: Φ2 = (1 − q1)(1 − q2) × 0.026980609 in all 4 cases.
- H4: OR3 r = 0: Φ1(0.4) is in [0.10, 0.25] and Φ1(0.45) in [0.04, 0.17].
- H5: the numbers of reachable states with positive full-group φ: at r = 0 exactly 4 of 16 (all with S = 0 and parties 0, equal φ to 1e-9), and at r = 0.1 all 16, in every two-relay case. (Read from the earlier run's rates, so not blind.)

The result is scored as stated; a refuted outcome is reported as refuted. Post-hoc findings are labelled.
