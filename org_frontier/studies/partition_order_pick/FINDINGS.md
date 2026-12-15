# partition_order_pick — findings

Exact IIT 4.0 Φ, PyPhi pin `b78d0e342`, `SYSTEM_PARTITION_TYPE = SET_UNI/BI`, `PRECISION = 13`,
`PARALLEL = False`. Hypotheses first committed 7 Dec as `d4166d34`, re-committed unchanged as
`925fc3f2` before this run (see the disclosure in `hypotheses.md`: the 7 Dec run's files were lost,
so this 13 Dec run is the scored run and a replication of it; the 7 Dec run gave the same counts).
Results: `results/run_output.txt`, `results/results.json`. The `--quick` flag (cases A and B, for CI)
was in `run.py` from the start.

**Scores: H1, H2, H3, H4 supported (4 of 4), as predicted.**

**Verdict: the reported whole Φ of the negative shared-block hub depends on the order PyPhi walks
the partitions.** In 20 shuffled orders, case C reported 0 fifteen times, −0.034115 twice and
−0.067251 three times. The default order gives −0.067251.

## Results (default order plus 20 shuffled orders, seeds 0–19)

| case | partitions | raw φ ≤ 0 | full-search minimum | default Φ | Φ over the 20 orders | distinct reported partitions |
|---|---:|---:|---:|---:|---|---:|
| A. OR3, η 0.1 | 150 | 0 | 0.618190 | 1.854569 | 1.854569 (20) | 1 |
| B. 2-of-3, η 0.1 | 150 | 0 | 0.026981 | 0.026981 | 0.026981 (20) | 3 |
| C. 3-of-5, k = 3 shared, η 0.2, ρ 1.0 | 7896 | 25 (16 at 0, 6 at −0.034115, 3 at −0.067251) | −0.067251 | −0.067251 | 0 (15), −0.034115 (2), −0.067251 (3) | 15 |
| D. same, ρ 0.5 | 7896 | 3 (all −0.001384) | −0.001384 | −0.001384 | −0.001384 (20) | 3 |

- **C1 PASS.** The default order reproduces all four known values.
- **H1 SUPPORTED.** A reports the all-singletons partition and 1.854569 in every order. The largest
  raw φ among its normalized ties belongs to one partition only, so order cannot matter.
- **H2 SUPPORTED.** B reports 0.026981 in every order, but 3 different partitions (the three mirror
  single-party cuts) win in different orders. Their raw φ is bit-identical; the first one reached wins.
- **H3 SUPPORTED.** C reports a value other than −0.067251 in 17 of 20 orders.
- **H4 SUPPORTED.** In C and D, every order reports exactly the raw φ of the first partition with raw
  φ ≤ 0 in that order, never below the full-search minimum.

## Reading

`sia` stops at the first partition whose raw φ is not positive (`shortcircuit_func=utils.is_falsy`).
In C, 25 of 7896 partitions are not positive, at three values, and PyPhi reports whichever it meets
first. In the default order the first is `{P1} | rest` at position 8, one of the three minimum cuts.
That is why `negative_phi_early_stop` (#1372) found the early stop on the minimum: it is a property
of the default order, not of the rule. In D the three non-positive partitions are the mirror cuts of
P1, P2 and P3 (the shared block), with one value, so only the label changes.

## What this means for earlier PRs

The negative whole-Φ values of `quorum_shared_block` (#1366), `shared_block_partial` (#1367) and
`negative_phi_anatomy` (#1368) are the minimum, as #1372 showed, but they are reproducible only
because `system_partitions` is deterministic. A change in partition order (a PyPhi update, another
partition scheme, parallel evaluation) can change the reported value; for C, most orders give 0.
Use a full scan when a reported Φ is ≤ 0. `early_stop_census` and `early_stop_error` on contrib show
the same rule giving a non-minimal value in the (3,1,1,1) hub; this study adds that the reported
value moves with the search order.

## Limits

Four cases, one state each, 20 orders. `PARALLEL = True` not tested.

## Reproduce

```
python -m org_frontier.studies.partition_order_pick.run           # all four cases, about 4 min
python -m org_frontier.studies.partition_order_pick.run --quick   # A and B only (CI)
```
