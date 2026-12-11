# light_pair_errors — findings

Exact IIT 4.0 Φ, PyPhi pin `b78d0e342`, `SYSTEM_PARTITION_TYPE = SET_UNI/BI`. Hypotheses committed
first (`639c8f67`). Results: `results/run_output.txt`, `results/results.json`. The scored run was
the first run.

**Scores: H1 and H4 supported; H2 and H3 refuted (2 of 4).** We predicted all four would hold.

Weights (1, 1, 2): P3 is heavy, and P1 and P2 are light and share mistakes with weight ρ. Quotas
2 and 3 gave identical whole Φ at every point (H4), so one column serves both.

| ρ | whole Φ, η = 0.1 | whole Φ, η = 0.2 | near-ties | MIP (quota 2) |
|---:|---:|---:|---:|---|
| 0 | 0.017672 | 0.023836 | 2 | {P1} \| rest and {P2} \| rest (mirror tie) |
| 0.001 | 0.017631 | 0.023770 | 2 | same mirror tie |
| 0.25 | 0.017326 | 0.026029 | 1 | {P1}, {P2}, {S P3} (3 parts) |
| 0.5 | 0.018015 | 0.028570 | 1 | {P1}, {P2}, {S P3} |
| 0.75 | 0.018707 | 0.031130 | 1 | {P1}, {P2}, {S P3} |
| 1 | 0.022200 | 0.040534 | 1 | {P1} \| rest (state 0111) |

- **C1 PASS.** ρ = 0 reproduces #1374, 0.017672 and 0.023836.
- **C2 PASS.** Each reported partition recomputes to the reported φ.
- **H1 SUPPORTED.** No jump. From ρ = 0 to 0.001, whole Φ moves by 0.000041 (η = 0.1) and
  0.000066 (η = 0.2). In the symmetric OR hub it fell by a factor of three (#1370).
- **H2 REFUTED.** The mirror tie survives only at ρ = 0.001. By ρ = 0.25 the MIP is a single 3-part
  cut that separates both light parties from the hub and the heavy party. Only at ρ = 1 does the
  max-φ state become lopsided (0111 or 1000), so one single cut wins.
- **H3 REFUTED.** Sharing mistakes *raises* whole Φ overall. At η = 0.2, Φ rises at every step of the H3 grid (ρ = 0, 0.25, 0.5, 0.75, 1),
  from 0.023836 to 0.040534 (+70%), after a tiny dip at ρ = 0.001. At η = 0.1, Φ dips to 0.017326 at ρ = 0.25, then rises to
  0.022200 at ρ = 1 (+26%).
- **H4 SUPPORTED.** Quotas 2 and 3 agree at every (η, ρ), though their max-φ states differ
  (see `results/run_output.txt`).

## Contrast with today's other sharing results

In the symmetric majority and OR hubs, shared mistakes lowered whole Φ or zeroed it (#1361,
#1364, #1366). Here, sharing between the two light parties of a weighted rule raises it. We did
not pre-register an explanation and give none here.

## Limits

One weight pattern, three parties, two noise levels, six ρ values, the max-φ state only.
