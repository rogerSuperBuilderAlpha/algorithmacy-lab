# Self-Referential Algorithmic Drift & Model Collapse

**Study:** Wave 113 (PR #36)  
**Formalism:** IIT 4.0 (2026) via PyPhi 2.0 (`929093f0`, `IIT_4_0_2026`), `eps = 0.05`.

## Question

When an algorithmic mediator `S` increasingly copies (or inverts) its own past output instead of computing on fresh human inputs `(W, C)`, what happens to triadic coordination, macro emergence, mixing, and human causal agency?

## Model

Six mediator triads, nodes `W` = 0, `S` = 1, `C` = 2, with `W' = S`, `C' = S`, and `S' = f(W, C)` (`MAJ` uses `MAJ(W, S, C)`), for `f` in `AND`, `OR`, `MAJ`, `XOR`, `W_AND_NOT_C`, `NAND`. Every mechanism carries noise `eps = 0.05`.

- **Part A, positive self-reference:** `P(S'=1 | W,S,C) = (1 − α) P_gate(1 | W,C) + α P_copy(1 | S)`, `α ∈ {0, 0.10, 0.25, 0.50, 0.75, 0.90, 1.0}`.
- **Part B, negative self-reference:** same with `P_invert(1 | S)`, `α ∈ {0, 0.25, 0.50, 0.75, 1.0}`.

Exact minimal connectivity matrix: no `S→S` at `α = 0` (except `MAJ`, whose gate reads `S`); `S→S`, `W→S`, `C→S` for `0 < α < 1`; at `α = 1` the `W→S` and `C→S` edges are cut and `S→S` kept.

Per cell: exact stationary `π`, `|λ₂|`, `E_π[φ_s]`, full-CES `E_π[Φ]`, `E_π[|D|]`, `E_π[|R|]`, `E_π[φ_s^macro]`, strict `TRUE_MACRO` mass, and a `valid_systems` `TRUE_MACRO` mass. The `valid_systems` measure counts a state when any valid macro candidate has a coarse-grained unit and `φ > φ_micro + 1e-6`. At `α ∈ {0, 0.25, 0.50, 0.75, 1.0}`, exact `pyphi.actual` causal shares `(W%, S%, C%)`, with each link's α split equally among the nodes in its mechanism and weighted by stationary transition probability.

72 cells, 77 s.

## Files

- `FINDINGS.md`: full table and takeaways.
- `study.py`, `test_study.py`: summary and pytest checks.
- `results/summary.json`: all cells and audit.
