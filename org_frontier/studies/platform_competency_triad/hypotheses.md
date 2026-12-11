# platform_competency_triad — hypotheses (fixed before any script exists)

**Question.** Roger's framework has three parties: the Automated Intermediary (A, the arbiter), the
Participant (P, the worker) and the Counterpart (C, the client or peer). It names three competencies,
each a flow among them:

- **Interpreting the verdict** (restores accountability): P reads A's verdict. Added edge A → P.
- **Specifying Intent** (restores common understanding): P's input enters A's verdict. Added edge P → A.
- **Keeping Track** over repeated cycles (restores predictability): P carries its own past state
  forward. Added self-loop P → P.

If each competency is a connection, adding it should change how integrated the triad is (Φ) and where
the triad is weakest (the minimum cut) in a predictable way.

**Model (fixed).** Three binary nodes A, P, C. Exact IIT 4.0 system Φ (PyPhi `new_big_phi.sia`).
Each node turns on with probability 0.9 when its rule is true and 0.1 when false (noise 0.1), so every
state is reachable. Φ is read in the state with the largest Φ (max over all 8 states).

Bare platform (no competencies): A' = C (the arbiter acts on the counterpart's request only),
C' = A (the counterpart receives the verdict), P' has no inputs (on with probability 0.5).

Competencies change only P's and A's rules:

| competency | change |
|---|---|
| Specifying Intent (S) | A' = g(P, C) instead of A' = C, with g = AND or XOR (two arbiter variants) |
| Interpreting (I) | P reads A: P' = A (or, with Keeping Track, P' = A AND P) |
| Keeping Track (K) | P reads its own past: P' = P (or, with Interpreting, P' = A AND P) |

All 2³ = 8 competency sets × 2 arbiter gates = 16 cases. (Without S the gate is irrelevant, so the
two gates give identical networks there; they are run anyway as a check.)

**Hypotheses.**

- **H1.** Bare platform: Φ = 0, and P is cut off on its own (P belongs to no loop).
- **H2.** Any single competency alone (S, I or K) leaves Φ = 0. A one-way flow, or memory with no
  tie to the arbiter, does not bring the participant into the system.
- **H3.** S and I together (P → A and A → P) give Φ > 0 for both arbiter gates.
- **H4.** Adding K to S + I raises Φ further: Φ(S+I+K) > Φ(S+I) for both gates.
- **H5.** With S + I (with or without K), the minimum cut no longer separates P alone from {A, C}.

**Control.** C1: for gate-irrelevant cases (no S), AND and XOR give the same Φ to 1e-9.

Every number in the write-up will come from `run.py` output in this folder. Refutations will be stated plainly.
