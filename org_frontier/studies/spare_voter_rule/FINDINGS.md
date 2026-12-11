# Three observations about spare voters held on rules not yet run, with one prediction refuted by the smallest rule: whole φ is zero for every k < m hub, up to seven nodes

Five of six pre-registered hypotheses were supported (H1, H3, H4, H5, H6); H2 was refuted (20/24). Hypotheses were committed (`ba40cc8c`) before any run. The three observations came from `threshold_hub_laws` (P1–P3, made after seeing its results); this study tests them on rules that study did not run. Exact IIT 4.0 φ, PyPhi pin `b78d0e342`; k-of-m threshold hubs, commit noise p ∈ {0.05, 0.15}, people noise q ∈ {0.02, 0.25}; spare rules (k < m) (2,1), (6,1), (6,2), (6,3), (6,4), (6,5) (24 cells) and control rules (k = m) (3,3), (6,6) (8 cells); 32 cells.

## Scores

- **H1 SUPPORTED, 24/24.** Effect φ and system φ are zero in every spare cell (largest value 5.4e-16), up to seven nodes.
- **H2 REFUTED, 20/24.** For 2 ≤ k ≤ 5 at m = 6 the minimum effect cut is exactly person 1's outgoing links in 16/16. For k = 1 I predicted a cut involving at least two nodes: it held for (6,1) (4/4; the cut is the outgoing links of five nodes, persons 2 to 6) and failed for (2,1) (0/4), where the cut is one node, person 2.
- **H3 SUPPORTED, 32/32.** The cause state is the hub on plus the first k people on and the rest off in every cell (for example [1, 1, 1, 1, 1, 1, 0] for 6-of-5; all-ones for the controls).
- **H4 SUPPORTED, 32/32.** Cause φ is positive in all 24 cells with k ≥ 2 and zero in all 8 cells with k = 1.
- **H5 SUPPORTED, 8/8 for effect, 8/8 for cause, 8/8 for states.** The conjunctive laws hold for the controls, including 7 nodes: (6,6) at p = 0.05, q = 0.02 gives effect 3.273947 and cause 0.901428; at p = 0.15, q = 0.25 effect 0.363222 and cause 0.197866 (system equals cause in these cells).
- **H6 SUPPORTED, 8/8.** For each of the four m = 6 spare rules with 2 ≤ k ≤ 5 and each p, the ratio of observed cause φ to the `threshold_hub_laws` formula is the same at q = 0.02 and q = 0.25. The ratios are 5.867623 (k = 2), 1.628998 (k = 3), 0.660279 (k = 4), 0.345771 (k = 5) at p = 0.05 and 5.621569, 1.594424, 0.682490, 0.401318 at p = 0.15. Cause φ itself is 0.016141 and 0.016119 (6-of-2, p = 0.05, q = 0.02 and 0.25).

## Post-hoc description (looked at after the H2 miss; not tested)

All eight k = 1 cells (both (2,1) and (6,1)) have the same cut: every person's outgoing links except person 1's. For (2,1) that is one node, for (6,1) five. This is a description of eight cells, not a test.

## Limits

Threshold hubs, all-ones effect state, m ≤ 6, p ∈ {0.05, 0.15}, q ∈ {0.02, 0.25}. That the cut falls on person 1 may reflect which zero-cost cut the code finds first when several tie; I have not checked. I do not have an explanation of the ratio in H6, only that it does not depend on q in these cells.

Source: [results/results.json](results/results.json).

## Reproduce

```sh
python org_frontier/studies/spare_voter_rule/run.py --quick           # CI subset, ~2 s
python org_frontier/studies/spare_voter_rule/run.py --write --jobs 4  # full run, ~4 min
python org_frontier/studies/spare_voter_rule/run.py --rescore         # re-score stored results
```
