# Findings: Smart Grid Virtual Power Plant (VPP), Prosumer & Automated Dispatch Coordination (`n = 4`)

**Study:** `org_frontier/studies/smart_grid_prosumer_vpp_triad_n4`  
**Pre-registration:** `hypotheses.md` (pushed as commit 1, `169c96576`, before any run)  
**Instrument:** Exact IIT 4.0 via PyPhi 4.0 (pinned `b78d0e342`, `PRECISION = 13`, stub `graphillion` — set-enumeration backend unavailable; IIT-4.0 `sia` does not use it)  
**Reproduce:** `PYPHI_WELCOME_OFF=1 python -m org_frontier.studies.smart_grid_prosumer_vpp_triad_n4.study --jobs 2` (full) or `--quick`

## Scale

- **126 systems**: 75 main-grid cells (`d` × `o` × 3 rules at `ε = 0.05`) + 48 additional noise-sweep cells (`ε ∈ {0.01, 0.15, 0.30, 0.50}` × 4 `(d, o)` points × 3 rules) + 3 `H`-decoupled control cells.
- **22,176 exact `sia` calls** (16 states × 11 subsets `|S| ≥ 2` per system), plus audit probes.
- Full run wall time **176.1 s** (`--jobs 2`, on a heavily loaded shared box; an earlier identical run took 163.6 s); grid alone 112.8 s.

Maximal complexes are determined by an explicit scan over the 11 subsets with `|S| ≥ 2` (ties within `1e-9`). A state is *positive* if some such subset has `Φ > 1e-12`. "Inclusion" of a node is the share of positive states in which the node belongs to at least one maximal complex.

## Controls

| Control | Result | Verdict |
|---|---|---|
| C1 `H`-decoupled control at `(0.5, 0.5)` | `max Φ_4 = 0.0`, `H` inclusion `0.0%` in all 3 rules | **PASS** |
| C2 node-relabeling `(H,B,G,A) → (G,A,H,B)` on positive states at `(0.5, 0.5)` | max difference `0.0` (only `XOR` has positive `Φ_4` states there: 3) | **PASS** |
| C3 high-noise collapse at `ε = 0.50` | 0 positive system states in all 12 cells; TPM all `0.5` | **PASS** |

## Hypothesis verdicts

**Tally: H2, H6 supported; H1, H3, H4, H5 informatively refuted.**

### H1 — Full automated dispatch expels the prosumer: **REFUTED (partly)**
At `(d = 1, o = 0)` the prosumer `H` is expelled (`0.0%` inclusion) in all 3 rules. But the predicted collapse target `{B, G, A}`/`{G, A}` holds only for `XOR` (`{B, G, A}` unique on **16/16** positive states) and `AND` (`{G, A}` 8/12 + `{B, A}` 4/12 = **66.7%**). Under `MAJ`, `{B, A}` wins 8/12 and `{G, A}` 4/12, so `{B,G,A}`/`{G,A}` is unique on only **33.3%** (< 50%). Expulsion happens, but under majority dispatch the remaining loop splits into battery–dispatch and grid–dispatch dyads rather than a `{B, G, A}` triad.

### H2 — Critical dispatch threshold `d*`: **SUPPORTED**
At `o = 0`, `H` inclusion by `d = 0, 0.25, 0.5, 0.75, 1`:
- `AND`: 50.0%, 26.7%, 13.3%, 7.1%, 0.0% — monotone, `d* = 0.25`
- `MAJ`: 63.6%, 60.0%, 33.3%, 20.0%, 0.0% — monotone, `d* = 0.50`
- `XOR`: 68.75%, 81.25%, 31.25%, 0.0%, 0.0% — not monotone (rises at `d = 0.25`), `d* = 0.50`

2 of 3 rules meet the criterion (monotone and interior threshold).

### H3 — Prosumer override restores 4-node integration rather than islanding: **REFUTED (islanding)**
At `(d = 1, o = 1)` the whole `{H, B, G, A}` is never the unique maximal complex (**0%** in all 3 rules), while the prosumer–battery island `{H, B}` is unique on **80.0%** (`AND`, `MAJ`; 8/10) and **66.7%** (`XOR`; 8/12) of positive states. Override brings `H` back to **100%** inclusion in all rules, but as a household–battery island, not as a re-integrated four-node VPP. Across the whole main grid, `{H, B}` is the most common winner in every rule (129 `AND`, 134 `XOR`, 139 `MAJ` states), and the whole system is the unique winner on only **6 of 1,032** positive states, all under `XOR`.

### H4 — `XOR > MAJ > AND` for mean clamped `Φ_4`: **REFUTED**
Mean clamped `Φ_4` over the 25 cells per rule: `XOR` **0.012711**, `AND` **0.003027**, `MAJ` **0.000132** bits, i.e. `XOR > AND > MAJ`. `XOR` has positive `Φ_4` in 15/25 cells, `AND` in 6/25, `MAJ` in 1/25.

### H5 — Noise robustness at `(0.5, 0.5)`: **REFUTED**
`XOR`: mean clamped `Φ_4` falls from 0.020444 (`ε = 0.01`) to 0.011410 (`ε = 0.15`), ratio **0.558** (passes). `AND` and `MAJ`: `Φ_4 = 0` at every `ε`, so the ratio is undefined and the criterion fails. The winner structure is stable under noise up to `ε = 0.30` and collapses only at `ε = 0.50`.

### H6 — PyPhi 4.0 upstream audit: **SUPPORTED** (7 issues, below)

## Headline reading
Automated dispatch authority does push the prosumer out of the grid's main complex, and prosumer override does bring it back — but override re-couples the household to its battery, forming a `{H, B}` island, rather than integrating all four parties. Four-node VPP integration is rare (6 of 1,032 positive states) and appears only under the `XOR` (imbalance-response) rule.

## PyPhi 4.0 upstream audit (`results/pyphi_audit.json`)

| ID | Severity | Location | Finding |
|---|---|---|---|
| `PYPHI-VPP-01` | Medium | `pyphi/network.py:98` | `Network(tpm, cm=None)` assumes all-to-all connectivity: **16.1×–16.3×** slower on `H`-decoupled networks, **18.7×–19.8×** slower at full bypass `(1, 0)`, where it also yields **2–4** spurious negative `Φ_4` states per rule and differs from the inferred-cm result by up to **1.4842** bits. |
| `PYPHI-VPP-02` | Medium | `pyphi/tpm.py:473` | `infer_edge()` uses exact `!=`; at `d = 1 − 1e-6` the prosumer's 1e-6 ghost edges count as full edges, **57.88×** slower on average than `d = 1`. |
| `PYPHI-VPP-03` | High | `pyphi/conf.py:722` | `PRECISION = 6` vs 13 at `d = 1 − 1e-6`: max error **0.2430** (`AND`), 0.1227 (`XOR`), 0.0678 (`MAJ`) bits; **6, 3, 3** sign flips. |
| `PYPHI-VPP-04` | High | `pyphi/new_big_phi/__init__.py:290` (`sia` at line 297) | **4,050 / 21,648 = 18.71%** of sweep `sia.phi` values are negative (worst **−3.4759**). At `(0.5, 0.5)` relabeling changes negative `Φ_4` on 10 (`AND`), 7 (`XOR`), 8 (`MAJ`) states, by up to **0.5318** bits. |
| `PYPHI-VPP-06` | Low | `pyphi/new_big_phi/__init__.py:578` | `maximal_complex()` returns one complex and does not expose ties (2 exact ties among `|S| ≥ 2` subsets in the main grid). |
| `PYPHI-VPP-08` | Medium | `pyphi/compute/network.py:23`; `pyphi/new_big_phi/__init__.py:578`; `pyphi/conf.py:757` | `maximal_complex()` includes single-node subsystems and, with default `SINGLE_MICRO_NODES_WITH_SELFLOOPS_HAVE_PHI = True`, returns a monad under `MAJ` on **22 of 58** positive states across 5 inspected cells (e.g. `(1, 0)`, state `(0,0,1,0)`: monad `A` with `Φ = 0.3886` vs best dyad `{B, A}` `Φ = 0.2505`). |
| `PYPHI-VPP-07` | Low | `pyphi/tpm.py:329` | `ExplicitTPM(tpm2d).conditionally_independent()` raises `ValueError: operands could not be broadcast together with shapes (16,4) (2,2,2,2,4)` on a valid 2D state-by-node TPM. |

No positive-`Φ` relabeling breaks were found in this study (C2 passed), so the tied-cause-state issue seen in earlier studies did not appear here.
