# Spectral and Cut-Capacity Predictors of IIT 4.0 phi_s (n = 4, 5; 100 Strongly Connected Graphs)

Evaluates 100 deterministic seeded random strongly connected directed graphs (50 at `n = 4`, 50 at `n = 5` across edge densities `0.30..0.90`) under `IIT_4_0_2026` for both conformist ferromagnetic Ising (`J_self = 0.4`, normalized `J_in = 1.8 / deg`) and deliberative noisy-parity XOR (`eps = 0.12`), correlating exact `phi_s` against 5 graph invariants: `edge_density`, `min_directed_cut`, `fiedler_value`, `spectral_gap`, and `gf2_nullity`.

## Key Results

1. **Deliberative XOR integration is governed by algebraic `gf2_nullity`, not spectral connectivity:** Across all 100 graphs, `gf2_nullity` strongly predicts both positive-state fraction (`Pearson r = -0.9575`, `Spearman rho = -0.9630`) and mean `phi_s` (`r = -0.8324`, `rho = -0.8357`), outperforming `edge_density` (`rho = +0.1191`), `min_directed_cut` (`rho = +0.2722`), `fiedler_value` (`rho = +0.1659`), and `spectral_gap` (`rho = +0.0681`). At unanimous consensus (`d = 0`), `min_directed_cut` is the top predictor (`rho = +0.5018`, `r = +0.3914`).
2. **Conformist Ising under a fixed coupling budget inverts spectral intuition:** `fiedler_value` (`r = -0.1687`, `rho = -0.1589`) and `edge_density` (`r = -0.1736`) correlate mildly *negatively* with `phi_ising_d0`, while `min_directed_cut` is mildly positive (`rho = +0.1109`), because spreading a fixed ferromagnetic budget across denser links dilutes per-edge leverage.
3. **Different dynamics select different structural predictors:** `ising_vs_xor_best_predictors_differ = true`, confirming that graph topology alone cannot predict organizational integration without specifying the update rule.

## Reproduce

```bash
/tmp/venv-pyphi-pr187/bin/python org_frontier/studies/pyphi2_spectral_and_cut_capacity_bounds/study.py
```
