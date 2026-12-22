# Dynamic Coalitions and Minority Voice Under Algorithmic Mediation (W1, W2, W3, S)

Wave 136 foundations study: 3 humans and one algorithmic mediator. 4 governance architectures (EQUAL_STAR, COALITION_2V1, HIERARCHICAL_LEADER, GATEKEEPER_FEED) x 5 gates for S (PASSIVE, AND, OR, XOR, MAJ) x coalition/asymmetry strength c in {0, 0.3, 0.7} = 60 exact 4-node binary systems (IIT_4_0_2026, PyPhi 2.0 929093f0, eps = 0.05).

Definitions (human pre-noise value x is a convex mixture of binary sources; P(node'=1) = (1-eps) x + eps (1-x)):
- EQUAL_STAR: Wi' <- (1-c) S + c mean(other two humans); S' <- gate(W1, W2, W3).
- COALITION_2V1: W1' <- (1-c) S + c W2; W2' <- (1-c) S + c W1; W3' <- S; S' <- gate(W1, W2, W3).
- HIERARCHICAL_LEADER: W1' <- S; W2', W3' <- (1-c) S + c W1; S' <- gate(W1, W2, W3).
- GATEKEEPER_FEED: W1' <- S; W2', W3' <- (1-c) S + c W1; S' <- (1-c) gate3(W1, W2, W3) + c gate2(W1, W2), so W3 is excluded from S's input with weight c, monotonically in c.
- Two-input reductions: PASSIVE mean, AND, OR, XOR, MAJ2 = 0.5 (AND + OR).
- At c = 0 all four architectures coincide.
- cm: exact minimal connectivity matrix inferred from each TPM.
- Complexes: Substrate.complexes on all 16 states, phi > 1e-12, pi-weighted.
- Actual-causation shares: alpha of each link split equally among its mechanism nodes.

Files: FINDINGS.md, study.py, test_study.py, results/summary.json, results/fig80_dynamic_coalition_reconfiguration.png.
