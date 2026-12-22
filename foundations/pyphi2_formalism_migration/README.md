# PyPhi 2.0 Formalism Migration & Full Phi-Structure Invariance (`IIT_4_0_2023` vs `IIT_4_0_2026`)

This foundations study validates the migration of `algorithmacy-lab`'s exact Integrated Information Theory (IIT 4.0) pipeline onto PyPhi 2.0 (`wmayner/pyphi` `main` at `929093f0`), verifying:

1. **Bit-for-bit full $\Phi$-structure invariance** between `IIT_4_0_2023` and `IIT_4_0_2026` across 11 mixed-alphabet, ternary, and $n=4$ organizational forms (205 states).
2. **Stationary-weighted $O(1/\epsilon)$ mediation separation** and **monotonic noise-driven relational drift** across $\epsilon \in [0.005, 0.20]$ on core triadic forms.

## Layout

- `FINDINGS.md` — Question, hypothesis, method, and verified numerical results.
- `study.py` — Reproducible verification and summary script over the recorded JSON artifacts.
- `results/formalism_invariance.json` — Exact 2023 vs 2026 $\Phi$-structure comparison across 11 forms (205 states).
- `results/noise_curve_big_phi.json` — Exact stationary-weighted $\mathbb{E}_\pi[\Phi]$ and relational share across $\epsilon \in [0.005, 0.20]$.
- `figures/fig_noise_curve_big_phi.png` — 300 DPI publication figure of the noise curve and relational drift.
- `test_study.py` — Fast `pytest` verification gate.
