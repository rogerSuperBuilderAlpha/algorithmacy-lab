# Stochastic Temperature and Exploration Noise (W, S, C)

Wave 153 foundations study: 3 noise sweeps x 5 S gates (LITERACY, AND, OR, XOR, MAJ) x 6 noise levels {0.01, 0.05, 0.10, 0.20, 0.35, 0.48} = 90 exact 3-node binary systems (IIT_4_0_2026, PyPhi 2.0 929093f0).

- Model: W' <- S, C' <- S with human behavioral noise eps_H; S' <- gate(W, C) with AI sampling-temperature noise eps_S (LITERACY = 0.5W+0.5C; MAJ = MAJ(W, S, C)). Noisy output p = (1-2eps) x + eps.
- ALGO_TEMPERATURE_SWEEP: eps_H = 0.05, eps_S swept. HUMAN_NOISE_SWEEP: eps_S = 0.05, eps_H swept. SYMMETRIC_TEMPERATURE_SWEEP: eps_H = eps_S swept.
- cm: exact minimal connectivity matrix inferred from each TPM; sensitivity check against cm = ones on all 90 systems.
- TRUE_MACRO strict: maximal macro complex multi-node and phi_macro > phi_micro + 1e-6; lenient adds TIED_UNRESOLVED states whose best record is multi-node and above micro.
- Complexes: Substrate.complexes on all 8 states, phi > 1e-12, pi-weighted; singleton {S} mass tracked.
- Actual-causation shares: alpha of each link split equally among its mechanism nodes.

Files: FINDINGS.md, study.py, test_study.py, results/summary.json, results/fig97_stochastic_temperature_and_exploration_noise.png.
Run: `python study.py`; test: `pytest test_study.py`.
