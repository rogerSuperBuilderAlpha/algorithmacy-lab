# Epistemic Diversity vs Cognitive Homogeneity (n = 4, 5, 6)

Compares 4 epistemic rule compositions (`homogeneous_majority`, `majority_plus_1_redteam`, `majority_plus_parity_mix`, `full_epistemic_diversity`) on fully connected decision committees (`n = 4, 5, 6`, `eps = 0.10`) across Hamming weights `w = 0..n` (`n = 4, 5`) and `d = 0, 1, 2` (`n = 6`) under `IIT_4_0_2023` and `IIT_4_0_2026`, plus full `analyze()` (`big_phi`) at `n = 4`.

## Key Results

- `homogeneous_majority` (groupthink): mean disagreement `phi_s = 0` (frac positive = `0`), `n = 4` disagreement `big_phi = 17.935731`.
- `majority_plus_1_redteam`: mean disagreement `phi_s = 0` (frac positive = `0`), `n = 4` disagreement `big_phi = 6.469507`.
- `majority_plus_parity_mix`: mean disagreement `phi_s = 0.010127` (frac positive = `0.1111`), `n = 4` disagreement `big_phi = 8.702665`.
- `full_epistemic_diversity`: mean disagreement `phi_s = 0.036287` (frac positive = `0.5556`), `n = 4` disagreement `big_phi = 8.168791`.

## Reproduce

```bash
/tmp/venv-pyphi-pr187/bin/python org_frontier/studies/pyphi2_epistemic_diversity_vs_homogeneity/study.py
```
