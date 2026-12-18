# Relabeling Three Nodes Changes PyPhi 4.0's Headline Φ by 3.08 Bits — Inside Our Audit of `PhiStructure`, Distinctions, Relations, and Partitions

*Study: [`org_frontier/studies/pyphi_ces_relations_partitions_audit/`](../../org_frontier/studies/pyphi_ces_relations_partitions_audit/)*

When you apply Integrated Information Theory (IIT 4.0) to an organizational triad or tetrad, there is one sanity check that must never fail: **renaming the actors cannot change the system's integrated information**. Swap the labels of Node 0 and Node 2 in a 3-node ring, keep every causal rule and state identical, and the full IIT 4.0 `PhiStructure` — its distinctions, its relations, and its headline `big_phi` (Φ) — must stay invariant.

In our dedicated upstream audit of PyPhi 4.0 (`b78d0e342`) across **48** canonical `n = 2, 3, 4` networks (`AND`, `XOR`, `MAJ`; deterministic and noisy; symmetric and asymmetric), that fundamental symmetry broke on **9 of 51 (17.6%)** positive-`sia` relabeling pairs — not on negative-`φ` edge cases, and not due to floating-point rounding, but on exact, strongly connected, positive-`φ` systems.

## 1. The Purview Tie-Breaking Bug (`PYPHI-CES-01`, Critical)

Take a deterministic 3-node directed ring with self-loops (`n3_C3_self_AND_e0.00`) in state `(1, 1, 1)`. Its system-level irreducibility is `sia.phi = 2.0` bits, and it has `7` distinctions summing to `9.5` bits. Now relabel the nodes by reflecting the ring: `(0, 1, 2) → (2, 1, 0)`.

- `sia.phi` stays `2.0`.
- The number of distinctions stays `7`.
- `sum_phi_distinctions` stays `9.5`.
- **Yet `n_relations` jumps from `87` to `98` (+11 relations), and headline `big_phi` jumps from `40.1667` to `43.2500` bits (+3.0833 bits, +7.68%).**

The same break persists under noise (`ε = 0.05`: `big_phi` jumps `33.8413 → 36.5006`, `+2.6594` bits), appears on asymmetric `n = 3` triads (`n3_Asym3_XOR_e0.00`: a relation **vanishes** `1 → 0`, dropping `big_phi` `-33.3%` from `0.75` to `0.50`), and persists at `n = 4` (`n4_Asym4_AND_e0.00`: `big_phi` shifts `10.5000 → 9.9167`, `-0.5833` bits).

**Why it happens**: In `pyphi/subsystem.py:1089-1155`, `find_mice()` resolves exact maximum-`φ` ties across candidate purviews by picking the **first purview in node-index order**. Changing node labels changes which tied purview wins for each mechanism, which changes how distinctions' purviews overlap — directly altering the relation count and `big_phi`.

## 2. Six Additional Upstream Bugs Uncovered in the Same Audit

Every single finding below is backed by a minimal reproducer in `results/pyphi_audit.json`, and 5 of them have verified, reversible in-memory fix prototypes (`patches.py`) with all 77 `site-packages/pyphi/*.py` files verified bit-for-bit untouched by SHA-256 (`C1 PASS`):

1. **Dead code silently breaks `partition_scheme="GENERAL"` (`PYPHI-CES-02`, High, `pyphi/new_big_phi/__init__.py:351-365`)**: Inside `if partitions is None:`, PyPhi checks `if partitions == "GENERAL":` — unreachable dead code instead of `partition_scheme == "GENERAL"`. On `n3_Asym3_AND_e0.05` and `n3_Asym3_XOR_e0.05`, leaking 7 non-disconnecting partitions collapses `sia.phi` to **`0.000000`** instead of **`0.793929`** and **`0.438635`** bits.
2. **`config.VALIDATE_SUBSYSTEM_STATES = False` is completely ineffective on unreachable states (`PYPHI-CES-03`, High, `pyphi/tpm.py:675-705; subsystem.py:110-115`)**: Across **8/8** unreachable states, BOTH proper subsystems and full-network subsystems still raise `StateUnreachableError` inside `tpm.backward_tpm()`. Meanwhile `maximal_complex()` silently swallows the error and returns `NullPhiStructure`, and `phi_structure()` on a feedforward chain (`sia.phi = 0`, `bool(ps) == False`) still computes `big_phi = 0.8797` bits.
3. **`AnalyticalRelations` breaks `PhiStructure` equality, hashing, `.components`, and JSON (`PYPHI-CES-04`, High, `pyphi/relations.py:258-315`)**: Two identical `PhiStructure` objects report `ps1 == ps2` as `False`, `ps1 == None` raises `AttributeError`, and both `list(ps1.components)` and `jsonify.dumps(ps1)` crash with `TypeError: 'AnalyticalRelations' object is not iterable`.
4. **`Relation` and `RelationFace` crash `deepcopy`, `pickle`, and JSON round-trips (`PYPHI-CES-05`, High, `pyphi/relations.py:22-96`)**: `RelationFace.__new__(*, phi=None)` breaks `copy.deepcopy()`, `pickle`, and `RelationFace.from_json(rf.to_json())` with `ValueError: phi keyword argument is required`. Worse, `@total_ordering` is misapplied to the `__lt__` method instead of the class, leaving `>`, `<=`, `>=` as `frozenset` subset comparisons rather than `phi` comparisons.
5. **Default `RELATION_COMPUTATION = "CONCRETE"` crashes via `graphillion` even on 0- and 1-distinction CES (`PYPHI-CES-06`, High, `pyphi/conf.py:893; relations.py:185-205`)**: On Python 3.13 where `graphillion` cannot be built (disclosed stub installed), `all_relations()` still calls `graphillion.setset` even when `len(distinctions) < 2`. Meanwhile our independent brute-force control (`C3 PASS`, 69 `n ≤ 3` cases) confirms `AnalyticalRelations` is exact to `2.8e-14` and takes **`< 0.2%`** (`0.86 ms`) of `n = 4` `phi_structure()` runtime — while `compute.ces()`'s sequential `MapReduce` dispatch (`1,718` calls) accounts for **78.3%** (`0.364 s`).
6. **`NullPhiStructure` crashes `jsonify.dumps()` with `KeyError: '_ties'` (`PYPHI-CES-07`, Medium, `pyphi/new_big_phi/__init__.py:471-505`)**.

## Why This Matters for Upstream PyPhi

Coding agents writing unit tests in isolation rarely test node-relabeling symmetry of `PhiStructure.big_phi`, cross-class `pickle`/`deepcopy`/`jsonify` round-trips, or dead branches inside `sia(partition_scheme="GENERAL")`. Running systematic, pre-registered scientific experiments surfaces these exact bugs immediately — giving us clean, minimal reproducers and verified patches ready for upstream `wmayner/pyphi` PRs.
