# Pre-registered hypotheses — O03 construct boundary (algorithmacy vs. directive algorithmic management)

Pre-committed before running any computation in `study.py`.

## Background and scope

`org_frontier/designs/O03_CONSTRUCT_BOUNDARY.md` and `org_frontier/essays/committed_determination_committee_review.md`
note that the earlier discriminant battery (`org_frontier/studies/discriminant_boundaries/discriminant.py`) used identical
rules (`W'=S, S'=W AND C, C'=S`) for both directive algorithmic management and the committing channel, leaving two formal
questions open on 3-party Boolean coordination models `(W, S, C)`:

1. Does there exist a coordination arrangement that satisfies the exact IIT-4.0 algorithmacy criterion
   (whole-system `Φ_MIP > 1e-9` over reachable states AND maximal complex `major_complex == {W, S, C}`)
   **without** being directive algorithmic management (a command hub `W'=S, C'=S`)?
2. Conversely, does directive algorithmic management always preserve triadic `Φ`, or can directive control
   collapse triadic integration?
3. Scope question (`O03_CONSTRUCT_BOUNDARY.md`, lines 25–29): does one-sided binding (`S` binds `W` only, not `C`)
   fall inside or outside the irreducible triadic form?

Exact IIT-4.0 calculations use PyPhi pinned at `b78d0e342` (`/workspace/obgs-venv/bin/python`, stub `graphillion` disclosed).
Every deterministic system is evaluated over all reachable states (`reachable_states`) using `new_big_phi.sia` and
`new_big_phi.maximal_complex`.

## Structural families tested

- **D2 (Two-sided directive command hub, 16 systems):** `W' = S`, `C' = S`, `S' = f(W, C)` across all 16 Boolean
  functions `f: {0,1}^2 -> {0,1}` (2 constant, 4 unilateral, 6 symmetric joint, 4 asymmetric joint).
- **D1 (One-sided directive binding, 120 systems):** `W' = S`, `S' = f(W, C)` (10 non-trivial joint rules), `C'` not bound
  by `S`: **D1a** (`C' = W` or `¬W`, 20 systems) and **D1b** (`C' = h(W, C)` over all 10 non-trivial joint rules, 100 systems).
- **ND-Auto (Non-directive autonomous strict mediation, 100 systems):** no direct `W <-> C` link; `S' = f(W, C)` (10 joint
  rules), `W' = g(W, S)`, `C' = g(C, S)` symmetrically across all 10 non-trivial binary rules `g`. Neither party simply obeys `S`.
- **ND-Peer (Non-directive peer coordination + co-determining third, 100 systems):** direct `W <-> C` channel present;
  `S' = f(W, C)` (10 joint rules), `W' = g(C, S)`, `C' = g(W, S)` symmetrically across all 10 non-trivial binary rules `g`.
- **ND-Cycle (Non-directive routed / blind-review cycles, 18 systems):** 8 pure copy/negation cycles (`W'=±C, S'=±W, C'=±S`)
  and 10 joint-determination cycles (`W' = C, C' = S, S' = f(W, C)`, where `S` does not directly bind `W`).
- **Graded-Dir (Stochastic directive-control sweep, 21 stochastic + 6 deterministic endpoint systems):** continuous mix
  `P(W'=1|x) = (1-α) g_ND(C,S) + α S`, `P(C'=1|x) = (1-α) g_ND(W,S) + α S` with `g_ND = XOR`, noise floor `ε = 0.01`,
  `α ∈ {0.0, 0.1, 0.25, 0.5, 0.75, 0.9, 1.0}` (plus exact `ε = 0` endpoints at `α = 0, 1`), across three gate rules:
  conjunctive `W ∧ C`, asymmetric veto `W ∧ ¬C`, and parity `W ⊕ C`.

## Validation controls

- **C1:** Built-in classifier controls (`factoring_control` -> dyadic `Φ = 0`; `irreducible_control` -> triadic `Φ > 0`, core `{W, S, C}`).
- **C2:** Exact reproduction of `discriminant.py` directive baseline (`W'=S, S'=W∧C, C'=S` -> `Φ = 2.0`, core `{W, S, C}`) and
  transparent CMC convey baseline (`W'=C, S'=W, C'=W` -> `Φ = 0`, dyadic, core `{W, C}`).

## Pre-registered hypotheses and falsification criteria

- **H1 (Directive control is not sufficient — collapse within D2):** Across all 16 D2 systems:
  - All 6 constant/unilateral rules have `Φ = 0` and lack full core `{W, S, C}`.
  - All 4 asymmetric joint rules (`W∧¬C, ¬W∧C, ¬W∨C, W∨¬C`) and both parity rules (`W⊕C, W≡C`) collapse to `Φ = 0`
    under directive synchronization (`W = C` on reachable states).
  - Exactly the 4 symmetric conjunctive/disjunctive rules (`W∧C, W∨C, ¬(W∧C), ¬(W∨C)`) retain `Φ > 1e-9` and full core `{W, S, C}`.
  - *Falsification:* Any deviation from this exact 4-of-16 split refutes H1.

- **H2 (One-sided binding can be irreducibly triadic — D1 scope test):** In Family D1 (120 systems), at least one system in
  D1a and at least one system in D1b achieve `Φ > 1e-9` and full core `{W, S, C}`.
  - *Falsification:* If 0 systems in D1a or 0 systems in D1b achieve `Φ > 1e-9` with full core `{W, S, C}`, H2 is refuted.

- **H3 (Non-directive autonomous strict mediation survives — ND-Auto):** In Family ND-Auto (100 systems), at least 20 systems
  (≥ 20%) achieve `Φ > 1e-9` and full core `{W, S, C}`.
  - *Falsification:* Fewer than 20 of 100 systems achieving `Φ > 1e-9` and full core `{W, S, C}` refutes H3.

- **H4 (Non-directive peer coordination + co-determining third — ND-Peer):** In Family ND-Peer (100 systems), strictly more
  than 50 systems (> 50%) achieve `Φ > 1e-9` and full core `{W, S, C}`.
  - *Falsification:* ≤ 50 of 100 systems achieving `Φ > 1e-9` and full core `{W, S, C}` refutes H4.

- **H5 (Joint-determination routed cycles — ND-Cycle):** In Family ND-Cycle, all 8 pure copy/negation cycles AND at least 5
  of 10 joint-determination cycles (`W'=C, C'=S, S'=f(W,C)`) achieve `Φ > 1e-9` and full core `{W, S, C}`.
  - *Falsification:* Any pure cycle failing or fewer than 5 of 10 joint-determination cycles achieving `Φ > 1e-9` and full core
    `{W, S, C}` refutes H5.

- **H6 (Increasing directive control collapses triadic Φ for parity and asymmetric gates — Graded-Dir):** Under the stochastic
  sweep (`g_ND = XOR`, `ε = 0.01`):
  - For `S' = W ∧ C`, `max Φ(α=0) > 0.1` and `max Φ(α=1) > 0.1` (triadic Φ preserved).
  - For `S' = W ∧ ¬C` and `S' = W ⊕ C`, `max Φ(α=0) > 5 * max Φ(α=1)`, and at exact `ε = 0`, `max Φ(α=0) > 0` while
    `max Φ(α=1) = 0` (directive control collapses triadic Φ).
  - *Falsification:* Failure of any of these inequalities refutes H6.

- **H7 (Construct boundary non-equivalence):** The exact IIT-4.0 algorithmacy predicate (`Φ > 1e-9` and full core `{W, S, C}`)
  is strictly non-equivalent to directive algorithmic management (D2): both (a) non-directive triadic arrangements
  (`ND-Auto ∪ ND-Peer ∪ ND-Cycle` joint) and (b) directive non-triadic arrangements (D2 collapses) are non-empty.
  - *Falsification:* Either set being empty refutes H7.
