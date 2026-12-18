# Hypotheses — weighted_quorum_correlated_noise

Pre-registered before writing or running any study code.

## Question

In Wave 1 (`weighted_quorum_core_census`, PR #1570), all 12 complement-distinct non-dummy monotone weighted-quorum classes at `n ∈ {3, 4}` were swept under independent per-reading input noise (`η ∈ [0, 0.5]`). Under independent noise, all 10 interior classes gained positive `whole_phi`, 0/72 asymmetric cases ever put the full group in `top_ties`, all 42/42 unique-leader asymmetric interior-noise cases had `top_ties == ["SP1"]`, tied-leader classes (`2211q2`, `2211q3`) showed noise-dependent tie switches, and `111q1`, `1111q1`, and `2211q2` showed negative per-state `whole_phi` at `η = 0.40`.

Meanwhile, `quorum_correlated_errors` showed on 3-party counting hubs and one 4-party weighted class (`2211q2`) that shifting reading errors from independent (`ρ = 0`) to fully shared (`ρ = 1`) drives `whole_phi` to `0` on majority and `2211q2` while raising `whole_phi` on OR/AND.

This study tests the full interaction **correlated input noise × weighted quorums** across all 12 `n ∈ {3, 4}` classes.

## Grid and Model

- **Classes (12)**:
  - Counting extreme (2): `111q1` `(1,1,1), q=1`; `1111q1` `(1,1,1,1), q=1`.
  - Counting interior (2): `111q2` `(1,1,1), q=2` (self-dual); `1111q2` `(1,1,1,1), q=2`.
  - Asymmetric unique-leader (6): `211q2`, `2111q2`, `2111q3` (self-dual), `3111q3`, `3211q3`, `3221q4`.
  - Asymmetric tied-leader (2): `2211q2`, `2211q3`.
- **Noise rates**: `η ∈ {0.10, 0.20, 0.40}`.
- **Shared-error share**: `ρ ∈ {0.0, 0.25, 0.50, 0.75, 1.0}`.
- **Total cells**: `12 × 3 × 5 = 180`.
- **TPM**: Exact `correlated_tpm(table, n, eta, rho)` from `org_frontier/studies/quorum_correlated_errors/run.py`: with probability `ρ` a single shared shock flips all `n` observed party bits together with probability `η` (leaving all `n` intact with probability `1 - η`); with probability `1 - ρ` each observed bit flips independently with probability `η`. Marginal per-reading error is `η` for every `ρ`. Parties `P1..Pn` copy `S` deterministically.
- **Instrument**: Exact IIT 4.0 via PyPhi pinned at `b78d0e342` (with the one-file `graphillion.py` stub on Python 3.13, explicitly disclosed). All `reachable_subsystems` are evaluated per reachable state so all ties within `PHI_EPS = 1e-9` are enumerated rather than silently dropped by `maximal_complex()`.

## Controls

- **C1 (Instrument gate)**: `gate_c1()` passes (conjunctive triad `Φ = 2.0`, full core; dyad `Φ = 0`).
- **C2 (Independent-noise anchor at `ρ = 0.0`)**:
  - For all 36 `ρ = 0.0` cells, `correlated_tpm(table, n, eta, 0.0)` matches `input_tpm(table, n, eta)` entrywise within `1e-12`.
  - Key anchors match PR #1570 (`weighted_quorum_core_census`) within `1e-5`:
    - `111q1, η=0.10, ρ=0.0`: `whole_phi = 1.854569`, `full_in_top = True`
    - `111q2, η=0.20, ρ=0.0`: `whole_phi = 0.036624`, `top_phi = 0.146495`, `ratio = 4.0000`
    - `2111q2, η=0.40, ρ=0.0`: `whole_phi = 0.010792`, `top_phi = 0.051852`, `ratio = 4.8046`
    - `2211q2, η=0.40, ρ=0.0`: `whole_phi = 0.007095`, `min_whole_phi = -0.153450`, `top_ties = ["SP1", "SP2", "SP1P2"]`
- **C3 (Self-dual commit-noise identity at `ρ = 1.0`)**: On both self-dual classes (`111q2` and `2111q3`), at `ρ = 1.0`, `correlated_tpm` equals `commit_tpm` (output-bit flip at rate `η`) entrywise within `1e-12` for all `η ∈ {0.10, 0.20, 0.40}`.

## Pre-Registered Hypotheses

- **H1 (Full correlation kills whole-system Φ on all 10 interior classes; boosts extremes)**:
  - (H1a) At `ρ = 1.0`, `whole_phi <= 1e-9` across all 30 interior-class cells (10 interior classes × 3 `η` values).
  - (H1b) For both counting-extreme classes (`111q1`, `1111q1`) at every `η ∈ {0.10, 0.20, 0.40}`, `whole_phi` strictly increases with `ρ` across all four steps `0.0 → 0.25 → 0.50 → 0.75 → 1.0`.
- **H2 (Monotone decay of interior whole-system Φ with `ρ`)**:
  - For every interior class (all 10) and every `η ∈ {0.10, 0.20, 0.40}`, `whole_phi > 1e-9` for all `ρ ∈ {0.0, 0.25, 0.50, 0.75}` and `whole_phi` strictly decreases at every step: `whole_phi(0.0) > whole_phi(0.25) > whole_phi(0.50) > whole_phi(0.75) > whole_phi(1.0)`.
- **H3 (Membership half of the extremes-only quorum law survives all correlations)**:
  - Across all 150 interior-class cells (10 interior classes × 3 `η` × 5 `ρ`, including all 120 asymmetric cells), `full_in_top == False` (zero violations).
  - Across all 30 extreme-class cells (2 extreme classes × 3 `η` × 5 `ρ`), `full_in_top == True`.
- **H4 (Unique-leader `["SP1"]` dominance across `ρ`)**:
  - (H4a) Across all 72 unique-leader cells with `ρ < 1.0` (6 unique-leader classes × 3 `η` × 4 `ρ`), `top_ties == ["SP1"]`.
  - (H4b) At `ρ = 1.0`, the 4 unique-leader classes with non-zero deterministic core at `η = 0` (`211q2`, `2111q2`, `3111q3`, `3211q3`) retain `top_ties == ["SP1"]` with `top_phi > 1e-9`, while the 2 unique-leader classes with zero deterministic core at `η = 0` (`2111q3`, `3221q4`) collapse to `top_phi <= 1e-9`.
- **H5 (Tied-leader core transitions and tie symmetry)**:
  - (H5a) On `2211q2`, at `ρ = 1.0` across all `η ∈ {0.10, 0.20, 0.40}`, `top_ties` is symmetric in `P1` and `P2` (both `"SP1"` and `"SP2"` appear together, resolving `quorum_correlated_errors`'s single-complex `{S, P4}` artifact), and `top_phi` equals `2 * (1 - η)` within `1e-5` (`1.800000`, `1.600000`, `1.200000`).
  - (H5b) On `2211q3`, `top_ties` is symmetric in `P1` and `P2` for every `ρ < 1.0` and collapses to `top_phi <= 1e-9` at `ρ = 1.0`.
- **H6 (Correlated noise suppresses negative per-state `whole_phi`)**:
  - (H6a) At `ρ = 1.0`, zero of 36 cells (12 classes × 3 `η`) have `min_whole_phi < -1e-9`.
  - (H6b) For each of the three classes with negative per-state `whole_phi` at `η = 0.40, ρ = 0.0` (`111q1`, `1111q1`, `2211q2`), `min_whole_phi` is monotonically non-decreasing in `ρ` across `0.0 → 0.25 → 0.50 → 0.75 → 1.0` and reaches `>= -1e-9` at `ρ = 1.0`.
