# Proxy-audit replication: pre-registered predictions (committed before any script)

Dec 13 2026, replication-audit lane, follow-up to PR #1410's queued item. The foundations proxy audit
(`foundations/proxy_audit/FINDINGS.md`) reports that total correlation is anti-correlated with exact IIT-4.0 Phi
(Spearman rho = -0.355, 270 random 3- and 4-node networks, seed 1; seed 99 gave -0.137 on 216 networks).
That number is one draw. We re-run the same ensemble recipe on fresh seeds and under other PyPhi settings.

Design (fixed now):
- Same generator and proxies as `foundations/proxy_audit` (sizes 3 and 4; density 0.3/0.5/0.8; noise 0/0.05/0.2; per_cell 15 = 270 networks).
- Seeds: 1 (the published one), 2, 3, 4, 5. Phi = mean over reachable states, as in the original.
- Settings: S0 = PyPhi defaults (SET_UNI/BI system cuts). S1 = DIRECTED_BI system cuts, same networks.
- Extra aggregation: phi_max (max over reachable states).
- Statistics: Spearman rho of each proxy vs Phi; AUC of each proxy for detecting Phi > 0.

Predictions:
- H1 Seed 1 under S0 reproduces the published total-correlation rho = -0.355 (within 0.005) and edge-count AUC = 0.638 (within 0.005).
- H2 Total-correlation rho is negative on all four new seeds (2-5) under S0, and its mean over those four lies between -0.40 and -0.10.
- H3 Under S1 (DIRECTED_BI) total-correlation rho stays negative on every seed.
- H4 With phi_max in place of the mean, total-correlation rho stays negative on every seed.
- H5 Edge count has the highest AUC for detecting Phi > 0 among the five proxies on at least 4 of the 5 seeds.
- H6 Pooling seeds 1-5 (1350 networks), the total-correlation rho among Phi > 0 networks only is within -0.2 and +0.2 (the sign flip the original reports is weak, not a real reversal).
- H7 Stratified by noise level (0, 0.05, 0.2) on the pooled sample, the total-correlation rho is negative in all three strata (the pooled sign is not a mix-of-levels artefact).
