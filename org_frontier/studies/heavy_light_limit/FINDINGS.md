# heavy_light_limit — findings

Exact IIT 4.0 Φ, PyPhi pin `b78d0e342`, `SYSTEM_PARTITION_TYPE = SET_UNI/BI`. Hypotheses committed
first (`85de3d52`). Results: `results/run_output.txt`, `results/results.json`. The scored run was
the first run.

**Scores: H1, H2 and H4 supported; H3 refuted (3 of 4).** We predicted all four would hold.

Weights (1, 2, 1), quota 2, light P1 and heavy P2 sharing mistakes with weight ρ.

**Grid A (η = 0.2):**

| ρ | state | whole Φ | MIP |
|---:|---|---:|---|
| 0.50 | 0000 | 0.011722 | {P3} \| rest |
| 0.55 | 0000 | 0.010533 | {P3} \| rest |
| 0.60 | 0000 | 0.009348 | {P3} \| rest |
| 0.65 | 1000 | 0.019516 | {P1}, {S P2}, {P3} |
| 0.70 | 1000 | 0.021506 | {P1}, {S P2}, {P3} |
| 0.75 | 1000 | 0.023508 | {P1}, {S P2}, {P3} |
| 0.80 | 1000 | 0.025524 | {P1}, {S P2}, {P3} |
| 0.85 | 1000 | 0.010435 | {P3} \| rest |
| 0.90 | 1000 | 0.006946 | {P3} \| rest |
| 0.95 | 1000 | 0.003468 | {P3} \| rest |
| 0.99 | 1000 | 0.000693 | {P3} \| rest |
| 0.999 | 1000 | 0.000069 | {P3} \| rest |
| 1 | — | 0.000000 | none |

**Grid B (ρ = 1):** whole Φ is 0.000000 at η = 0.05, 0.1, 0.2 and 0.3. At state 0000 the maximal
complex is S+P2, with φ 0.883130, 0.776247, 0.589572 and 0.380449.

- **C1 PASS.** ρ = 0.5, 0.75 and 1 reproduce #1377.
- **H1 SUPPORTED.** Whole Φ is 0 at ρ = 1 at every noise level tried.
- **H2 SUPPORTED.** Φ(0.999) = 0.000069. The approach is smooth: from ρ = 0.85 on, Φ is close to
  0.069 × (1 − ρ) (0.006946 at 0.90, 0.000693 at 0.99, 0.000069 at 0.999). This is a reading, not
  a fitted law.
- **H3 REFUTED.** There are two switches, not one. The 3-part cut is the MIP only from ρ = 0.65 to
  0.80. It wins in state 1000, and Φ rises over that range. From ρ = 0.85 the single cut {P3} | rest
  returns, and Φ falls toward 0.
- **H4 SUPPORTED.** At ρ = 1 the maximal complex is the hub and the heavy party, S+P2. P1 is not in
  it. With P1 always misheard together with P2, the hub's best-integrated part is the hub and P2
  alone.

## Limits

One weight pattern and quota. Grid A is at one noise level, with a step of 0.05, so the switch
points are known only to within 0.05 (between 0.60 and 0.65, and between 0.80 and 0.85).
