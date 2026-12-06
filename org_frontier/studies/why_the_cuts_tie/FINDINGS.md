# The two-way cut and the outgoing-only cut have the same score because they have the same repertoires

Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`), r = 0.1, the six published-negative cases from `second_negative_cut` (pairs (2,1), (3,1), (3,2) at state 00001 in "and" e = 0.0 and "or" e = 0.5). Hypotheses committed first (`7b2c4613a5970d5296f46a673789497963d447a5`). Control passed: at (2,1) "and" e = 0.0 state 00001, `sia` and `evaluate_partition` on both the two-way cut and the outgoing-only cut recover the stored whole-group φ −0.16212407515427057 (1e-9) and the published MIP cut string `0000100001000010000111110`, and the repo's C1 gate passed.

**Scores: H1, H2, H3, H4 all supported.**

- **H1 SUPPORTED.** In all six cases, the two-way cut and the outgoing-only cut have identical cause-side forward repertoires, identical cause-side partitioned repertoires, and identical cause-side selectivity (maximum absolute difference 0).
- **H2 SUPPORTED.** The same three identities hold on the effect side in all six cases (maximum absolute difference 0).
- **H3 SUPPORTED.** In all six cases, the incoming-only cut is not identical to the two-way cut on both sides: the cause partitioned repertoire and the effect partitioned repertoire both differ.
- **H4 SUPPORTED.** In all six cases, the incoming-only cut's system φ differs from the two-way cut's system φ.

## Exact numbers

In every case the two-way and outgoing-only system φ values are equal, and every compared cause and effect piece of those two cuts matches to difference 0. The incoming-only cut has system φ = 0.

| cell | pair | two-way = outgoing φ | incoming φ | cause part. diff (incoming vs two-way) | effect part. diff (incoming vs two-way) |
|---|---|---:|---:|---:|---:|
| and e = 0.0 | (2,1) | −0.16212407515427057 | 0.0 | 0.12150000000000005 | 0.12150000000000005 |
| and e = 0.0 | (3,1) | −0.17868701092283154 | 0.0 | 0.13500000000000012 | 0.13500000000000012 |
| and e = 0.0 | (3,2) | −0.01934236982944921 | 0.0 | 0.013500000000000068 | 0.013500000000000068 |
| or e = 0.5 | (2,1) | −0.16212407515427074 | 0.0 | 0.015187500000000007 | 0.015187500000000007 |
| or e = 0.5 | (3,1) | −0.1786870109228317 | 0.0 | 0.016875000000000015 | 0.016875000000000015 |
| or e = 0.5 | (3,2) | −0.004835592457362302 | 0.0 | 0.0016875000000000084 | 0.0016875000000000084 |

Featured product, (2,1) "and" e = 0.0, effect side of the two-way (and outgoing-only) cut: 0.7289999999999999 × log2(0.7289999999999999 / 0.8504999999999999) = −0.16212407515427057.

## Why (the reading)

The two cuts cost the same because they are the same computation: every cause and effect ingredient matches. Cutting the links into L, on top of cutting L's outgoing links, does not change those ingredients at this state. The incoming links are not idle in general. Used alone, that one-way cut is a different computation, and its system φ is not the MIP score.

## Post-hoc (not scored)

In all six cases the incoming-only cut's system φ is exactly 0. Its forward repertoire and selectivity match the two-way cut (difference 0); only the partitioned repertoire differs. After the incoming-only cut, the partitioned probability at the specified state equals the forward probability, so the log ratio is 0. After the two-way or outgoing-only cut, the partitioned probability is larger than the forward probability, and that is what makes the score negative.

## Limits

The six published-negative cases only: two cells, one L = 1 state, one error rate (0.1), three pairs.

## Reproduce

`python org_frontier/studies/why_the_cuts_tie/run.py --quick`, then `run.py --write` (about 5 seconds after the control).
