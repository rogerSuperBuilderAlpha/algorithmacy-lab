# Findings: PyPhi 4.0 Upstream Audit of `PhiStructure`, `Distinctions`, `Relations`, `compute_phi_structure` & `Partitions`

- **Study**: `org_frontier/studies/pyphi_ces_relations_partitions_audit/`
- **Target PyPhi build**: `/workspace/obgs-venv/lib/python3.13/site-packages/pyphi/` (pinned `b78d0e342`, 77 `.py` files, Python 3.13)
- **Environment disclosure**: `graphillion` cannot be built on Python 3.13 on this box; a minimal stub `graphillion.py` is installed whose `setset` raises `RuntimeError`. This study explicitly audits both `ANALYTICAL` (which requires no `graphillion`) and `CONCRETE` (the default) paths.
- **Scale & wall time**: 48 canonical `n = 2, 3, 4` networks (`AND`, `XOR`, `MAJ`; `ε ∈ {0.00, 0.05}`; symmetric & asymmetric topologies), 51 positive-`sia` relabeling pairs, 8 `SYSTEM_PARTITION_TYPE` × 3 `PARTITION_TYPE` schemes, 8 unreachable-state probes + 3 reducible-`phi_structure` probes, 10 IIT-4.0 object-model classes, 11 profiled networks + `cProfile` hotspot run, and 6 reversible in-memory patch prototypes. Full run wall time: **45.55 s**.

---

## Controls & Pre-Registered Verdicts

- **C1 (Site-packages integrity)**: **PASS** — all **77/77** `.py` files under `site-packages/pyphi/` have identical SHA-256 digests before and after execution.
- **C2 (Determinism)**: **PASS** — 6/6 repeated `n ≤ 3` `phi_structure()` calls match bit-for-bit (max drift `0.0`).
- **C3 (`AnalyticalRelations` vs. pure-Python brute-force exactness)**: **PASS** — across **69/69** `n ≤ 3` cases, `AnalyticalRelations.num_relations()` matches exact subset enumeration with **0** count error, and `AnalyticalRelations.sum_phi()` matches with max absolute error **`2.8e-14`**.

| Hypothesis | Verdict | Summary |
|---|---|---|
| **H1** | **Refuted (informatively — worse bug found)** | `CONCRETE` fails 3/3 calls (even on 0- and 1-distinction CES) and 0 negative distinction/relation `phi` occur, **but** `phi_structure()` under `ANALYTICAL` breaks node-relabeling invariance on **9 / 51 (17.6%)** positive-`sia` pairs — shifting `n_relations` by up to **+11** (`87 → 98`) and `big_phi` by up to **+3.0833 bits** (`40.1667 → 43.2500`, +7.68%) on `n3_C3_self_AND_e0.00` and even making a relation vanish (`1 → 0`, `-33.3%` `big_phi`) on `n3_Asym3_XOR_e0.00`. |
| **H2** | **Refuted (partial)** | The dead-code bug `if partitions == "GENERAL":` (`pyphi/new_big_phi/__init__.py:353`) leaks non-disconnecting partitions on **5/5** tested `n = 3` networks and collapses `sia.phi` to **`0.000000`** instead of **`0.793929`** (`n3_Asym3_AND_e0.05`) and **`0.438635`** (`n3_Asym3_XOR_e0.05`). However, all 8 `SYSTEM_PARTITION_TYPE` and 3 `PARTITION_TYPE` schemes ran with **0** crashes and **0** `sia.phi` relabeling breaks on the full-run target set. |
| **H3** | **Refuted (informatively — worse bug found)** | Setting `config.VALIDATE_SUBSYSTEM_STATES = False` is **100% ineffective** for unreachable states: not only do **8/8** proper subsystems still raise `StateUnreachableError`, **8/8** full-network subsystems (empty background) ALSO still raise `StateUnreachableError` inside `tpm.backward_tpm()` (`pyphi/tpm.py:699`, called unconditionally from `subsystem.py:113`). Meanwhile `maximal_complex()` silently swallows `StateUnreachableError` on **8/8** cases and returns `NullPhiStructure`, and `phi_structure()` on reducible (`sia.phi <= 0`, `bool(ps) == False`) subsystems still returns `big_phi = 0.8797` bits (feedforward chain) and `0.8942` bits (`n3_K3_AND_e0.05`). |
| **H4** | **Supported** | **5** distinct predicted object-model contract bugs reproduced — plus **2 additional** severe bugs discovered: both `Relation` and `RelationFace` crash `copy.deepcopy()` and `pickle.loads(pickle.dumps())` with `ValueError: phi keyword argument is required`, and `NullPhiStructure` crashes `jsonify.dumps()` with `KeyError: '_ties'`. |
| **H5** | **Refuted (informative scaling profile)** | Mean `phi_structure()` wall time scales **5.28×** from `n = 2 → 3` (`0.0132 s → 0.0694 s`) and **6.69×** from `n = 3 → 4` (`0.0694 s → 0.4649 s`). At `n = 4`, `distinctions + relations` accounts for **78.5%** of total time (`3.65×` `sia()`), with `compute.ces()` taking `0.3640 s` (**78.3%**) while `AnalyticalRelations` takes only `0.00086 s` (**0.19%**). |
| **H6** | **Refuted (5/6 patches passed)** | **5 / 6** reversible in-memory fix prototypes (`PATCH-01`, `PATCH-02`, `PATCH-04`, `PATCH-05`, `PATCH-06`) eliminated 100% of targeted failures and reverted cleanly with `C1` intact. `PATCH-03` did not trigger a pre-patch error because `frozenset` does not override `__init__`, so Python's MRO actually calls `Relations.__init__` on `ConcreteRelations`. |

**Tally**: `H1 R, H2 R, H3 R, H4 S, H5 R, H6 R`

---

## Detailed Findings & Ranked Upstream PyPhi 4.0 Issues (`results/pyphi_audit.json`)

### 1. `PYPHI-CES-01` (Critical) — Purview tie-breaking in `find_mice()` breaks node-relabeling invariance of `PhiStructure.big_phi` and `n_relations` on positive-`sia` systems
- **Location**: `pyphi/subsystem.py:1089-1155`; `pyphi/compute/subsystem.py:29-70`
- **Mechanism**: When a mechanism has exact maximum-`φ` ties across multiple purviews, `find_mice()` (`resolve_ties.purviews`) silently selects the first purview in node-index iteration order. That leaves `sia.phi`, `len(distinctions)`, and `sum_phi_distinctions` invariant, **but** different tied purviews have different overlaps with other distinctions' purviews — breaking permutation invariance of `n_relations`, `sum_phi_relations`, and headline `PhiStructure.big_phi`.
- **Empirical reproducers (9 / 51 positive-`sia` pairs broken)**:
  - `n3_C3_self_AND_e0.00`, state `(1,1,1)`, perm `(2,1,0)`: `sia = 2.0`, `d = 7`, `n_relations: 87 → 98` (**+11**), `big_phi: 40.1667 → 43.2500` (**+3.0833 bits, +7.68%**).
  - `n3_C3_self_AND_e0.05`, state `(1,1,1)`, perm `(2,1,0)`: `sia = 1.5879`, `d = 7`, `n_relations: 87 → 98` (**+11**), `big_phi: 33.8413 → 36.5006` (**+2.6594 bits**).
  - `n3_Asym3_AND_e0.00`, state `(1,1,1)`, perm `(1,2,0)` & `(2,1,0)`: `sia = 2.0`, `n_relations: 6 → 4`, `big_phi: 4.0000 → 3.5000` (**-0.5000 bits, -12.5%**).
  - `n3_Asym3_XOR_e0.00`, state `(1,1,1)`, perm `(2,1,0)`: `sia = 1.0`, `d = 1`, `n_relations: 1 → 0` (relation vanishes), `big_phi: 0.7500 → 0.5000` (**-33.3%**).
  - `n4_Asym4_AND_e0.00`, state `(1,1,1,1)`, perm `(2,3,0,1)`: `sia = 1.0`, `d = 5`, `n_relations: 20 → 20`, `big_phi: 10.5000 → 9.9167` (**-0.5833 bits**).

### 2. `PYPHI-CES-02` (High) — Dead code `if partitions == "GENERAL":` silently disables disconnecting-partition filter in `new_big_phi.sia()`
- **Location**: `pyphi/new_big_phi/__init__.py:351-365`
- **Evidence**: Nested inside `if partitions is None:`, the check `if partitions == "GENERAL":` can never be `True`. On `n = 3` networks this leaks **17 / 64** non-disconnecting partitions on `K3` and **7 / 64** on `Asym3`, collapsing `sia(sub, partition_scheme="GENERAL").phi` to **`0.000000`** instead of **`0.793929`** (`n3_Asym3_AND_e0.05`) and **`0.438635`** (`n3_Asym3_XOR_e0.05`).
- **Fix verified**: `PATCH-01` (one-line fix: `partition_scheme == "GENERAL"`) restores exact disconnecting-partition filtering.

### 3. `PYPHI-CES-03` (High) — `config.VALIDATE_SUBSYSTEM_STATES = False` is completely broken for unreachable states; `maximal_complex()` returns `NullPhiStructure`
- **Location**: `pyphi/tpm.py:675-705`; `pyphi/subsystem.py:110-115`; `pyphi/new_big_phi/__init__.py:567-582`
- **Evidence**: Across **8/8** unreachable states on deterministic `n = 3` networks, setting `VALIDATE_SUBSYSTEM_STATES = False` STILL raises `StateUnreachableError` on **8/8** proper subsystems AND **8/8** full-network subsystems because `subsystem.py:113` unconditionally calls `_backward_tpm()` which raises at `tpm.py:699` when `normalization == 0.0`. Meanwhile `maximal_complex()` silently swallows `StateUnreachableError` on **8/8** cases and returns `NullPhiStructure` (wrong return type), and `phi_structure()` on reducible subsystems (`bool(ps) == False`) still computes `big_phi = 0.8797` bits on a feedforward chain and `0.8942` bits on `n3_K3_AND_e0.05` (`sia.phi = 0`).
- **Fix verified**: `PATCH-06` restores `VALIDATE_SUBSYSTEM_STATES = False` behavior in `backward_tpm()`.

### 4. `PYPHI-CES-04` (High) — `AnalyticalRelations` breaks `PhiStructure` equality, hashing, `.components`, and `jsonify.dumps()`
- **Location**: `pyphi/relations.py:258-315`; `pyphi/new_big_phi/__init__.py:456-480`
- **Evidence**: Two identically computed `PhiStructure` objects evaluate `ps1 == ps2` as `False` and `hash(ps1) != hash(ps2)`; `list(ps1.components)` and `jsonify.dumps(ps1)` crash with `TypeError: 'AnalyticalRelations' object is not iterable`; `ps1 == None` crashes with `AttributeError: 'NoneType' object has no attribute 'sia'`.
- **Fix verified**: `PATCH-02` fixes all 4 contracts simultaneously.

### 5. `PYPHI-CES-05` (High) — `RelationFace.__new__(*, phi=None)` breaks `deepcopy`, `pickle`, `to_json/from_json`, and misapplies `@total_ordering`
- **Location**: `pyphi/relations.py:22-96`
- **Evidence**: Both `Relation` and `RelationFace` crash `copy.deepcopy()` and `pickle.loads(pickle.dumps())` with `ValueError: phi keyword argument is required`. `RelationFace.from_json(rf.to_json())` crashes with the same `ValueError`. Applying `@total_ordering` to the `__lt__` method instead of the class leaves `>`, `<=`, `>=` bound to `frozenset` subset operations, so `rf2 > rf1` returns `False` even when `rf2.phi > rf1.phi`.
- **Fix verified**: `PATCH-04` fixes JSON round-trip and ordering.

### 6. `PYPHI-CES-06` (High) — Default `RELATION_COMPUTATION = "CONCRETE"` crashes via `graphillion` even on 0- and 1-distinction CES
- **Location**: `pyphi/conf.py:893`; `pyphi/relations.py:185-205`
- **Evidence**: `all_relations()` unconditionally invokes `graphillion.setset` even when `len(distinctions) < 2` (0 or 1 distinctions), where multi-distinction combinations cannot exist. Meanwhile `C3` proves `AnalyticalRelations` matches exact brute-force enumeration to `2.8e-14` without `graphillion`.
- **Fix verified**: `PATCH-05` short-circuits `len(distinctions) < min_degree`.

### 7. `PYPHI-CES-07` (Medium) — `NullPhiStructure` crashes `jsonify.dumps()` with `KeyError: '_ties'`
- **Location**: `pyphi/new_big_phi/__init__.py:471-505`
- **Evidence**: `jsonify.dumps(NullPhiStructure())` raises `KeyError: '_ties'`, and `NullPhiStructure() == None` raises `AttributeError`.

---

## Profiling & Bottleneck Summary (`H5`)

| Size `n` | Mean `sia()` (s) | Mean `compute.ces()` (s) | Mean `AnalyticalRelations` (s) | Mean Total (s) | `(ces + rel) / total` |
|---:|---:|---:|---:|---:|---:|
| `n = 2` (3 nets) | `0.00346` | `0.00951` | `0.00020` | `0.01316` | `73.7%` |
| `n = 3` (4 nets) | `0.01206` | `0.05713` | `0.00026` | `0.06945` | `82.6%` |
| `n = 4` (4 nets) | `0.09997` | `0.36403` | `0.00086` | `0.46486` | `78.5%` |

Top `cProfile` hotspots on `n4_K4_XOR_e0.05` (`2.092 s` under profiler): `pyphi/parallel/__init__.py:431` (`MapReduce.run`, **1,718 calls**, `2.065 s`), `_map_sequential` (`6,777 calls`), and `shortcircuit` (`8,081 calls`) — confirming that `compute.ces()`'s sequential `MapReduce` dispatch overhead dominates `n = 4` `phi_structure()` while `AnalyticalRelations` takes `< 0.2%` of wall time.

---

## Reproducibility

```bash
PYPHI_WELCOME_OFF=1 python -m org_frontier.studies.pyphi_ces_relations_partitions_audit.study
PYPHI_WELCOME_OFF=1 python ci/reproduce.py pyphi-ces-relations-partitions-audit-quick
```
