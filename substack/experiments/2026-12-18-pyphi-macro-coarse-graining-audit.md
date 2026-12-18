# Five Real Bugs Hiding in PyPhi 4.0 That Only Show Up When You Run Real Experiments

When you use Integrated Information Theory (IIT 4.0) to study multi-node coordination, you spend most of your time on the core solver: building a transition table, calling `new_big_phi.sia`, and reading off a number. That hot path is well exercised.

The rest of the library — coarse-graining a four-node group into two departments, temporarily switching a config setting, saving results to disk, or inspecting partitions — gets far less traffic. So we ran a pre-registered engineering audit of PyPhi 4.0 (`b78d0e342`) across five under-tested surfaces, with two controls and six falsifiable hypotheses (`org_frontier/studies/pyphi_macro_coarse_graining_audit/`).

Both controls passed (24/24 baseline IIT-4.0 evaluations deterministic to `0.0`, and all 77 installed PyPhi files untouched). Five of our six hypotheses were supported, and one was cleanly falsified.

## 1. Coarse-graining breaks the moment you hand it to IIT 4.0

If you group a 4-node organizational network (`Org4_Block2x2`) into two 2-node departments using `CoarseGrain` or `Blackbox`, the pure mapping helpers work fine: the macro transition table has the right shape and every row sums to 1.

The moment you build a `MacroSubsystem` and pass it to `new_big_phi.sia`, PyPhi crashes inside `Subsystem._cause_repertoire` (`pyphi/subsystem.py:350`) with a NumPy broadcast error: `shape (2,2,1,1) doesn't match the broadcast shape (2,2,2,2)`. Meanwhile, the three higher-level macro functions — `coarse_graining`, `emergence`, and `phi_by_grain` — still call legacy IIT-3.0 `compute.phi`, which crashes with `MissingOptionalDependenciesError` asking for `pyphi[parallel]` even on a 3-node network. Four of five high-level `pyphi.macro` entry points failed.

## 2. A one-line config override writes to disk 44 times and runs 145× slower

In PyPhi 4.0, wrapping a single setting in `with pyphi.config.override(PRECISION=6): pass` looks harmless. Under the hood, exiting that block calls `load_dict` on a full snapshot of all 43 config options, and every single option triggers an atomic YAML write to disk.

Across 20 measured runs, a single 1-key `config.override` triggered **44.0 disk writes**, emitted **1 spurious warning** about `DISTINCTION_PHI_NORMALIZATION` (which was never touched), and took **124.12 ms** — compared to **0.857 ms** when the disk write is turned off (a **144.75×** slowdown). Worse, `config.load_dict` is not atomic: passing one valid option and one invalid option raises `ConfigurationError` after leaving the valid option mutated. And running `config.override` concurrently in two threads permanently corrupted `pyphi.config.PRECISION` from `13` to `11` after both blocks exited.

## 3. `maximal_complex` swaps return types and swallows unreachable states

On a disconnected 3-node network with zero integration, `new_big_phi.maximal_complex` does not return a `SystemIrreducibilityAnalysis` with `phi = 0`. It returns a `NullPhiStructure` — a different class entirely that has no `.node_indices` and no `.subsystem`. Calling it on an unreachable state (`(0, 0, 0)` in `Triad_Unreachable`) silently returns `NullPhiStructure` instead of raising `StateUnreachableError`. And comparing it to legacy `compute.network.major_complex` diverged on all 10 tested canonical states.

## 4. Six of ten core objects fail serialization

Testing `pickle` and `pyphi.jsonify` across 10 core objects exposed six failures:
- `NullPhiStructure` crashes `jsonify.dumps` with `KeyError: '_ties'` (`pyphi/new_big_phi/__init__.py:164`).
- `PhiStructure` crashes `jsonify.dumps` with `TypeError: 'AnalyticalRelations' object is not iterable` (`pyphi/relations.py:263`) and fails equality after `pickle.loads(pickle.dumps(...))`.
- `CoarseGrain` and `Blackbox` silently serialize to `"{}"` under `jsonify.dumps`, dropping all data.
- `Bipartition` drops its `node_labels` on `jsonify` round-trip, and `StateUnreachableError` comes back as a plain dictionary.

## 5. Partition classes violate their own contracts

Six of seven partition probes reproduced concrete bugs in `pyphi/models/cuts.py`: `Bipartition` documents `part0` and `part1` attributes that do not exist, duplicates its parent's `__slots__`, and accepts 1 or 3 parts without error until `.to_json()` crashes with `IndexError`. `KPartition.purview` returns sorted indices while `KPartition.mechanism` does not, and `KPartition.__eq__` depends on part order unless you remember to call `.normalize()`.

## What did *not* break (H6 falsified)

We also swept small perturbations (`eps` from `0` to `1e-5`) comparing `PRECISION = 13` against `PRECISION = 6` on balanced weak-edge and symmetric near-deterministic networks (64 runs). Every single run matched to `0.000000` bits with zero partition flips. Unlike asymmetric zero-vs-`1e-6` veto edges where `PRECISION = 6` flips the winning cut, balanced `0.5 ± eps` perturbations do not trip the rounding boundary.

## Why this matters

Every one of these five bugs has a small, clean upstream fix with an exact file, line number, and 5-line reproducer in `org_frontier/studies/pyphi_macro_coarse_graining_audit/results/pyphi_audit.json`. Running real scientific workloads is the fastest way to find the rough edges that unit tests and static code review miss.
