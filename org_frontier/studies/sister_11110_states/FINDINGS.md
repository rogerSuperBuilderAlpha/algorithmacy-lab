# 11101 matches 11110; 11011 stops one cut later, not at the isolate-off cut (3 of 5)

Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`), `noisy_tpm`, per-state Φ of states 11101 and 11011 on (3,1,1,1), quota 4. Hypotheses committed first (`6a520691ff1a2ee56d12cf5c4a1122e64db07cc6`), before any Phi for these states.
Results: `results/results.json`. Control passed: MAJ4 at η = 0.25 gives 0.0190329 at ε = 0.4165 and 0.0758625 at ε = 0.4168.
`run.py` was written after the hypotheses commit (caching, stop-position scoring, and the later-cut comparison only). `derivation.py` was part of the hypotheses commit (partition order only; no sia).

**Scores: H1, H2, H5 supported; H3, H4 refuted (3 of 5).**

| case | state | η | ε | predicted stop | measured stop | Φ | later isolate nphi vs reported nphi |
|---|---|---|---|---|---|---|---|
| A10 | 11101 | 0.10 | 0.474 | 24 | 24 | −0.000276890 | −0.001365214 < −0.000046148 |
| A30 | 11101 | 0.30 | 0.476 | 24 | 24 | −0.000177404 | −0.000945800 < −0.000029567 |
| B10 | 11011 | 0.10 | 0.474 | 45 | 26 | −0.000276890 | (not scored) −0.001365214 < −0.000046148 |
| B30 | 11011 | 0.30 | 0.476 | 45 | 26 | −0.000177404 | (not scored) −0.000945800 < −0.000029567 |

- **H1 SUPPORTED.** A10: stop position 24, 2-part `{0,1,2} → {3,4}` (rows 0, 1 and 2, six ones), Φ = −0.000276890.
- **H2 SUPPORTED.** A30: stop position 24, same MIP type, Φ = −0.000177404.
- **H3 REFUTED.** B10: the walk did not stop at position 45. It stopped at position 26, the one-way 2-part `{0,3,4} → {1,2}` (parts `[[1, 2], [0, 3, 4]]`, rows 0, 3 and 4, six ones), with Φ = −0.000276890, the same score as A10.
- **H4 REFUTED.** B30: the walk likewise stopped at position 26, not 45, with Φ = −0.000177404, the same score as A30.
- **H5 SUPPORTED.** In A10 and A30, the later one-way 2-part `{0,1,2,4} → {3}` (position 301) has a strictly lower normalized score than the cut `sia` reports.

## Post-hoc (not scored)

For 11011, the isolate-off cut at position 45 is still cheaper than the cut `sia` reports, but the walk never reaches it: it stops two places after position 24, at a different six-one 2-part cut. The scores at a given ε match the 11101 scores exactly.

## Limits

- One rule, two new states, four points.
- Two of the five predictions failed: the 11011 walk does not stop at the isolate-off cut.
