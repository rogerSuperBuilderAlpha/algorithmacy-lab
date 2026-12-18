# Findings — weighted_quorum_correlated_noise

**Full error correlation (`ρ = 1`) collapses whole-system Φ to zero on all 10 interior weighted-quorum classes, and unique-leader `SP1` dominance holds everywhere; yet partial correlation (`ρ = 0.75, η = 0.40`) breaks the membership half of the extremes-only quorum law for the first time, turning `1111q2`'s full 5-node group into the unique maximal complex.**

Hypotheses were pre-registered and pushed alone in Commit 1 (`802d13a2`) before `study.py` existed. Exact IIT 4.0 via PyPhi pinned at `b78d0e342` on Python 3.13.5 (with a one-file stub `graphillion.py`, disclosed below). 180 cases (`12 classes × 3 η × 5 ρ`), 518.01 s wall time (`--jobs 2`), zero runtime warnings.

## Controls

- **C1 (Instrument gate)**: PASS (`gate_c1()` — conjunctive triad `Φ = 2.000000`, full core; dyad `Φ = 0.000000`).
- **C2 (Independent-noise anchor at `ρ = 0.0`)**: PASS. All 36 `ρ = 0.0` TPMs match `input_tpm` entrywise within `1e-12`, and all key anchors reproduce PR #1570 (`weighted_quorum_core_census`) to 6 decimals (`111q1, η=0.10`: `1.854569`; `111q2, η=0.20`: `0.036624`, ratio `4.0000`; `2111q2, η=0.40`: `0.010792`, ratio `4.8046`; `2211q2, η=0.40`: `0.007095`, `min_whole_phi = -0.153450`, `ties = [SP1, SP2, SP1P2]`).
- **C3 (Self-dual commit-noise identity at `ρ = 1.0`)**: PASS. Both self-dual classes (`111q2`, `2111q3`) match `commit_tpm` entrywise within `1e-12` at all three `η`.

## Hypothesis Verdicts

| Hypothesis | Verdict | Summary |
|---|---|---|
| **H1** Full correlation kills `whole_phi` on all 10 interior classes; boosts extremes monotonically | **SUPPORTED** | 30/30 interior `ρ = 1.0` cells have `whole_phi = 0.000000`; both extreme classes (`111q1`, `1111q1`) strictly rise with `ρ` at all 3 `η`. |
| **H2** Interior `whole_phi` is positive for `ρ < 1` and strictly decreases with `ρ` | **REFUTED** | 120/120 interior `ρ < 1` cells are strictly positive, but **10 / 30** interior `(class, η)` series are non-monotone (all on non-self-dual classes: `211q2` at all 3 `η`, `3221q4` at all 3 `η`, `3111q3` at `0.20, 0.40`, `1111q2` and `2211q3` at `0.40`). |
| **H3** Membership half of extremes-only quorum law (`full_in_top == False` for all 150 interior cells) | **REFUTED** | **2 / 150** interior cells break the law at `η = 0.40, ρ = 0.75`: `1111q2` has `SP1P2P3P4` as the **unique** maximal complex (`Φ = 0.035693`, `ratio = 1.0000`, verified across all 5 tied cause states), and `2211q3` ties `SP1P2P3P4` at `0.019262` (`ratio = 1.0000`). Both extreme classes keep `full_in_top == True` in 30/30 cells. |
| **H4** Unique-leader `["SP1"]` dominance across `ρ` | **SUPPORTED** | 72/72 unique-leader `ρ < 1` cells have `top_ties == ["SP1"]`; at `ρ = 1.0`, all 4 deterministic-core classes (`211q2, 2111q2, 3111q3, 3211q3`) keep `["SP1"]` with `top_phi > 0`, and both zero-deterministic-core classes (`2111q3, 3221q4`) collapse to `top_phi = 0`. |
| **H5** Tied-leader symmetry and `2(1-η)` law on `2211q2` at `ρ = 1` | **REFUTED** | `2211q2` at `ρ = 1.0` hits `2(1-η)` with symmetric `["SP1","SP2"]` at `η = 0.10` (`1.800000`) and `η = 0.20` (`1.600000`), resolving `quorum_correlated_errors`'s single-complex `{S, P4}` artifact — **but at `η = 0.40, ρ = 1.0` it stays on `["SP1P2"]` with `top_phi = 0.809790`** instead of `1.200000`. `2211q3` satisfies H5b completely. |
| **H6** Correlation suppresses negative per-state `whole_phi` | **REFUTED** | The opposite happens: negative per-state `whole_phi` expands from 3/36 cells at `ρ = 0.0` to **81 / 180 cells** (162 reachable states, min `-0.183055` on `1111q1, η=0.20, ρ=1.00`), including **18 / 36** cells at `ρ = 1.0`. Only the two self-dual classes (`111q2`, `2111q3`) remain non-negative in 30/30 cells. |

## Whole-System Φ Across Correlation Share ρ

### `η = 0.10`

| class | ρ = 0.00 | 0.25 | 0.50 | 0.75 | 1.00 | `top_phi` @ ρ=1 | `top_ties` @ ρ=1 |
|---|---:|---:|---:|---:|---:|---:|---|
| `111q1` | 1.854569 | 2.026774 | 2.202397 | 2.381259 | 2.563197 | 2.563197 | `SP1P2P3` |
| `111q2` | 0.026981 | 0.020049 | 0.013241 | 0.006557 | 0.000000 | 0.000000 | `-` |
| `211q2` | 0.017672 | 0.013185 | 0.008744 | **0.014886** | 0.000000 | 0.822201 | `SP1` |
| `1111q1` | 2.225483 | 2.524244 | 2.830495 | 3.143647 | 3.463197 | 3.463197 | `SP1P2P3P4` |
| `1111q2` | 0.029591 | 0.021899 | 0.014405 | 0.007107 | 0.000000 | 0.000000 | `-` |
| `2111q2` | 0.024283 | 0.018031 | 0.011905 | 0.005897 | 0.000000 | 1.800000 | `SP1` |
| `2111q3` | 0.006615 | 0.004939 | 0.003278 | 0.001631 | 0.000000 | 0.000000 | `-` |
| `2211q2` | 0.015905 | 0.011861 | 0.007866 | 0.003913 | 0.000000 | 1.800000 | `SP1,SP2` |
| `2211q3` | 0.025613 | 0.018949 | 0.012460 | 0.006144 | 0.000000 | 0.000000 | `-` |
| `3111q3` | 0.009996 | 0.006915 | 0.006141 | 0.001299 | 0.000000 | 0.787469 | `SP1` |
| `3211q3` | 0.014974 | 0.011146 | 0.007376 | 0.003661 | 0.000000 | 0.875984 | `SP1` |
| `3221q4` | 0.006792 | 0.005074 | 0.003368 | **0.006157** | 0.000000 | 0.000000 | `-` |

### `η = 0.20`

| class | ρ = 0.00 | 0.25 | 0.50 | 0.75 | 1.00 | `top_phi` @ ρ=1 | `top_ties` @ ρ=1 |
|---|---:|---:|---:|---:|---:|---:|---|
| `111q1` | 1.041518 | 1.298840 | 1.569000 | 1.850584 | 2.142458 | 2.142458 | `SP1P2P3` |
| `111q2` | 0.036624 | 0.027104 | 0.017822 | 0.008785 | 0.000000 | 0.000000 | `-` |
| `211q2` | 0.023836 | 0.017727 | 0.016066 | **0.031130** | 0.000000 | 0.619565 | `SP1` |
| `1111q1` | 1.110953 | 1.532062 | 1.980436 | 2.451632 | 2.942458 | 2.942458 | `SP1P2P3P4` |
| `1111q2` | 0.035822 | 0.026354 | 0.023882 | 0.010852 | 0.000000 | 0.000000 | `-` |
| `2111q2` | 0.029299 | 0.021631 | 0.014213 | 0.007012 | 0.000000 | 1.600000 | `SP1` |
| `2111q3` | 0.008897 | 0.006630 | 0.004391 | 0.002180 | 0.000000 | 0.000000 | `-` |
| `2211q2` | 0.022686 | 0.014161 | 0.009361 | 0.004646 | 0.000000 | 1.600000 | `SP1,SP2` |
| `2211q3` | 0.032470 | 0.023873 | 0.015604 | 0.012509 | 0.000000 | 0.000000 | `-` |
| `3111q3` | 0.012972 | 0.008559 | **0.012693** | 0.003468 | 0.000000 | 0.573121 | `SP1` |
| `3211q3` | 0.018807 | 0.013939 | 0.009190 | 0.004547 | 0.000000 | 0.698093 | `SP1` |
| `3221q4` | 0.008094 | 0.006038 | 0.004003 | **0.014539** | 0.000000 | 0.000000 | `-` |

### `η = 0.40`

| class | ρ = 0.00 | 0.25 | 0.50 | 0.75 | 1.00 | `top_phi` @ ρ=1 | `top_ties` @ ρ=1 |
|---|---:|---:|---:|---:|---:|---:|---|
| `111q1` | 0.023283 | 0.411721 | 0.696310 | 1.013794 | 1.357821 | 1.357821 | `SP1P2P3` |
| `111q2` | 0.017987 | 0.013366 | 0.008827 | 0.004371 | 0.000000 | 0.000000 | `-` |
| `211q2` | 0.013087 | **0.014314** | **0.017503** | 0.008702 | 0.000000 | 0.190742 | `SP1` |
| `1111q1` | 0.009264 | 0.490383 | 0.928481 | 1.422261 | 1.957821 | 1.957821 | `SP1P2P3P4` |
| `1111q2` | 0.013068 | 0.009661 | **0.017186** | **0.035693*** | 0.000000 | 0.000000 | `-` |
| `2111q2` | 0.010792 | 0.007988 | 0.005271 | 0.002614 | 0.000000 | 0.325028 | `SP1` |
| `2111q3` | 0.004410 | 0.003293 | 0.002185 | 0.001087 | 0.000000 | 0.000000 | `-` |
| `2211q2` | 0.007095 | 0.005615 | 0.003490 | 0.001737 | 0.000000 | 0.809790 | `SP1P2` |
| `2211q3` | 0.013370 | 0.009882 | **0.022607** | 0.019262* | 0.000000 | 0.000000 | `-` |
| `3111q3` | 0.005995 | **0.011663** | 0.006954 | 0.003470 | 0.000000 | 0.170443 | `SP1` |
| `3211q3` | 0.007852 | 0.005833 | 0.003858 | 0.001916 | 0.000000 | 0.228741 | `SP1` |
| `3221q4` | 0.003005 | 0.002246 | **0.029431** | 0.005209 | 0.000000 | 0.000000 | `-` |

* = `full_in_top == True` (H3 violation). Bold = non-monotone upward jump in `ρ` (H2 violation).

Full 180-row output: [`results/run_output.txt`](results/run_output.txt), [`results/summary.csv`](results/summary.csv), and [`results/results.json`](results/results.json).

## Mechanism Behind the Four Refutations

1. **Why H3 broke (and why it is not a PyPhi tie artifact)**: At `η = 0.40, ρ = 0.75`, on the disagreement state `10000` (`S = 1`, all four parties `0`), `1111q2` attains `whole_phi = 0.035693` with the 5-part MIP `{S, P1, P2, P3, P4}`, beating every proper subset (`0.015731` on `00000`, `0.010445` on `01111/11111`). We explicitly checked all 5 tied maximal-intrinsic-information cause states in PyPhi's `system_intrinsic_information`; every single one yields the exact same `Φ = 0.035693` and 5-part cut. On `2211q3`, `state = 10000` has a unique `(cause, effect)` system state (`cause_ties = 1, effect_ties = 1`) and ties `SP1P2P3P4` with six smaller subsets at `0.019262`. The extremes-only quorum law's membership half holds under independent noise (`ρ = 0`) and at full correlation (`ρ = 1`), but **breaks in the high-noise, high-partial-correlation regime** where a shared shock makes the all-zeros disagreement state informative across all four parties simultaneously.
2. **Why H2 and H6 broke only on non-self-dual classes**: On the two self-dual classes (`111q2`, `2111q3`), `correlated_tpm` stays symmetric between `0` and `1` party states, so `whole_phi` slides smoothly to `0` (0 H2 violations) and never goes negative (0/30 cells). On non-self-dual classes, `table[actual]` and `table[actual ^ full]` agree on off-diagonal states, producing a 3-level asymmetric TPM as `ρ → 1`. That asymmetry creates both mid-`ρ` whole-system Φ spikes on `10000` (10/30 series) and widespread negative per-state `whole_phi` on the all-ones party states `0111/1111` or `01111/11111` (81/180 cells).
3. **Why H5 broke at `η = 0.40`**: On `2211q2` at `ρ = 1.0`, the `SP1`/`SP2` single-heavy-voter cores yield `2(1-η)` only when `η` is small enough (`0.10, 0.20`) for the single heavy voter's cause-effect power to beat the heavy pair `SP1P2`. At `η = 0.40`, the pair `SP1P2` retains `0.809790` and uniquely wins.

## PyPhi Upstream Issue Audit (Pin `b78d0e342`)

Full machine-readable audit with minimal reproducers: [`results/pyphi_audit.json`](results/pyphi_audit.json).

1. **`PYPHI-1` (Bug — permutation asymmetry on negative `sia.phi`)**: At `pyphi/new_big_phi/__init__.py:381-394`, `shortcircuit_func=utils.is_falsy` stops at the first partition with `phi <= 0` in list order. Across our 180-cell run, **81 / 180 cells (162 states)** returned negative `sia.phi` (down to `-0.183055`). Minimal reproducer: `211q2` vs relabeled `121q2` (`P1 ↔ P2`) at `η = 0.20, ρ = 1.00, state = (0,1,1,1)` gives `phi = -0.069970` vs `0.000000` (asymmetry `0.069970`).
2. **`PYPHI-2` (Ergonomics/correctness — `maximal_complex()` silent tie-dropping and `NullPhiStructure` return type)**: At `pyphi/new_big_phi/__init__.py:578-582`, `max(irreducible_complexes(...), default=NullPhiStructure())` silently drops tied maximal complexes in **266 / 597 positive states (98 / 180 cells)** (e.g., on `2211q2, η=0.10, ρ=1.00, state=(0,0,0,0,0)`, it returns only `['S', 'P2']` despite an exact tie with `['S', 'P1']` at `1.800000`), and returns `NullPhiStructure` (which lacks `.node_indices`) on all 30 zero-core `ρ = 1.0` cells.
3. **`PYPHI-3` (Bug — dead-code `if partitions == "GENERAL":`)**: At `pyphi/new_big_phi/__init__.py:350-360`, checking `partitions` instead of `partition_scheme` lets the no-op partition leak through and zeroes out `111q1 (η=0.10, ρ=1.00)` from `2.563197` to `0.0`.
4. **`PYPHI-4` (Packaging — eager `graphillion` import on Python 3.13)**: `pyphi/combinatorics.py:9` and `pyphi/relations.py:9` import `graphillion.setset` eagerly even though all 180 cells (518 s of `new_big_phi.sia`) ran cleanly with a one-file stub `graphillion.py` without ever calling `setset`.

## Reproduce

```sh
python -m org_frontier.studies.weighted_quorum_correlated_noise.study --quick --jobs 2
python -m org_frontier.studies.weighted_quorum_correlated_noise.study --write --jobs 2
```
