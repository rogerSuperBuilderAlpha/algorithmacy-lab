# Findings: Autonomous Vehicle Fleet & Smart-City Traffic Coordination (n = 4)

**Study**: `org_frontier/studies/autonomous_vehicle_traffic_coordination_n4`  
**Branch**: `study/dec18-av-traffic-n4`  
**Pre-registration**: `hypotheses.md`, pushed alone as Commit 1 (`639256a42`) before any PyPhi run.  
**Instrument**: Exact IIT 4.0 via pinned PyPhi `1.2.1.dev1470+gb78d0e342`, `PRECISION = 13`. The unused `graphillion` helper is replaced by a stub on this box (disclosed; this study calls `sia` only).

Reproduce: `PYPHI_WELCOME_OFF=1 python -m org_frontier.studies.autonomous_vehicle_traffic_coordination_n4.run_study --jobs 2` (full) or add `--quick` (CI; main grid restricted to the 12 corner cells `a, m in {0.0, 1.0}`, noise sweep at `(0.5, 0.5)` only, C2 on 3 networks, AV-03 skipped in the audit; H2 and H4 are reported `N`). The pre-registration described quick mode as 27 cells; it was narrowed to the corners so the CI check finishes under 45 s on the shared box.

Every number below is read from `results/grid_results.csv`, `results/summary.json`, or `results/pyphi_audit.json`.

## Scale

- Main grid: 5 `a` x 5 `m` x 3 rules = **75 cells** at `eps = 0.05`; noise sweep: 5 `eps` x 4 `(a, m)` points x 3 rules = **60 cells** (12 overlap the main grid).
- **13,536** exact `sia` calls over the grid and sweep (8,992 grid + 4,544 sweep if counted per cell; the 12 overlapping cells are evaluated once and reused) plus 288 for C2; full run wall time `224.7 s` with `--jobs 2` (`runtime_s` in `results/summary.json`).

## Controls

| Control | Verdict | Evidence |
|---|---|---|
| C1 no-V2I proprietary decoupling `(a = 1, m = 0)` | **PASS** (3 cells) | `cm[T,V] = cm[V,T] = cm[R,T] = 0`, 4-node system not strongly connected, `max(0, Phi_4) = 0`, `{H,V,R,T}` never wins in all 3 rules |
| C2 relabeling invariance, untied positive states | **PASS** | 9 networks, 18 untied positive pairs, max diff `2.22e-16`; no tied positive pairs; negative pairs break on 61/71 (max diff `1.350060`), logged as PYPHI-AV-02 |
| C3 noise collapse `eps = 0.50` | **PASS** (12 cells) | TPM all `0.5`, `cm` all zero, no positive maximal complex, `max abs(sia.phi) = 0` |

## Hypothesis verdicts

**Tally: H1 R, H2 R, H3 R, H4 R, H5 S, H6 S.**

### H1 — Proprietary override without V2I closes a `{V, R}` routing dyad: **REFUTED**

At `(a = 1, m = 0)`, `H` and `T` inclusion are `0.0%` in all three rules. `{V, R}` is the unique maximal complex on `100%` of positive states under `AND` (4/4) and `MAJ` (16/16). Under `XOR`, however, **no state has a positive maximal complex** (0/16 positive), so the `{V, R}` share of positive states is undefined and scored `0`. The dyad closure holds for `AND` and `MAJ`, but under `XOR` full proprietary override with no V2I destroys every irreducible complex rather than closing a routing dyad.

### H2 — Critical autonomy `a*` in `{0.25, 0.5, 0.75}` with monotone capture: **REFUTED**

Unique `{V, R}` share of positive states at `m = 0`, `a = 0, 0.25, 0.5, 0.75, 1`:

| rule | sequence | `a*` |
|---|---|---|
| `AND` | 0.00, 0.50, 1.00, 1.00, 1.00 | 0.25 |
| `XOR` | 0.00, 0.25, 0.25, 0.50, 0.00 | 0.75 |
| `MAJ` | 0.20, 0.625, 1.00, 1.00, 1.00 | 0.25 |

`AND` and `MAJ` meet the criterion, but `XOR` is not monotone: capture appears at `a = 0.75` (6/12 positive states) and vanishes at `a = 1` because no state stays positive (positive states fall from 12 to 0).

### H3 — Shared municipal V2I restores 4-node integration under full override: **REFUTED**

At `a = 1`, the unique 4-node win rate is `0.0%` at `m = 0` and stays `0.0%` at `m = 1` in all three rules, so it never strictly increases.

- `AND`: at `(1, 1)`, 2 positive states, winners `{V, R}` (1 unique) plus 1 tie; `H` and `T` inclusion `6.25%`. The only 4-node win on the `a = 1` line is 1 state at `m = 0.75`.
- `XOR`: at `(1, 1)`, `{H, V, T}` is the unique winner on 16/16 states; `H` and `T` inclusion are `100%`, but the fleet router `R` is excluded.
- `MAJ`: at `(1, 1)`, winners are `{V, R}` 8, `{H, T}` 2, `{H, V, T}` 2 of 12 positive states.

Full V2I without proprietary override (`a = 0, m = 1`) does integrate all four nodes under `XOR` (unique `{H,V,R,T}` on 8/16 states), so V2I helps only when the router is not fully proprietary.

### H4 — `XOR` integrates the four nodes best on the interior: **REFUTED**

Interior grid (`a, m in {0.25, 0.5, 0.75}`, 9 cells per rule):

| rule | mean `mean_pos_phi_4` (bits) | mean unique 4-node win rate |
|---|---|---|
| `AND` | **0.058838** | 0.006944 |
| `XOR` | 0.051737 | **0.125** |
| `MAJ` | 0.013347 | 0.0 |

`XOR` wins the most 4-node states (34 unique 4-node wins across the grid in 7 cells, vs 2 for `AND` and 0 for `MAJ`), but its interior mean four-node `Phi` is below `AND`, so the joint prediction fails.

### H5 — Noise monotonically erodes integration: **SUPPORTED**

At `(a, m) = (0.5, 0.5)`, `mean_pos_phi_4` over `eps = 0.01, 0.05, 0.15, 0.30, 0.50`:

- `AND`: 0.063079, 0.052086, 0.028236, 0.008558, 0.0
- `XOR`: 0.061740, 0.053398, 0.034040, 0.012324, 0.0
- `MAJ`: 0.005703, 0.005207, 0.003835, 0.001820, 0.0

All three are non-increasing and reach `0` at `eps = 0.50`. The other sweep points are also non-increasing (several are `0` throughout).

### H6 — PyPhi 4.0 upstream audit: **SUPPORTED**

8 of 9 logged checks reproduced (details below).

## PyPhi 4.0 upstream audit (`results/pyphi_audit.json`)

| ID | Reproduced | Location | Finding |
|---|---|---|---|
| PYPHI-AV-01 | yes | `pyphi/network.py:94` (`_build_cm`) | `Network(tpm, cm=None)` assumes all-ones connectivity: 21.18x slower at `XOR (1, 0)`, 15.46x at `eps = 0.50`, 51.88x at `MAJ (1, 0)`, where it also returns `sia.phi` down to `-0.540581` on 8 states of a disconnected system (inferred `cm` gives 0) |
| PYPHI-AV-02 | yes | `pyphi/new_big_phi/__init__.py:389` | negative `sia.phi` on 4,420/13,536 grid+sweep calls (32.65%), worst `-2.602098`; negative C2 pairs break relabeling invariance on 61/71, max diff `1.350060` |
| PYPHI-AV-03 | yes | `pyphi/new_big_phi/__init__.py:578`, `:519` | `maximal_complex()` returns `NullPhiStructure` without `node_indices` on 21/144 states, silently drops ties on 20/123 positive states, and changes its winner under relabeling on 3/123 |
| PYPHI-AV-04 | yes | `pyphi/tpm.py:446`, exact `!=` at `:473` | a ghost V2I coupling `m = 1e-6` adds 6 `cm` edges under `XOR` (8 -> 14) and slows 16-state `Phi_4` evaluation **127.09x**; ghost `a = 1e-6` adds no edges |
| PYPHI-AV-05 | yes | `pyphi/data_structures/pyphi_float.py:9`, `pyphi/conf.py:41` | `PRECISION = 6` vs `13` at ghost couplings flips positivity on 4 (`AND`, `a = 1e-6`), 1 (`AND`, `m = 1e-6`), 4 (`MAJ`, `a = 1e-6`) and 6 (`MAJ`, `m = 1e-6`) states; max diff `1.03e-6` |
| PYPHI-AV-06 | no | `pyphi/new_big_phi/__init__.py:32` | no tied positive C2 pairs occurred, so not exercised here |
| PYPHI-AV-07 | yes (static) | `pyphi/new_big_phi/__init__.py:350-353` | dead `if partitions == "GENERAL"` branch nested inside `if partitions is None` |
| PYPHI-AV-08 | yes | `pyphi/conf.py:288` (`Config.override`) | exiting `config.override(PROGRESS_BARS=False)` emits a spurious `DISTINCTION_PHI_NORMALIZATION` cache warning |
| PYPHI-AV-09 | yes | `pyphi/warnings.py:21`, emitted from `pyphi/jsonify.py:131` | `jsonify.dumps()` on `sia` results warns that tie information cannot be serialized and drops it |

SHA-256 over `site-packages/pyphi/**/*.py` (77 files) was identical before and after the runs.

## Interpretation

In this minimal model, proprietary fleet routing does push the human driver and the city controller out of the winning complex when there is no V2I, and under `AND` and `MAJ` the fleet vehicle–router pair takes over. But shared municipal V2I does not put all four back together under full proprietary override: the router keeps following only its own plan, and the corridor instead settles on `{H, V, T}` (XOR) or a mix of pairs. Four-node corridor integration appears mainly when the router itself shares municipal feedback (`a` low) and V2I is strong, and mostly under `XOR`.
