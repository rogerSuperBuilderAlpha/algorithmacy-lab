# asymmetric_party_memory — hypotheses (fixed before computing)

**Gap.** `memory_rules` gave every party the same memory rule (copy, and, or, toggle of its own last
bit with the mediator) and found that the wrong one-way memory breaks "any yes" and "all yes". No study
gives the two parties *different* memory rules, or lets only one party remember.

**Forms (fixed).** Three nodes, W = 0, S = 1, C = 2. Parties read the mediator and their own last bit:

| rule | next state |
|---|---|
| copy | S |
| and | S ∧ own |
| or | S ∨ own |
| toggle | S ⊕ own |

Each party takes any of the 4 rules: 16 party pairs. Mediator rule: AND (S' = W ∧ C), and in a second
pass OR (S' = W ∨ C). Deterministic, and with flip noise η = 0.1 on every node. 16 × 2 × 2 = 64 cases.

**Readings.** Exact IIT-4.0. Whole Φ = largest `sia` Φ over reachable states; core = maximal complex
with the largest Φ over reachable states.

**Control.** C1: AND with both parties copy gives whole Φ 2.0 and core W+S+C (atlas A22, ±1e-6);
OR with both parties copy gives whole Φ 2.0.

## H1 — mirror
Swapping the two parties' memory rules leaves whole Φ and core Φ unchanged (±1e-9), all settings.

## H2 — the breaking memory is fatal even on one side
AND: if W or C uses **or** memory, whole Φ = 0, deterministic.
OR: if W or C uses **and** memory, whole Φ = 0, deterministic.

## H3 — one toggling party keeps the triad
With the mediator plain, exactly one party toggling (the other copy, and under AND, or under OR)
keeps whole Φ > 0, deterministic.

## H4 — memory rules that do not break keep the plain value
AND: every pair from {copy, and, toggle} gives the same whole Φ as copy/copy, deterministic.
OR: every pair from {copy, or, toggle} gives the same whole Φ as copy/copy, deterministic.

## H5 — noise does not rescue a broken form
At η = 0.1, every form with whole Φ = 0 deterministically still has whole Φ = 0.

## Prediction
H1–H5 hold.
