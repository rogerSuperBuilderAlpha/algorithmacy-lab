# Pre-Registered Hypotheses: PyPhi 4.0 Tie-Breaking, Permutation Invariance & Negative-Φ Canonical Fix Benchmark

- **Study slug:** `pyphi_tie_breaking_canonical_fix`
- **Branch:** `study/dec18-pyphi-canonical-fix`
- **Date:** 2026-12-18
- **PyPhi pin:** PyPhi 4.0 (`b78d0e342`, with stub `graphillion` disclosed)
- **Rule:** All four upstream PR designs (A–D) are implemented strictly as standalone/wrapper functions in the study script; installed `site-packages/pyphi` is never mutated.

---

## Motivation & Scope

Across Waves 1–5 of `algorithmacy-lab`, exact IIT 4.0 runs repeatedly surfaced four concrete, reproducible defects in PyPhi 4.0 (`b78d0e342`):

1. **PR Design A — Tie-preserving `maximal_complexes()`** (`pyphi/new_big_phi/__init__.py:578-583`): `maximal_complex()` uses Python's `max()`, silently dropping tied maximal complexes in node-index iteration order and returning `NullPhiStructure()` on empty sets.
2. **PR Design B — Negative-`φ_s` permutation invariance** (`pyphi/new_big_phi/__init__.py:345-405`): `sia()` short-circuits via `MapReduce(..., shortcircuit_func=utils.is_falsy)` on the first partition with `φ_s <= 0`, returning a raw negative `sia.phi` that depends on partition enumeration order (and hence node relabeling). We benchmark two candidate fixes:
   - **Design B1 (clamped early-exit):** Preserve early-exit on `φ_s <= 0` and clamp non-positive early-exit returns to `phi = 0.0, normalized_phi = 0.0`.
   - **Design B2 (full minimization):** Disable short-circuiting (`shortcircuit_func=None`) and evaluate all partitions to find the true global minimum under `sia_minimization_key`.
3. **PR Design C — `system_state` tie-resolution** (`pyphi/new_big_phi/__init__.py:35-65, 369-370`): `system_intrinsic_information()` discards `cause.ties` and `effect.ties`, picking the first maximizing state in state-space order even when tied `(cause, effect)` pairs yield different `Φ` values. We benchmark default first-tie vs. `min`, `max`, and `all`-ties evaluation.
4. **PR Design D — Tolerance-aware `ExplicitTPM.infer_cm(atol=1e-12)`** (`pyphi/tpm.py:470-489`): `infer_edge()` tests exact floating-point inequality (`!=`), turning `1e-16` rounding residuals from matrix powers (`P^k`) and marginalization into spurious edges that defeat `connectivity.is_strong()`.

## Benchmark Corpus (324 Forms, `n = 3, 4, 5`)

All experiments run over a deterministic, seeded corpus of **324 real lab forms** across 6 families:

| Family | `n` | Count | Purpose |
|---|---:|---:|---|
| `symmetric_triads_quads` | 3, 4 | 72 | Canonical symmetric/near-symmetric Boolean & noisy triads/quads (AND, OR, XOR, MAJ, VETO, rings, hubs) |
| `stochastic_logistic` | 3, 4, 5 | 72 | Continuous logistic-threshold networks (`β ∈ {1.5, 3.0, 6.0}`) with symmetric & sparse couplings |
| `weighted_quorums` | 3, 4, 5 | 48 | Monotone weighted-quorum platform-party systems (`111q2`, `2111q3`, `1111q2`, `2211q3`, `3221q4`, `n=5`) under independent & correlated noise |
| `macro_timescale_pk` | 3, 4 | 60 | Multi-step `P^k` (`k ∈ {2, 3}`) noisy marginal TPMs of hubs, rings, chains, and decoupled graphs |
| `readonly_observer` | 3, 4 | 40 | Core triad/dyad + strictly read-only observer node `T` (with exact & `~1e-15` roundtrip noise) plus weak-edge sensitivity controls |
| `near_identity_chains` | 3, 4 | 32 | Sticky reputation/Markov chains `T_λ = λI + (1-λ)F` (`λ ∈ {0.9, 0.99, 0.999, 0.9999}`) |
| **Total** | **3, 4, 5** | **324** | Diverse multi-family coverage across all 4 PR designs |

---

## Pre-Registered Controls

- **C1 (Positive-`Φ` exact identity for Design B1):** On 100% of evaluated `(form, state)` pairs where baseline `sia.phi > 0`, Design B1 (`clamp_nonpositive=True`) returns the exact same `phi` (`max |Δ| == 0.0`) and exact same `partition` as baseline PyPhi.
- **C2 (Zero false negatives on genuine weak edges for Design D):** Across all synthetic weak-coupling controls with genuine edge strength `r ∈ {1e-6, 1e-4, 1e-2}` (all `> atol = 1e-12`), `infer_cm(atol=1e-12)` recovers 100.0% of true edges (0 false negatives).
- **C3 (Permutation isomorphism & determinism):** Relabeling a network by a node permutation `π` and mapping `s → π(s)` preserves exact TPM isomorphism (`max |T_π(π(s)) - π(T(s))| == 0.0`), and repeated baseline `sia()` calls on the same unpermuted network are 100% deterministic.

---

## Pre-Registered Falsifiable Hypotheses

- **H1 (PR Design A — `maximal_complex()` relabeling failure & `maximal_complexes()` invariance):** Across corpus forms with at least one positive-`Φ` state tested under random non-trivial node permutations, baseline `maximal_complex()` fails node-relabeling invariance on **≥ 15%** of such forms, whereas tie-preserving `maximal_complexes()` (comparing the set of mapped node-label frozensets) reduces the invariance failure rate to **0.0%** with **≤ 5%** wall-clock overhead.

- **H2 (PR Design B1 — Clamped early-exit restores 100% `sia.phi` permutation invariance at ~0% cost):** Across corpus `(form, state)` pairs with baseline `sia.phi < 0` tested under node permutations, baseline `sia()` breaks node-permutation invariance on **≥ 20%** of negative-`Φ` states, whereas Design B1 (clamping early-exit non-positive returns to `0.0`) reduces `sia.phi` permutation-invariance failures on those states to **0.0%** while staying within **±10%** of baseline wall-clock time.

- **H3 (PR Design B2 — Full minimization restores negative-`φ_s` invariance at ≥ 2× cost for `n = 4, 5`):** Disabling short-circuiting (`shortcircuit_func=None`) reduces negative-`φ_s` permutation-invariance failures to **0.0%**, but increases mean wall-clock time on strongly connected `Φ ≤ 0` states by **≥ 2.0×** at `n = 4` and **≥ 5.0×** at `n = 5`.

- **H4 (PR Design C — `system_state` tie prevalence & non-zero `Φ` spread):** Across the full corpus, tied `(cause, effect)` system states (`|cause.ties| × |effect.ties| ≥ 2`) occur on **≥ 25%** of evaluated `(form, state)` pairs and produce a non-zero `Φ` spread (`max_Φ - min_Φ > 1e-6`) on **≥ 2%** of tied states; on those nonzero-spread tied states, default first-tie selection breaks node-permutation invariance on **≥ 50%** of cases, whereas `min`/`max`/all-ties evaluation reduces `Φ` permutation failures to **0.0%**.

- **H5 (PR Design D — `infer_cm(atol=1e-12)` eliminates spurious edges on `P^k` & observer TPMs):** On noisy macro-timescale `P^k` and read-only observer TPMs with absent true edges, exact-`!=` `infer_cm(atol=0.0)` produces spurious edges on **≥ 30%** of such forms, whereas `infer_cm(atol=1e-12)` eliminates **≥ 99%** of spurious edges (0% false positives on floating-point rounding noise) while retaining 100% of genuine edges above `1e-12`.

- **H6 (PR Design D — Downstream `sia()` speedup via accurate `is_strong()` pruning):** On read-only observer and decoupled macro-timescale `P^k` forms, passing `cm = infer_cm(atol=1e-12)` to `Network(tpm, cm=cm)` yields a **≥ 5.0×** median `sia()` speedup over default `Network(tpm)` (all-ones CM) and a **≥ 2.0×** median speedup over `Network(tpm, cm=infer_cm(atol=0.0))` on forms where `atol=0.0` introduces spurious feedback edges, with **0.0** discrepancy on all `Φ > 0` states.
