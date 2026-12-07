# single_voter_cut — findings

Exact IIT 4.0 Φ, PyPhi pin `b78d0e342`. The formula, predictions and hypotheses were committed first
(`59690033`). Results: `results/run_output.txt`, `results/results.json`. The scored run was the first
run.

**Scores: H1, H2, H3 supported (3 of 3).** C1 passed.

All-off state of k-of-n threshold hubs. The reported cut is {P1} / rest in every case.

| hub | η | Φ (= cause φ) | effect φ (PyPhi) | effect φ (formula) | effect / Φ |
|---|---:|---:|---:|---:|---:|
| 2-of-3 | 0.10 | 0.026980609 | 0.107922436 | 0.107922436 | 4 |
| 2-of-3 | 0.20 | 0.036623716 | 0.146494864 | 0.146494864 | 4 |
| 2-of-4 | 0.10 | 0.029590834 | 0.147954168 | 0.147954168 | 5 |
| 2-of-4 | 0.20 | 0.035822025 | 0.179110123 | 0.179110123 | 5 |
| 3-of-4 | 0.10 | 0.001424197 | 0.015666172 | 0.015666172 | 11 |
| 3-of-4 | 0.20 | 0.003834280 | 0.042177076 | 0.042177076 | 11 |
| 2-of-5 | 0.15 | 0.033683016 | 0.202098094 | 0.202098094 | 6 |
| 3-of-5 | 0.15 | 0.003133456 | 0.050135293 | 0.050135293 | 16 |
| 4-of-5 | 0.15 | 0.000223304 | 0.005805917 | 0.005805917 | 26 |

- **H1 SUPPORTED.** The effect-side formula φ_e = A0 · log2(2·A0 / (A0 + A1)) matches PyPhi to nine
  digits in all nine cases.
- **H2 SUPPORTED.** Φ is always the cause-side φ, which is always below the effect-side φ.
- **H3 SUPPORTED.** The n = 5 cases use the single-voter cut {P1} / rest.

## Not pre-registered: an exact ratio

The last column was not predicted. In every case, effect φ / Φ is a whole number: N = Σ_{j<k} C(n, j),
the number of input patterns with fewer than k yeses (4, 5, 11, 6, 16 and 26). Φ × N − φ_e is at most
3.3e-16 in all nine cases (computed from `results/results.json`). If it holds generally, the full closed form is

**Φ(k-of-n, all-off) = A0 · log2(2·A0 / (A0 + A1)) / Σ_{j<k} C(n, j).**

This is a post-hoc pattern from nine cases. It needs an out-of-sample test before it counts.

## Limits

All-off state, n ≤ 5, one or two η per hub. The cause-side value is reported, not derived. The ratio is
observed, not explained.
