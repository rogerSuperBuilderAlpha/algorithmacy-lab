# The negative whole-group scores when the learner is on are the no-floor signed GID; both sides of the chosen cut are negative

Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`), r = 0.1, two published L = 1 cells from `quota_ls_rule_L1_side` (state 00001; "and" e = 0.0 and "or" e = 0.5), six quota pairs, plus L = 0 counterparts at state 00000. Hypotheses committed first (`bf2ccfec01a540c78a194b764cc0706c9bdfcd94`). Control passed: (2,1) "and" e = 0.0 at state 00001 reproduces the stored whole-group φ −0.16212407515427057 (1e-9), and the repo's C1 gate passed.

**Scores: H1, H3, H4, H5, H6 supported; H2 refuted.**

- **H1 SUPPORTED.** In all six published-negative cases, system φ equals the stored value (1e-9), equals the minimum of the MIP's cause-side and effect-side φ (1e-12), and that minimum is negative.
- **H2 REFUTED.** The MIP's effect-side φ is negative in all six cases, not non-negative. Cause-side φ is also negative in all six. System φ equals the effect side in the "and" e = 0.0 cell and the cause side in the "or" e = 0.5 cell.
- **H3 SUPPORTED.** On the side that equals system φ, log2(forward / partitioned) is negative, selectivity is positive, and their product equals that side's φ and system φ (relative error 0 in all six cases).
- **H4 SUPPORTED.** In all six published-zero cases, every one of the 1,061 partitions has φ ≥ 0, and system φ is 0 (within 1e-12).
- **H5 SUPPORTED.** All six L = 0 counterparts (state 00000) are reachable and have non-negative system φ: 0 in the "and" e = 0.0 cell, and 0.011312792633564996, 0.0007227955261307357, 0.0007227955261307357 for (2,1), (3,1), (3,2) in the "or" e = 0.5 cell.
- **H6 SUPPORTED.** In all six published-negative cases, system φ equals the minimum φ among the 1,061 partitions (1e-12).

## Exact numbers (negative cases)

The MIP is the same in all six: a two-part cut `{S, P1, P2, P3} / {L}` that severs every link between L and the others, including L → S. The specified state on both sides is the current state 00001. Within each case the log ratio is the same on both sides; only selectivity differs.

| cell | pair | system φ | cause φ | effect φ | smaller side | selectivity | forward | partitioned | informativeness |
|---|---|---:|---:|---:|---|---:|---:|---:|---:|
| and e = 0.0 | (2,1) | −0.16212407515427057 | −0.15770824431349303 | −0.16212407515427057 | effect | 0.7289999999999999 | 0.7289999999999999 | 0.8504999999999999 | −0.22239242133644802 |
| and e = 0.0 | (3,1) | −0.17868701092283154 | −0.1405877347937307 | −0.17868701092283154 | effect | 0.7289999999999999 | 0.7289999999999999 | 0.864 | −0.24511249783653163 |
| and e = 0.0 | (3,2) | −0.01934236982944921 | −0.004528768398372562 | −0.01934236982944921 | effect | 0.972 | 0.972 | 0.9855 | −0.019899557437704947 |
| or e = 0.5 | (2,1) | −0.16212407515427074 | −0.16212407515427074 | −0.020265509394283822 | cause | 0.7290000000000006 | 0.09112499999999998 | 0.10631249999999999 | −0.22239242133644802 |
| or e = 0.5 | (3,1) | −0.1786870109228317 | −0.1786870109228317 | −0.022335876365353943 | cause | 0.7290000000000006 | 0.09112499999999998 | 0.108 | −0.24511249783653163 |
| or e = 0.5 | (3,2) | −0.004835592457362302 | −0.004835592457362302 | −0.002417796228681151 | cause | 0.24300000000000002 | 0.1215 | 0.1231875 | −0.019899557437704947 |

Featured product (first row, effect side): 0.7289999999999999 × log2(0.7289999999999999 / 0.8504999999999999) = −0.16212407515427057.

## Why (the reading)

The minus is already in PyPhi's signed GID formula, with no floor, just as in `negative_phi_source`, but here it appears on *both* sides of the chosen cut. The partitioned repertoire at this state is larger than the intact one, so the log ratio is negative. System φ is the smaller of the two sides, which is why it equals the most negative of the 1,061 partitions. IIT 4.0 does not define a negative value; these are PyPhi's outputs.

## Post-hoc (not scored)

- In every negative case, exactly 2 of 1,061 partitions are negative, 1,058 are positive, and 1 is zero. I did not look at which the other negative partition is.
- The log ratio for a given pair is the same in both cells and on both sides; only selectivity changes, and that is what flips which side is smaller.
- For the published-zero pairs (2,3) and (1,2), the MIP is the same split of units but does not cut L → S, and forward equals partitioned. For (2,2) "and" e = 0.0 the MIP is the same full cut as the negative cases but forward equals partitioned (0.972), so φ = 0. For (2,2) "or" e = 0.5, `sia` returns no partition (a null SIA) with φ = 0; still no negative partition.

## Limits

Two cells, one L = 1 state, one error rate (0.1), six pairs, and the matching L = 0 state. The state is not a best state (every L = 1 state in the source study had full-group φ at most 0).

## Reproduce

`python org_frontier/studies/learner_on_negative_phi/run.py --quick`, then `run.py --write` (about 3 minutes; cells are cached under `/workspace/partials` or `$PARTIALS` and reused).
