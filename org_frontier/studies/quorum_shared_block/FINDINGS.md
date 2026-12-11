# quorum_shared_block — findings

**Verdict: the three-party rule does not carry over. H2, H3 and H4 were refuted.** In a 3-of-5
majority, when four or five readings share their errors the whole-system Φ is zero, as predicted
(H1). But a shared block of just two readings already zeroes it, and a block of three gives a
*negative* value. Only fully independent errors leave the five-party majority positive. So "at most
one independent reading" is not the rule at five parties. The 2-of-5 and 4-of-5 hubs also drop to
zero once four or five readings share errors (H4 refuted). OR and AND stay positive throughout.

Hypotheses committed alone in `29e26145`, then `run.py` in `374cee90`, before any Φ. C1 (Probe 457
gate) passed. C2 passed: at k = 0, 3-of-5 gives whole Φ 0.004260, matching
`five_six_node_quorum_ties` on main. The full output is in `results/run_output.txt` and the data in
`results/results.json`.

**Disclosures.**
- After the scored run I added a `--quick` flag to `run.py` for CI. It runs the five 3-of-5 cases
  and C2, and skips scoring. I also moved `results.json` into `results/`. The scored path is
  unchanged.
- The negative value is looked at post hoc below.

## Results (η = 0.2; whole-system Φ; maximizing cores)

| q \ k | 0 | 2 | 3 | 4 | 5 |
|---|---:|---:|---:|---:|---:|
| 1 (OR) | 1.110953 | 0.833215 | 0.694346 | 0.433966 | 3.742458 |
| 2 | 0.032322 | 0.019533 | 0.011918 | **0** | **0** |
| 3 (majority) | 0.004260 | **0** | **−0.067251** | **0** | **0** |
| 4 | 0.032322 | 0.019533 | 0.011918 | **0** | **0** |
| 5 (AND) | 1.110953 | 0.833215 | 0.694346 | 0.433966 | 3.742458 |

Some cases have a whole-system Φ of zero but still contain a smaller bound core:

| case | core | φ |
|---|---|---:|
| 3-of-5, k = 2 | {S,P5} | 0.071173 |
| 2-of-5 and 4-of-5, k = 4 | {S,P2,P3,P4} | 0.121602 |

The other cores are in `results/run_output.txt`. Only 3-of-5 at k = 4 and k = 5 passes the
output-slip check, which was computed before any Φ.

| hypothesis | result |
|---|---|
| H1 3-of-5 at k = 4, 5 reads zero | SUPPORTED |
| H2 3-of-5 at k = 0, 2, 3 positive | **REFUTED** (k = 2: 0; k = 3: −0.067251) |
| H3 "at most one independent reading" | **REFUTED** (needs H1 and H2) |
| H4 other quotas positive at every k | **REFUTED** (q = 2 and 4 are 0 at k = 4, 5) |
| H5 Φ(q, k) = Φ(6 − q, k) | SUPPORTED (identical in all 25) |
| H6 majority never binds the full group | SUPPORTED |

My prediction was that H1, H2, H3, H5 and H6 would hold. H2 and H3 failed, and H4, my least sure
hypothesis, failed too.

## The negative value (post hoc, not pre-registered)

`posthoc.py` (output in `results/posthoc_output.txt`) prints the whole-system Φ in each of the four
reachable states. For 3-of-5 at k = 3, all four states give −0.067251, and the minimum-information
partition cuts P1 off from the rest. At k = 2 all four give 0.000000, with the same cut. PyPhi
returned a negative Φ before, once in `quorum_noise_sweep`, where the value was small. This one is
not round-off. The pre-registered rule counts Φ > PHI_EPS as positive, so this case is not
positive, and H2 fails on k = 2 alone anyway. I have not explained why the cut system scores higher
than the whole.

## Reading

The output-slip rule is enough to zero a majority, since it held in both cases where it applied.
But it is not needed: at five parties, sharing errors between two readings already zeroes the whole
system, though not every part of it. Three-party results do not scale up by counting independent
readings. Quotas next to majority (2 and 4 of 5) behave like majority once most readings share
errors. Unanimity rules (OR, AND) do not; their Φ jumps to 3.742458 when all five share.

## Limits

One noise level (η = 0.2), errors fully shared within the block (no partial sharing), unit weights.
These are toy hubs. Cores are single `maximal_complex` picks; ties among interchangeable parties are
not listed (see #1365).

## Reproduce

```
python -m org_frontier.studies.quorum_shared_block.run --write   # ~25 min
python -m org_frontier.studies.quorum_shared_block.run --quick   # ~2.5 min (CI)
python -m org_frontier.studies.quorum_shared_block.posthoc       # ~3 s
```
