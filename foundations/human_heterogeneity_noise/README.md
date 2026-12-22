# Human Heterogeneity (Expert vs Novice) and Algorithmic Hallucination/Noise

Wave 122 foundations study with per-node noise on ORACY, LITERACY, AND, XOR, MAJ and W_AND_NOT_C (`IIT_4_0_2026`, PyPhi 2.0 `929093f0`). Sweep A degrades human C from expert to coin-flip novice while W stays expert (36 systems). Sweep B adds noise to the algorithm while both humans stay expert (30 systems). Each system is measured by exact stationary π, φ_s, Φ, |D|, |R|, `macro.complexes` TRUE_MACRO (strict and lenient), Δφ_s, the winning macro coarse-graining CG\*, and `actual.account` causal shares.

- `FINDINGS.md` — full table, interpretation, cm audit.
- `study.py` — loads `results/summary.json` and computes checks.
- `test_study.py` — pytest checks.
- `results/summary.json` — exact results.
