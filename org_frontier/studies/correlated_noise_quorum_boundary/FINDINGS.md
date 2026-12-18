# Findings — correlated_noise_quorum_boundary

**Full-group binding under correlated input noise is not a point anomaly: on both `1111q2` (27/48 fine-grid cells) and `2211q3` (29/48 cells), the full 5-node group `SP1P2P3P4` occupies a sweeping diagonal high-`(η, ρ)` phase island reaching down to `η = 0.20` (at `ρ = 0.90`) and `ρ = 0.50` (at `η = 0.45`), with a unique-MC onset ridge (16/27 on `1111q2`, 6/29 on `2211q3`) driven 100% by the `10000` disagreement state and invariant across all tied system states. Meanwhile, `3221q4` breaks unique-leader `SP1` dominance for the first time at `η = 0.45, ρ = 0.50`, forming a 4-node coalition `["SP1P2P3"]`.**

Hypotheses were pre-registered and pushed alone in Commit 1 (`6cd65348`) before `study.py` existed. Exact IIT 4.0 via PyPhi pinned at `b78d0e342` on Python 3.13.5 (with a one-file stub `graphillion.py`, disclosed below). 264 unique `(class, η, ρ)` cells across all 10 interior monotone weighted-quorum classes for `n ∈ {3, 4}` (120 Tier-1 census cells + 144 additional Tier-2 fine-grid cells on `1111q2, 2211q3, 111q2, 211q2`), 893.55 s wall time (`--jobs 2`), zero runtime warnings.

## Controls

- **C1 (Instrument gate)**: PASS (`gate_c1()` — conjunctive triad `Φ = 0.830075`, 3-of-3 AND and 1-of-3 OR `Φ = 3.000000` full core, 2-of-3 majority `Φ = 0.000000`, decoupled dyad `Φ = 0.000000`).
- **C2 (PR #1577 exact anchor reproduction)**: PASS (4/4 anchors reproduced within `1e-5`):
  - `1111q2` at `(0.40, 0.75)`: `whole_phi = top_phi = 0.035693`, `min_whole_phi = -0.045487`, `top_ties = ["SP1P2P3P4"]`, `full_in_top = True`.
  - `2211q3` at `(0.40, 0.75)`: `whole_phi = top_phi = 0.019262`, `min_whole_phi = -0.048069`, `top_ties = ["SP1","SP2","SP1P2","SP3P4","SP1P3P4","SP2P3P4","SP1P2P3P4"]`, `full_in_top = True`.
  - `111q2` at `(0.20, 0.50)`: `whole_phi = 0.017822`, `top_phi = 0.071286`, `full_in_top = False`.
  - `3221q4` at `(0.40, 0.50)`: `whole_phi = 0.029431`, `top_phi = 0.046235`, `top_ties = ["SP1"]`, `full_in_top = False`.

## Hypothesis Verdicts

| Hypothesis | Verdict | Summary |
|---|---|---|
| **H1** Class restriction & self-dual immunity | **REFUTED** | Self-dual immunity holds 100% (`0/60` cells on `111q2, 2111q3`) and full-group breaking (`full_in_top == True`) occurs **exclusively** on `1111q2` and `2211q3` (`0` other classes). However, unique-leader `["SP1"]` dominance breaks for the first time on `3221q4` at `η = 0.45, ρ = 0.50`, where `top_ties = ["SP1P2P3"]` (`top_phi = 0.038169` vs `whole_phi = 0.004925`, state `10000`). |
| **H2** Extended phase island with onset `ρ > 0.50, η ≥ 0.30` and persistence to `ρ = 0.95` | **REFUTED** | The breaking island is much wider than predicted: both `1111q2` (`27/48` cells) and `2211q3` (`29/48` cells) break all the way down to `η = 0.20` (at `ρ = 0.90, 0.95`) and `ρ = 0.50` (at `η = 0.45`). Both persist to `ρ = 0.95` at `η = 0.40`, but `1111q2` also exhibits a two-cell interior notch at `(0.35, 0.90)` and `(0.40, 0.85)` where 4-node subsets briefly outscore the 5-node system during MIP switching. |
| **H3** Uniqueness asymmetry (`1111q2 ≥ 50%` unique, `2211q3 = 0%` unique) | **REFUTED** | `1111q2` exceeds the 50% threshold (`16/27 = 59.3%` unique full-group MC), **but `2211q3` also achieves a unique full-group maximal complex on `6/29 = 20.7%` of its breaking cells** along its lower-`ρ` onset ridge: `(0.25, 0.85), (0.30, 0.80), (0.35, 0.75), (0.40, 0.60), (0.40, 0.70), (0.45, 0.50)` (peak `Φ = 0.045495`, margin `+0.022325` above second-best subset at `(0.40, 0.70)`). |
| **H4** Single-state disagreement driver (`10000`) | **SUPPORTED** | **56 / 56** breaking cells (`27` on `1111q2`, `29` on `2211q3`) achieve `whole_phi == top_phi` exclusively on the `S = 1, P_all = 0` disagreement state `10000`. Zero violations. |
| **H5** Tie-robustness across all tied `(cause, effect)` system states | **SUPPORTED** | Across all **56 / 56** breaking cells (176 total tied `(cause, effect)` evaluations, up to 6 tied cause states × 1 effect state), `max_tie_spread = 2.78e-17` (machine epsilon) and 100% of breaking and unique-MC verdicts remain invariant across every tied system state. |
| **H6** Negative `whole_phi` co-occurrence vs state-level disjointness | **SUPPORTED** | **56 / 56** breaking cells have `min_whole_phi < -1e-9` (100% cell-level co-occurrence), **0 / 56** have any state overlap (breaking is 100% on `10000`; negative `whole_phi` is 100% on `01111, 11111` at `n = 4` and `0111, 1111` at `n = 3`), and **135 / 148 (91.2%)** of non-breaking non-self-dual cells also have negative `whole_phi` (`0/60` on self-dual classes). |

## Exact `(η, ρ)` Phase Maps (`1111q2` and `2211q3`)

Legend: `U` = unique full-group maximal complex (`top_ties == ["SP1P2P3P4"]`), `T` = full group in `top_ties` (15-way all-subsets tie on `1111q2`; 7-way tie on `2211q3`), `.` = `full_in_top == False`.

### `1111q2` (27/48 breaking, 16/27 unique, peak `Φ = 0.041171` at `(0.35, 0.85)`)

| `η \ ρ` | 0.50 | 0.60 | 0.70 | 0.75 | 0.80 | 0.85 | 0.90 | 0.95 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **0.20** | . | . | . | . | . | . | **U** | **T** |
| **0.25** | . | . | . | . | . | **U** | **U** | **T** |
| **0.30** | . | . | . | . | **U** | **U** | **U** | **T** |
| **0.35** | . | . | . | **U** | **U** | **U** | **.** | **T** |
| **0.40** | . | **U** | **U** | **U** | **U** | **.** | **T** | **T** |
| **0.45** | **U** | **U** | **U** | **T** | **T** | **T** | **T** | **T** |

### `2211q3` (29/48 breaking, 6/29 unique, peak `Φ = 0.045495` at `(0.40, 0.70)`)

| `η \ ρ` | 0.50 | 0.60 | 0.70 | 0.75 | 0.80 | 0.85 | 0.90 | 0.95 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **0.20** | . | . | . | . | . | . | **T** | **T** |
| **0.25** | . | . | . | . | . | **U** | **T** | **T** |
| **0.30** | . | . | . | . | **U** | **T** | **T** | **T** |
| **0.35** | . | . | . | **U** | **T** | **T** | **T** | **T** |
| **0.40** | . | **U** | **U** | **T** | **T** | **T** | **T** | **T** |
| **0.45** | **U** | **T** | **T** | **T** | **T** | **T** | **T** | **T** |

### Two-Regime Mechanism & the `1111q2` Coalition Notch

Both breaking classes share the **exact same diagonal onset curve** (`η = 0.20 → ρ = 0.90`, `0.25 → 0.85`, `0.30 → 0.80`, `0.35 → 0.75`, `0.40 → 0.60`, `0.45 → 0.50`) and divide cleanly into two physical regimes:

1. **Unique-MC onset ridge (`U`)**: On the lower-`ρ` flank of the island, the full 5-node system's MIP on state `10000` is a fine multi-way partition — 5 parts `{S, P1, P2, P3, P4}` on `1111q2` (and on `2211q3` at `η ≥ 0.40`) or 4 parts `{SP1, P2, P3, P4}` on `2211q3` at `η ∈ {0.25, 0.30, 0.35}`. Because the multi-part cut preserves higher `Φ` (`0.031–0.045`), `SP1P2P3P4` strictly beats every proper subset.
2. **All-subsets tie plateau (`T`)**: At higher `ρ` approaching `1.0`, both the 5-node system and all smaller subsets containing `S` switch to a 2-part bipartition (`{P1, SP2P3P4}` on `1111q2`) with identical `Φ`, producing a 15-way tie on `1111q2` and a 7-way tie on `2211q3`.
3. **The 4-node coalition notch on `1111q2`**: At `(0.35, 0.90)` and `(0.40, 0.85)`, the 5-node system switches from the 5-part MIP to the 2-part MIP (`whole_phi = 0.009650` and `0.009401`) slightly *before* the four 4-node subsets (`SP1P2P3, SP1P2P4, SP1P3P4, SP2P3P4`) switch (`top_phi = 0.016650` and `0.015223`). That asynchronous MIP switch carves a narrow 4-node-coalition notch between the `U` ridge and the `T` plateau.

## 10-Class Interior Summary & `3221q4` Coalition Break

| class | `n` | self-dual | unique leader | cells | `full_in_top` | unique full | neg `whole_phi` cells | max `whole_phi` | min `whole_phi` |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `111q2` | 3 | True | False | 48 | 0 | 0 | 0 | 0.017822 | 0.000000 |
| `211q2` | 3 | False | True | 48 | 0 | 0 | 47 | 0.036142 | -0.109052 |
| `1111q2` | 4 | False | False | 48 | **27** | **16** | 44 | 0.041171 | -0.102002 |
| `2111q2` | 4 | False | True | 12 | 0 | 0 | 12 | 0.014213 | -0.115655 |
| `2111q3` | 4 | True | True | 12 | 0 | 0 | 0 | 0.004391 | 0.000000 |
| `2211q2` | 4 | False | False | 12 | 0 | 0 | 12 | 0.009361 | -0.145114 |
| `2211q3` | 4 | False | False | 48 | **29** | **6** | 43 | 0.045495 | -0.075656 |
| `3111q3` | 4 | False | True | 12 | 0 | 0 | 11 | 0.024331 | -0.057730 |
| `3211q3` | 4 | False | True | 12 | 0 | 0 | 12 | 0.009190 | -0.111019 |
| `3221q4` | 4 | False | True | 12 | 0 | 0 | 10 | 0.029431 | -0.095753 |

On `3221q4` at `(η = 0.45, ρ = 0.50)`, the 4-node proper subset `SP1P2P3` reaches `top_phi = 0.038169` on state `10000`, displacing the unique-leader dyad `SP1` (`top_ties = ["SP1P2P3"]`) while `whole_phi = 0.004925` (`ratio = 7.7493`). All other 11 Tier-1 cells of `3221q4` — and all 96 cells of the other five unique-leader classes — keep `top_ties == ["SP1"]`.

## Tie-Robustness & Negative-`Φ` Hemisphere Separation

- **Tie-robustness (H5)**: Across the 56 breaking cells, the distribution of tied maximal intrinsic-information cause states on `SP1P2P3P4` at state `10000` is: 13 cells with 1 cause state, 7 with 2, 8 with 3, 18 with 4, 1 with 5, and 9 with 6 tied cause states (always 1 effect state; 176 total `sia()` evaluations). Maximum `Φ` spread across tied system states is `2.78e-17`.
- **Hemisphere separation (H6)**: Every negative `whole_phi` observation across all 264 cells (191 cells, 382 states: 47 × `0111`, 47 × `1111` at `n = 3`; 144 × `01111`, 144 × `11111` at `n = 4`) occurs on the `P_all = 1` hemisphere, whereas every full-group breaking event (56/56) occurs on the `P_all = 0, S = 1` state `10000`.

## PyPhi Upstream Issue Audit

Logged in full in `results/pyphi_audit.json` (PyPhi pinned `b78d0e342`, Python 3.13.5, one-file `graphillion.py` stub).

1. **`PYPHI-1` (ergonomics/correctness) — `maximal_complex()` silently masks a 7-way boundary tie as a unique full-group complex** (`pyphi/new_big_phi/__init__.py:578-582`):
   - *Scope*: 651 / 1056 positive states across 122 / 264 cells had `≥ 2` tied maximal complexes.
   - *Reproducer*: `2211q3` at `η = 0.40, ρ = 0.75, state = (1,0,0,0,0)` has a 7-way tie `["SP1","SP2","SP1P2","SP3P4","SP1P3P4","SP2P3P4","SP1P2P3P4"]` at `Φ = 0.019262`, yet `new_big_phi.maximal_complex(net, (1,0,0,0,0))` returns `SP1P2P3P4` alone and silently drops the 6 smaller tied subsets — making a 7-way tie look indistinguishable from `1111q2`'s genuinely unique maximal complex.
2. **`PYPHI-2` (bug) — Negative `sia.phi` breaks node-permutation invariance on breaking-class interior boundary cells** (`pyphi/new_big_phi/__init__.py:381-394`):
   - *Scope*: 191 / 264 cells (382 reachable states, min `-0.145114` on `2211q2, η = 0.45, ρ = 0.50`) returned negative `sia.phi`.
   - *Reproducer*: `2211q3` vs relabeled `1122q3` at `η = 0.40, ρ = 0.75, state = (0,1,1,1,1)` returns `-0.048069` vs `-0.013178` (asymmetry `0.034890` bits) because `shortcircuit_func=utils.is_falsy` halts at the first `phi <= 0` partition in enumeration order.
3. **`PYPHI-3` (performance) — `CLEAR_SUBSYSTEM_CACHES_AFTER_COMPUTING_SIA` clears subsystem caches between tied `(cause, effect)` system-state audits** (`pyphi/new_big_phi/__init__.py:410-411`):
   - *Benchmark*: On `1111q2` at `η = 0.40, ρ = 0.75, state = (1,0,0,0,0)` (5 tied cause states × 1 effect state), `CLEAR_SUBSYSTEM_CACHES_AFTER_COMPUTING_SIA = True` took `7.7157 s` vs `7.6589 s` when `False` (ratio `1.007×`), confirming that for 5-node correlated-noise subsystems partition evaluation dominates over repertoire caching, while still lacking a first-class `sia_over_ties()` API.
4. **`PYPHI-4` (stability check — PASS) — `PRECISION = 6` vs `12` invariance on `1111q2` boundary cells** (`pyphi/new_big_phi/__init__.py:291-295`):
   - Checked `1111q2` at `(0.40, 0.70), (0.40, 0.75), (0.40, 0.80), (0.45, 0.75)` on state `(1,0,0,0,0)`: `0.0` difference in `Φ` and identical MIP partitions across all four cells, ruling out `sia_minimization_key` rounding artifacts on this phase boundary.
5. **`PYPHI-5` (packaging) — Eager `from graphillion import setset` blocks Python 3.13 import** (`pyphi/combinatorics.py:9`, `pyphi/relations.py:9`):
   - All 264/264 cells ran exact `new_big_phi.sia` under Python 3.13.5 with a one-file stub `graphillion.py` without ever calling `setset`.

## Disclosure

PyPhi `b78d0e342` is imported on Python 3.13.5 using a one-file stub `graphillion.py` because `graphillion` has no Python 3.13 wheel; `new_big_phi.sia` never invokes `graphillion`, verified by C1/C2 exact agreement with prior runs.
