# Shapley pivotality at five nodes (O02) — pre-registered hypotheses

Locked 13 Dec 2026 before any run script for this study exists. `OPEN_QUESTIONS.md` O02 asks whether exact
Shapley pivotality sharpens the membership law past the null-player corner at larger forms. The Shapley
thread (`org_frontier/threads/shapley_membership/THREAD.md`) reports rank-AUC 0.870 at n = 3 (150 forms)
and 0.80 at n = 4. Nothing has been run at n = 5.

## Family and instrument

- **Five-node hub family.** Four parties P1, P2, P3, P4 and one mediator S. Each party's next state is one
  of the four Boolean functions of S alone (constant 0, copy, negate, constant 1), drawn uniformly. S's next
  state is a uniformly random Boolean function of the four parties (16-entry truth table). No direct
  party–party links. N = 150 forms, seed 13.
- Exact IIT-4.0 Φ through the repo pin, using the thread's harness unchanged: coalition value
  v(T) = φ_s(T) maximised over reachable states (0 for singletons); exact Shapley value over v;
  major complex = highest-Φ maximal complex over reachable states (`org_frontier/probes/lib.py`);
  single-node influence from `_harness.influence`. Observations: all five nodes of every form (750).

## Hypotheses

- **H1 (Shapley still predicts membership at n = 5).** Rank-AUC of the Shapley value for major-complex
  membership ≥ 0.80.
- **H2 (Shapley beats single-node influence).** Shapley rank-AUC > influence rank-AUC.
- **H3 (categorical extremes).** No node with Shapley value < 0 is in the core, and every node with Shapley
  value ≥ 0.5 is in the core. Refuted by any exception (each listed).

## Verdict rule

- `SHAPLEY_HOLDS_N5` if H1 and H2 hold.
- `SHAPLEY_WEAKENS_N5` if H2 holds but H1 fails.
- `SHAPLEY_FAILS_N5` if H2 fails.

O02 is updated in `OPEN_QUESTIONS.md` with the verdict; it stays `open` (the coalition-formation account is
not tested here).
