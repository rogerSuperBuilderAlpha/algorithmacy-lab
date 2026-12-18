# Algorithmacy is not the same as directive algorithmic management

*Experiment o03_construct_boundary, algorithmacy-lab, 2026-12-17.*

Earlier lab models used the exact same Boolean rules (`W'=S, S'=W AND C, C'=S`) for both directive algorithmic management and a committing channel, leaving open whether exact IIT-4.0 `Φ` separates algorithmacy from directive control. This study tests 381 three-party coordination systems across six structural families—two-sided directive hubs, one-sided binding, autonomous non-directive mediation, direct peer coordination with a co-determining third, routed cycles, and a continuous stochastic sweep from non-directive coordination to directive command.

**Algorithmacy and directive management are not equivalent.** Directive control is neither necessary nor sufficient for irreducible triadic integration (`Φ > 0` with full `{W, S, C}` core):

- **56 non-directive joint-determination systems** are irreducibly triadic with a full `{W, S, C}` core without command: 36/100 autonomous strict-mediation systems (no direct `W ↔ C` edge, neither party obeying `S`), 12/100 direct-peer + co-determining-third systems (up to `Φ = 6.0`), and 8/10 joint-determination routed cycles (where `S` never binds `W` directly).
- **10 of 16 two-sided directive hubs collapse to `Φ = 0`**: all 6 constant/unilateral rules and all 4 asymmetric joint rules (`W∧¬C, ¬W∧C, ¬W∨C, W∨¬C`). Turning up directive control on an asymmetric veto gate (`W ∧ ¬C`) drives triadic `Φ` monotonically from `1.912460` (full `{W, S, C}` core) down to `0.000000`.
- **One-sided binding still forms triads:** 36/120 systems where `S` binds only `W` (not `C`) achieve `Φ > 0` with full core `{W, S, C}`.

Four of seven pre-registered hypotheses held and three were refuted (`H1 R, H2 S, H3 S, H4 R, H5 S, H6 R, H7 S`). The refutations were informative: parity directive gates (`XOR, XNOR`) survive directive synchronization at `Φ = 0.5` (6/16 directive hubs survive, not 4/16), and adding a direct `W ↔ C` peer link often lets the `{W, C}` dyad beat the full triad in `maximal_complex` (only 12/100 `ND-Peer` systems keep `{W, S, C}` as the global maximum, even though 92/100 have positive whole-system `Φ`).

Study: [`org_frontier/studies/o03_construct_boundary/`](../../org_frontier/studies/o03_construct_boundary/)
