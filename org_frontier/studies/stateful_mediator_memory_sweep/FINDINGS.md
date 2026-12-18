# Findings — Stateful Mediator Memory Sweep

**Study:** `org_frontier/studies/stateful_mediator_memory_sweep/`
**Pre-registration:** `hypotheses.md` (Commit 1, `e0369583`)
**Engine:** Exact IIT-4.0 PyPhi pinned at `b78d0e342` (`/workspace/obgs-venv/bin/python`, disclosing one-file `graphillion` stub; `VALIDATE_SUBSYSTEM_STATES = True`).
**Run:** `492` deterministic systems (`3,636` reachable states), wall time `203.48s` (`--jobs 2`), seed `20261217`.

## 1. Headline Verdict

**Tally: `H1:S, H2:R, H3:R, H4a:S, H4b:R, H5:R, H6:R` (2 supported, 5 informative refutations; Controls C1 and C2 both PASS 100%).**

Adding an explicit 1-bit memory register (`n = 4`) to a 2-party + 1-platform strict star (`B0`, `n = 3`) produces three crisp structural laws:

1. **What the platform remembers determines whether integration expands or shrinks (`H1` supported, with a sharp split):**
   - Memoryless `n = 3` strict-star census (`B0`, `N = 64`): **24/64 (37.5%)** have `whole_phi_max > 0` (mean `0.5625`).
   - **Platform-internal history (`P_plat_SM`, `M' = g(S, M)`)** *shrinks* whole-system integration to **10/60 (16.7%)** (`-20.8 pp`, mean `0.1207`): an internal scratchpad attached only to `S` adds a cuttable side-branch.
   - **Platform user-profile memory (`P_plat_WCM`, `M' = g(W, C, M)`)** *expands* whole-system integration to **30/60 (50.0%)** (`+12.5 pp` over `B0`, supporting `H1`'s `>= +10 pp` bar; mean `0.3582`): profiling both parties builds a second causal bridge across the star.
2. **Party-side memory self-captures far more often than platform-side memory (`H4a` strongly supported; `H2`, `H3`, `H4b` refuted):**
   - In `P_party_WM`, the peripheral party-memory dyad `{W, M_W}` enters `Core_global` in **41/60 (68.3%)** of systems (and **39/60 = 65.0%** in `P_party_WSM`), versus only **12/60 (20.0%)** for `{S, M}` in `P_plat_SM` (**+48.3 pp** asymmetry, strongly supporting `H4a`).
   - Unlike Wave 2 O03's coupled mediators `{S1, S2}`, `{S, M}` strictly captures `Core_global` in only **4/60 (6.7%)** of `P_plat_SM` systems (below `H2`'s `30% / 15%` bar) because both parties still connect directly to `S`, leaving `{S, W}` (60.0%) and `{C, S}` (55.0%) as the dominant cores. In `P_plat_WCM`, `{S, M}` capture drops to **0/60 (0.0%)**, while full 4-node core rises only from **5.0% → 6.7%** (`+1.7 pp`, refuting `H3`'s `+10 pp` bar).
   - Both local-memory placements exhibit low whole-system integration (**16.7%** in `P_plat_SM` vs. **13.3%** in `P_party_WM`, `+3.3 pp`, refuting `H4b`'s `+10 pp` bar).
3. **Shared institutional memory (`P_ledger`) maximizes whole-system irreducibility but rarely wins peak Φ (`H5` split-refuted):**
   - `P_ledger` reaches **47/60 (78.3%)** with `whole_phi_max > 0` (mean `0.6047`), beating `P_plat_SM` by **+61.7 pp** and `P_party_WM` by **+65.0 pp**.
   - However, full 4-node global core attainment (`{W, S, L, C} ∈ Core_global`) is only **1/60 (1.7%)**, refuting the second clause of `H5`: deterministic 2-node loops (`{C, S}` 31, `{L, W}` 30, `{S, W}` 27, `{C, L}` 23, `{L, S}` 22) hit `Φ = 2.0` and outscore the irreducible 4-node whole (`mean_peak = 1.9363`).

## 2. Controls (`C1`, `C2`)

| Control | Scope | Max `whole_phi` / Diff | Max `phi_peak` Diff | Tie-Aware Core Matches | Verdict |
|---|---|---:|---:|---:|---|
| **C1 (Inert memory)** | 16 systems (8 sink `M'=S`, 8 const `M'=0`) | `0.0e+00` | `0.0e+00` | `16/16` | **PASS** |
| **C2 (Party symmetry)** | 20 mirrored pairs (`P_party_WM ↔ P_party_CM`) | `0.0e+00` | `0.0e+00` | `20/20` | **PASS** |

*Note on C2:* While exact tie-aware `Core_global` matches `20/20` pairs to machine precision, PyPhi's raw `new_big_phi.maximal_complex()` broke exact `W ↔ C` symmetry on **37** reachable states across the 20 pairs (see Section 5).

## 3. Part 1 — Random-Rule Architectural Ensemble (`N = 64` B0 census + `5 × 60 = 300` `n = 4`)

| Architecture | `N` | `whole_phi > 0` | Mean `whole_phi_max` | `pos` (`peak > 0`) | Full Core in `Core_global` | Focus Dyad in `Core_global` | Focus Dyad Strict | Mean `phi_peak` |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `B0` (`n=3` census) | 64 | 24 (37.5%) | 0.5625 | 56 | 24 (42.9%) | — | — | 1.5625 |
| `P_plat_SM` (`{S,M}`) | 60 | 10 (16.7%) | 0.1207 | 60 | 3 (5.0%) | 12 (20.0%) | 4 (6.7%) | 1.7732 |
| `P_plat_WCM` (`{S,M}`) | 60 | 30 (50.0%) | 0.3582 | 60 | 4 (6.7%) | 0 (0.0%) | 0 (0.0%) | 1.8268 |
| `P_party_WM` (`{W,M_W}`) | 60 | 8 (13.3%) | 0.1333 | 60 | 0 (0.0%) | 41 (68.3%) | 0 (0.0%) | 1.9833 |
| `P_party_WSM` (`{W,M_W}`) | 60 | 13 (21.7%) | 0.1763 | 60 | 2 (3.3%) | 39 (65.0%) | 0 (0.0%) | 1.9472 |
| `P_ledger` (`{S,L}`) | 60 | 47 (78.3%) | 0.6047 | 60 | 1 (1.7%) | 22 (36.7%) | 0 (0.0%) | 1.9363 |

**Dominant `Core_global` subsets (Part 1):**
- `P_plat_SM`: `{S, W}` (36), `{C, S}` (33), `{C, S, W}` (13), `{M, S}` (12), `{M}` (3), `{C, M, S, W}` (3).
- `P_plat_WCM`: `{C, S}` (39), `{S, W}` (32), `{C, M, S}` (12), `{M, S, W}` (8), `{M}` (5), `{C, M, S, W}` (4).
- `P_party_WM`: `{C, S}` (51), `{M_W, W}` (41), `{S, W}` (32), `{C, S, W}` (7). Party memory splits the system into two co-equal 2-node cores `{W, M_W}` and `{C, S}` tied at `Φ = 2.0`.
- `P_ledger`: `{C, S}` (31), `{L, W}` (30), `{S, W}` (27), `{C, L}` (23), `{L, S}` (22).

## 4. Part 2 — Paired Canonical Rule Sweep (`72` systems)

Across `4` mediator gates (`AND, OR, XOR, VETO`) × `3` memory update rules (`DELAY, STICKY_OR, PARITY_XOR`) × `2` readout couplings (`GATED_AND, MODULATED_XOR`) × `3` placements:

| Placement | `whole > 0` | `DELAY` Mean `whole_phi` | `PARITY_XOR` Mean `whole_phi` | `STICKY_OR` Mean `whole_phi` | `GATED_AND` (`whole>0`) | `MODULATED_XOR` (`whole>0`) |
|---|---:|---:|---:|---:|---:|---:|
| `P_plat_SM` | 8/24 | **0.4375** | 0.3125 | 0.1875 | 1/12 (0.2500) | 7/12 (0.3750) |
| `P_party_WM` | 13/24 | **0.8750** | 0.6250 | 0.2500 | 3/12 (0.3333) | 10/12 (0.8333) |
| `P_ledger` | 19/24 | **1.1191** | 0.9538 | 1.0000 | 7/12 (0.3473) | 12/12 (1.7013) |

- **`H6` refuted:** `PARITY_XOR` outperforms `STICKY_OR` on `P_plat_SM` and `P_party_WM`, but `STICKY_OR` edges out `PARITY_XOR` on `P_ledger` (`1.0000` vs `0.9538`, driven by 4 `MODULATED_XOR` gates hitting `Φ = 2.0` with full 4-node core). Unexpectedly, simple 1-step **`DELAY`** memory beats both `PARITY_XOR` and `STICKY_OR` on all three placements.
- **Readout coupling dominates:** `MODULATED_XOR` produces `29/36` whole-integrated canonical systems (including `12/12` on `P_ledger`, mean `1.7013`) vs. `11/36` under `GATED_AND`.

## 5. PyPhi 4.0 Upstream Issue Audit (Standing Rule)

Full structured telemetry and probes are saved in `results/pyphi_audit.json` (PyPhi `b78d0e342` at `/workspace/obgs-venv/lib/python3.13/site-packages/pyphi/`, disclosing the one-file `graphillion` stub; `0` Python warnings across all `492` systems / `3,636` reachable states):

1. **Critical — `partition_scheme="GENERAL"` silent zero (`pyphi/new_big_phi/__init__.py:350-360`):**
   Line 352 checks `if partitions == "GENERAL":` inside `if partitions is None:` instead of `if partition_scheme == "GENERAL":`. Verified live on `P_plat_SM_r013` state `(1, 1, 1, 1)`: default `sia(sub).phi = 0.678072`, whereas `sia(sub, partition_scheme="GENERAL").phi = 0.0`.
2. **High — `maximal_complex()` return-type mismatch & `repr()` crash (`pyphi/new_big_phi/__init__.py:578-582, 178-191`):**
   `maximal_complex()` passes `default=NullPhiStructure()` instead of `NullSystemIrreducibilityAnalysis()`, causing **606** `AttributeError`s on `.node_indices` across **251/492 (51.0%)** systems (3,636 states). Verified live on `P_plat_SM_r001` state `(0, 0, 1, 0)`: `repr(mc)` also crashes at line 183 with `AttributeError: 'NoneType' object has no attribute 'coerce_to_labels'`.
3. **High — Silent tie-dropping breaks `W ↔ C` symmetry in `maximal_complex()` (`pyphi/new_big_phi/__init__.py:578-582`):**
   Across **662** tied reachable states (**276/492 = 56.1%** of systems), `max(irreducible_complexes(...))` silently drops ties. In `C2`, this broke exact `W ↔ C` mirror symmetry on **37** reachable states across the 20 pairs (e.g., `C2_WM_00` state `(1, 0, 0, 0)` picks `('C', 'S')`, while its exact mirror `C2_CM_00` state `(0, 0, 1, 0)` picks `('C', 'M_C')` instead of `('S', 'W')`, both tied at `Φ = 2.0`).
4. **Low / Ergonomics — Unreachable-state API inconsistency & Python 3.13 `graphillion` import:**
   - Verified across `366` unreachable whole-system states that `irreducible_complexes(net, state)` cleanly yields `0` complexes (no leakage), while `maximal_complex(net, state)` silently returns `NullPhiStructure()` rather than raising `StateUnreachableError` as `Subsystem(net, state)` does.
   - `pyphi/combinatorics.py:9` and `pyphi/relations.py:9` eagerly import `graphillion` despite `0` runtime calls across all `492` systems / `3,636` states.
   - Slowest `n = 4` systems (`P_party_WM_r040`: `7.59s` for 16 reachable states) are dominated by full subset enumeration across all reachable states; avoiding redundant `maximal_complex()` calls (which re-run `irreducible_complexes()`) yielded a 2× speedup in this study.

## 6. Reproduction

```bash
# Fast CI verification (~32s)
PYPHI_WELCOME_OFF=true python -m org_frontier.studies.stateful_mediator_memory_sweep.study --quick --jobs 2

# Full study (~203s, writes results/results.json, results/systems.csv, results/pyphi_audit.json)
PYPHI_WELCOME_OFF=true python -m org_frontier.studies.stateful_mediator_memory_sweep.study --jobs 2 --write
```
