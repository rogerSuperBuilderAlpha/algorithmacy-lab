# tie_robust_threshold — findings

Exact IIT 4.0 Φ, PyPhi pin `b78d0e342`, `SYSTEM_PARTITION_TYPE = SET_UNI/BI`, `PRECISION = 13`.
Hypotheses committed first (`6e51b062`). Results: `results/run_output.txt`, `results/results.json`.
The scored run was the first run. `--quick` (2-of-3 only, for CI) was in `run.py` from the start.

**Scores: H1 and H2 supported (2 of 2), as predicted.**

Rule R (from `tie_robust_phi`, #1401): among partitions whose normalized φ is within 1e-9 of the
minimum, report the smallest raw φ.

| hub | η | state | PyPhi Φ | Φ_R | PyPhi − Φ_R | near-ties | near-ties are |
|---|---:|---|---:|---:|---:|---:|---|
| 2-of-3 | 0.1 | 0000 | 0.026980609 | 0.026980609 | 0 | 3 | the 3 single-party cuts |
| 2-of-5 | 0.2 | 000000 | 0.032321668 | 0.032321668 | 2.8e-17 | 5 | the 5 single-party cuts |
| 3-of-5 | 0.2 | 000000 | 0.004260018 | 0.004260018 | 0 | 5 | the 5 single-party cuts |
| 4-of-5 | 0.2 | 111111 | 0.032321668 | 0.032321668 | 3.5e-17 | 5 | the 5 single-party cuts |

- **C1 PASS.** PyPhi reproduces the four values of #1373.
- **H1 SUPPORTED.** Φ_R equals PyPhi's Φ in all four hubs; the largest gap is 3.5e-17 (float round-off).
- **H2 SUPPORTED.** In every hub the near-tie set is exactly the n cuts that put one party alone.

## Reading

R changes nothing on hubs whose ties all carry one raw value. With #1401 (R removes the n-fold
inflation in OR/AND hubs and agrees with PyPhi once symmetry breaks), R now agrees with PyPhi in
every non-inflated case tested and differs only where PyPhi's tie-break inflates the value. It is
safe to report next to PyPhi's Φ.

## Limits

Four hubs, the max-φ state only, unit weights, one tolerance (1e-9).

## Reproduce

```
python -m org_frontier.studies.tie_robust_threshold.run           # about 4 min
python -m org_frontier.studies.tie_robust_threshold.run --quick   # 2-of-3 only (CI)
```
