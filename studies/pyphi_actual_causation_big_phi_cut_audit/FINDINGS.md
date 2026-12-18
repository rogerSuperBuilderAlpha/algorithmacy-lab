# Findings: PyPhi 4.0 Actual Causation, Cut Models, Validators, Utilities, and Concept-Style Big-Phi Audit

- **Study slug:** `pyphi_actual_causation_big_phi_cut_audit`
- **Branch:** `study/dec18-pyphi-actual-causation-audit` (off `contrib`)
- **Date:** 2026-12-18
- **Target build:** PyPhi `1.2.0` / IIT 4.0 (`b78d0e342`) at `/workspace/obgs-venv/lib/python3.13/site-packages/pyphi/` (77 `.py` files)
- **Runtime:** `18.339 s` (`audit.py`, sequential)
- **Environment disclosure:** The virtual environment contains a 401-byte compatibility stub at `/workspace/obgs-venv/lib/python3.13/site-packages/graphillion.py` (installed earlier for optional graphillion imports). This audit does **not** import, invoke, or depend on `graphillion.py`, and all 77 files inside `site-packages/pyphi/` remained byte-identical on disk throughout the run.

---

## 1. Executive Summary

All **12/12** pre-registered defects (`PYPHI-ACV-01` through `PYPHI-ACV-12`) across `tpm.py`, `actual.py`, `models/cuts.py`, `validate.py`, `utils.py`, `compute/subsystem.py`, and `compute/network.py` reproduced deterministically across **48/48** baseline probes. Every reversible in-memory context-manager patch in `patches.py` resolved **48/48** probes individually and **48/48** probes simultaneously under `all_patches()`, with **3/3** controls passing (`C1`: `0/77` PyPhi files modified; `C2`: `12/12` individual + combined clean teardowns; `C3`: `46/46` canonical IIT 4.0 `new_big_phi.sia()` pairs invariant with `max |ΔΦ| = 0.000000` bits) and **6/6** hypotheses (`H1–H6`) supported.

---

## 2. Hypothesis & Control Verdicts

| ID | Verdict | Empirical Evidence (`results.json`) |
|---|---|---|
| **H1** | **Supported** | `12/12` defects and `48/48` baseline probes reproduced deterministically on unmodified PyPhi 4.0. |
| **H2** | **Supported** | `48/48` probes fixed by their respective individual context-manager patches. |
| **H3** | **Supported** | `48/48` probes fixed simultaneously by `all_patches()` with zero inter-patch conflicts. |
| **H4** | **Supported** | `20/20` actual-causation probes (`PYPHI-ACV-01`–`05`) fixed: unreachable `before_state` transitions build cleanly, string-labeled transitions recover the `0.925999`-bit effect ratio (vs `0.000000` baseline), `noise_background=True` survives `apply_cut()` and JSON round-trip, `find_mip()` handles empty mechanisms, and `nice_true_ces()` handles asymmetric cause/effect counts. |
| **H5** | **Supported** | `16/16` cut-model probes (`PYPHI-ACV-06`–`09`) fixed: `SystemPartition` distinguishes `CAUSE`/`EFFECT`/`BIDIRECTIONAL`, `Cut.format()` renders without `AttributeError`, `CompleteGeneralKCut` and `CompleteGeneralSetPartition` pass both `from_json()` and `jsonify.loads(jsonify.dumps())`, and `Part` equality/ordering work cleanly including `KPartition.normalize()`. |
| **H6** | **Supported** | `12/12` validator, utility, and concept-style probes (`PYPHI-ACV-10`–`12`) fixed: `validate.coarse_grain()` rejects overlapping/empty groupings, `validate.time_scale(True)` raises `ValueError`, `utils.all_are_equal`/`all_are_identical`/`all_minima`/`all_maxima` accept lists/tuples/ndarrays, and `sia_concept_style()`/`ConceptStyleSystem.concept()` run without `TypeError`. |
| **C1** | **PASS** | SHA-256 across all `77/77` `.py` files in `site-packages/pyphi/`: **`0/77` modified**. |
| **C2** | **PASS** | **`12/12`** individual patch teardowns + combined `all_patches()` teardown verified clean (baseline defects reproduce identically after exit). |
| **C3** | **PASS** | **`46`** canonical IIT 4.0 `new_big_phi.sia()` pairs (`examples.basic_network()` + 3-node XOR/AND/MAJ noisy triads at `eps = 0.02` and `0.10`): **`0` mismatches**, **`max |ΔΦ| = 0.000000` bits**. |

---

## 3. Defect-by-Defect Empirical Table

| Defect ID | Exact Source Location | Baseline Reproduction (`4/4` probes each) | Patched Behavior (`4/4` indiv & combined) |
|---|---|---|---|
| `PYPHI-ACV-01` | `tpm.py:697-705`, `subsystem.py:110-113`, `actual.py:134-149` | `StateUnreachableError` raised by `backward_tpm()`, `Subsystem()`, and `actual.Transition()` even with `VALIDATE_SUBSYSTEM_STATES=False`. | Falls back to uniform background marginalization when `VALIDATE_SUBSYSTEM_STATES=False`; still raises when `True`. |
| `PYPHI-ACV-02` | `actual.py:108-129` | String labels `("A", "B")` freeze all nodes `external_indices=(0, 1, 2)` (vs `(2,)` for ints) and collapse `effect_ratio((0,), (1,))` from `0.925999` to `0.000000` bits. | Coerces `cause_indices` before computing `external_indices`; string and integer transitions match bit-for-bit (`0.925999` bits). |
| `PYPHI-ACV-03` | `actual.py:101, 121-125, 173-193, 205-225` | `apply_cut()` flips `external_indices` from `()` to `(2,)`; `to_json()` omits `noise_background`; `eq` returns `True` for frozen vs noised; `tr == None` raises `AttributeError`. | Stores and propagates `self.noise_background` through `apply_cut()`, `to_json()`, `__eq__`, and `__hash__`; `tr == None` returns `False`. |
| `PYPHI-ACV-04` | `actual.py:393-432` | `find_mip(direction, (), purview)` raises `UnboundLocalError: cannot access local variable 'acria'` across cause/effect/multi-node/`allow_neg`. | Returns `_null_ac_ria(...)` with `alpha = 0.0`. |
| `PYPHI-ACV-05` | `actual.py:763-794` | `nice_true_ces()` raises `IndexError` when causes > effects and silently truncates (`len=1` / `len=0`) when effects > causes. | Uses `itertools.zip_longest(cause_list, next_list, fillvalue=None)`, preserving all causes and effects without crashing. |
| `PYPHI-ACV-06` | `models/cuts.py:202-225` | `SystemPartition(CAUSE, (0,), (1,)) == SystemPartition(EFFECT, (0,), (1,))` is `True`; sets/dicts collapse both into 1 entry. | Overrides `__eq__` and `__hash__` to include `self.direction`; sets/dicts keep all directional partitions distinct. |
| `PYPHI-ACV-07` | `models/cuts.py:189-190` | `Cut.format()` and `SystemPartition.format()` unconditionally raise `AttributeError: 'Cut' object has no attribute 'mechanism'`. | Calls `fmt.fmt_cut(...)` (respecting optional `node_labels` and `direction`), returning formatted cut strings. |
| `PYPHI-ACV-08` | `models/cuts.py:326-344, 395-398`, `jsonify.py:263` | `from_json(c.to_json())` raises `TypeError` (unexpected `cut_matrix`); `jsonify.loads(jsonify.dumps(c))` raises `KeyError` (unregistered class). | Overrides `CompleteGeneralKCut.from_json()` and registers both classes in `_loadable_models()`; lossless round-trip. |
| `PYPHI-ACV-09` | `models/cuts.py:400-428` | `Part((0,), (1,)) == None` and `== tuple` raise `AttributeError`; `Part` ordering with mixed `NodeLabels`/`None` raises `TypeError`, breaking `KPartition.normalize()`. | Guards `__eq__` with `isinstance(other, Part)` and restricts ordering to `(mechanism, purview)`. |
| `PYPHI-ACV-10` | `validate.py:165-167, 181-196` | `validate.coarse_grain()` accepts overlapping `((0, 1), (1,))`, `((0, 1), (1, 2))`, and empty `((0, 1), ())`; `validate.time_scale(True)` silently passes. | Rejects overlapping/empty groupings and `bool` time scales with `ValueError`. |
| `PYPHI-ACV-11` | `utils.py:360-415` | `all_are_equal([...])`, `all_are_identical((...))`, `all_minima([...])`, and `all_maxima(np.array(...))` all raise `TypeError: ... object is not an iterator`. | Calls `iter(seq)` at entry of `all_same` and `all_extrema`; all standard iterables work. |
| `PYPHI-ACV-12` | `compute/subsystem.py:311-314, 360-377, 435-442`, `compute/network.py:130-142` | `ConceptStyleSystem.concept()` raises `TypeError` on `directions`/`progress` (and defaults `purviews=False` -> `'bool' object is not iterable`); `sia_concept_style()` rejects `progress=False` from `sia()`/`major_complex()`. | Accepts `**kwargs` in `sia_concept_style()` and `directions=None, progress=False` with `None` purview defaults in `ConceptStyleSystem.concept()`. |

---

## 4. Additional Empirical Observations (Outside Pre-Registered 12)

During probe construction we also observed two additional PyPhi 4.0 defects worth tracking in follow-up upstream issues:
1. **`actual.py:285-291` (`Transition.state_probability`):** Indexes a subsystem-shaped `cause_repertoire` (length `len(subsystem.node_indices)`) with a tuple built over `enumerate(purview_state)` (length `network.size`), raising `IndexError: too many indices for array` on any proper-subset `Transition` when calling `probability(Direction.CAUSE, ...)` or `find_mip(Direction.CAUSE, ...)`.
2. **`compute/subsystem.py:200, 205` (`_ces`, `_sia_map_reduce`):** Passes `config.PARALLEL_CUT_EVALUATION` (which is a `Mapping` in PyPhi 4.0, not a `bool`) directly as `parallel=config.PARALLEL_CUT_EVALUATION`, making `bool(parallel)` truthy even when `PARALLEL=False` and triggering `MissingOptionalDependenciesError` when `pyphi[parallel]` is not installed.

---

## 5. Ranked Upstream PyPhi 4.0 PR Candidates

### Priority 1 — High Impact / Silent Data Corruption & Broken Core Flags
1. **PR Candidate 1 (`PYPHI-ACV-01` — `pyphi/tpm.py:697-705`):** Respect `config.VALIDATE_SUBSYSTEM_STATES = False` in `backward_tpm()` so `Subsystem` and `actual.Transition` work on unreachable `before_state`.
   ```diff
   -    if normalization == 0.0:
   -        raise exceptions.StateUnreachableError(current_state)
   -    backward_tpm = (
   -        forward_tpm * pr_current_state_given_only_background / normalization
   -    ).sum(axis=background_indices, keepdims=True)
   +    if normalization == 0.0:
   +        if config.VALIDATE_SUBSYSTEM_STATES:
   +            raise exceptions.StateUnreachableError(current_state)
   +        backward_tpm = (
   +            forward_tpm.tpm.mean(axis=background_indices, keepdims=True)
   +            if background_indices
   +            else forward_tpm.tpm.copy()
   +        )
   +    else:
   +        backward_tpm = (
   +            forward_tpm * pr_current_state_given_only_background / normalization
   +        ).sum(axis=background_indices, keepdims=True)
   ```
2. **PR Candidate 2 (`PYPHI-ACV-02` + `PYPHI-ACV-03` — `pyphi/actual.py:101-225`):** Fix silent full-network freezing on string `cause_indices` (`set(network.node_indices) - set(self.cause_indices)`) and persist `self.noise_background` through `apply_cut()`, `to_json()`, `__eq__`, and `__hash__`.
   ```diff
   -            external_indices = tuple(
   -                sorted(set(network.node_indices) - set(cause_indices))
   -            )
   +            external_indices = tuple(
   +                sorted(set(network.node_indices) - set(self.cause_indices))
   +            )
   +        self.noise_background = bool(noise_background)
   ```
3. **PR Candidate 3 (`PYPHI-ACV-06` + `PYPHI-ACV-07` + `PYPHI-ACV-08` + `PYPHI-ACV-09` — `pyphi/models/cuts.py` & `pyphi/jsonify.py`):** Bundle the four surgical cut-model fixes (`SystemPartition` directional `__eq__`/`__hash__`, `Cut.format()` -> `fmt.fmt_cut`, `CompleteGeneralKCut.from_json` + `_loadable_models`, and `Part` safe `__eq__` + label-independent ordering).

### Priority 2 — Unconditional API Crashes & Validator Soundness
4. **PR Candidate 4 (`PYPHI-ACV-11` — `pyphi/utils.py:361-415`):** Add `seq = iter(seq)` at the top of `all_same` and `all_extrema` so `all_are_equal`, `all_are_identical`, `all_minima`, and `all_maxima` accept lists, tuples, and NumPy arrays.
5. **PR Candidate 5 (`PYPHI-ACV-12` — `pyphi/compute/subsystem.py:360-377, 435-442`):** Accept `**kwargs` in `sia_concept_style()` and `directions=None, progress=False` (with `None` purview defaults) in `ConceptStyleSystem.concept()`.
6. **PR Candidate 6 (`PYPHI-ACV-10` — `pyphi/validate.py:165-167, 181-196`):** Reject overlapping/empty state groupings in `validate.coarse_grain()` and reject `bool` in `validate.time_scale()`.
7. **PR Candidate 7 (`PYPHI-ACV-04` + `PYPHI-ACV-05` — `pyphi/actual.py:393-432, 791-794`):** Guard empty `mechanism` in `Transition.find_mip()` and use `itertools.zip_longest` in `nice_true_ces()`.
