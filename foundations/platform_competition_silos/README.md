# Platform Competition vs. Algorithmic Monopoly (W, S1, S2, C) under IIT 4.0

Wave 133 foundations study: two competing algorithmic platforms S1 and S2 between two humans W and C. 6 platform matchups (AND_vs_AND, XOR_vs_XOR, XOR_vs_AND, XOR_vs_PASSIVE, MAJ_vs_PASSIVE, AND_vs_OR) x 2 market structures (MULTI_HOMING, POLARIZED_SILOS) x market share q in {0, 0.25, 0.5, 0.75, 1} = 60 exact 4-node binary systems (IIT_4_0_2026, PyPhi 2.0 929093f0, eps = 0.05).

Definitions:
- Platforms: S1' = gate1(W, C) with eps noise; MAJ means MAJ(W, S1, C). S2' = gate2(W, C). PASSIVE: pre-noise P(S'=1) = 0.5*W + 0.5*C.
- MULTI_HOMING: both humans follow S1 with probability q and S2 with probability 1-q.
- POLARIZED_SILOS: W follows S1 with probability q and S2 with 1-q; C follows S1 with probability 1-q and S2 with q. At q = 1, W uses only S1 and C only S2.
- Human noise: pre-noise x = mixture of S1 and S2; P(H'=1) = (1-eps) x + eps (1-x).
- cm: exact minimal connectivity matrix inferred from each TPM.
- Complexes: Substrate.complexes on all 16 states, complexes with phi > 1e-12; masses are pi-weighted. Pure-AI complex {S1, S2} mass is 0 everywhere.
- Actual-causation shares: alpha of each link split equally among its mechanism nodes.

- FINDINGS.md - full table, tests, answers, audit.
- study.py - loads results/summary.json and computes checks.
- test_study.py - pytest checks.
- results/summary.json - exact results, including a fine q sweep for XOR_vs_PASSIVE.
- results/fig77_platform_competition_silos.png - figure.
