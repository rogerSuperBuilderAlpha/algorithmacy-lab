# Findings: a mediator that also learns

Hypotheses were committed first at `a8f6e3eb7e684abc672fe4f748cc86e5e0082d67` (`study/nov30-mediator-also-learns-hyp`). The run used that text as written. H1–H5 all SUPPORTED. No prediction failed. PyPhi 1.2.1.dev1470+gb78d0e342. The `--quick` control is the published five-node (2,1) "and" e=0.0 cell only.

## Method (disclosed before the run)

A state is scored only if PyPhi will build a full-group subsystem there. `VALIDATE_SUBSYSTEM_STATES` is turned off only while scoring the 21 one- and two-node subsets, then restored. That method was taken from the disclosed fix in `second_latch_learner` and was written into `run.py` before this run. The forward path from 000000 is every state reachable from everyone-off by walking the TPM along next states with positive probability.

Controls passed: C1; and at the published five-node (2,1) "and" e=0.0 state 00001, whole-group φ = −0.16212407515427057, MIP `0000100001000010000111110`, incoming-only φ = 0, and at 00000 incoming-only φ = 0.011352526476231807.

## Outcomes

- H1 SUPPORTED: in all six networks, no state on the forward path from 000000 has L=1 and SM=0. The forward path has 4 states in each "and" e=0.0 network and 48 states in each "or" e=0.5 network.
- H2 SUPPORTED: each network has PyPhi-buildable states with SM=1 and L=0 (2 of 10 in each "and" network; 16 of 64 in each "or" network).
- H3 SUPPORTED: incoming-to-L φ is exactly 0 at every PyPhi-buildable L=1 state (6 per "and" network, 32 per "or" network). Both named incoming cuts were found in every network.
- H4 SUPPORTED: incoming-to-SM φ is exactly 0 at every PyPhi-buildable SM=1 state (6 per "and" network, 32 per "or" network).
- H5 SUPPORTED: at every PyPhi-buildable state of every network (222 states in all), whole-group φ ≤ the strongest 1- or 2-node subset. Gap (best subset minus whole) min 0.0057823642090458855, max 1.550312989077169.

## Featured numbers

All from the `--write` run. State bits are S, P1, P2, P3, L, SM.

"and" e=0.0 (2,1), 10 PyPhi-buildable states, 4 on the forward path (000000, 100000, 000001, 100001):

- 000000 (both off, on the path): whole 0.0 / best 1.0000000000000004
- 000001 (only SM, on the path): whole 0.0 / best 1.0
- 000010 (only L, not on the path): whole −0.08418289149913348 / best 1.0; incoming-to-L 0.0
- 000011 (both on, not on the path): whole −0.08418289149913338 / best 0.9335922042235931
- 111111 (both on, not on the path): whole 0.0 / best 0.0057823642090458855

"or" e=0.5 (2,1), 64 PyPhi-buildable states, 48 on the forward path:

- 000000 (both off, on the path): whole 0.011312792633564996 / best 1.0000000000000004
- 000001 (only SM, on the path): whole −0.01630613569774353 / best 1.0; incoming-to-SM 0.0
- 000010 (only L, not on the path): whole −0.08418289149913348 / best 1.0; incoming-to-L 0.0
- 111111 (both on, on the path): whole 0.0 / best 0.0057823642090458855

## Post hoc (not scored)

PyPhi will build a full-group subsystem at some L=1 SM=0 states: 2 of 10 in each "and" network (000010 and 100010) and 16 of 64 in each "or" network. None of those states lie on the forward path from 000000 (0 of 2 in each "and" network; 0 of 16 in each "or" network). In each "and" network the forward path from everyone-off never turns L on at all: its four states are only both-off and only-SM. In each "or" network the forward path includes both-off, only-SM, and both-on states, and still no only-L states. Every only-SM PyPhi-buildable state does lie on the forward path.
