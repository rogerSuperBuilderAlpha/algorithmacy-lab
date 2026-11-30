# Findings: a learner that can forget, in the published noisy-readers networks

Hypotheses were committed first at `9d286f09f39b142f785bd48a2a6695c57439ebe3` (`study/nov30-forgetful-noisy-readers-hyp`). The run used that text as written. H1, H3, and H4 SUPPORTED. H2 REFUTED. PyPhi 1.2.1.dev1470+gb78d0e342. The `--quick` control is the published five-node (2,1) "and" e=0.0 cell at f = 0 only.

## Method

A state is scored only if PyPhi will build a full-group subsystem there. Controls passed: C1; and at the published five-node (2,1) "and" e=0.0 state 00001 with f = 0, whole-group φ = −0.16212407515427057, MIP `0000100001000010000111110`, incoming-only φ = 0, and at 00000 incoming-only φ = 0.011352526476231807.

## Outcomes

- H1 SUPPORTED: incoming-to-L φ is exactly 0 at every PyPhi-buildable L=1 state in all twelve networks (4 such states in each tight-cell network, 16 in each loose-cell network).
- H2 REFUTED: I predicted that the whole-group φ at state 00001 would differ from the stored f = 0 value by more than 1e-9 in all twelve networks. That held in all six tight-cell ("and" e=0.0) runs and failed in all six loose-cell ("or" e=0.5) runs, where the 00001 score matched the stored f = 0 value to machine precision (largest absolute difference 3.9e-17).
- H3 SUPPORTED: in all three "or" networks, at both f = 0.1 and f = 0.5, the forward path from 00000 contains 16 L=1 states, and at least one of those on-states has a positive-probability next state with L=0.
- H4 SUPPORTED: in all three "and" networks, at both forgetting rates, no state on the forward path from 00000 has L=1. That path has two states (00000 and 10000) in each tight-cell network.

## Featured numbers

All from the `--write` run. State bits are S, P1, P2, P3, L. Stored f = 0 whole-group scores at 00001 were recomputed before the hypotheses were written.

Tight cell, "and" e=0.0, 8 PyPhi-buildable states, 4 with L=1, 2 on the forward path:

| pair | f | 00000 whole | 00000 incoming | 00001 whole | stored f=0 at 00001 |
|---|---:|---:|---:|---:|---:|
| (2, 1) | 0.1 | 0.0 | 0.010054082033801407 | −0.15770824431349295 | −0.16212407515427057 |
| (2, 1) | 0.5 | 0.0 | 0.005246427799193645 | −0.15770824431349303 | −0.16212407515427057 |
| (3, 1) | 0.1 | 0.0 | 0.0060218843835365835 | −0.16081830983054837 | −0.17868701092283154 |
| (3, 1) | 0.5 | 0.0 | 0.0031854840699997652 | −0.1405877347937307 | −0.17868701092283154 |
| (3, 2) | 0.1 | 0.0 | 0.005894266938402616 | −0.017408132846504144 | −0.01934236982944921 |
| (3, 2) | 0.5 | 0.0 | 0.002884294237039404 | −0.009671184914724604 | −0.01934236982944921 |

Loose cell, "or" e=0.5, 32 PyPhi-buildable states, 16 with L=1, all 32 on the forward path:

| pair | f | 00000 whole | 00000 incoming | 00001 whole | stored f=0 at 00001 |
|---|---:|---:|---:|---:|---:|
| (2, 1) | 0.1 | 0.010148087700817451 | 0.010148087700817451 | −0.16212407515427077 | −0.16212407515427074 |
| (2, 1) | 0.5 | 0.005565148287994657 | 0.005565148287994657 | −0.16212407515427074 | −0.16212407515427074 |
| (3, 1) | 0.1 | 0.0007227955261307357 | 0.010429979025840157 | −0.17868701092283173 | −0.1786870109228317 |
| (3, 1) | 0.5 | 0.0007227955261307357 | 0.005719735740438953 | −0.1786870109228317 | −0.1786870109228317 |
| (3, 2) | 0.1 | 0.0007227955261307357 | 0.010429979025840157 | −0.004835592457362263 | −0.004835592457362302 |
| (3, 2) | 0.5 | 0.0006424849121162095 | 0.005084209547056848 | −0.004835592457362302 | −0.004835592457362302 |

Incoming-to-L is exactly 0.0 at every L=1 state in all twelve networks.

## Post hoc (not scored)

In the tight cell, forgetting moves the 00001 whole-group score closer to zero than the stored latch value, in all six runs. At (2, 1) the f = 0.1 and f = 0.5 scores agree to 1e-16; at (3, 1) and (3, 2) the higher forgetting rate moves the score further toward zero. In the loose cell, the 00001 score is unchanged at both rates, but the 00000 whole-group score does change with f in some cells (for example (2, 1) falls from the published 0.011312792633564996 at f = 0 to 0.010148087700817451 at f = 0.1 and 0.005565148287994657 at f = 0.5). I have no explanation yet for why forgetting changes the usual on-state score only in the tight cell.
