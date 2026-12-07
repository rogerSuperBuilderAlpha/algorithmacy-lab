# or_phi_closed_form — findings

Exact IIT 4.0 Φ, PyPhi pin `b78d0e342`. The formula, the predictions and the hypotheses were committed
first (`a044d1c4`). Results: `results/run_output.txt`, `results/results.json`. The scored run was the
first run.

**Scores: H1, H2, H3 supported (3 of 3).** C1 passed.

**Closed form.** All-off state of a symmetric OR_n hub with independent input noise η, q = 1 − (1 − η)^n:

- below the flip point η* (#1386): **Φ = n (1 − η)^n (1 + log2(1 − η))**
- above η*: **Φ = q · log2(q / (1 − 2^−n))**

| n | η | branch | PyPhi | formula | difference |
|---|---:|---|---:|---:|---:|
| 2 | 0.05 | below | 1.671428950 | 1.671428950 | −8.9e-16 |
| 2 | 0.15 | below | 1.106197708 | 1.106197708 | −8.9e-16 |
| 3 | 0.05 | below | 2.381786254 | 2.381786254 | −4.0e-15 |
| 3 | 0.15 | below | 1.410402078 | 1.410402078 | −3.1e-15 |
| 3 | 0.27 | below | 0.637172931 | 0.637172931 | −7.8e-16 |
| 4 | 0.12 | below | 1.956387202 | 1.956387202 | −7.5e-15 |
| 4 | 0.27 | below | 0.620181653 | 0.620181653 | 1.1e-16 |
| 5 | 1/6 | below | 1.480849718 | 1.480849718 | −2.1e-14 |
| 5 | 0.25 | below | 0.694071717 | 0.694071717 | 0.0 |
| 2 | 0.43 | above | −0.102473008 | −0.102473008 | −1.4e-17 |
| 3 | 0.42 | above | −0.096984956 | −0.096984956 | 1.2e-16 |
| 4 | 0.37 | above | −0.129902792 | −0.129902792 | −8.3e-17 |
| 5 | 0.35 | above | −0.116795073 | −0.116795073 | −1.5e-16 |

- **H1 SUPPORTED.** All nine below-η* points match to 2.1e-14 or better.
- **H2 SUPPORTED.** All four above-η* points match to 2e-16 or better.
- **H3 SUPPORTED.** At every below-η* point, the all-off state carries the whole Φ.

## What this means

- The whole Φ of a symmetric OR (or, by #1387, AND) hub is a one-line function of n and η. In this
  family, PyPhi's search over cuts adds nothing beyond this formula.
- **The tie rule from #1379/#1380 follows algebraically.** n(1 − η)^n = (n + 1)(1 − η)^(n+1) exactly
  when 1 − η = n/(n + 1), that is η = 1/(n + 1). The factor (1 + log2(1 − η)) is shared.
- The below-η* branch reaches zero at η = 1/2, where the inputs carry no information. But η* comes
  first for every n tested (#1386), so the reported Φ flips negative before it can fade.
- The negative branch is the effect-side information of "hub on" measured against a cut in which
  the hub ignores its inputs. In this family it is negative whenever the hub's real chance of turning
  on, q, is below the cut chance 1 − 2^−n, which always holds for η < 1/2.

## Limits

Symmetric OR hubs, all-off state, n ≤ 5. The formula was derived by hand from the structure
reported in #1383 and #1384, then checked against three published values (disclosed in
`hypotheses.md`). The 13 test points were new.
