# 2D Noise-vs-Reciprocity Phase Diagram (n = 6 Mobius Platform)

Sweeps a 6 x 5 grid of channel noise `eps in {0.01, 0.05, 0.10, 0.15, 0.25, 0.35}` against reciprocity weight `w in {0.0, 0.25, 0.50, 0.75, 1.0}` on a 6-unit Mobius platform (2 controllers, 2 intermediaries, 2 workers) at `d = 0` and `d = 1` under both `IIT_4_0_2023` and `IIT_4_0_2026`.

## Key Results

1. **Exact stochastic resonance ridge in `IIT_4_0_2026` vs monotonic `eps -> 0` in `IIT_4_0_2023`:** At `w = 1.00`, `IIT_4_0_2026` peaks at interior noise **`eps* = 0.10`** (`phi_s = 0.901321` for both `d = 0` and `d = 1`), whereas `IIT_4_0_2023` is strictly monotonic with peak at **`eps* = 0.01`** (`phi_s = 1.855658`).
2. **Noise-invariant reciprocity phase boundary `w_c(eps) = 0.75`:** Across every noise level `eps in {0.01..0.35}` and both `d = 0` and `d = 1`, `phi_s = 0.000000` for `w in {0.00, 0.25, 0.50}` and turns strictly positive at **`w_c = 0.75`**.

## Reproduce

```bash
/tmp/venv-pyphi-pr187/bin/python org_frontier/studies/pyphi2_noise_reciprocity_phase_diagram/study.py
```
