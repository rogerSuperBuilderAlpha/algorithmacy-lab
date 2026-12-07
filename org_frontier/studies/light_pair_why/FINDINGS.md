# light_pair_why — findings

Exact IIT 4.0 Φ, PyPhi pin `b78d0e342`. Hypotheses committed first (`300d6b38`). Results:
`results/run_output.txt`, `results/results.json`. The scored run was the first run. η = 0.2;
P1 and P2 share mistakes with weight ρ.

**Scores: H1 supported; H2 and H3 refuted (1 of 3). The predictability explanation is refuted.**

| hub | ρ | mean hub output entropy | whole Φ | ii_c | ii_e |
|---|---:|---:|---:|---:|---:|
| (1, 1, 2) quota 2 | 0 | 0.732318 | 0.023836 | 0.520759 | 1.562278 |
| | 0.25 | 0.722554 | 0.026029 | 0.296273 | 1.451992 |
| | 0.5 | 0.708663 | 0.028570 | 0.301123 | 1.505615 |
| | 0.75 | 0.690461 | 0.031130 | 0.305993 | 1.529964 |
| | 1 | 0.667663 | 0.040534 | 0.558163 | 1.554411 |
| majority (1, 1, 1) quota 2 | 0 | 0.777647 | 0.036624 | 0.412512 | 1.650047 |
| | 0.25 | 0.771222 | 0.027104 | 0.392923 | 1.571693 |
| | 0.5 | 0.759775 | 0.017822 | 0.373573 | 1.494291 |
| | 0.75 | 0.743365 | 0.008785 | 0.354468 | 1.417870 |
| | 1 | 0.721928 | 0.000000 | 0.335614 | 1.342458 |

- **C1 PASS.** Reproduces #1376 (ρ = 0 and 1) and #1361 (majority, ρ = 0).
- **H1 SUPPORTED.** In the (1, 1, 2) hub the hub's output gets steadily more predictable as ρ rises.
- **H2 REFUTED.** It gets more predictable in the majority hub too (0.777647 to 0.721928), where Φ
  falls to 0. A more predictable hub does not explain why Φ rises in one hub and falls in the other.
- **H3 REFUTED.** In the (1, 1, 2) hub ii_e falls slightly from ρ = 0 to 1 (1.562278 to 1.554411).
  It falls in the majority hub too.

## Observations not pre-registered

- The cause side differs between the hubs: from ρ = 0 to 1, ii_c rises in the (1, 1, 2) hub
  (0.520759 to 0.558163) and falls in the majority hub (0.412512 to 0.335614). It dips between,
  where the max-φ state changes. This is a lead to test, not a result.
- The majority hub's whole Φ with only P1 and P2 sharing mistakes equals, to six digits, #1361's
  values with all three parties sharing (0.027104, 0.017822, 0.008785, 0 at ρ = 0.25 to 1).

## Limits

One noise level, one weight pattern, the max-φ state only.
