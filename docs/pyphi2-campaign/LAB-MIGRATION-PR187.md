# Lab Migration Notes for PyPhi PR #186 and PR #187

## Current pin: upstream main 00b5adaf4 (December 31, 2026)

`requirements-pyphi2.txt` now pins `wmayner/pyphi` `main` at `00b5adaf4f7520ea19333448cc9076f7f73bf366` (`2.0.0rc5.dev1415+g00b5adaf4`), fifteen commits after `4abcfc99e`. `requirements.txt` remains on `feature/iit-4.0` at `b78d0e342d37175cbd55cf35a6d52ae035b4c50f`.

These commits complete the tables of old and new names in PyPhi's migration guide. Accessing a removed name now gives an ordinary `AttributeError`, and setting an unknown configuration option raises `ConfigurationError`. The examples `pqr_substrate` and `pqr_system` were removed. Their replacements are `pyphi.examples.basic_substrate` and `pyphi.examples.basic_system`. No lab code uses the removed example names.

PyPhi removed its MCP server (`pyphi.mcp`, the `pyphi-mcp` command, and the `mcp` extra) and now includes an agent skill in `pyphi/.agents/skills/pyphi`. The audit `pyphi2_pr187_interfaces_cache_upper_bound_audit` still runs the MCP check on older commits that provide the server. On the current pin, it records the skipped server check and computes the direct Python values. Its archived results are unchanged.

The published controls were recomputed on `00b5adaf4`, and every printed figure matches `4abcfc99e`. The twelve studies that enforce a specific commit accept `404a74b81`, `4abcfc99e`, and `00b5adaf4`. New runs record the installed commit when saving provenance. The controls and CI accept both the nine-character and eight-character suffixes of the current commit.

## Merged into upstream main (December 31, 2026)

On December 31, 2026, at 1:52 PM ET, Will Mayner merged [PyPhi #185](https://github.com/wmayner/pyphi/pull/185), [#186](https://github.com/wmayner/pyphi/pull/186), and [#187](https://github.com/wmayner/pyphi/pull/187) into upstream `main`, at `4abcfc99e42f031baabc8cd5a02ba70f744b9402` (`2.0.0rc5.dev1400+g4abcfc99e`).

Roger Hunt's upstream changes [#190](https://github.com/wmayner/pyphi/pull/190), [#191](https://github.com/wmayner/pyphi/pull/191), [#192](https://github.com/wmayner/pyphi/pull/192), and [#193](https://github.com/wmayner/pyphi/pull/193) landed on `main` through #187. The same merge includes his input-validation fixes, prepared for #187 to replace [#189](https://github.com/wmayner/pyphi/pull/189), with the additional macro-level validation and further checks added by Will Mayner. The lab's `requirements-pyphi2.txt` pinned this commit for new studies after that merge. `requirements.txt` remains on `feature/iit-4.0` at `b78d0e342d37175cbd55cf35a6d52ae035b4c50f` for archived reproduction.

`pyphi.analyze(substrate, state)` takes a `Substrate` and the current state of every unit. Configuration is flat: use `pyphi.config.iit_version`, `pyphi.config.progress_bars`, and `pyphi.config.parallel`. The presets `pyphi.iit4_2023` and `pyphi.iit4_2026` still work with `pyphi.config.override`.

```python
import pyphi

analysis = pyphi.analyze(substrate, state, formalism="IIT_4_0_2023")

with pyphi.config.override(**pyphi.iit4_2026, progress_bars=False):
    analysis_2026 = pyphi.analyze(substrate, state)
```

The earlier notes below record the behavior observed before these pull requests merged. The classifier shim in `org_frontier/pyphi2/legacy_api.py` maps the PyPhi 1.x names `PROGRESS_BARS` and `PARALLEL` to `progress_bars` and `parallel`. The shared classifier modules themselves remain unchanged for archived reproduction. Continue to gate `big_phi` on `phi_s > 0` or use `maximal_complex()`, because #186 changed the choice among tied system states when `phi_s` is zero.

The published PyPhi 2.0 controls were recomputed on `4abcfc99e` and every printed figure matches the previous pin `bffcf18e`. The classifier instrument validation also passes.

Twelve studies enforce a specific PyPhi commit before running. They now accept both the original #187 commit `404a74b81` and the merged main commit `4abcfc99e`. Studies that previously wrote the #187 commit into every result now record the merged main commit when they run on it. Committed results from earlier runs retain their original version records.

The local source checkout reports `2.0.0rc5.dev1400+g4abcfc99e`, while a direct Git install with pip reports `2.0.0rc5.dev1400+g4abcfc99`. Both strings identify the same pinned commit, and the controls accept both.

## Earlier migration history

Updated: Tuesday, December 29, 2026, 9:45 AM ET

## Scope

Will Mayner opened two stacked pull requests at 8:32 AM ET on December 29, 2026 on top of PR #185 (20f48af6):

1. PR #186 (review/symmetry-and-results, eb33c10db4eb324d992b25b86bb7db3ebbdd2b6f): adds symmetry-reduced search across candidate systems, mechanisms, and tied states; refines near-zero phi rounding and exact weighted-input sums; chooses the tied system state with the largest big_phi when phi_s is 0 (commit 3f3b7ec59); defines SUM_SMALL_PHI by absolute difference (fac591b1a); and clamps only sensory units in PerceptualSystem.perceptions (86f1d4d98).
2. PR #187 (review/option-names, 835146d01cceaebc86b60bfacade6328be34b1e4): stacks on PR #185 and PR #186, flattens pyphi.config by removing all group prefixes (such as config.iit., config.numerics., and config.infrastructure.), and renames 11 configuration options.

## Option Renames in PR #187

All dotted paths (such as "iit.relation_computation") raise ConfigurationError on PR #187, and grouped attribute access (such as pyphi.config.iit.precision) raises AttributeError. The 11 renamed options are:

- formalism -> iit_version
- mip_tie_resolution -> mechanism_partition_tie_resolution
- sia_tie_resolution -> system_partition_tie_resolution
- state_tie_resolution -> purview_state_tie_resolution
- shortcircuit_sia -> shortcircuit_partitions
- alpha_measure -> actual_causation_measure
- ac_partition_scheme -> actual_causation_partition_scheme
- ac_partitioned_repertoire_scheme -> actual_causation_partitioned_repertoire_scheme
- parallel_partition_evaluation -> parallel_system_partition_evaluation
- memory_ceiling_percentage -> maximum_cache_memory_percentage
- memory_ceiling_bytes -> maximum_cache_memory_bytes
- Parallel level name "partitions" -> "system_partitions"

Presets still unpack directly into pyphi.config.override(**pyphi.iit4_2026, progress_bars=False) with no changes.

## Audit of Algorithmacy-Lab Scripts

Scanning all 146 pyphi2_* study scripts (25 in algorithmacy-lab/org_frontier/studies and 121 staged in /tmp/pyphi-campaign-scratch/lab-pending) plus /workspace/phi-lab found zero breakages in any PyPhi 2.0 script (0/146). Every pyphi2_* study uses preset unpacking in pyphi.config.override and remains compatible with PR #187. Only one legacy PyPhi 1.x script references an old name: algorithmacy-lab/org_frontier/studies/hierarchical_federation_n5/study.py at line 596 reads pyphi.config.SHORTCIRCUIT_SIA.

Six representative pyphi2_* studies (three from the repository and three staged robustness studies) ran end to end under PR #187 with exit code 0.

## Behavioral Change Relevant to Lab Results

Commit 3f3b7ec59 in PR #186 changes unguarded pyphi.analyze() output when phi_s is 0 and multiple system states tie. When Study 141 (pyphi2_robustness_adv_nonbinary_triad_full_structure_n3) ran on PR #187, the one-way ternary triad (where phi_s = 0) rose from mean_big_phi = 2.364383 and mean_rel = 1.000 on PR #185 to mean_big_phi = 2.579327 and mean_rel = 1.333333 on PR #187, under both IIT_4_0_2026 and IIT_4_0_2023. The reciprocal ternary triad (phi_s > 0) was bit-for-bit unchanged at mean_big_phi = 1.911. This reinforces Lab Methods Rule 1: never report unguarded whole-system big_phi when phi_s is 0, and always gate on phi_s > 0 or maximal_complex().

## Verification and Symmetry Speedup Summary

Across 611 differential checks comparing PR #187 against PR #185 (exp_224 through exp_229: 54 symmetric and near-symmetric cases, 465 random binary, mixed-arity, and AC 2019 cases, 81 symmetry-torture cases including mixed-arity (3,2,3,2), tiny symmetry-breaking perturbations from 1e-16 to 1e-8, background-conditioned subsystems, and 50 random circulant networks, plus 11 large-ring and near-zero checks), PR #187 matched PR #185 with zero numerical discrepancies. Full pytest on PR #187 passed (11,871 passed, 8 skipped, 27 deselected, 0 failed) and ruff check pyphi/ passed cleanly.

Measured symmetry speedups on PR #187 over PR #185:
- K_5 clique full analyze(): 0.57 s vs 2.23 s (3.92x faster, 5,165,498 relations)
- n=6 symmetric Ising ring maximal_complex(): 0.086 s vs 0.395 s (4.62x faster)
- n=7 symmetric Ising ring full analyze(): 0.123 s vs 0.378 s (3.08x faster, 1,806,253 relations)
- n=8 symmetric Ising ring full analyze(): 0.157 s vs 0.350 s (2.23x to 2.41x faster)
- n=8, n=9, n=10 symmetric Ising ring maximal_complex(): 4.51x, 10.13x, and 14.86x faster (n=10 in 0.296 s vs 4.590 s)

## Update for Latest Heads b80441dfc (#186) and 404a74b81 (#187) (10:36 AM ET)

1. IIT 3.0 symmetry repair (commit b80441dfc, merged into #187 as 404a74b81): "Analyze every system by itself under IIT 3.0" disables symmetry reuse across candidate systems under IIT 3.0 because equal-size purview ties depend on unit order (3 of 1,480 random symmetric n=3 networks differed). None of our algorithmacy-lab studies or tie findings (PW-02, PW-04, PW-11, #162, #164) use IIT 3.0, so there is zero overlap and zero lab impact.
2. Resolution of #162, #164, and PW-04: on PR #187 (404a74b81), Issue #162 (2-XOR state relabeling), Issue #164 (both Example 1 tied cause states and Example 2 unused-connection purview eligibility), and PW-04 (binary state relabeling at phi_s = 0) are all resolved for pyphi.analyze(). Per commit 3f3b7ec59, system.sia() alone still does not compare big_phi when phi_s is 0.
3. Preset unpacking caution discovered during PW-12 rebase: because PR #187 flattens preset dictionaries (such as pyphi.iit4_2026), passing a key that already appears in the preset alongside unpacked kwargs (pyphi.config.override(**pyphi.iit4_2026, mip_search="EXACT")) raises TypeError for duplicate keyword argument. Use positional preset form instead: pyphi.config.override(pyphi.iit4_2026, mip_search="EXACT"). None of the 146 existing pyphi2_* lab studies hit this (they only add progress_bars=False), and all 20 of 20 runnable repo pyphi2_* studies completed under PR #187 with exit code 0 (4 long-running studies hit the 180 s smoke timeout).
4. Expanded PR #187 oracle and scaling verification (exp_231 and exp_233): 6,000 independent brute-force IIT 4.0 phi_s oracle checks across n=3..5 binary and (3,2,2) mixed-arity substrates (0 failures, max error 4.51e-16), 210 UPPER_BOUND vs EXACT checks for n=4..10 (0 violations, 210/210 exact), 100 ANALYTICAL vs CONCRETE relations checks (0 failures, max error 1.70e-16), and FactoredTPM.from_factors + UPPER_BOUND at n=50 in 0.768 s and 2.67 MB (1.47x faster than PR #185).


## Round 23 Verification of Under-Tested Areas on PR #187 (404a74b81) (1:55 PM ET)

Upstream remained unchanged at `main` (`bffcf18e`), PR #185 (`20f48af6`), PR #186 (`b80441dfc`), and PR #187 (`404a74b81`). Four under-tested areas were verified with independent calculations and differential checks (committed as `org_frontier/studies/pyphi2_pr187_under_tested_audit/`):

1. **IIT 3.0 on symmetric networks after `b80441dfc` (`exp_236`):** Tested 132 reachable symmetric `n=3, 4` networks (100 circulant Ising `n=3`, 12 reachable symmetric deterministic Boolean `n=3`, 20 circulant Ising `n=4`). PR #187 matched an independent direct per-subset `System(...).sia()` sweep with **0 / 132** mismatches and matched PR #185 (`20f48af6`) with **0 / 132** diffs (`max = 1.11e-15`).
2. **IIT 3.0 `ces_measure="SUM_SMALL_PHI"` open question in #186 (`fac591b1a`, `exp_236` + `exp_239`):**
   - Verified PR #187 against direct `min_cut |sum_phi_unpart - sum_phi_part|` across 179 reachable `n=2, 3` networks (`0 / 179` mismatches, `max = 2.22e-16`) and 154 additional `n=3` networks in the full cut-enumeration audit (`0 / 154` mismatches).
   - Reducibility safety: **0 / 20** feedforward DAG and disconnected `n=3` networks were made positive by `abs()`.
   - Complex-status flips vs PR #185: **5 / 179** (all deterministic, 0 / 100 stochastic), including Will's 2-unit `A = A OR B, B = A XOR B` in state `(1, 1)` (`-0.083333 -> +0.083333`, `bool(sia): False -> True`).
   - Partition-choice audit (`104` deterministic + `50` stochastic `n=3` networks): **19 / 104** deterministic networks (0 / 50 stochastic) had at least one negative-diff cut, and all 19 had both negative-diff and positive-diff cuts. On **11 / 19**, `min_cut |Delta|` selected a different MIP than signed `min_cut Delta` — notably preserving `Phi = 0` reducibility when a zero-diff cut coexisted with a negative-diff cut (e.g., `det_17`: `0.0` vs `-0.095696`; `det_35`: `0.0` vs `-0.125`).
3. **Actual Causation 2019 (`exp_238` + non-binary oracle):**
   - PR #187 vs PR #185 across 60 random `n=3, 4` full AC 2019 accounts: **0 / 60** diffs (`max = 0.0`).
   - Unit-permutation invariance (50 `n=3` accounts, `max_err = 1.78e-15`) and binary state-relabeling invariance (50 `n=3` accounts, `max_err = 8.88e-16`): **0 failures**.
   - Independent zero-PyPhi Albantakis et al. (2019) PMI brute-force oracle: **0 / 2,940** mismatches on stochastic `n=3` (`max_err = 1.11e-15`), **0 / 1,960** mismatches on deterministic `n=3` (`max_err = 3.61e-16`), and **0 / 180** mismatches on non-binary `(3, 2)` `FactoredTPM` transitions (`max_err = 6.11e-16`).
4. **Serialization / saving and loading (`exp_237` + `exp_239`):**
   - **28 / 28** distinct PyPhi 2.0 object types (including `Substrate`, `System`, `Analysis` across `iit4_2026`/`iit4_2023`/mixed-arity/tied/null/concrete, `SIA`, `NullSIA`, `CES`, `ResolvedDistinctions`, `AnalyticalRelations`, `ConcreteRelations`, `Complex`, IIT 3.0 `SIA`/`Complex`, binary & non-binary AC 2019 `Transition`/`Account`, `MacroUnit`/`MacroSystem`/`Macro_Analysis`, and PR #187 flattened `Settings`) passed full round-trips across `pyphi.serialize.dumps/loads`, `.json.gz` `save/load`, and `pickle`.
   - Malformed payloads (**4 / 4**) and PR #185 `ConfigSnapshot` cross-version loads cleanly raised `ValueError` with no silent corruption.
   - No new upstream bugs were found on PR #187 (`404a74b81`).


## Round 24 Verification: Macro, `n=6` Relations, and Non-Binary IIT 3.0 (2:15 PM ET)

Committed as `org_frontier/studies/pyphi2_pr187_macro_rel6_nonbin_iit3_audit/`:

1. **Macro analysis under PR #187's flattened options (`exp_240`):**
   - Independent coarse-graining TPM oracle on 10 random `n=4 -> n=2` macro systems: **0 / 10** mismatches (`max_err = 3.33e-16`).
   - `pyphi.macro.complexes` across 4 `n=3, 4` symmetric and random substrates: bit-for-bit identical between PR #187 and PR #185.
   - Impossible micro-state history at `update_grain=2` cleanly raises `TransitionUnreachableError`, and depth-2 `is_intrinsic_unit` evaluates recursively without error.
2. **`IIT_4_0_2026` relations at `n=6` (`exp_241`):**
   - `ANALYTICAL` vs `CONCRETE` across 5 tractable `n=6` networks (up to 1,646 relations): **0 / 5** mismatches (`max_err = 0.0`).
   - `ANALYTICAL` vs an independent zero-PyPhi brute-force IIT 4.0 relation oracle across all 5 tractable `n=6` networks (2,953 total relations): **0 / 5** mismatches (`max_err = 4.90e-13`).
   - `ANALYTICAL` scaled cleanly to 167,206, 2,129,240, and 139,162,999 relations on dense `n=6` networks in 3.77 s total.
3. **Non-binary IIT 3.0 (`exp_242`):**
   - Tested 20 mixed-arity `(3, 2)` and `(3, 2, 2)` `FactoredTPM` substrates under both `EMD` and `SUM_SMALL_PHI`: **0 / 20** failures on unit-permutation invariance (`max_err = 2.50e-16`), ternary state-relabeling invariance (`max_err = 1.94e-16`), and independent `min_cut |Delta|` verification (`max_err = 0.0`).
   - Differential check vs PR #185 also observed 1 stochastic `(3, 2, 2)` network whose `SUM_SMALL_PHI` was negative on PR #185 (`-0.002427`) and positive on PR #187 (`+0.002427`) under commit `fac591b1a`.
4. **Neutral evidence note drafted:** `/workspace/pyphi-campaign-2026-12/drafts/PR186-abs-phi-sum-small-phi-note.md` (not posted).


## Round 25 Verification: Performance Regressions, Parallel Determinism, and Config Edge Cases (2:30 PM ET)

Committed as `org_frontier/studies/pyphi2_pr187_perf_parallel_config_audit/`:

1. **Performance regressions (#187 `404a74b81` vs #185 `20f48af6`; `main` `bffcf18e` requires `joblib` which PR #185 removed):**
   - **Flagged >10% regression on asymmetric `maximal_complex()`:** `asym_n4_mc_x10` `+29.6%` (0.2073 s -> 0.2687 s), `asym_n5_mc_x5` `+26.7%` (0.2247 s -> 0.2846 s), `asym_n6_mc_x3` `+34.6%` (0.2969 s -> 0.3995 s), `asym_n7_mc_x2` `+41.5%` (0.4561 s -> 0.6456 s).
   - **Root cause (not symmetry detection):** `cProfile` attributes 93.4% of the delta (`0.467 s` of `+0.500 s` on `asym_n6_mc_x3`) to `pyphi/formalism/iit4/_minimum.py:206` (commit `d21a53780`), where `exact = self.signed_phi < 0 or ...` unconditionally evaluates Python `fractions.Fraction` objects on `141 / 189` candidate subsystems even though `141 / 141` already have `|phi| > 1e-6` in both directions. Drafted upstream-worthy note at `/workspace/pyphi-campaign-2026-12/drafts/PR186-asymmetric-maximal-complex-regression-note.md` (not posted).
   - **Whole-system `analyze()` and real lab studies:** `asym_n6_analyze_x3` was `-3.5%` faster; `sym_n6_analyze_x1` and `sym_n7_mc_x1` were `-64.2%` and `-60.6%` faster; three completed heavy repo studies (`pyphi2_full_structure_cooptation_n5`: 66.32 s vs 70.49 s; `pyphi2_cooptation_triad_2026_n4`: 11.01 s vs 11.63 s; `pyphi2_bipartite_platform_2026_n4`: 16.23 s vs 18.24 s) were 5.3% to 11.0% faster on PR #187.
2. **Parallel determinism & worker-count invariance (`exp_244`):**
   - **0 / 30** mismatches across 6 symmetric and asymmetric `n=6..8` networks x 5 configs (`serial`, `parallel_workers=1, 2, 4, 8`).
   - Forced parallel dispatch (`sequential_threshold=1` across all 4 parallel levels) at `n=6` (1,658,497 relations) and `n=7` (`maximal_complex`) also had **0** mismatches across `serial`, `w=2`, and `w=4` while speeding up cleanly (`1.104 s -> 0.588 s` at `n=6`, `0.426 s -> 0.181 s` at `n=7`).
3. **Config edge cases (`exp_245`):**
   - All **15 / 15** removed/renamed PR #185 attributes, **6 / 6** tested PyPhi 1.x names, and **5 / 5** dotted paths raised clear `AttributeError`/`ConfigurationError` pointing to the replacement name.
   - Conflicting overrides (`iit4_2026` + `ces_measure="EMD"`, negative `precision`, `parallel_workers=0`) raised cleanly and left global config untouched; nested `override()` blocks restored outer and global snapshots bit-for-bit even after inner runtime and config exceptions.


## Round 27 Verification: Other Exact-Arithmetic Paths and `n=8..10` Memory (3:10 PM ET)

Committed as `org_frontier/studies/pyphi2_pr187_exact_paths_and_memory_n8_n10/`:

1. **Other `exact_phi` / `Fraction` paths (`exp_246`):** Audited all remaining `exact_phi` and `Fraction` call sites across `pyphi/` (`_minimum.py:128`, `_search.py:779,886`, `formalism.py:138`). Across 5 rotated interleaved runs of `asym_n5_ces_x5` (+3.09%), `asym_n6_ces_x2` (-3.64%), `round03_n4_analyze_x12` (+5.80%), `det_n5_mc_x8` (-1.49%), and `asym_n6_sia_exact_x4` (+8.21%, -0.68% with PW-16), zero other paths showed a >10% regression. PW-16 (`_minimum.py:206`) is the sole hot-path `exact_phi` regression on PR #187.
2. **Memory at `n=8..10` (`exp_247`):** Isolated subprocesses measuring peak `tracemalloc` and peak OS RSS on PR #187 vs PR #185:
   - Symmetric rings `maximal_complex()` (`n=8, 9, 10`): PR #187 used less memory (`sym_n10_mc`: 10.015 MB vs 11.088 MB tracemalloc, -9.68%; 63.82 MB vs 65.08 MB RSS, -1.94%).
   - Asymmetric `sia()` (`n=8, 9, 10`): virtually identical (+0.04% to +0.13% tracemalloc, +0.63% to +0.93% RSS; ~2.4–2.7 MB tracemalloc, ~53 MB RSS).
   - Asymmetric `n=8` `maximal_complex()`: +12.0% tracemalloc (9.616 MB -> 10.770 MB) and +3.07% RSS (64.18 MB -> 66.15 MB) on unpatched PR #187, attributable to PW-16's `Fraction` allocations (time under `tracemalloc` dropped from 4.742 s to 1.661 s with PW-16).

## Round 28 (2026-12-29): Hot-Path Regression Hunt & All-149 Lab Study Audit on PR #187 (`404a74b81`)
- Benchmarked 43 cases across 6 hot-path families (10–12 alternating interleaved pairs, PR #185 `20f48af6b` vs PR #187 `404a74b81`): full `analyze()` on asymmetric `n=5..7` under `IIT_4_0_2023` and `IIT_4_0_2026`, `sia()` with `EXACT` and `UPPER_BOUND`, AC 2019 `actual.account()` at `n=4..5`, `macro.complexes()` at `n=4..5`, eager `relations` (`ANALYTICAL` and `CONCRETE`), and `substrate_generator` builders. Result: **0 new `>10%` regressions at `p < 0.01`**, **100% checksum parity**, and significant speedups at `n=7` (`analyze_asym_n7_2023`: `-12.60%` `p=5.83e-4`; `analyze_asym_n7_2026`: `-15.54%` `p=2.20e-3`).
- Ran all 149 executable `org_frontier/studies/pyphi2_*/study.py` studies on PR #187 (`150` dirs total; `pyphi2_controls` is docs-only): **138 passed** with **0 API/migration failures**, **2 failed** solely from missing optional `pyphi[emd]` (`pyemd`) in the scratch venv (`pyphi2_pr187_macro_rel6_nonbin_iit3_audit`, `pyphi2_pr187_under_tested_audit`), and **9 timed out** at 90s under 4-worker parallel load.
- Committed study: `org_frontier/studies/pyphi2_pr187_hotpath_regression_and_lab_audit/`.

## Round 29 (2026-12-29): PW-17 Downgrade (Folded into PW-16) & Full 149/149 Lab Suite Green on PR #187 (`404a74b81`)
- **PW-17 candidate downgraded & folded into PW-16:** 16 rotated interleaved triples on a 1,024-eval `n=10` `sia()` slice from `pyphi2_robustness_adv_random_ensemble_n10_1024states` gave **+8.35%** (`1.9339 s -> 2.0953 s`, `p=5.09e-5`, below 10%) on unpatched PR #187 and **+1.98%** (`1.9339 s -> 1.9721 s`, `p=0.118`, indistinguishable from PR #185) with the PW-16 patch.
- **Optional `pyphi[emd]` (`POT 0.9.7.post1`) installed in scratch venv:** both previously skipped EMD studies passed on PR #187 with 0 mismatches (`pyphi2_pr187_macro_rel6_nonbin_iit3_audit`: `20.81 s`; `pyphi2_pr187_under_tested_audit`: `49.61 s`).
- **All 9 previously timed-out studies re-run sequentially (no timeout) on PR #185 vs PR #187:** 9/9 passed (`rc=0`), **9/9 bit-for-bit numerical parity (`max_diff = 0.0`)**, all within `-2.74%` to `+2.88%` (`pyphi2_coalition_oversight_n6` -1.09%, `pyphi2_cooptation_asymmetry_n6` -0.81%, `pyphi2_hierarchical_oversight_n7` +0.67%, `pyphi2_modular_condensation_n6` -2.74%, `pyphi2_timescale_cooptation_n5` +2.66%, `pyphi2_algorithmacy_nonbinary_triadic_actual_causation_n3_n4` +0.06%, `pyphi2_algorithmacy_triad_actual_causation_n5` -2.51%, `pyphi2_iit2026_federated_noise_asymmetry_n7` +2.88%, `pyphi2_mobius_blackmail_threshold_n6` -2.06%).
- **Final suite tally on PR #187 (`404a74b81`):** **149 / 149 executable `pyphi2_*` studies PASS** (plus 1 docs-only `pyphi2_controls`), 0 API/migration failures, 0 numerical parity mismatches.

## Round 30 (2026-12-29): Lab PR Preparation & One-Command Campaign Runner
- Confirmed upstream `wmayner/pyphi` PRs #185 (`20f48af6b`), #186 (`b80441dfc`), and #187 (`404a74b81`) unchanged.
- Added `ci/run_pyphi2_campaign.py` (one-command runner and numerical parity gate against stored reference JSON, supporting `--fast`, `--pattern`, `--studies`, `--workers`, `--tol`, and `--json-out`, restoring `results/` cleanly with zero repo pollution). Tested `--fast` on PR #187 `404a74b81`: 11/11 passed, 0 parity diffs, wall `33.831s`.
- Audited branch hygiene against `origin/contrib` (`2e6ab157`): 0 files > 1 MB, 0 generated junk files, clean local test merge in `/tmp` with 0 conflicts.
- Drafted PR description at `/workspace/pyphi-campaign-2026-12/drafts/lab-pr-description.md`.

## Round 31 (2026-12-30): CI fix, interfaces, caching, and mip_search on PR #187 (404a74b81)
- CI: reproduce-the-numbers failed on 039b2b0c because the campaign commits added study directories without regenerating README.md, MAP.md, catalog.json, and research-atlas/snapshot.json. The bot commits dc39cbb7 and 44d25583 regenerated them. After merging origin/contrib (5711f970) all index checks pass, and ci/reproduce.py passes 9 of 9 checks on the branch diff.
- Disk cache: 7 subset and background cases gave identical results with the cache off, cold, and warm.
- MCP server: analyze over stdio equals the Python API under both 4.0 formalisms. Reuse and errors behave as documented.
- mip_search: formalism= on sia() or analyze() resets an override of mip_search to EXACT without a warning (PW-18). Set the option after the preset instead: pyphi.config.override(pyphi.iit4_2026, mip_search="UPPER_BOUND").
- Correction: systems of 12 units or fewer are always searched exactly, so earlier UPPER_BOUND checks at those sizes (including the 210 checks at n=4..10 above) compared the exact search with itself. First real checks at n=13..15: 17 of 18 agree; the one miss understated phi_s by half (PW-19 candidate).
- Macro analysis rejects units with more than two states, with a clear error.
- Study: org_frontier/studies/pyphi2_pr187_interfaces_cache_upper_bound_audit/.

## Round 32 (2026-12-30): PW-18 Patch & Real UPPER_BOUND Audit at n=13..24 on PR #187 (404a74b81)
- PW-18: confirmed formalism= replacing all 23 options in RESULT_OPTIONS - {"relation_computation"} is intentional documented precedence in PR #187, but silently resetting mip_search="UPPER_BOUND" produces a contradictory error at n>=21. Saved minimal UserWarning patch (patches/0001-PW18-warn-when-formalism-resets-mip-search-pr187.patch) and note (drafts/PW-18-formalism-mip-search-warning.md); verified 10,588 pytest, ruff, pyright, and mutation check.
- Real UPPER_BOUND vs EXACT at n=13..15: 96 checks (62 IIT_4_0_2026 + 34 IIT_4_0_2023, 68 nonzero) gave 0 partition_score or normalized_phi bound violations and 94/96 exact phi_s agreement (2/68 nonzero misses had raw phi_ub < phi_exact while partition_score_ub > partition_score_exact). Scaling at n=16..24 succeeded in 0.09 to 0.52 s.
- PW-19 closed: docs/howto/large-systems.md, docs/theory/algorithms.md, and pyphi/conf/settings.py already state both that n<=12 runs exact search and that sia.partition_score is the upper bound while sia.phi is not a bound in either direction.
- Study: org_frontier/studies/pyphi2_pr187_upper_bound_n13_24_audit/.

## Round 33 (2026-12-30): Large-Scale Governance Study (n=14..20) & FactoredTPM/Landscape Fuzzing on PR #187 (404a74b81)
- Large-scale study (org_frontier/studies/pyphi2_org_scale_governance_cooptation_n14_20/): tested one_way_cooptation, captured_auditor, reciprocal_return, and federated_resilient at n=14, 16, 18, 20 under IIT_4_0_2023 and IIT_4_0_2026 using FactoredTPM + UPPER_BOUND, plus a return-strength sweep at n=16, 20 (8 s total). All 4 hypotheses held (one-way cooptation and captured auditors -> phi_s=0; reciprocal return -> phi_s>0; federated resilient beats single-return by +33.7% to +53.5% on partition_score; inverted-U return-strength peak).
- Fuzzing FactoredTPM, convert, distribution, and landscape_section found 0 new upstream bugs (le_index2state(0, -1) already covered by PW-06); FactoredTPM scales cleanly to n=30 in 0.17 s with specified_state_certified=True.

## Round 34 (2026-12-30): Large-Scale Mobius Cooptation, Mixed-Arity Governance, Adversarial Falsification, & 12-Patch Audit on PR #187 (404a74b81)
- Study A (pyphi2_mobius_four_mode_cooptation_n16_24): threat=0, blackmail_captured=0, blackmail_weak 3.7x-4.7x below reciprocal modes, inspiration edged out reason via lateral cohort resonance, n=24 specified_state_certified=True.
- Study B (pyphi2_mixed_arity_governance_n8_10): binary vs ternary governance under EXACT search; 0.0 max diff on unit-permutation and cyclic ternary state-relabeling invariance.
- Study C (pyphi2_adversarial_falsification_n16_20): internal cohort ring retains phi_s>0 under one-way cooptation; frustrated and antagonistic reciprocity collapse phi_s to 0; 0/32 random states at n=16 and n=20 had phi_s>0.
- Full 12-patch stack (PW-01, PW-06..PW-13, PW-15, PW-16, PW-18) verified on fresh 404a74b81: 12/12 apply cleanly, 569/569 modified-file tests pass, ruff & pyright clean.
- Study D (pyphi2_org_scale_n26_30_certified_frontier): extended governance matrix to n=26, 28, 30 (up to 1.07B states) in 1.78 s total; federated_resilient beat reciprocal_return by +17.1% to +25.1% on partition_score with specified_state_certified=True on all 12 strongly connected runs. Full 12-patch stack passed 10,645 full-suite pytest tests (0 regressions); ci/run_pyphi2_campaign.py --fast passed 11/11.

## Round 35 (2026-12-30): Non-Binary UPPER_BOUND (n=13..18) & Positive-Integration Manifold (n=16, 20) on PR #187 (404a74b81)
- Non-binary FactoredTPM + UPPER_BOUND (pyphi2_pr187_nonbinary_upper_bound_n13_18): 20/20 differential checks at n=13, 14 (0 bound violations, 20/20 exact match), scaling to all-ternary n=18 (387M states in 0.10 s, specified_state_certified=True), 0.0 relabeling diff, 4.34e-19 permutation diff. 0 new upstream bugs.
- Positive-integration manifold (pyphi2_positive_manifold_hamming_mechanisms_n16_20): ferromagnetic logistic/Ising governance collapses at Hamming distance d=1 (0/64 positive across d=1..n/2 vs 8/8 at d=0); across 32 random states at n=16 and n=20, logistic_ising and threshold_majority gave 0/32 positive while noisy_xor (eps=0.15) gave 32/32 (100%) positive (mean phi_s 0.110 at n=16, 0.057 at n=20).

## Round 36 (2026-12-30): Dissent Collapse Phase Diagram (n=12, 16) & Option-Matrix / AC FactoredTPM Audit on PR #187 (404a74b81)
- Dissent collapse & phase diagram (pyphi2_dissent_collapse_and_mechanism_phase_diagram_n16): d=1 collapse is a structural zero-cost directional cut of the lone dissenter across all beta in {0.4..1.5}; continuous p_blend sweep at n=16 shows a two-stage transition between p=0.50 (0/16 random) and p=0.75 (10-12/16 random, d=2,4 positive, d=1 still 0/6), reaching 16/16 and d=1 6/6 at p=1.00.
- Option-matrix & AC FactoredTPM (pyphi2_pr187_option_matrix_and_ac_factored): 14/14 option overrides clean (0.0 diff CONCRETE/ANALYTICAL and shortcircuit); pyphi.actual FactoredTPM == dense TPM (0.00e+00 max alpha diff at n=5, 6, 7). 0 new upstream bugs.
### Round 37 (Dec 30, 2026, ~10:15 AM EST)
- Added `org_frontier/studies/pyphi2_phase_transition_universality_binary_ternary/` (scale-invariant `p_c = 0.55` across `n = 12, 16, 20`, `GF(2)` coprimality law `3 | 12`, and ternary `k = 3, n = 14` `noisy_mod3` phase transition) and `org_frontier/studies/pyphi2_arity_order_dyadic_triadic_tetradic_n12_16/` (dyadic/triadic/tetradic arity sweep confirming `gcd(k, n)` / `GF(2)` invertibility governs dissent resilience).
- Updated `ci/run_pyphi2_campaign.py` `IGNORE_KEYS` for `time_s`, `t_exact_s`, `t_ub_s`, `t_dense_s`, `t_factored_s`: **22/22 PASS** (11/11 Round 31–37 studies at `0.00e+00` + 11/11 `--fast` sweep at `<= 1.11e-16`, 0 failures, 0 parity diffs).
- Refreshed `docs/pyphi2-campaign/MASTER-STUDY-INDEX.{csv,md}` to **164** studies.
### Round 38 (Dec 30, 2026, ~10:26 AM EST)
- Added `org_frontier/studies/pyphi2_gf2_gf3_invertibility_and_institutional_rescue/` (confirming exact `GF(2)` & `GF(3)` nullity-coverage law across `n = 11..20` and rank-1 institutional rescue requiring `>= nu` unit tie-breakers for 100% coverage & `d = 1` survival) and `org_frontier/studies/pyphi2_pr187_analyze_compute_modes_and_edge_substrates/` (12/12 PASS, 0 bugs).
- Refreshed `docs/pyphi2-campaign/MASTER-STUDY-INDEX.{csv,md}` to **166** studies.
### Round 39 (Dec 30, 2026, ~10:35 AM EST)
- Added `org_frontier/studies/pyphi2_gf2_general_graphs_and_creeping_cooptation_n12_20/` (generalizing the `2^{-nullity}` law across 64 sparse graphs, `r = 0.9484`, `R^2 = 0.8982`, and separating algebraic rank drop from topological strong-connectivity collapse under creeping cooptation) and `org_frontier/studies/pyphi2_pr187_validate_utils_tpm_timescale_audit/` (5/5 PASS, 0 bugs).
- Refreshed `docs/pyphi2-campaign/MASTER-STUDY-INDEX.{csv,md}` to **168** studies.
### Round 40 (Dec 30, 2026, ~10:42 AM EST)
- Added `org_frontier/studies/pyphi2_exact_image_membership_theorem_gf2_gf3/` (3,584/3,584 = 100.00% exact `s in im(M)` equivalence over `GF(2)`; 0 FP / 98.15% over `GF(3)`; 0/48 nonlinear `AND`/`OR` rescue) and wrote synthesis doc `docs/pyphi2-campaign/ALGEBRAIC-INTEGRATION-LAW.md`.
- Refreshed `docs/pyphi2-campaign/MASTER-STUDY-INDEX.{csv,md}` to **169** studies.
### Round 41 (Dec 30, 2026, ~10:51 AM EST)
- Added `org_frontier/studies/pyphi2_gf3_fn_diagnosis_bigphi_complexes_and_multistep/` (18/18 `GF(3)` FNs eliminated by `0.002` jitter → 972/972; 10.7x `big_phi` & 13.7x relations drop outside `im(M)` with 70.8% tiny sub-complex survival; 100% `im(M^t)` tracking when strongly connected) and `org_frontier/studies/pyphi2_pr187_complexes_differential_audit/` (108/108 PASS, `0.00e+00` diff, 0 bugs).
- Updated `docs/pyphi2-campaign/ALGEBRAIC-INTEGRATION-LAW.md` and refreshed `MASTER-STUDY-INDEX.{csv,md}` to **171** studies.
### Round 42 (Dec 30, 2026, ~10:55 AM EST)
- Added `org_frontier/studies/pyphi2_macro_emergence_and_actual_causation_boundary/` (macro causal emergence `0.3135` on reciprocal governance vs elite-only `0.4204` on one-way cooptation; 0 macro rescue outside `im(M)`; AC stays nonzero when `phi_s = 0`) and `org_frontier/studies/pyphi2_pr187_relations_system_models_visualize_audit/` (4/4 PASS, 0 bugs).
- Updated `docs/pyphi2-campaign/ALGEBRAIC-INTEGRATION-LAW.md` and refreshed `MASTER-STUDY-INDEX.{csv,md}` to **173** studies.
### Round 43 (Dec 30, 2026, ~11:02 AM EST)
- Added `org_frontier/studies/pyphi2_cooptation_four_modes_mobius/` (4-mode Threat/Blackmail/Inspiration/Reason Möbius micro/macro/AC study + `n = 14..24` certified `UPPER_BOUND` scaling) and `org_frontier/studies/pyphi2_pr187_macro_actual_causation_edge_audit/` (8/8 PASS, 0 bugs).
- Refreshed `docs/pyphi2-campaign/MASTER-STUDY-INDEX.{csv,md}` to **175** studies.
### Round 44 (Dec 30, 2026, ~11:12 AM EST)
- Added `org_frontier/studies/pyphi2_cooptation_escape_interventions/`, `org_frontier/studies/pyphi2_triad_vs_higher_order_composition/`, and `org_frontier/studies/pyphi2_pr187_benchmark_suite/` (up to `26.38x` speedup over `main`, `0.00e+00` parity diff).
- Refreshed `docs/pyphi2-campaign/MASTER-STUDY-INDEX.{csv,md}` to **178** studies.
