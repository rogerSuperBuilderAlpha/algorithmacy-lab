# The MAJ3 jump at flip noise 0.44 sits at η = 0.2000 and is one step of ×3.0; it is a crossing of a boundary curve in (η, ε), not a feature of η alone

Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`), MAJ3 (weights (1,1,1), quota 2), reading noise η, flip noise ε, whole Φ = largest Φ over reachable states. Hypotheses committed first (`38a8acc0898258d37b5ea601fefce33a1e5e830c`).
Results: `results/results.json` (pre-registered grids), `results/posthoc.json` (post-hoc). Control gate passed.
Disclosure: the stored `majority_eta_curve` results (ε = 0.31 and 0.44, eight η each) were seen before the hypotheses; I computed nothing else beforehand.

**Scores: H2, H3, H5, H6, H7 supported; H1, H4 refuted.**

- **H1 REFUTED.** At ε = 0.44 there is exactly one jump on the 0.01 grid, but it is at 0.19 → 0.20 (Φ 0.024488 → 0.073984), not in {0.16, 0.17, 0.18}.
- **H2 SUPPORTED.** On the 0.001 grid from 0.190 to 0.200 there is one step (η = 0.199 → 0.200) and every other neighbouring pair changes by less than 5%.
- **H3 SUPPORTED.** The step is 0.024648547 → 0.073984400, a ratio of **3.0016** (box 2.3 to 3.2).
- **H4 REFUTED.** No jump at ε = 0.48, and none at ε = 0.40 either, on η = 0.10 … 0.30. The prediction needed one at ε = 0.48 at a smaller η than at ε = 0.44.
- **H5 SUPPORTED.** No jump at ε = 0.31, 0.34 (or 0.37, 0.40) on η = 0.10 … 0.30.
- **H6 SUPPORTED.** At ε = 0.44 every one of the 21 η points has at least four tied strongest states.
- **H7 SUPPORTED.** After the jump, Φ falls at every 0.01 step: 0.073984, 0.073177, 0.072341, … 0.064736 at η = 0.30.

## Post-hoc (after seeing results.json; not scored)

- **It is a jump in ε as well.** At η = 0.19, Φ goes from 0.024488 (ε = 0.44) to 0.067464 (ε = 0.445); at η = 0.21 from 0.025225 (ε = 0.435) to 0.066034 (ε = 0.445). So the jump is a crossing of a boundary curve in (η, ε).
- **The boundary to 10⁻⁷.** At ε = 0.44 the η-jump is between 0.19999994 and 0.2. The ε-jump is between 0.4410999 and 0.4411001 at η = 0.19, and between 0.4390999 and 0.4391001 at η = 0.21.
- **A closed form that fits these three points:** ε* = 0.5 − 0.5·η + η² gives 0.4411, 0.4400 and 0.4391 at η = 0.19, 0.20, 0.21. That is two fitted numbers for three points, so it has one degree of freedom of check; it is a candidate, not a result.
- If the formula held, the boundary would be crossed at η = 0.2 and again at η = 0.3 for ε = 0.44, and never for η in 0.10 … 0.30 when ε ≤ 0.43 or ε ≥ 0.47 (the minimum of the curve is 0.4375 at η = 0.25). That fits the grids here (no jump at 0.31 … 0.40 and 0.48) but I have not tested it away from η ≈ 0.2.
- On the high side, Φ at η = 0.20 falls with ε roughly in a line to 0 at ε = 0.5 (0.0740, 0.0668, 0.0597, 0.0461, 0.0213 at ε = 0.44, 0.445, 0.45, 0.46, 0.48).

## Limits

MAJ3 only; η = 0.10 … 0.30 and ε = 0.31 … 0.48; no mechanism for the jump; the closed form is a three-point fit.

## Reproduce

```sh
python org_frontier/studies/maj3_jump_location/run.py --quick
python org_frontier/studies/maj3_jump_location/run.py --write
python -m org_frontier.studies.maj3_jump_location.posthoc --write
```

An AI assistant working as the open harness around IIT 4.0/PyPhi wrote the script and this report; every number is printed by `run.py`/`posthoc.py` or stored in `results/`. No human review is claimed.
