# A majority vote scores 0 with no reading noise, rises to 0.0336 at η = 0.20, then falls; the "η(1 − η)³" guess and the separable shape both fail

Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`). Hypotheses committed first (`f4868afa4bbecc236a46b3f7ef191d3c5283f4b9`). Whole Φ = largest Φ over reachable states; model and noise as in `swap_state_switch`.
Control gate passed. 28 runs (MAJ3 16, (1,1,2) q2 8, MAJ5 4). Results: `results/results.json`, `results/posthoc.json`.
Disclosure: the η(1 − η)³ guess in H2 came from the two earlier MAJ3 points (η = 0.05 and 0.15) in `swap_form_holdout`; no other η had been run for these votes.

**Scores: H1, H3, H6 supported; H2, H4, H5 refuted.**

- **H1 SUPPORTED.** MAJ3 whole Φ is exactly 0 at η = 0 (both ε) and strictly increases through η = 0.02, 0.05, 0.10, 0.15 (ε = 0.31: 0.006282, 0.014450, 0.024737, 0.031012; ε = 0.44: 0.004613, 0.010613, 0.018168, 0.022776).
- **H2 REFUTED.** Φ/[η(1 − η)³] at ε = 0.31 runs 0.33370, 0.33708, 0.33933, 0.33665, 0.32792, 0.31159, 0.28553 for η = 0.02 … 0.30. Maximum deviation from the η = 0.15 value is 15.2% (η = 0.30), not under 2%. Up to η = 0.15 it stays within 0.8%, never constant.
- **H3 SUPPORTED.** MAJ3 at ε = 0.31 peaks at η = 0.20 (0.033579); 0.25 gives 0.032863, 0.30 gives 0.029381.
- **H4 REFUTED (4 of 7).** The ratio Φ(η, 0.44)/Φ(η, 0.31) is 0.7344395061629 at η = 0.02, 0.05, 0.10, 0.15 (equal to about 1e-13), but 2.2033185185 at η = 0.20, 2.1199928294 at 0.25 and 2.2033185185 at 0.30.
- **H5 REFUTED.** MAJ5 whole Φ at η = 0 is 0 as predicted, but Φ(0.15)/Φ(0.05) = 5.687 (0.003077130/0.000541073), not in [1.6, 1.85].
- **H6 SUPPORTED.** For (1,1,2) q2 the same quotient runs 0.3603, 0.3667, 0.3749, 0.3788, 0.3771, 0.3674, 0.3466; the largest deviation from its η = 0.15 value is 8.5%.

## Post-hoc (after seeing results.json; not scored). `posthoc.py`

- At ε = 0.44, MAJ3 whole Φ jumps from 0.022776 (η = 0.15) to 0.073984 (η = 0.20) and stays high (0.069670 at 0.25, 0.064736 at 0.30). Below the jump, the ε-ratio is the same to 1e-13 across four η values (separable f(η)·g(ε)); above it, a different ratio appears. I did not locate the jump point or explain it. At ε = 0.31 the curve has no visible jump on this grid.
- Several states tie for the strongest in every MAJ3 case (for example 1000, 0000, 0111, 1111 at ε = 0.44, η = 0.15: all 0.022776), so which state is listed as "strongest" flips between ties; the value does not.
- MAJ5's strongest state is 100000 at η = 0.05 and 111111 at 0.15 and 0.25, so its ratio of 5.69 straddles a change of strongest state.
- A search of products of small powers of 0.44/0.31, 0.56/0.69 and 0.12/0.38 for the number 0.7344395 found nothing; I have no closed form.

## Limits

Three votes, ε = 0.31 and 0.44 only, grid step 0.05 above 0.10. The η(1 − η)³ guess was my own, not from theory.

## Reproduce

```sh
python org_frontier/studies/majority_eta_curve/run.py --quick
python org_frontier/studies/majority_eta_curve/run.py --write
python org_frontier/studies/majority_eta_curve/posthoc.py --write
```

An AI assistant working as the open harness around IIT 4.0/PyPhi wrote the script and this report; every number is printed by `run.py` / `posthoc.py` or stored in `results/`. No human review is claimed.
