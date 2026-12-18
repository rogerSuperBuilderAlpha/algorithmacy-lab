# Pre-Registered Hypotheses: PyPhi 4.0 Invariant, Correctness, and Performance Audit

- **Study path:** `org_frontier/studies/pyphi_4_0_invariant_audit/`
- **Branch:** `study/dec17-pyphi-4-0-invariant-audit`
- **Date locked:** 2026-12-17
- **Target PyPhi build:** Exact IIT-4.0 PyPhi pinned at commit `b78d0e342` (`Fix bugs in test_tpm.py and tpm.simulate()`) running on Python 3.13.5 (`/workspace/obgs-venv/bin/python`) with a one-file stub `graphillion.py` (raising `RuntimeError` if `setset` is ever instantiated).
- **Random seed:** `20261217` (fixed, deterministic benchmark generation).
- **Parallelism cap:** `--jobs 2`.

## Motivation

During our December 17, 2026 Wave 1 exact IIT-4.0 empirical sweeps across organizational triads and higher-order coordination forms, we encountered recurring correctness bugs, symmetry-breaking artifacts, API inconsistencies, and performance bottlenecks inside PyPhi 4.0 (`b78d0e342`) that unit-test-only inspection or coding agents without empirical sweeps would miss. This study pre-registers a systematic, reproducible empirical audit across a diverse benchmark suite of 3-, 4-, and 5-node organizational transition probability matrices (TPMs), both deterministic and stochastic, to measure exact prevalence, severity, minimal reproducers (<=15 lines), and verified upstream patch candidates for 8 distinct issues (7 Wave 1 candidates plus 1 newly identified `NullSystemIrreducibilityAnalysis._repr_columns` crash).

## Benchmark Suite (Pre-Registered)

All TPMs are generated deterministically from closed-form organizational rules or `numpy.random.default_rng(20261217)`:

1. **Suite A — Canonical Organizational Triads & Motifs (`n = 3`):**
   - **A1 (Deterministic, 12 forms):** Conjunctive Triad (`AND`), Disjunctive Triad (`OR`), Parity Triad (`XOR`), `XNOR` Triad, Asymmetric Veto (`W & ~C`), Pure 3-Cycle, 3-Node Majority (`111q2`), Weighted Quorum `211q2`, Reducible Feedforward Chain (`A->B->C`), Disconnected Dyad+Isolate, Single-Source Broadcast Hub, All-Zero Constant (triggers `NO_CAUSE`/`NO_EFFECT`).
   - **A2 (Stochastic, 10 forms, `eps = 0.01`):** Noisy `AND`, `OR`, `XOR`, `XNOR`, Asymmetric Veto, Majority, `211q2`, Graded Directive `AND(a=0.25)`, Graded Directive `XOR(a=0.90)`, and Noisy 3-Cycle.
2. **Suite B — Random 3-Node Boolean TPMs (`n = 3`, seed `20261217`):**
   - **B1 (Deterministic, 60 forms):** Random 3-node deterministic Boolean TPMs (uniformly sampled truth tables).
   - **B2 (Stochastic, 30 forms, `eps = 0.05`):** Random 3-node strongly-connected Boolean TPMs with symmetric bit-flip noise `eps = 0.05`.
3. **Suite C — 4-Node Organizational & Weighted-Quorum TPMs (`n = 4`):**
   - **C1 (Deterministic, 8 forms):** 4-node Conjunctive Hub, 4-node Parity Hub, 4-node Ring, `2111q2` weighted quorum, `2211q2` tied-leader quorum, `2111q3`, Reducible 4-node Feedforward Chain, and a 4-node Strongly-Connected Zero-TV Directional-Cut Dyad.
   - **C2 (Stochastic, 6 forms, `eps = 0.05`):** Noisy `2111q2`, Noisy `2211q2`, Noisy Conjunctive Hub, Noisy Parity Hub, Noisy Ring, and 1 random strongly-connected 4-node noisy TPM.
4. **Suite D — 5-Node Organizational & Strongly-Connected Dyad Benchmark (`n = 5`, deterministic, 6 forms):**
   - 5-node Conjunctive Hub, 5-node Ring, 5-node `2211q2` star-weighted quorum (`S` + 4 parties), 5-node Strongly-Connected Zero-TV Directional-Cut Dyad (exact Audit 7b benchmark), and 2 random strongly-connected 5-node Boolean TPMs (seed `20261217`).

## Pre-Registered Hypotheses & Pass/Fail Criteria

### H1 (Audit 1): Dead-code `if partitions == "GENERAL":` (`pyphi/new_big_phi/__init__.py:350-360`)
- **H1a:** Inside `sia()`, line 352 checks `if partitions == "GENERAL":` inside `if partitions is None:`, so `is_disconnecting_partition` is never applied. Because the unfiltered `GENERAL` generator emits the all-zeros no-op cut, calling `sia(sub, partition_scheme="GENERAL")` returns a false zero (`phi == 0.0`) on **100%** of truly irreducible (`Phi_true > 0`) states tested across Suite A1 (`n = 3`) and Suite C1 (`n = 4`).
- **H1b:** On strongly connected `n = 3, 4, 5` subsystems, the dead-code branch leaks non-disconnecting partitions (`>=3` at `n = 3`, `>=100` at `n = 4`, `>=4,000` at `n = 5`), and replacing `if partitions == "GENERAL":` with `if partition_scheme == "GENERAL":` eliminates **100%** of false zeros on all tested irreducible states.

### H2 (Audit 2): Negative `sia.phi` node-relabeling symmetry breaking (`pyphi/new_big_phi/__init__.py:381-394`, `:115`)
- **H2a:** Because `MapReduce(..., shortcircuit_func=utils.is_falsy)` stops at the first partition with `phi <= 0` in node-index order, testing all `3! = 6` permutations on Suite A2 + B2 (`n = 3` stochastic) and all `4! = 24` permutations on Suite C2 (`n = 4` stochastic) will reveal permutation-invariance violations (`max_perm_phi - min_perm_phi > 1e-9`) on **>=50%** of all negative-`phi` `(form, state)` pairs.
- **H2b:** Evaluating all partitions without falsy short-circuiting on negative `phi` restores exact permutation invariance (`spread <= 1e-12`) on **100%** of tested `(form, state)` pairs.

### H3 (Audit 3): `maximal_complex()` return-type mismatch & silent tie-breaking (`pyphi/new_big_phi/__init__.py:578-582`)
- **H3a:** On **100%** of reducible states where `irreducible_complexes()` is empty, `maximal_complex()` returns `NullPhiStructure` instead of `NullSystemIrreducibilityAnalysis`, causing `mc.node_indices` to raise `AttributeError`.
- **H3b:** Across all `3! = 6` node permutations of Suite A1 + B1 (`n = 3` deterministic, 72 forms), `maximal_complex()` changes the physical node set of the returned complex (mapped back via inverse permutation) on **>=10%** of forms, and changes even the **cardinality** (`len(node_indices)`) on canonical tied forms (including Conjunctive Triad `AND`).

### H4 (Audit 4): Silent state-tie `Phi` ambiguity in `sia()` (`pyphi/new_big_phi/__init__.py:369-370`, `:48-61`)
- **H4a:** Across Suite A1 + B1 (`n = 3` deterministic, 72 forms x 8 states = 576 state evaluations), tied maximal intrinsic-information `(cause, effect)` states occur on **>=50%** of forms, and different tied `(cause, effect)` states yield distinct `sia.phi` values (`spread > 1e-9`) on **>=10%** of forms.
- **H4b:** On **>=3%** of Suite A1 + B1 forms, different tied `(cause, effect)` states flip the binary irreducibility verdict (`Phi > 0` vs `Phi <= 0`) with zero warning emitted by PyPhi.

### H5 (Audit 5): `GeneralKCut` / `GeneralSetPartition.cut_matrix(self, n)` ergonomics (`pyphi/models/cuts.py:301-305`)
- **H5a:** Calling `cut.cut_matrix()` without `n` raises `TypeError` on 100% of `GeneralKCut` and `GeneralSetPartition` instances despite `self.node_indices` being stored on the object, and passing `n <= max(self.node_indices)` raises `IndexError`. Defaulting `n=None` to `max(self.node_indices) + 1` (or `len(self.node_indices)` if empty) preserves 100% backward compatibility with explicit `n`.

### H6 (Audit 6): Eager `from graphillion import setset` blocking Python 3.13 (`pyphi/combinatorics.py:9`, `pyphi/relations.py:9`)
- **H6a:** Static AST scan of the entire `pyphi` package finds `graphillion` imported at module top level in exactly two files (`pyphi/combinatorics.py` and `pyphi/relations.py`), and runtime instrumentation confirms `graphillion.setset` is invoked **0 times** across all `new_big_phi.sia()` and `new_big_phi.maximal_complex()` evaluations in Suites A–D.

### H7 (Audit 7): Performance bottlenecks (`pyphi/new_big_phi/__init__.py:372-392`, `:410-411`)
- **H7a (Cache clearing across tied `system_state`s):** Disabling `CLEAR_SUBSYSTEM_CACHES_AFTER_COMPUTING_SIA` when evaluating multiple tied `system_state`s on the same subsystem achieves **>=1.15x** wall-clock speedup on tied-state sweeps across `n = 3, 4` forms with `max |Delta Phi| == 0.0`.
- **H7b (Zero-TV directional-cut ordering/short-circuit):** On strongly-connected `n = 4, 5` forms with an exact zero-TV directional cut (`min_dircut_tv == 0.0`), evaluating zero-TV directional cuts first yields **>=5.0x** wall-clock speedup at `n = 5` with **0** false zeros across all irreducible forms in Suites A–D.

### H8 (Audit 8 — Newly Identified): `NullSystemIrreducibilityAnalysis._repr_columns()` crashes (`pyphi/new_big_phi/__init__.py:179-191`)
- **H8a:** Calling `repr()` or `str()` on `NullPhiStructure()` (returned by `maximal_complex()` on reducible states) or `NullSystemIrreducibilityAnalysis()` with `node_labels=None` raises `AttributeError` on **100%** of instances.
- **H8b:** Calling `repr()` or `str()` on any `NullSystemIrreducibilityAnalysis` returned by `sia()` with `NO_CAUSE` or `NO_EFFECT` (`system_state is not None`) raises `ValueError` in `fmt.align_columns` on **100%** of instances due to `columns.append(self.system_state._repr_columns())` instead of `columns.extend(...)`.

## Planned Artifacts

- `org_frontier/studies/pyphi_4_0_invariant_audit/hypotheses.md` (this file, Commit 1)
- `org_frontier/studies/pyphi_4_0_invariant_audit/study.py` (reproducible audit harness with `--quick` and `--jobs 2`)
- `org_frontier/studies/pyphi_4_0_invariant_audit/results/audit_summary.json`
- `org_frontier/studies/pyphi_4_0_invariant_audit/results/upstream_pr_candidates.json`
- `org_frontier/studies/pyphi_4_0_invariant_audit/results/audit_details.csv`
- `org_frontier/studies/pyphi_4_0_invariant_audit/FINDINGS.md`
- `org_frontier/studies/pyphi_4_0_invariant_audit/README.md`
- `org_frontier/studies/pyphi_4_0_invariant_audit/BACKLOG.md`
- `substack/experiments/2026-12-17-pyphi-4-0-invariant-audit.md`
- `substack/experiments/README.md` (index update)
- `ci/reproduce.json` (final separate commit after PR is open)
