# Algorithmic Retraining, RLHF Sycophancy & Model Collapse

Iteratively retrains the mediator S of five initial triads (LITERACY, AND, OR, XOR, MAJ) under three regimes (SELF_DISTILL, SYCOPHANCY_RLHF, CONTRAST_ENGAGEMENT) for 8 generations, measuring exact IIT 4.0 φ_s, Φ, TRUE_MACRO, Δφ_s and actual-causation shares at g = 0, 1, 2, 4, 8 (75 systems).

## Key results
- Self-distillation collapses micro φ_s (XOR 0.2009 → 0.0009; AND/OR → 0) but XOR's strict TRUE_MACRO stays locked at 90.5%.
- RLHF sycophancy removes XOR co-option (90.5% → 9.5%) with no transient spike, and all gates converge to about 9.5% TRUE_MACRO.
- Engagement sharpening raises only LITERACY (0% → 26.1% at g = 2 → 17.4% at g = 8); AND and MAJ do not rise.
- Human alignment P(W = C) = 0.905 in every system, fixed by the copy noise.

## Layout
- FINDINGS.md, study.py, test_study.py, results/summary.json, results/fig84_algorithmic_drift_retraining.png.
