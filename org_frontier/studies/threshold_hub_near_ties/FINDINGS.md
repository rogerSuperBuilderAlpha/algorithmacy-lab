# threshold_hub_near_ties — findings

Exact IIT 4.0 Φ, PyPhi pin `b78d0e342`, `SYSTEM_PARTITION_TYPE = SET_UNI/BI`. Hypotheses committed
first (`f0ebb139`). Results: `results/run_output.txt`, `results/results.json`. The scored run was
the first run. A `--quick` flag (three-party cases only, for CI) was part of `run.py` from the
start.

**Scores: H1 supported, H2 refuted, H3 supported (2 of 3).** We predicted all three would hold.

| parties | quota | η | state | whole Φ | partitions | near-ties | ratio | `len(sia.ties)` | core | core φ | core near-ties | core ratio |
|---:|---:|---:|---|---:|---:|---:|---:|---:|---|---:|---:|---:|
| 3 | 2 | 0.1 | 0000 | 0.026981 | 150 | 3 | 1.000000 | 3 | S+P3 | 0.107922 | 1 | 1.000000 |
| 3 | 2 | 0.2 | 0000 | 0.036624 | 150 | 3 | 1.000000 | 3 | S+P3 | 0.146495 | 1 | 1.000000 |
| 5 | 2 | 0.2 | 000000 | 0.032322 | 7896 | 5 | 1.000000 | 1 | S+P5 | 0.193930 | 1 | 1.000000 |
| 5 | 3 | 0.2 | 000000 | 0.004260 | 7896 | 5 | 1.000000 | 5 | S+P4+P5 | 0.068160 | 2 | 1.000000 |
| 5 | 4 | 0.2 | 111111 | 0.032322 | 7896 | 5 | 1.000000 | 4 | S+P5 | 0.193930 | 1 | 1.000000 |

- **C1 PASS.** All five whole-Φ values match #1364 and #1366. Each reported partition recomputes to
  the same raw φ.
- **H1 SUPPORTED.** In every case the whole-system near-ties all have the same raw φ (ratio 1), so
  the reported value is the cheapest single cut, with no inflation. The reported cut always
  separates one party's input (`{P1} | rest`).
- **H2 REFUTED.** No core is inflated. Four cores are a hub with one party (only bipartitions, one
  near-tie). The 3-of-5 core S+P4+P5 has two near-ties with equal raw φ.
- **H3 SUPPORTED.** The whole-system near-tie set is exactly the n single-party cuts: 3 or 5.

## Post hoc (not pre-registered, from `results/results.json`)

`len(sia.ties)` varies (1, 3, 3, 5, 4) even though every case has n mirror-image near-ties with the
same raw φ to about 1e-16. The full-precision raw values explain it. `sia.ties` keeps only the
near-ties whose raw φ equals the largest one *to the last float digit*:

- Five parties, quota 2: four cuts at 0.032321667788856624 and one at 0.032321667788856652. The
  largest stands alone, so the length is 1.
- Five parties, quota 4: one at …541 and four at …576, so the length is 4.
- Where all the raw values are bit-identical (three parties; five parties, quota 3), the length
  equals the near-tie count.

So the length of `sia.ties` depends on float round-off. It does not count mirror-image ties
reliably.

## What this means for earlier PRs

The intermediate-threshold baselines checked here (2-of-3 in #1364; 2-, 3- and 4-of-5 in #1366, and 3-of-5 at ρ = 0 in #1367) are
not tie-inflated. Their whole Φ is the cheapest single cut. The inflation that
`symmetric_hub_near_ties` (#1371) found is specific to OR and AND (quota 1 or n). Drops measured
from these baselines are on a single scale.

## Limits

Five symmetric hubs, unit weights, the max-φ state of the whole system only. The core is taken at
that same state.
