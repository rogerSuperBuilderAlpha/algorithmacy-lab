# heavy_light_switch_bisect — findings

Exact IIT 4.0 Φ, PyPhi pin `b78d0e342`. Hypotheses committed first (`105407c9`). Results:
`results/run_output.txt`, `results/results.json`. The scored run was the first run.

**Scores: H2 and H4 supported; H1 and H3 refuted (2 of 4).**

Setup from #1378: weights (1, 2, 1), quota 2, light P1 and heavy P2 share mistakes with weight ρ.

## Lower switch (η = 0.2): two events, not one

| ρ | max-φ state | whole Φ | MIP |
|---:|---|---:|---|
| 0.612500 | 0000 | 0.009052 | {S P1 P2} \| {P3} |
| 0.615625 | 1000 | 0.009041 | {P1} \| {S P2 P3} |
| 0.617188 | 1000 | 0.009100 | {P1} \| {S P2 P3} |
| 0.617969 | 1000 | 0.018249 | {P1}, {S P2}, {P3} |

1. Between ρ = 0.6125 and 0.615625 the max-φ state changes from 0000 to 1000. Whole Φ barely moves
   (0.009052 to 0.009041), and the MIP becomes a different 2-part cut, {P1} | rest.
2. Between ρ = 0.617188 and 0.617969 the 3-part cut takes over and whole Φ doubles, from 0.009100
   to 0.018249.

## Upper switch (η = 0.2)

Between ρ = 0.812500 and 0.813281 the MIP goes from the 3-part cut back to {S P1 P2} | {P3}. The
state is 1000 on both sides. Whole Φ halves, from 0.026029 to 0.013004.

## η = 0.1

The 3-part cut is the MIP at ρ = 0.70, 0.75 and 0.80 only (Φ 0.011998, 0.013220, 0.014446). At
η = 0.2 the window was 0.65 to 0.80, so at this grid step the window starts later at the lower noise.

## Hypotheses

- **C1 PASS.** ρ = 0.60, 0.65, 0.80 and 0.85 reproduce #1378.
- **H1 REFUTED.** The state change and the MIP change happen in different brackets (above).
- **H2 SUPPORTED.** Φ jumps by 0.009149 at the lower switch, across a bracket of width 0.00078.
- **H3 REFUTED.** Φ also jumps at the upper switch, by 0.013025, with no change of state.
- **H4 SUPPORTED.** The 3-part window exists at η = 0.1.

Both cut changes come with a jump in Φ, even where the max-φ state does not change. A minimum over
cuts whose values move smoothly cannot jump, so some cut's value itself must jump there. The likely
cause is a flip of the state the system specifies, as #1384 found for the OR hub, but we did not
check it here.

## Limits

One weight pattern and quota, six halvings per switch, and a 0.05 grid at η = 0.1.
