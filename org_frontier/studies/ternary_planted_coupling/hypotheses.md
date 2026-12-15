# Ternary coupling condition with planted failures — pre-registered hypotheses

Locked 13 Dec 2026 before any run script for this study exists. Follows PR #1433
(`ternary_two_condition`), whose uniform random ternary panels produced 0 non-bidirectional nodes and 0
zero-influence observations, so its H1 and H2 had no test cases. This study plants those cases on purpose.

## Protocol

Same instrument as #1433: exact multivalued IIT-4.0 Φ (`third_party/pyphi_iit4_mv`), 3 nodes with states
{0,1,2}, deterministic updates; the major complex is the highest-Φ maximal complex over reachable states,
first strict maximum in state order. Influence (primary) = fraction of the other inputs' configurations
at which some change of X's value changes the function.

- **Panel P (planted full family), N = 400 forms, seed 21.** Each node's update is a random function of
  the other two, {0,1,2}^2 → {0,1,2}. In every form one node X (uniform over the three) gets a planted
  failure, alternating by form index:
  - even forms, **deaf**: X's own update is a constant (uniform in {0,1,2}); X reads no one.
  - odd forms, **unread**: both other nodes' updates ignore X (random functions of the remaining input only).
  Bidirectionality is then computed from the actual functions for all three nodes, exactly as in #1433
  (non-constant own function and out-influence > 0). The non-planted nodes are scored too.
- **Panel Q (planted mediated), N = 400 forms, seed 22.** W' = S, C' = S, S' = g(W,S,C). In even forms g
  ignores W (a random function of (S,C)); in odd forms g ignores C (a random function of (W,S)).

## Hypotheses

- **H1 (coupling is necessary).** Panel P: zero non-bidirectional nodes are in the major complex.
  Refuted by any. Reported separately for deaf and unread plants.
- **H2 (zero influence excludes).** Panel Q: zero observations with influence 0 are in the major complex.
  Refuted by any.
- **H3 (the planted node's removal leaves a triad-free core).** Panel P: in every form the major complex
  has at most two nodes. Follows from H1 if H1 holds; refuted by any three-node core.
- **H4 (the remaining pair still binds).** Panel Q: the other party is in the core in at least 50% of forms.
  Descriptive bar; refuted if below 50%.

## Verdict rule

- `COUPLING_NECESSARY_TERNARY` if H1 and H2 hold.
- `COUPLING_FAILS_TERNARY` if H1 or H2 fails (every exception listed in FINDINGS).

The O04 row in `OPEN_QUESTIONS.md` is updated with the verdict and the study path in the same pull request.
