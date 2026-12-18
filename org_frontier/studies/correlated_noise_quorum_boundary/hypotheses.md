# Pre-Registered Hypotheses — correlated_noise_quorum_boundary

**Study**: Mapping the exact `(η, ρ)` phase boundary where the full-group subsystem (`SP1P2P3P4` at `n = 4`, `SP1P2P3` at `n = 3`) enters `top_ties` across interior monotone weighted-quorum classes under correlated input noise.

**Follow-up to**: PR #1577 (`org_frontier/studies/weighted_quorum_correlated_noise/`), which discovered the first break of the membership half of the extremes-only quorum law at `η = 0.40, ρ = 0.75`: `1111q2` made `SP1P2P3P4` the unique maximal complex (`whole_phi = top_phi = 0.035693`, `ratio = 1.0000`), and `2211q3` put `SP1P2P3P4` in `top_ties` (`0.019262`, 7-way tie).

**Committed alone as Commit 1 before any study code exists.**

## Instrument & Design

- **Exact IIT 4.0**: PyPhi pinned at `b78d0e342` on Python 3.13.5 (`/workspace/obgs-venv/bin/python`, one-file `graphillion` stub disclosed in `FINDINGS.md` and `results/pyphi_audit.json`).
- **TPM family**: Same correlated input-noise mixture as PR #1577: with probability `ρ`, all `n` observed voter bits flip together with probability `η` (or none flip with probability `1 - η`); with probability `1 - ρ`, each bit flips independently with probability `η`. Voters copy `S` deterministically, giving 4 reachable states (`00000, 10000, 01111, 11111` for `n = 4`; `0000, 1000, 0111, 1111` for `n = 3`).
- **Classes (all 10 interior monotone weighted-quorum classes for `n ∈ {3, 4}`)**:
  - `n = 3`: `111q2` (self-dual), `211q2` (unique leader)
  - `n = 4`: `1111q2` (counting interior, non-self-dual), `2211q3` (tied leaders, non-self-dual), `2111q2` (unique leader), `2111q3` (unique leader, self-dual), `2211q2` (tied leaders, non-self-dual), `3111q3` (unique leader), `3211q3` (unique leader), `3221q4` (unique leader)
- **Two-tier exact grid**:
  - **Tier 1 (10-class census, 120 cells)**: All 10 interior classes × `η ∈ {0.20, 0.35, 0.40, 0.45}` × `ρ ∈ {0.50, 0.75, 0.90}`.
  - **Tier 2 (Fine `(η, ρ)` phase-boundary grid, 48 points per class)**: `η ∈ {0.20, 0.25, 0.30, 0.35, 0.40, 0.45}` × `ρ ∈ {0.50, 0.60, 0.70, 0.75, 0.80, 0.85, 0.90, 0.95}` on both known breaking classes (`1111q2`, `2211q3`), both `n = 3` classes (`111q2`, `211q2`), and automatically on any additional `n = 4` class that exhibits `full_in_top == True` in Tier 1.
- **Tie-robustness audit**: On every cell with `full_in_top == True`, enumerate all tied maximal intrinsic-information `(cause, effect)` system states of the full subsystem and evaluate exact `new_big_phi.sia` on each tied pair.

## Controls

- **C1 (Instrument gate)**: `gate_c1()` passes (conjunctive triad `Φ = 2.000000`, full core; dyad `Φ = 0.000000`).
- **C2 (PR #1577 exact anchor reproduction)**: Every overlapping anchor reproduces PR #1577 within `1e-5`:
  - `1111q2` at `(η = 0.40, ρ = 0.75)`: `whole_phi = top_phi = 0.035693`, `min_whole_phi = -0.045487`, `top_ties = ["SP1P2P3P4"]`, `full_in_top = True`.
  - `2211q3` at `(η = 0.40, ρ = 0.75)`: `whole_phi = top_phi = 0.019262`, `min_whole_phi = -0.048069`, `top_ties = ["SP1","SP2","SP1P2","SP3P4","SP1P3P4","SP2P3P4","SP1P2P3P4"]`, `full_in_top = True`.
  - `111q2` at `(η = 0.20, ρ = 0.50)`: `whole_phi = 0.017822`, `top_phi = 0.071286`, `full_in_top = False`.
  - `3221q4` at `(η = 0.40, ρ = 0.50)`: `whole_phi = 0.029431`, `top_phi = 0.046235`, `top_ties = ["SP1"]`, `full_in_top = False`.

## Falsifiable Hypotheses

- **H1 (Class restriction & self-dual immunity)**: Across all 120 Tier-1 cells and all 96 `n = 3` Tier-2 cells:
  1. Both self-dual classes (`111q2`, `2111q3`) remain 100% immune (`full_in_top == False` everywhere).
  2. All 6 unique-leader classes (`211q2, 2111q2, 2111q3, 3111q3, 3211q3, 3221q4`) remain 100% immune with `top_ties == ["SP1"]` everywhere.
  3. `full_in_top == True` occurs exclusively on `1111q2` and `2211q3` (never on `2211q2` or either `n = 3` class).
  *Falsified if* any self-dual, unique-leader, `n = 3`, or `2211q2` cell exhibits `full_in_top == True`, or any unique-leader cell drops `top_ties == ["SP1"]`.

- **H2 (Extended high-`(η, ρ)` phase island with persistence to `ρ = 0.95`)**: On the `6 × 8 = 48`-point fine grid, both `1111q2` and `2211q3` exhibit a non-trivial phase island of `full_in_top == True` cells (`> 1` cell each), with onset strictly above `ρ = 0.50` and `η ≥ 0.30`, and with `full_in_top == True` persisting all the way to `ρ = 0.95` along `η = 0.40` (no early offset prior to the singular `ρ = 1.0` collapse).
  *Falsified if* either class has `≤ 1` breaking cell, breaks at `ρ = 0.50` or `η < 0.30`, or exits `full_in_top == True` before `ρ = 0.95` at `η = 0.40`.

- **H3 (Uniqueness asymmetry between `1111q2` and `2211q3`)**: Across the fine-grid breaking island, `1111q2` makes `SP1P2P3P4` the **unique** maximal complex (`top_ties == ["SP1P2P3P4"]`) on at least 50% of its breaking cells, whereas `2211q3` never makes `SP1P2P3P4` the unique maximal complex (0% unique; always tied with smaller subsets).
  *Falsified if* `1111q2` is unique on `< 50%` of its breaking cells or `2211q3` achieves a unique full-group maximal complex anywhere on the grid.

- **H4 (Single-state disagreement driver)**: Every breaking cell (`full_in_top == True`) across all classes achieves its full-group `whole_phi == top_phi` exclusively on the `S = 1, P_all = 0` disagreement state (`10000` for `n = 4`, `1000` for `n = 3`), never on consensus states (`00000`, `11111`) or the opposite disagreement state (`01111`).
  *Falsified if* any breaking cell achieves `whole_phi == top_phi` on any state other than `10000` (or `1000` for `n = 3`).

- **H5 (Tie-robustness across tied maximal intrinsic-information states)**: Across every breaking cell (`full_in_top == True`), enumerating all tied maximal intrinsic-information `(cause, effect)` system states for the full subsystem yields zero `Φ` spread (`max_phi - min_phi <= 1e-9`) and 100% invariance of `full_in_top == True` (and of unique full-group MC wherever it is unique).
  *Falsified if* any breaking cell shows `phi_spread > 1e-9` across tied system states or loses `full_in_top == True` under any tied system state.

- **H6 (Cell-level co-occurrence vs state-level disjointness with negative `whole_phi`)**:
  1. At the cell level, 100% of breaking cells (`full_in_top == True`) also have `min_whole_phi < -1e-9` (`has_neg_whole_phi == True`).
  2. At the state level, 0% of breaking states overlap with negative-`whole_phi` states (the state achieving `whole_phi == top_phi` is always distinct from the state(s) achieving `whole_phi < -1e-9`).
  3. Across non-breaking cells of non-self-dual classes, `> 50%` still exhibit `has_neg_whole_phi == True`, establishing that negative `whole_phi` is a broad non-self-dual correlate rather than a sufficient signature of full-group breaking.
  *Falsified if* any breaking cell has `min_whole_phi >= -1e-9`, any state overlaps, or `≤ 50%` of non-breaking non-self-dual cells have negative `whole_phi`.
