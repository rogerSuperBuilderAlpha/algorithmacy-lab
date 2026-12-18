# Pre-Registered Hypotheses: PyPhi 4.0 Actual Causation, Cuts, Validators, Utilities, and Concept-Style Big-Phi Audit

- **Study slug:** `pyphi_actual_causation_big_phi_cut_audit`
- **Branch:** `study/dec18-pyphi-actual-causation-audit` (off `contrib`)
- **Date:** 2026-12-18
- **Target PyPhi build:** PyPhi 4.0 (`b78d0e342`) in `/workspace/obgs-venv/lib/python3.13/site-packages/pyphi/` (77 `.py` files; **strictly read-only on disk**)
- **Target modules:** `tpm.py`, `actual.py`, `models/cuts.py`, `validate.py`, `utils.py`, `compute/subsystem.py`, `compute/network.py`

---

## 1. Pre-Registered Defect Catalog (12 Defects)

Each defect was identified by read-only static source inspection prior to running any probe script and will be tested with minimal empirical reproducers and reversible in-memory context-manager patches in `patches.py`:

| ID | Module & Exact Lines | Defect Summary |
|---|---|---|
| `PYPHI-ACV-01` | `tpm.py:697-705`, `subsystem.py:110-113`, `actual.py:134-149` | `backward_tpm()` unconditionally raises `StateUnreachableError` when `normalization == 0.0`, ignoring `config.VALIDATE_SUBSYSTEM_STATES = False` and breaking both `Subsystem` and `actual.Transition` on unreachable `before_state`. |
| `PYPHI-ACV-02` | `actual.py:108-129` | `Transition.__init__` computes `external_indices` using the raw `cause_indices` argument instead of coerced `self.cause_indices`, silently freezing all network nodes as background when string node labels are passed. |
| `PYPHI-ACV-03` | `actual.py:101, 121-125, 173-193, 205-225` | `Transition` never stores `noise_background`, so `apply_cut()` (and therefore `actual.sia()`), `to_json()`, `__eq__()`, and `__hash__()` silently drop `noise_background=True`; `__eq__` also crashes with `AttributeError` on non-`Transition` objects. |
| `PYPHI-ACV-04` | `actual.py:393-432` | `Transition.find_mip()` does not guard empty `mechanism = ()` (or empty `mip_partitions`), crashing with `UnboundLocalError` on `return acria`. |
| `PYPHI-ACV-05` | `actual.py:763-794` | `nice_true_ces()` indexes `next_list[event]` for `range(len(cause_list))`, crashing with `IndexError` when causes outnumber effects and silently dropping effects when effects outnumber causes. |
| `PYPHI-ACV-06` | `models/cuts.py:202-225` | `SystemPartition` inherits `Cut.__eq__` and `Cut.__hash__` without including `self.direction`, treating `CAUSE` and `EFFECT` partitions with identical `(from_nodes, to_nodes)` as equal with colliding hashes. |
| `PYPHI-ACV-07` | `models/cuts.py:189-190` | `Cut.format()` calls `fmt.fmt_part(self, node_labels=node_labels)` instead of `fmt.fmt_cut`, unconditionally crashing with `AttributeError: 'Cut' object has no attribute 'mechanism'`. |
| `PYPHI-ACV-08` | `models/cuts.py:326-344, 395-398` | `CompleteGeneralKCut` and `CompleteGeneralSetPartition` inherit `GeneralKCut.from_json()`, which passes `cut_matrix=...` to `CompleteGeneralKCut.__init__(self, node_indices, node_labels=None)`, crashing JSON round-trip with `TypeError`. |
| `PYPHI-ACV-09` | `models/cuts.py:400-428` | `Part.__eq__` crashes with `AttributeError` on non-`Part` comparisons (e.g. `None`), and dataclass ordering includes `node_labels`, raising `TypeError` when ordering `Part` instances with mixed `NodeLabels`/`None` (breaking `KPartition.normalize()`). |
| `PYPHI-ACV-10` | `validate.py:165-167, 181-196` | `validate.coarse_grain()` accepts overlapping or empty state groupings (e.g., `((0, 1), (1,))` or `((0, 1), ())`), and `validate.time_scale()` accepts `bool` (`True`) as a positive integer. |
| `PYPHI-ACV-11` | `utils.py:360-415` | `utils.all_same` (`all_are_equal`, `all_are_identical`) and `utils.all_extrema` (`all_minima`, `all_maxima`) call `next(seq, sentinel)` without `iter(seq)`, crashing with `TypeError` on any `list`, `tuple`, or `np.ndarray`. |
| `PYPHI-ACV-12` | `compute/subsystem.py:311-314, 360-377, 435-442`, `compute/network.py:130-142` | Under `config.SYSTEM_CUTS = "CONCEPT_STYLE"`, `compute.subsystem.sia(sub, **kwargs)` forwards kwargs to `sia_concept_style(subsystem)` (which accepts no kwargs), and `ConceptStyleSystem.concept()` rejects `directions` and `progress` passed by `ces()`, crashing unconditionally with `TypeError`. |

---

## 2. Pre-Registered Hypotheses (`H1–H6`)

- **H1 (Defect Reproduction):** All **12/12** pre-registered defects (`PYPHI-ACV-01` through `PYPHI-ACV-12`) reproduce deterministically on unmodified PyPhi 4.0 (`b78d0e342`) across all baseline probes.
- **H2 (Individual Patch Efficacy):** Every individual reversible context-manager patch in `patches.py` resolves **100%** of its target probes while leaving all other modules untouched.
- **H3 (Simultaneous Combined Patch Efficacy):** Applying `all_patches()` simultaneously resolves **100%** of probes across all 12 defects with zero inter-patch conflicts.
- **H4 (Actual-Causation End-to-End Integrity):** Fixing `PYPHI-ACV-01`–`PYPHI-ACV-05` enables unreachable-`before_state` transitions, string-labeled transitions matching integer-labeled transitions bit-for-bit, `noise_background=True` preservation across `apply_cut()` and JSON round-trip, safe `find_mip()` on empty mechanisms, and crash-free asymmetric `nice_true_ces()`.
- **H5 (Cut-Model & Serialization Invariants):** Fixing `PYPHI-ACV-06`–`PYPHI-ACV-09` restores directional distinctness in `SystemPartition` equality/hashing, working `Cut.format()`, lossless JSON round-trip for `CompleteGeneralKCut` and `CompleteGeneralSetPartition`, and safe `Part` equality/ordering including `KPartition.normalize()`.
- **H6 (Validator, Utility, and Concept-Style API Reliability):** Fixing `PYPHI-ACV-10`–`PYPHI-ACV-12` causes `validate.coarse_grain` / `validate.time_scale` to reject invalid inputs, enables `utils.all_are_equal` / `all_minima` / `all_maxima` on lists/tuples/arrays, and eliminates the unconditional `TypeError` crashes in `sia_concept_style()` and `ConceptStyleSystem.concept()`.

---

## 3. Controls (`C1–C3`)

- **C1 (Read-Only `site-packages/pyphi/` Integrity):** Compute SHA-256 hashes of all **77** `.py` files under `/workspace/obgs-venv/lib/python3.13/site-packages/pyphi/` before and after the full audit run; verify **0/77** files modified on disk.
- **C2 (Clean Teardown):** Verify that after exiting each individual patch context manager and after exiting `all_patches()`, every patched target restores its exact original Python object/behavior and every baseline defect reproduces again (**12/12** clean teardowns).
- **C3 (Canonical IIT 4.0 `sia()` Invariance):** Run `pyphi.new_big_phi.sia(subsystem)` across **>= 30** canonical `(network, state)` pairs (spanning `examples.basic_network()`, `examples.fig4()`, 3-node XOR/AND/MAJ triads, and 4-node coupled networks) under unmodified PyPhi vs. `all_patches()`; verify **100%** invariance with `max |ΔΦ| = 0.000000` bits.
