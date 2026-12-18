# Auditing PyPhi 4.0's Actual Causation, Cut Models, Validators, and Utilities: 12 Reproducible Defects and Reversible Fixes

*Published 2026-12-18 · Study: [`studies/pyphi_actual_causation_big_phi_cut_audit/`](../../studies/pyphi_actual_causation_big_phi_cut_audit/)*

Running Integrated Information Theory (IIT 4.0) experiments at scale in `algorithmacy-lab` keeps exposing real bugs in PyPhi 4.0 (`b78d0e342`) that standard unit tests miss. Following our standing rule to log and verify every PyPhi issue we encounter, we audited seven previously lightly inspected modules: `tpm.py`, `actual.py`, `models/cuts.py`, `validate.py`, `utils.py`, `compute/subsystem.py`, and `compute/network.py`.

Before running a single test, we pre-registered **12 defects** (`PYPHI-ACV-01` through `PYPHI-ACV-12`), **6 hypotheses (`H1–H6`)**, and **3 controls (`C1–C3`)**. We then wrote 48 empirical probes and 12 reversible in-memory context-manager patches—never touching a single byte of `site-packages/pyphi/` on disk.

## Headline Result

- **12/12 defects reproduced** deterministically across **48/48** baseline probes.
- **48/48 probes fixed** both individually and simultaneously under `all_patches()`.
- **All 3 controls passed:** `0/77` PyPhi `.py` files modified on disk (`C1`), `12/12` individual plus combined clean teardowns (`C2`), and **46/46** canonical IIT 4.0 `new_big_phi.sia()` network-state pairs invariant with `max |ΔΦ| = 0.000000` bits (`C3`).
- **All 6 hypotheses (`H1–H6`) supported** in `18.339 s`.

## The Most Consequential Bugs

1. **`backward_tpm()` ignores `VALIDATE_SUBSYSTEM_STATES = False` (`tpm.py:698-699`).** Even when a caller—including PyPhi's own `actual.Transition.__init__`—explicitly disables state validation so an unreachable `before_state` can be analyzed, `backward_tpm()` still raises `StateUnreachableError`. Falling back to uniform background marginalization when `VALIDATE_SUBSYSTEM_STATES` is `False` restores both `Subsystem` and `Transition` while keeping strict validation intact when `True`.
2. **String node labels silently freeze the entire network in `actual.Transition` (`actual.py:128`).** `Transition.__init__` coerces `cause_indices` from labels like `("A", "B")` to `(0, 1)`, then subtracts the *raw* string argument from `set(network.node_indices)`. Every node is silently frozen as background, collapsing a `0.925999`-bit actual effect ratio to `0.000000` bits with no warning.
3. **`noise_background=True` is silently dropped by `Transition.apply_cut()` and JSON serialization (`actual.py:101-225`).** `Transition` never stores `self.noise_background`, so every cut transition reverts to frozen background (`external_indices` jumps from `()` to `(2,)`), JSON round-trip loses it, and `==` treats frozen and noised transitions as equal.
4. **Cut-model invariants and serialization breaks (`models/cuts.py`, `jsonify.py`).** `SystemPartition` ignores `direction` in `__eq__` and `__hash__` (collapsing `CAUSE` and `EFFECT` partitions in sets and dicts); `Cut.format()` calls `fmt_part` and crashes unconditionally; `CompleteGeneralKCut` and `CompleteGeneralSetPartition` fail both `from_json()` (`TypeError`) and `jsonify.loads()` (`KeyError`); and `Part` crashes on `== None` and on ordering mixed `NodeLabels`/`None`.
5. **Validators, utilities, and concept-style Big-Phi (`validate.py`, `utils.py`, `compute/subsystem.py`).** `validate.coarse_grain()` accepts overlapping and empty state groupings; `validate.time_scale(True)` accepts a boolean; `utils.all_are_equal`, `all_minima`, and `all_maxima` crash on plain Python lists, tuples, and NumPy arrays; and `sia_concept_style()` / `ConceptStyleSystem.concept()` crash unconditionally with `TypeError`.

## Next Steps

Every fix in `patches.py` is minimal, self-contained, and verified not to shift canonical IIT 4.0 `sia()` by even `1e-16` bits across 46 canonical network-state pairs. The ranked PR candidates in `FINDINGS.md` give exact `file:line` locations and diffs ready for upstream PyPhi 4.0 issues and pull requests.
