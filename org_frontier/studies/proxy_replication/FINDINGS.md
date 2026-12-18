# Proxy-audit replication: findings

Pre-registered in [HYPOTHESES.md](HYPOTHESES.md) (commit 0ef5c9b8, pushed before `audit.py` or `analyze.py` existed).
Reproduce a run: `python org_frontier/studies/proxy_replication/audit.py <S0|S1> <SEED> 15` (about 1 to 2 minutes each).
Score every prediction from the saved runs: `python org_frontier/studies/proxy_replication/analyze.py`.
Raw per-network rows: `results/S{0,1}_seed{1..5}.csv`. Printed output: `results/summary.txt`.
PyPhi: the benchmark pin b78d0e34 (feature/iit-4.0), as in `requirements.txt`.

## What was run

The foundations proxy audit (`foundations/proxy_audit/FINDINGS.md`) reported that total correlation is
anti-correlated with exact IIT-4.0 Phi (Spearman rho = -0.355, 270 random 3- and 4-node networks, seed 1).
We rebuilt the same ensemble recipe (same code, same random-number sequence) on seeds 1 to 5 and scored Phi
two ways: S0 = PyPhi defaults, S1 = `SYSTEM_PARTITION_TYPE = DIRECTED_BI`. S0 on seed 1 is the published run.
1,350 networks per setting. Phi is the mean over reachable states; `phi_max` is the max.

## Results (Spearman rho of total correlation vs Phi; AUC of edge count for detecting Phi > 0)

| seed | networks | Phi>0 | rho_TC S0 | rho_TC S0, phi_max | rho_TC S1 | edge-count AUC (best proxy?) |
|---|---|---|---|---|---|---|
| 1 | 270 | 72 | -0.355 | -0.348 | -0.324 | 0.638 (yes) |
| 2 | 270 | 69 | -0.185 | -0.172 | -0.140 | 0.631 (yes) |
| 3 | 270 | 73 | -0.224 | -0.211 | -0.206 | 0.619 (yes) |
| 4 | 270 | 66 | -0.239 | -0.237 | -0.194 | 0.672 (yes) |
| 5 | 270 | 89 | -0.294 | -0.282 | -0.257 | 0.646 (yes) |

Pooled over seeds 1 to 5 under S0 (1,350 networks, 369 with Phi > 0):

- rho_TC, all networks: -0.260. Among Phi > 0 networks only: +0.038.
- rho_TC by noise level: 0.00: -0.295; 0.05: -0.394; 0.20: -0.321.
- Share of networks with Phi > 0 by noise level: 0.271, 0.293, 0.256. Mean total correlation: 1.094, 0.340, 0.060.
- Pooled rho against Phi for every proxy: total correlation -0.260, stochastic interaction +0.141,
  LZ complexity +0.041, mean |pairwise corr| -0.060, edge count +0.277.

## Scored predictions: 7 of 7 held

- H1 held. Seed 1 under S0: rho_TC = -0.355 and edge-count AUC = 0.638, exactly the published values.
- H2 held. Seeds 2 to 5: -0.185, -0.224, -0.239, -0.294; all negative, mean -0.235 (predicted -0.40 to -0.10).
- H3 held. DIRECTED_BI: -0.324, -0.140, -0.206, -0.194, -0.257; all negative.
- H4 held. With phi_max: -0.348, -0.172, -0.211, -0.237, -0.282; all negative.
- H5 held. Edge count has the highest detection AUC on 5 of 5 seeds (predicted at least 4).
- H6 held. Among Phi > 0 networks the rho is +0.038, inside the predicted -0.2 to +0.2.
- H7 held. Negative in all three noise strata (-0.295, -0.394, -0.321).

## What this says, plainly

- The finding replicates in sign and in the rest of the ranking. The size does not: the published -0.355 is the
  largest of the five seeds. A typical draw is -0.19 to -0.29; the pooled value is -0.26, and XX
  value of -0.137 is weaker than any of these five. The claim "total correlation is anti-correlated with Phi"
  stands; the number -0.355 should be quoted as one draw, with -0.26 (pooled, 1,350 networks) as the better estimate.
- The anti-correlation is not caused by noise level: it is present, and slightly stronger, inside each noise level.
- It is about telling integrated from not integrated systems, not about grading Phi: among Phi > 0 networks there is no relation (+0.038).
- The change of system cut scheme moves rho_TC by 0.01 to 0.05 toward zero on every seed and changes no conclusion.
  The AUCs are identical on seeds 1 and 2 and differ by at most 0.03 elsewhere.

## Caveats

- Same generator as the original: five gate types, 3 or 4 nodes, three densities and three noise levels. Nothing here says
  the sign holds for other ensembles.
- I did not test why total correlation is negatively related to Phi. The noise result rules out one explanation (noise
  level as a common cause); it does not give the mechanism.
- Phi is the mean over reachable states, as in the original; `phi_max` is the only other aggregation tried.
- Only one alternative setting (DIRECTED_BI) was run. PRECISION was not varied here because the Dec 7 audit found no effect on these claims.
