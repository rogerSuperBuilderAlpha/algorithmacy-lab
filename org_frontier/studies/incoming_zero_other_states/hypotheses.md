# Does the incoming-only cut score 0 at every state where the learner is on?

Fixed before this study's computation (Nov 30, 2026). Follow-up to `incoming_cut_zero`, backlog item 1.

## Gap

`incoming_cut_zero` found that, in each of six networks, when L is already on, P(L_{t+1} = 1 | state) is exactly 1.0 for every setting of the other units. At the one published L = 1 state (00001), the incoming-only isolation of L scores 0, and its full forward and partitioned repertoires are identical. The open question is whether that zero holds at every reachable state with L = 1, not only at 00001.

## What I did before writing this (disclosure, not blind)

I read the published TPM identity (P(L_{t+1} = 1 | L = 1) = 1.0 in all 16 settings, all six networks) and the incoming-only score of 0 at state 00001, all from `incoming_cut_zero`. I have not listed the reachable L = 1 states of these networks, and I have not scored the incoming-only cut at any state other than 00001 (and the published L = 0 counterparts from earlier studies, which were not incoming-only scores).

## Model

Exactly the six `noisy_readers` networks from `incoming_cut_zero`: pairs (2,1), (3,1), (3,2) in "and" e = 0.0 and in "or" e = 0.5, r = 0.1. For each network, every reachable state is listed. At each reachable state with L = 1, the incoming-only isolation (`0000100001000010000100000`) is scored with `evaluate_partition`. The same cut is also scored at each reachable state with L = 0, as a contrast.

Controls (a gate; the run stops as written, writes the failure, and scores nothing if they fail): the repo's C1 gate; at (2,1) "and" e = 0.0 state 00001, `sia` recovers the stored whole-group φ −0.16212407515427057 to 1e-9 and the MIP cut string is the published two-way cut `0000100001000010000111110`; and in that same case, `evaluate_partition` on the incoming-only cut recovers system φ = 0 to 1e-12.

A score is treated as zero when its absolute value is ≤ 1e-12.

## Outcomes

- H1: in every network, at every reachable state with L = 1, the incoming-only cut's system φ is 0.
- H2: in every such L = 1 state, on both the cause side and the effect side, the partitioned probability at the specified state equals the forward probability (absolute difference ≤ 1e-12).
- H3 (contrast): it is not true that the incoming-only cut scores 0 at every reachable L = 0 state. In at least one network, some reachable L = 0 state has incoming-only |φ| > 1e-12.

Scored as written. A refuted outcome is reported as refuted. Anything else computed afterwards is labelled post hoc.
