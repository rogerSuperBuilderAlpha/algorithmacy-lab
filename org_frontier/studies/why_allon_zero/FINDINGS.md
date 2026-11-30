# Findings: why the score is zero when the mediator and all three parties are on

Hypotheses were committed first at `41eb1079ca964d0c945ac756599bddab7a65ce9f` (`study/nov30-why-allon-zero-hyp`). The run used that text as written. H1, H2, H3, H4, H5, and H6 SUPPORTED. PyPhi 1.2.1.dev1470+gb78d0e342. The `--quick` control is the published five-node (2,1) "and" e=0.0 cell.

## Disclosure

The pre-registered cut string in `hypotheses.md` had an extra trailing 0 (50 characters). The 7×7 incoming-only matrix described in words in that same file is the 49-character string `0000001000000100000010000001000000100000010000000`. The runner used that described matrix. No hypothesis was changed.

## Method

The six `learner_two_relays` networks and the four states 1111001, 1111101, 1111011, and 1111111 (24 cases), plus the contrast state 0000001 in tight (2,1) "and" e=0.0. Controls passed: C1; the published five-node (2,1) "and" e=0.0 state 00001, whole-group φ = −0.16212407515427057, MIP `0000100001000010000111110`, incoming-only φ = 0; and at the seven-node contrast state 0000001, whole-group φ = −0.1313205008749592.

## Outcomes

- H1 SUPPORTED: in all 24 cases, whole-group φ is exactly 0.0.
- H2 SUPPORTED: in all 24 cases, the incoming-only isolation of L scores exactly 0.0.
- H3 SUPPORTED: in all 24 cases, the cheapest-cut string is `0000001000000100000010000001000000100000010000000` (incoming-only isolation of L).
- H4 SUPPORTED: in all 24 cases, on both the cause side and the effect side, the incoming-only cut's full partitioned list equals its full forward list (maximum absolute difference 0.0).
- H5 SUPPORTED: in every cell, P(L_{t+1} = 1 | state) = 1.0 at all 64 states with L = 1 (range 0.0).
- H6 SUPPORTED: at tight (2,1) "and" e=0.0 state 0000001, the incoming-only isolation of L still scores exactly 0.0, with matching lists on both sides (difference 0.0), but the cheapest-cut string is `0000001000000100000010000001000000100000011111110` (the two-way isolation of L), and whole-group φ = −0.1313205008749592.

## Post hoc (not scored)

I did not try to name the six other tight-cell learner-on states that also scored 0 in `learner_two_relays`. I did not ask whether other cuts also score 0 at the four named states.
