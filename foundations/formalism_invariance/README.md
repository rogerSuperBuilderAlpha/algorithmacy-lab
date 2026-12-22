# Cross-Formalism & Distance-Metric Invariance of Triadic Coordination Results (PyPhi 2.0 `main` `929093f0`, $\varepsilon = 0.05$)

Wave 130 asks which headline findings of the foundations program are properties of the underlying Markov dynamics, and which depend on the IIT formalism or the distance measure.

## Live registry (queried, not assumed)
- **Formalisms** (`pyphi.formalism.FORMALISM_REGISTRY.keys()`): `IIT_3_0`, `IIT_4_0_2023`, `IIT_4_0_2026`. There is no separate `IIT_4_0` name; `IIT_4_0_2023` is the 2023 formulation.
- **Distribution measures** (`pyphi.measures.distribution.distribution_measures`): `EMD`, `L1`, `ENTROPY_DIFFERENCE`, `PSQ2`, `MP2Q`, `KLD`, `ID`, `BLD`, `KLM`, `AID`. `JSD` and `HELLINGER` are not registered.
- **Composite measures**: `INTRINSIC_SPECIFICATION`, `GENERALIZED_INTRINSIC_DIFFERENCE`, `INTRINSIC_INFORMATION`.
- **CES measures**: `EMD`, `SUM_SMALL_PHI`.

## Systems
8 canonical triads: `oracy_ring` (W' = C, S' = S, C' = W), `literacy_moderator`, `AND`, `OR`, `MAJ`, `XOR`, `W_AND_NOT_C`, `NAND`. Each uses the exact minimal cm and the exact stationary distribution $\pi$ over its 8 states.

## Axes
1. **Formalism presets:** all 8 triads under each of the 3 registered formalisms. Recorded: $\mathbb{E}_\pi[\varphi_s]$, $\mathbb{E}_\pi[\Phi]$, micro-complex decomposition (`Substrate.complexes`), `TRUE_MACRO` strict and lenient (Wave 109/111 convention), and pairwise Spearman rank correlations across the 8 triads.
   - IIT 3.0 has no structure integrated information (`Analysis.big_phi` raises `AttributeError`), so its $\Phi$ is the system-level value (`.phi`).
   - `pyphi.macro` is defined for IIT 4.0 only and raises `ValueError` under IIT 3.0, so `TRUE_MACRO` is n/a for IIT 3.0.
2. **Distance measures:**
   - IIT 4.0 accepts only `GENERALIZED_INTRINSIC_DIFFERENCE` as the mechanism distance. Every classical distance is rejected with `ConfigurationError`.
   - The classical distances are therefore swept under IIT 3.0, each with `ces_measure` = `EMD` and `SUM_SMALL_PHI` where valid. That gives 12 valid settings.
   - Under `IIT_4_0_2026`, the three `specification_measure` choices are swept instead.
   - `BLD` and `KLM` are registered but not accepted by IIT 3.0. `MP2Q`, `KLD`, `ID` and `AID` are asymmetric and are rejected when `ces_measure = EMD`.
3. **Actual causation:** `actual.account` causal shares per triad. These use the separate `AC_2019` actual-causation formalism, so they do not depend on the IIT preset.

## Layout
- `FINDINGS.md`, `study.py`, `test_study.py`, `results/summary.json`.
- Source script: `scripts/wave130_formalism_invariance.py`. Figure: `results/figures/fig74_formalism_invariance.png` (sprint workspace).
