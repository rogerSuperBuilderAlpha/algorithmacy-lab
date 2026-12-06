# The other negative cut is the outgoing-only isolation of L, and it has the same φ as the published MIP

Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`), r = 0.1, the six published-negative cases from `learner_on_negative_phi` (pairs (2,1), (3,1), (3,2) at state 00001 in "and" e = 0.0 and "or" e = 0.5). Hypotheses committed first (`14e9be4f92c30f2aa381baeac7e4bd5b74d3314d`). Control passed: (2,1) "and" e = 0.0 at state 00001 reproduces the stored whole-group φ −0.16212407515427057 (1e-9) and the published MIP cut string `0000100001000010000111110`, and the repo's C1 gate passed.

**Scores: H1, H2, H3, H5 supported; H4 refuted.**

- **H1 SUPPORTED.** In all six cases, exactly two of the 1,061 partitions have φ < −1e-12.
- **H2 SUPPORTED.** In all six cases, the second negative partition is also a split of `{S, P1, P2, P3}` against `{L}`.
- **H3 SUPPORTED.** The second negative partition is the same cut in all six cases: `0000000000000000000011110`.
- **H4 REFUTED.** That cut is not the incoming-only isolation of L (`0000100001000010000100000`). It does cut L → S.
- **H5 SUPPORTED.** The second negative partition is the outgoing-only isolation of L (`0000000000000000000011110`): every link from L to the others is severed, and no link into L is.

## Exact numbers

Both negative cuts isolate L from the other four units. The published MIP severs every link in both directions. The second cut severs only L's outgoing links (including L → S). In every case the two cuts have exactly the same φ, equal to the published whole-group score.

| cell | pair | system φ = MIP φ = second φ | second cut | cuts L → S |
|---|---|---:|---|---|
| and e = 0.0 | (2,1) | −0.16212407515427057 | `0000000000000000000011110` | yes |
| and e = 0.0 | (3,1) | −0.17868701092283154 | `0000000000000000000011110` | yes |
| and e = 0.0 | (3,2) | −0.01934236982944921 | `0000000000000000000011110` | yes |
| or e = 0.5 | (2,1) | −0.16212407515427074 | `0000000000000000000011110` | yes |
| or e = 0.5 | (3,1) | −0.1786870109228317 | `0000000000000000000011110` | yes |
| or e = 0.5 | (3,2) | −0.004835592457362302 | `0000000000000000000011110` | yes |

## Why (the reading)

The minus lives on a cut that turns L's influence off (its outgoing links), not on a cut that stops others from talking to L. The full two-way isolation that PyPhi chose as the MIP is no cheaper than this one-way cut.

## Post-hoc (not scored)

In all six cases the outgoing-only cut and the published MIP have exactly the same φ (relative error 0). Cutting the links into L, on top of cutting L's outgoing links, does not change the score at this state.

## Limits

The six published-negative cases only: two cells, one L = 1 state, one error rate (0.1), three pairs.

## Reproduce

`python org_frontier/studies/second_negative_cut/run.py --quick`, then `run.py --write` (about 2 minutes; cases are cached under `/workspace/partials` or `$PARTIALS` and reused).
