# Counterfactual Accountability and the Responsibility Gap

Compares IIT 4.0 actual causation, Pearl single-agent counterfactuals and exact Shapley attribution across 24 triadic systems (8 triads × 3 noise levels), and links them to IIT 4.0 macro co-option.

## Key result
Algorithmic co-option does not widen the responsibility gap. TRUE_MACRO strict correlates negatively with the Responsibility Gap Index (Spearman −0.132, Pearson −0.348). The largest gaps are in literacy (about 25%) and noisy MAJ (19.7%), which have no TRUE_MACRO. Pearl and Shapley agree with each other (Spearman 1.0) but disagree with IIT actual causation (Spearman −0.384): they give the mediator 100% of human-outcome attribution in mediator gates, while actual causation spreads singleton causes across all three agents. Over-specifying cm leaves actual.account unchanged.

## Layout
- FINDINGS.md, study.py, test_study.py, results/summary.json, results/fig68_counterfactual_accountability.png.
