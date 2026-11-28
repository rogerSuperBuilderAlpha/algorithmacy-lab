# Quota q and quota W − q + 1 give the same whole Φ because flipping every vote maps one rule's whole transition table onto the other's; one-sided noise breaks it

Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`), whole Φ = largest Φ over reachable states, `noisy_tpm`-style transition tables. Hypotheses committed first (`9b667aed2cc4a07ac4677e772f139ccf68014034`).
Results: `results/results.json` (pre-registered), `results/posthoc.json` (post-hoc). Control passed: the table-built transition matrix for MAJ3 equals `noisy_tpm` exactly (difference 0), and MAJ3 whole Φ at (η, ε) = (0.25, 0.43) is 0.025077 as stored.
Disclosure: I computed no Φ for the other families, four-party rules, non-threshold rules or one-sided noise before the hypotheses. The `--quick` points were chosen after the full run (no result affected).

**Scores: H1, H2, H3, H4 supported; H5 refuted (4 of 5 supported).**

- **H1 SUPPORTED.** 52 of 52 (rule, quota, point) cases: the dual-quota truth table equals the dual of the table, and the whole transition matrix of the dual rule equals the original with every node's state flipped, largest difference 4.4×10⁻¹⁶.
- **H2 SUPPORTED.** 22 of 22 dual pairs have equal whole Φ, largest difference 8.1×10⁻¹⁶ (three-party families (1,1,1), (2,1,1), (3,1,1), (2,2,1); four-party (1,1,1,1) and (2,1,1,1); both points). Examples at η = 0.25, ε = 0.43: (1,1,1) quotas 1 and 3 both 0.044307; (2,1,1) quotas 2 and 3 both 0.021846; (1,1,1,1) quotas 2 and 3 both 0.058928, quotas 1 and 4 both 0.025255.
- **H3 SUPPORTED.** 12 random three-party truth tables and their duals: 24 of 24 (table, point) cases equal, largest difference 1.9×10⁻¹⁶. So the equality is about the dual truth table, not about thresholds.
- **H4 SUPPORTED.** With one-sided flip noise at (0.25, 0.43), OR3 and AND3 differ (0.567429 against 0.137106) and (2,1,1) quotas 2 and 3 differ (0.023329 against 0.023593, a difference of 2.6×10⁻⁴: the break is real but small for this pair).
- **H5 REFUTED.** I predicted at least 10 distinct whole-Φ values among the 15 distinct truth tables of F at the first point; there are 8. My count ignored that the three parties are interchangeable in the model, so a table and its party-permuted copies also tie. The prediction was badly specified; the number is as computed.

## Post-hoc (after results.json; not scored)

- Group the tables by orbit under (permute the parties, take the dual). At both points, in both the family F (15 tables, 9 orbits) and the random tables with their duals (22 tables, 10 orbits), **no orbit contains two different whole-Φ values** (0 of 38 orbits; largest in-orbit difference 8.0×10⁻¹⁶). Eight distinct whole-Φ values across 9 orbits of F at both points (the two orbits that tie are "party 1 alone" and "party 1 and party 2 both", both at whole Φ = 0), and 8 and 7 across the 10 random orbits.
- Whole Φ can be negative: the random tables (0,1,0,0,1,0,1,1) and its dual (0,0,1,0,1,1,0,1) have whole Φ −0.002925 at (0.25, 0.43), as PyPhi reports it.

## Limits

Two (η, ε) points; six threshold families; 12 random tables of three parties; one pair of one-sided noise cases; I did not prove the Φ-invariance, I tested it (but the transition-table identity H1 is exact algebra on the model's definition). Only noise that is symmetric under 0 ↔ 1 in both η and ε keeps the symmetry.

## Reproduce

`python org_frontier/studies/dual_quota_symmetry/run.py --quick`, then `run.py --write` and `posthoc.py --write`.
