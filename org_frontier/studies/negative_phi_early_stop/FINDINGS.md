# negative_phi_early_stop — findings

Exact IIT 4.0 Φ, PyPhi pin `b78d0e342`, `SYSTEM_PARTITION_TYPE = SET_UNI/BI`. Hypotheses committed
first (`82e4f1c9`). Results: `results/run_output.txt`, `results/results.json`. We wrote and fixed
`run.py` (a copy-paste indentation error) before its first complete run. That run is the scored one.

**Scores: H1 supported, H2 refuted, H3 supported (2 of 3).** We predicted all three would hold.

Five parties, quota 3, a shared block of k = 3 parties, state 000000. 7896 partitions in each case.

| η | ρ | whole Φ | reported cut position | first φ ≤ 0 position | reported normalized φ | full-search minimum normalized φ | full-search minimum position |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 0.1 | 0.00 | 0.001770 | 8 | none | 0.000354 | 0.000354 | 8 |
| 0.1 | 0.50 | −0.011894 | 8 | 8 | −0.002379 | −0.002379 | 8 |
| 0.1 | 0.75 | −0.031564 | 8 | 8 | −0.006313 | −0.006313 | 8 |
| 0.1 | 1.00 | −0.050925 | 8 | 8 | −0.010185 | −0.010185 | 8 |
| 0.2 | 0.00 | 0.004260 | 8 | none | 0.000852 | 0.000852 | 8 |
| 0.2 | 0.50 | −0.001384 | 8 | 8 | −0.000277 | −0.000277 | 8 |
| 0.2 | 0.75 | −0.034810 | 8 | 8 | −0.006962 | −0.006962 | 8 |
| 0.2 | 1.00 | −0.067251 | 8 | 8 | −0.013450 | −0.013450 | 8 |

The reported cut is `{P1} | S P2 P3 P4 P5`, cutting the inputs into P1 (position 8, zero-based), in
every case.

- **C1 PASS.** All 8 whole-Φ values reproduce #1368 and #1367.
- **C2 PASS.** At ρ = 0 the reported cut is the full-search minimum.
- **H1 SUPPORTED.** In all 6 negative cases the reported cut is the first partition in scoring order
  with φ ≤ 0. `sia` stops there.
- **H2 REFUTED.** No partition scores lower. In all 6 negative cases the early stop lands on the
  full-search minimum, the same cut that is the minimum at ρ = 0.
- **H3 SUPPORTED.** The full-search minimum normalized φ is negative in all 6 negative cases.

## What this means for earlier PRs

The negative whole-Φ values tested here are not early-stop artifacts. Scoring every partition
gives the same cut and the same value. These values are −0.067251 from `quorum_shared_block`
(#1366), plus the six negative points of `shared_block_partial` (#1367) and
`negative_phi_anatomy` (#1368). `zero_crossing_prediction` (#1369) uses the same family at other ρ,
but its points were not rechecked here. The early-stop rule on main (`why_11110_negative_mip`) can
produce a non-minimal negative value in other systems. It does not in these cases.

## Limits

One rule (3-of-5), one block size (k = 3), one state, two noise levels. We did not check other
reachable states, or the five-party k = 3 points of #1366 with other quotas. A `--quick` flag
(η = 0.2, ρ = 1.0 only, for CI) was added after the scored run.
