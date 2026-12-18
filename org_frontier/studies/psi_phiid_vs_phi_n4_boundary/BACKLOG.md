# Backlog: `psi_phiid_vs_phi_n4_boundary`

- **Stochastic / noisy ΦID vs. exact Φ**: Under execution noise (`ε ∈ {0.01, 0.05, 0.10}`), test whether CCS-`ΦID` `sts` stops collapsing to `<= 0` on deterministic networks and whether `max_state_min_dircut_tv_exact` still dominates `Φ_R` and Rosas `Ψ`.
- **Full-core sub-complex competition proxy**: Because `max_state_min_dircut_tv` drops from AUC `0.9580` (`Φ > 0`) to `0.8276` (`full_core`), test a cheap zero-PyPhi ratio comparing whole-system `min_dircut_tv` against the strongest proper-subset `min_dircut_tv` to predict full-core capture directly.
- **Residual 7 SC-Dyads with `max_state_min_dircut_tv > 0`**: Characterize the exact cause-side or multi-way cut structure of the 7 strongly-connected dyads (`n3:SC-Rand:30`, `n4:A-ND-Cycle:Joint:VETO_12_NOT3`, and 5 `SC-Rand-n4` forms) that pass the effect-side directional-cut screen yet collapse to `Φ = 0`.
