# Findings: why two tight-network zeros with the mediator on and the parties off score 0, and the other two do not

Hypotheses were fixed in `hypotheses.md` at commit `2c6a4b07c69dcebbc052ba5233cfd166c51e7a97` before any run. The run used PyPhi `1.2.1.dev1470+gb78d0e342`. Controls passed: the C1 gate, and the published five-person (2,1) "and" e=0.0 state 00001 control (whole-group φ = −0.16212407515427057, MIP `0000100001000010000111110`, incoming-only φ = 0).

All five pre-registered predictions held.

H1 SUPPORTED. In all three tight cells, whole-group φ is exactly 0 at 1000011 and at 1000111.

H2 SUPPORTED. In all three tight cells, whole-group φ is below 0 at 1000001 and at 1000101. The published scores were recovered to 1e-9: tight (2,1) both states −0.1313205008749591; tight (3,1) both states −0.14473647884749347; tight (3,2) both states −0.01566731956185397.

H3 SUPPORTED. In all 12 cases, the incoming-only isolation of L scores exactly 0. On both the cause side and the effect side, the partitioned probability list equals the forward list.

H4 SUPPORTED. In all three tight cells, at 1000011 and at 1000111, the cheapest-cut string is that incoming-only isolation of L (`0000001000000100000010000001000000100000010000000`).

H5 SUPPORTED. In all three tight cells, at 1000001 and at 1000101, the cheapest-cut string is not that incoming-only isolation.

The reading is the same as in `why_allon_zero`: the free incoming-only cut is available in all four states, and it is the cheapest cut at the two zeros, so those scores are 0; at the other two states a cheaper cut is found, so the score is below 0.

Post hoc, not as a prediction: in all six non-zero cases, the cheapest-cut string is the same, `0000001000000100000010000001000000100000011111110`. That cut blocks every link into the learner and every link out of the learner (a two-way isolation of L). This study did not try to name that cheaper cut in advance, and it does not explain why that cut is cheaper only when the second relay is off.

Reproduce: `python org_frontier/studies/why_two_tight_relay_zeros/run.py --quick` prints `(2,1) and e=0.0 state=00001 full-group phi=-0.162124 mip=0000100001000010000111110 incoming_phi=0.000000`.
