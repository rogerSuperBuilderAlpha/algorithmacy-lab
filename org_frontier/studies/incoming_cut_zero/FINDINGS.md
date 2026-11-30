# Cutting only the links into L scores 0 because, when L is already on, those links do not change L's next state

Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`), r = 0.1, the six published-negative cases from `why_the_cuts_tie` (pairs (2,1), (3,1), (3,2) at state 00001 in "and" e = 0.0 and "or" e = 0.5). Hypotheses committed first (`a433e46e334b01e0658eb9b1d0625b109ad8a6f2`). Control passed: at (2,1) "and" e = 0.0 state 00001, `sia` recovers the stored whole-group φ −0.16212407515427057 (1e-9) and the published MIP cut string `0000100001000010000111110`; `evaluate_partition` on the incoming-only cut recovers system φ = 0 (1e-12) with partitioned_at_state equal to forward_at_state on both sides; and the repo's C1 gate passed.

**Scores: H1, H2, H3, H4 all supported.**

- **H1 SUPPORTED.** In all six cases, on both the cause side and the effect side, the incoming-only cut's full partitioned repertoire vector equals its full forward repertoire vector (maximum absolute difference 0).
- **H2 SUPPORTED.** In all six cases, on both sides, the outgoing-only cut's full partitioned repertoire vector differs from its full forward repertoire vector.
- **H3 SUPPORTED.** In all six cases, when L = 1, P(L_{t+1} = 1 | state) does not depend on the states of S, P1, P2, and P3 (range 0 across the 16 such states).
- **H4 SUPPORTED.** In all six cases, when L = 0, P(L_{t+1} = 1 | state) does depend on the states of S, P1, P2, and P3 (range 1.0 across the 16 such states).

## Exact numbers

| cell | pair | incoming φ | outgoing φ | incoming vec. diff (cause, effect) | outgoing vec. diff (cause, effect) | P(L_{t+1}=1 \| L=1) range | P(L_{t+1}=1 \| L=0) range |
|---|---|---:|---:|---|---:|---:|---:|
| and e = 0.0 | (2,1) | 0.0 | −0.16212407515427057 | 0, 0 | 0.12150000000000005, 0.12150000000000005 | 0 | 1.0 |
| and e = 0.0 | (3,1) | 0.0 | −0.17868701092283154 | 0, 0 | 0.13500000000000012, 0.13500000000000012 | 0 | 1.0 |
| and e = 0.0 | (3,2) | 0.0 | −0.01934236982944921 | 0, 0 | 0.013500000000000068, 0.013500000000000068 | 0 | 1.0 |
| or e = 0.5 | (2,1) | 0.0 | −0.16212407515427074 | 0, 0 | 0.015187500000000007, 0.015187500000000007 | 0 | 1.0 |
| or e = 0.5 | (3,1) | 0.0 | −0.1786870109228317 | 0, 0 | 0.016875000000000015, 0.016875000000000015 | 0 | 1.0 |
| or e = 0.5 | (3,2) | 0.0 | −0.004835592457362302 | 0, 0 | 0.0016875000000000084, 0.0016875000000000084 | 0 | 1.0 |

## Why (the reading)

The links into L only feed L. When L is already on, L's next state does not use those links, so cutting them cannot change the next-state distribution. That is the effect-side account of why the incoming-only cut leaves the full forward and partitioned repertoires identical, and why its score is 0. Cutting L's outgoing links does change the after-the-cut distribution, and that is where the negative score lives. H1 also held on the cause side; a finer cause-side mechanism is left open.

## Post-hoc (not scored)

In all six TPMs, when L = 1, P(L_{t+1} = 1 | state) is exactly 1.0 for every one of the 16 settings of the other units (the latch stays on with certainty). When L = 0, P(L_{t+1} = 1 | state) takes only the two values 0.0 and 1.0 (the learner turns on or stays off with certainty, depending on the others).

## Limits

The six published-negative cases only: two cells, one L = 1 state for the partition scores, one error rate (0.1), three pairs. The TPM identities were checked at all 32 input states of each of those six networks.

## Reproduce

`python org_frontier/studies/incoming_cut_zero/run.py --quick`, then `run.py --write` (about 5 seconds after the control).
