# Multi-State Ternary Human-AI Mediation (W, S, C)

Wave 161 foundations study: 4 ternary gates x m in {0, 0.25, 0.5, 0.75, 1.0} = 20 exact ternary (q = 3, 27 states) systems (W, S, C), plus their 20 binary (q = 2, 8 states) counterparts = 40 systems (IIT_4_0_2026, PyPhi 2.0 main 929093f0, eps = 0.05).

## Model
- Nodes: 0 = W (human), 1 = S (algorithmic mediator), 2 = C (human).
- Mediation weight m (humans' update rule): W' copies C with probability 1 - m and S with probability m; C' copies W with probability 1 - m and S with probability m. So m = 0 is the direct human dyad (no algorithmic co-option) and m = 1 is the lab's standard fully mediated baseline (W' <- S, C' <- S).
- Ternary units take values {0, 1, 2}, with 1 read as the neutral / abstain state. Ternary noise: each unit's next-state distribution is p' = (1 - eps) p + eps / 3 (uniform over the three values with probability eps).
- Binary noise: p' = (1 - eps) p + eps / 2, equal to the lab's (1 - 2 eps) x + eps.
- Ternary gates S':
  - TERNARY_AVERAGE: the exact midpoint (W + C) / 2, an integer if W + C is even, otherwise a 50/50 split between floor and ceil (ternary analog of LITERACY).
  - TERNARY_CONSENSUS_ABSTAIN: W if W == C, else 1 (ternary analog of unanimity with explicit abstention; counterpart AND).
  - TERNARY_MOD3_PARITY: (W + C) % 3 (ternary analog of XOR).
  - TERNARY_MAJORITY_WITH_SELF: the mode of (W, S, C), or uniform over {0, 1, 2} if all three are distinct (ternary analog of MAJ).
- Binary counterparts: LITERACY = 0.5W + 0.5C, AND, XOR, MAJ(W, S, C), each with the same mediation rule on W and C.
- PyPhi 2.0 ternary API: `pyphi.Substrate(marginals=[m_W, m_S, m_C], cm=cm, alphabet=3, node_labels=("W", "S", "C"))`, with each marginal of shape (3, 3, 3, 3).
- cm: exact minimal connectivity matrix inferred from each TPM (an input u connects to an output v if changing u's state changes v's output distribution); cm = ones sensitivity check on all 40 systems.
- Stationary pi: left eigenvector of the state-by-state transition matrix over all 27 (or 8) states.
- Complexes: `Substrate.complexes` on every state, complexes with phi > 1e-12, pi-weighted mass.
- Actual-causation shares alpha_W, alpha_S, alpha_C: alpha of each causal link split equally among its mechanism nodes, over all transitions weighted by pi(before) P(before -> after).
- TRUE_MACRO: computed for binary systems only (strict: maximal macro complex multi-node and phi_macro > phi_micro + 1e-6; lenient adds TIED_UNRESOLVED). `pyphi.macro.complexes` rejects non-binary substrates, so TRUE_MACRO is not available for the ternary systems.

## Files
- FINDINGS.md, study.py, test_study.py, results/summary.json, results/fig105_multi_state_ternary_human_ai_mediation.png.
- Run summary: `python study.py`; test: `pytest test_study.py`.
