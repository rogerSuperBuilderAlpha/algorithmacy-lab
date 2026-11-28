# Hypotheses: how whole Φ of a majority vote depends on reading noise η (written before any new Φ was computed)

## What is being tested

`swap_form_holdout` found that for MAJ3 (weights 1,1,1, quota 2) and (1,1,2) quota 2 the swap form (1 − η)^n · W(0, ε) fails: W(0, ε) = 0 for these votes
(no reading noise gives whole Φ = 0), yet the measured whole Φ with reading noise is 0.0084 to 0.0349. Post-hoc there, whole Φ separated into f(η)·g(ε).
Only η = 0.05 and 0.15 were ever run. This study measures the η curve on a grid for ε = 0.31 and 0.44. Whole Φ = largest Φ of the whole group over reachable states
(IIT 4.0, PyPhi pin `b78d0e342`; model and noise as in `swap_state_switch`, `dummy_party_noise.noisy_tpm(w, q, eta, eps)`).

## What I already saw (disclosed)

From `swap_form_holdout/results/results.json`, MAJ3: whole Φ(η = 0.05, ε = 0.31) = 0.014450211928, Φ(0.15, 0.31) = 0.031011587154; (ε = 0.44): 0.010612806513, 0.022776134755.
(1,1,2) q2 at ε = 0.31: 0.015721380310 and 0.034897284034. The guess in H2 comes from those points: the ratio 0.031011587/0.014450212 = 2.14610 is close to
3 · (0.85/0.95)^3 = 2.1486, i.e. close to η(1 − η)^3 between the two points. No other η was run for these votes before this commit.

## Cases (all ε > η)

- **MAJ3:** η ∈ {0, 0.02, 0.05, 0.10, 0.15, 0.20, 0.25, 0.30} × ε ∈ {0.31, 0.44} (16 runs).
- **(1,1,2) q2:** the same η values at ε = 0.31 only (8 runs).
- **MAJ5** (weights 1,1,1,1,1, quota 3): η ∈ {0, 0.05, 0.15, 0.25} at ε = 0.31 (4 runs).

## Predictions

- **H1 (zero without reading noise, rises with it).** For MAJ3 at both ε, whole Φ at η = 0 is 0 (below 1e-9) and whole Φ is strictly increasing across η = 0.02, 0.05, 0.10 and 0.15. Predicted: true for both ε.
- **H2 (near η(1 − η)^3, not exact).** For MAJ3 at ε = 0.31, Φ(η) / [η(1 − η)^3] stays within 2% of its value at η = 0.15 for all seven η > 0, but is not constant to relative 1e-6 (the 0.12% gap seen between 0.05 and 0.15 does not vanish). Predicted: both parts true.
- **H3 (peak).** For MAJ3 at ε = 0.31 the largest whole Φ on the grid is at η ∈ {0.20, 0.25, 0.30}. (η(1 − η)^3 peaks at 0.25.) Predicted: true.
- **H4 (separable).** For MAJ3 the ratio Φ(η, ε = 0.44) / Φ(η, ε = 0.31) is the same at all seven η > 0 to relative 1e-6. Predicted: 7 of 7 within 1e-6 of the η = 0.15 value.
- **H5 (MAJ5).** For MAJ5 at ε = 0.31, whole Φ at η = 0 is 0 and Φ(0.15)/Φ(0.05) lies in [1.6, 1.85] (η(1 − η)^5 would give 1.717). Predicted: both true.
- **H6 (not universal).** For (1,1,2) q2 at ε = 0.31, Φ(η) / [η(1 − η)^3] is not within 2% of its η = 0.15 value across the seven η > 0 (it differed by 3% between 0.05 and 0.15 already). Predicted: outside 2% at some η.

## Scoring rules

Computed from `results/results.json` by `run.py --write`; H1 to H6 each scored supported or refuted. Post-hoc findings after the run are labelled post-hoc and not scored.
