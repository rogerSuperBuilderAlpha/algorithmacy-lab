# Findings: the three_relays control expectation was wrong

PyPhi pin `b78d0e342`; hypotheses and decision rule committed in `f790f096` before the run. The control (stored `delay_quorum` values) passed.

| check | result |
|---|---|
| `delay_quorum` rows | d = 0, 1, 2 only (H1) |
| `relay_tpm` == `delay_tpm` at q = 0, 1–3 relays | equal to 1e-12 |
| whole Φ at 1 and 2 relays, OR3 r = 0 | 1.000000, 1.000000 (`delay_quorum`: 1.0, 1.0) |
| whole Φ at 1 and 2 relays, OR3 r = 0.1 | 0.729000, 0.729000 (0.729, 0.729) |
| whole Φ at 1 and 2 relays, MAJ3 r = 0.1 | 0.026981, 0.026981 (same) |
| 3 relays, OR3 r = 0, all-zero state, `delay_quorum`'s builder | 2.0; the wrapper gives 2.0 |
| same state, full search over 61,888 cuts | 2.0 |

- H1 supported. H2 supported (6 of 6). H3 supported. H4 supported.
- **H5 refuted:** I predicted the number of ones in PyPhi's cut matrix would equal φ (1, 1, 2). They are 6, 9 and 26 (φ is 1, 1, 2).
- **Verdict (decision rule fixed in advance): wrong control expectation.** No factor-2 bug in the `three_relays` code was found, and PyPhi's
  early stop did not inflate the value.

What this does not show: why three relays doubles φ while one and two relays give the same value; the r = 0.1 value at three relays (1.458) was
not recomputed here (only the failed run's log has it); MAJ3 at three relays was not rechecked. The original `three_relays` run was not
re-scored.

Limits: one state (all zeros), OR3 r = 0 for the three-relay check.
