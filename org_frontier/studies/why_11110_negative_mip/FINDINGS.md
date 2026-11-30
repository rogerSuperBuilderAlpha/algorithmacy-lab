# sia stopped at position 24 in all four cases: the score is slightly negative, and a later cut is cheaper (5 of 5)

Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`), `noisy_tpm`, per-state Φ of state 11110 on (3,1,1,1), quota 4. Hypotheses committed first (`2e3b37c2f4dfc3bd044dc8d3757d61958d278761`), before any Phi at the new η or ε.
Results: `results/results.json`. Control passed: MAJ4 at η = 0.25 gives 0.0190329 at ε = 0.4165 and 0.0758625 at ε = 0.4168.
`run.py` was written after the hypotheses commit (caching, stop-position scoring, and the later-cut comparison only). `derivation.py` was part of the hypotheses commit (partition order only; no sia).

**Scores: H1, H2, H3, H4, H5 supported (5 of 5).**

| case | η | ε | stop position | Φ | cause ratio | later-cut nphi vs reported nphi |
|---|---|---|---|---|---|---|
| A10a | 0.10 | 0.474 | 24 | −0.000276890 | 0.9972960000 | −0.001365214 < −0.000046148 |
| A10b | 0.10 | 0.476 | 24 | −0.000234186 | 0.9976960000 | −0.001248523 < −0.000039031 |
| A30a | 0.30 | 0.474 | 24 | −0.000209754 | 0.9972960000 | −0.001034198 < −0.000034959 |
| A30b | 0.30 | 0.476 | 24 | −0.000177404 | 0.9976960000 | −0.000945800 < −0.000029567 |

- **H1 SUPPORTED.** A10a: stop position 24, 2-part `{0,1,2} → {3,4}` (rows 0, 1 and 2, six ones), Φ = −0.000276890.
- **H2 SUPPORTED.** A10b: stop position 24, same MIP type, Φ = −0.000234186.
- **H3 SUPPORTED.** A30a: stop position 24, same MIP type, Φ = −0.000209754.
- **H4 SUPPORTED.** A30b: stop position 24, same MIP type, Φ = −0.000177404.
- **H5 SUPPORTED.** In all four cases the cause-side uncut/cut ratio is below 1, and the later one-way 2-part `{0,1,2,3} → {4}` (position 152) has a strictly lower normalized score than the cut `sia` reports.

## Limits

- One rule, one state, two new η, four points.
- The stop-position account uses the already-documented early-stop rule. There is still no closed formula for the cause-side ratio of position 24.
