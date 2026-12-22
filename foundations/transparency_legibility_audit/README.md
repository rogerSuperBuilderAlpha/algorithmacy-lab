# Algorithmacy Is Not Legibility: Transparency / Legibility Audit (W, S, E, C)

Wave 141 foundations study: 4 transparency/governance interventions x 5 gates for S (LITERACY, AND, OR, XOR, MAJ) x attention/action weight a in {0, 0.3, 0.7} = 60 exact 4-node binary systems (IIT_4_0_2026, PyPhi 2.0 929093f0, eps = 0.05).

Definitions (pre-noise values, then P(node'=1) = (1-eps) x + eps (1-x)):
- S' = gate(W, C); LITERACY: 0.5 W + 0.5 C; MAJ: MAJ(W, S, C).
- PASSIVE_EXPLAINER (pure legibility): E' <- S; W', C' <- (1-a) S + a E.
- DISAGREEMENT_AUDITOR (actionable conflict alert): E' <- W xor C; W' <- (1-a) S + a (W if E = 1 else S); C' symmetric.
- OVERRIDE_ON_CONFLICT (explainable override): E' <- S; W' <- (1-a) S + a W if E != W, else S; C' symmetric.
- PEER_TRANSPARENCY (unmediated peer visibility): E' <- W (E relays W); C' <- (1-a) S + a E; W' <- (1-a) S + a C.
- At a = 0 humans follow S in every intervention.
- cm: exact minimal connectivity matrix inferred from each TPM.
- Complexes: Substrate.complexes on all 16 states, phi > 1e-12, pi-weighted.
- Actual-causation shares: alpha of each link split equally among its mechanism nodes.

Files: FINDINGS.md, study.py, test_study.py, results/summary.json, results/fig85_transparency_legibility_audit.png.
