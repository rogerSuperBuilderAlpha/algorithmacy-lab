# Findings: why a hub that needs only some of its people can lose one person for free

Pinned PyPhi b78d0e342d37175cbd55cf35a6d52ae035b4c50f (`results.json`: 1.2.1.dev1470+gb78d0e342). Pre-registration commit 8b00db0424635fe1f6bcb4a7721c275c67066e15. All numbers from `results/results.json`. Fresh grid: 16 cells, commit noise p in {0.06, 0.17, 0.26, 0.35} × people noise q in {0.07, 0.14, 0.23, 0.34}; for each cell, m = 2, 3, 4, 5, k = 1..m, both uniform states (448 networks). Named cuts: every outgoing cell of the first s people, including people-to-people cells, for s = 1 and (when m ≥ 3) s = 2.

| | Bar (pre-registered) | Result |
|---|---|---|
| C1 (k = m, all-on) system phi equals the closed form, 16 cells × 4 sizes, ≤ 1e-6 | 64/64 | 64/64; largest difference 2.3e-15 |
| C2 (k = 1, all-off) system phi equals the same closed form, 16 cells × 4 sizes, ≤ 1e-6 | 64/64 | 64/64; largest difference 2.3e-15 |
| H1 one-person effect is 0 (≤ 1e-9) when the cut is free | 320/320 | 320/320; largest absolute value 3.0e-17 |
| H1 one-person effect is > 1e-6 when the cut is not free (the two twin cases) | 128/128 | 128/128; smallest 0.030811 (m = 5, k = 5, all-on, p = 0.35, q = 0.34) |
| H2 two-person effect is 0 (≤ 1e-9) iff the cut is free (m = 3, 4, 5) | 192/192 free zeros; 192/192 not-free positives | 192/192 and 192/192; free zeros at most 3.0e-17; smallest not-free 0.014398 (m = 5, k = 4, all-on, p = 0.35, q = 0.34) |
| H3 system phi is 0 (≤ 1e-9) when the one-person cut is free, and equals the closed form (≤ 1e-6) when it is not | 320/320 zeros; 128/128 closed form | 320/320 and 128/128; zeros at most 3.0e-17; closed-form largest difference 2.3e-15 |

All two controls and all three hypotheses held in every cell. No bar was missed. None is refuted.

## What the derivation says (confirmed)

A cut of s people's outgoing links leaves those s people unconstrained and leaves the other m − s people as they are.
- All-on: the remaining m − s people already meet "at least k on" iff s ≤ m − k, so the hub's next-state chances are unchanged and the cut's effect value is 0.
- All-off: the remaining people are off, and the unconstrained s people can meet the threshold only if s ≥ k; if s < k the hub's next-state chances are unchanged and the effect value is 0.

For s = 1 that is: free in the all-on state iff k < m, and free in the all-off state iff k > 1. Whenever the one-person cut is free, system phi is 0. Whenever it is not — (k = m, all-on) and (k = 1, all-off), which are 0/1 twins — system phi is the closed form of `system_phi_closed_form`. In those two cases the one-person cut itself is positive (smallest 0.030811 on this grid) and is not the system's phi, which is the cheaper family cut. In every twin pair the one-person effect value in the all-on k = m network equals the value in the all-off k = 1 network (largest difference 8.9e-16, 64 of 64).

Worked example, p = 0.17, q = 0.14, four people:
- Needs all four, all-on (and the twin: needs one, all-off): system phi 0.484439, one-person effect 0.331969, two-person effect 0.594285.
- Needs two, all-on: system 0, one-person 0, two-person 0 (2 ≤ 4 − 2, both cuts free).
- Needs three, all-on: system 0, one-person 0, two-person 0.145175 (2 > 4 − 3, the two-person cut is not free). The all-off k = 2 row is the 0/1 mirror of that: two-person effect 0.145175, one-person 0.

At the noisiest official cell (p = 0.35, q = 0.34) the same pattern holds, including the five-person twin: system phi 0.046631, one-person effect 0.030811.

## Disclosure

- `threshold_hub_laws` P1 (post-hoc, all-on, a different grid) and the zero rule of `threshold_below_m` (PR #1180) are the prompt for the derivation. `spare_voter_rule` confirmed that effect and system phi are 0 for k < m in the all-on state, up to seven nodes, and found that the *reported* minimum cut is not always the one-person cut when k = 1. `spare_cause_law` gives a formula for the cause side of that free cut (all-on). This study is the reason the effect side is zero, tested on named constructed cuts (not only the cut PyPhi reports), in both uniform states, and for one- and two-person cuts, including the two twin cases where the one-person cut is *not* free. Those cells and this grid do not overlap.
- Exploratory PyPhi probes at (p, q) = (0.10, 0.08) for m = 2, 3, 4, every k, both states (18 networks), and three high-noise settings off this grid, (0.32, 0.32), (0.36, 0.40) and (0.20, 0.45), for selected m = 4 cells, were run before pre-registration and are described in hypotheses.md. No cell of this grid had been run.
- `run.py` and `__init__.py` were written after the pre-registration commit and before the official grid; they are not part of the pre-registered files. `run.py` was not changed after the official run.

## Limits

- Uniform states only (all on, or all off). Mixed states are not tested.
- One family of systems: a threshold hub and its people, one commit-noise p and one people-noise q. Asymmetric noise is not tested.
- I do not register a closed form for the *value* of a non-free one- or two-person cut, only that it is not zero. System phi in the two twin cases is the family-cut closed form, which is a different cut.
- The derivation is about the effect value of a named cut, not about which of several free cuts PyPhi lists first as the minimum. When several cuts are free, any of them can be the reported MIP; that is already known from `spare_voter_rule` H2.

## Reproduce

```sh
python org_frontier/studies/spare_person_cut/run.py --quick           # CI: two four-person networks at p=0.17 q=0.14, about 4 seconds
python org_frontier/studies/spare_person_cut/run.py --write --jobs 4  # full grid (448 networks), about 4 minutes
python org_frontier/studies/spare_person_cut/gen_predictions.py       # regenerate predictions.json from laws.py (no PyPhi)
```
