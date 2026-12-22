# FINDINGS — PyPhi 2.0 Formalism Invariance & $O(1/\epsilon)$ Mediation Separation

## Question
Does upgrading `algorithmacy-lab`'s exact IIT 4.0 pipeline from `IIT_4_0_2023` to PyPhi 2.0's `IIT_4_0_2026` formalism preserve full $\Phi$-structure rankings and values across mixed-alphabet, ternary, and $n=4$ organizational forms, and how does stationary-weighted full $\mathbb{E}_\pi[\Phi]$ separate genuine triadic mediation from false-dyad baselines across noise $\epsilon$?

## Hypothesis
1. Full $\Phi$-structure values ($\Phi$, distinction counts $|D|$, relation counts $|R|$) are invariant between `IIT_4_0_2023` and `IIT_4_0_2026` on binary, mixed-alphabet, and $n=4$ substrates.
2. Stationary-weighted $\mathbb{E}_\pi[\Phi]$ preserves the $O(1/\epsilon)$ mediation-separation law between genuine `ats_triad_mediator` and `gig_false_dyad`.

## Method
- Evaluated 11 real `algorithmacy-lab` forms (205 total states) under both `formalism="IIT_4_0_2023"` and `formalism="IIT_4_0_2026"` on `wmayner/pyphi` `main` (`929093f0`); results archived in `results/formalism_invariance.json`.
- Swept stationary-weighted $\mathbb{E}_\pi[\Phi]$ and relational share `% R` across $\epsilon \in \{0.005, 0.01, 0.02, 0.05, 0.10, 0.15, 0.20\}$ on 4 core triadic forms; results archived in `results/noise_curve_big_phi.json`.

## Results
1. **Exact Formalism Invariance (`results/formalism_invariance.json`):** Across all **11 forms (205 states)**, `IIT_4_0_2023` and `IIT_4_0_2026` agree bit-for-bit on full $\Phi$-structure values (Spearman $\rho = +1.000000$, `max_abs_diff = 0.0`).
2. **$O(1/\epsilon)$ Mediation Separation & Monotonic Relational Drift (`results/noise_curve_big_phi.json`):** Genuine `ats_triad_mediator` separates from `gig_false_dyad` by **`26.78x`** in $\mathbb{E}_\pi[\Phi]$ at $\epsilon = 0.005$, while the relational share `% R` increases monotonically with noise $\epsilon$ across all 4 tested forms (see `figures/fig_noise_curve_big_phi.png`).

## Verify
```bash
pytest foundations/pyphi2_formalism_migration/test_study.py
python foundations/pyphi2_formalism_migration/study.py
```
