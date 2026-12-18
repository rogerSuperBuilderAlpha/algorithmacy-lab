# Findings — Human-in-the-Loop Oversight & Triad Capture (`oversight_hitl_triad_capture`)

- **Pre-registered hypotheses**: [`hypotheses.md`](hypotheses.md) (commit `9bb0127ae`, pushed before any PyPhi run)
- **PyPhi build**: Exact IIT 4.0 pinned at `b78d0e342` on Python 3.13.5 (with disclosed one-file stub `graphillion.py`; `0` runtime calls to `graphillion` across all 132 systems / 2,080 states)
- **Runtime**: 132 systems (4 base `n = 3` + 128 `n = 4`) in **80.63 s** wall time (`--jobs 2`); `--quick` (56 systems) in **29.77 s**
- **Controls**: **C1 PASS**, **C2 PASS** (`passive_wsc_max_abs_diff = 0.00e+00`, `maximal_complex_phi_mismatches = 0`)
- **Verdict tally**: **`H1 S, H2 R, H3 R, H4 S, H5 S, H6 R`** (3 supported, 3 informative refutations)

---

## 1. Executive Summary & Formal Boundary

Adding an explicit human oversight / auditor node `O` to an irreducibly triadic mediated arrangement `{W, S, C}` (`AND`, `OR`, `XOR`, and matched-sign asymmetric `VETO`) partitions the design space into four sharp, formally distinct regimes:

| Regime | Systems | `OUTSIDE` (rubber stamp) | `BREAKS_TRIAD` | `CAPTURED_SUBCORE` | `ABSORBED_4CORE` |
|---|---:|---:|---:|---:|---:|
| **R1: Passive audit-log** | 16 | **16** | 0 | 0 | 0 |
| **R2: Veto / kill-switch** | 20 | 6 | 1 | 5 | **8** |
| **R3: Sampled / intermittent (`p ∈ [0,1]`)** | 72 | 27 | 16 | 25 | 4 |
| **R4: Co-determining** | 20 | 1 | 0 | 10 | **9** |
| **Total (`n = 4`)** | **128** | **50** | **17** | **40** | **21** |

Three structural laws emerge from the exact IIT 4.0 census:

1. **Observability without causal feedback is strictly outside the complex (H1 supported, 16/16).** Logging `S`, logging the full triad majority `maj(W, S, C)`, logging the full triad parity checksum `W ⊕ S ⊕ C`, or adding 10% audit noise leaves `whole_phi_max == 0.0`, `O ∉ T_global`, and `phi_WSC_max` untouched to `0.00e+00`.
2. **Inhibitory kill-switches destroy threshold triads and replace them with a platform–auditor `{S, O}` dyad.** Under `veto_reactive_inhibit` (`O' = S, S' = g(W, C) ∧ ¬O`), `AND`, `OR`, and `VETO` all collapse `whole_phi_max = 0.0` and crush `phi_WSC_max` (`2.0 → 0.0` on `AND`/`VETO`; `2.0 → 0.0690` on `OR`), while `{S, O}` jumps to `Φ = 2.0000` (`T_global = [SO]`). Across the intermittent sampling sweep `p ∈ [0, 1]` on `AND` and `VETO`, `phi_WSC_max` decays **exactly linearly** as `2(1 − p)` (`2.00 → 1.80 → 1.50 → 1.00 → 0.50 → 0.00`), transitioning sharply from `BREAKS_TRIAD` (`p ≤ 0.50`) to `{S, O}` capture (`p ≥ 0.75`).
3. **Half of all irreducible 4-node systems are still sub-core captured (H5 supported, 21/42 = 50.0%).** Even when `{W, S, C, O}` has strictly positive whole-system `Φ`, in exactly half of all active systems a smaller sub-complex (`{W, S, C}`, `{S, O}`, `{W, S}`, `{S, C}`, or `{W, C, O}`) strictly outscores the 4-node core. Only specific couplings—positive-feedback conjunctive approval on `AND`/`VETO` (`Φ = 3.0000`), party-level override (`veto_party_override_inhibit` on `AND`/`XOR`/`VETO`), and parity co-determination (`codet_joint_party_xor`, 4/4 strict unique `[WSCO]`)—absorb `O` cleanly into a strict unique 4-node core.

---

## 2. Controls & Hypothesis Verdicts

### Controls
- **C1 (PASS)**: All 4 base `n = 3` gates are irreducibly triadic (`AND: 2.0`, `OR: 2.0`, `XOR: 0.5`, `VETO: 2.0`) with `{W, S, C} ∈ T_global`. All 128 `n = 4` TPMs are valid row-stochastic `(16, 4)` arrays. Regime 3 endpoints at `p = 0.0` and `p = 1.0` match Regimes 1, 2, and 4 to `0.0` max absolute difference.
- **C2 (PASS)**: Across all 16 Regime 1 systems, `max |phi_WSC_max − phi_base_triad| = 0.00e+00`. Across all 2,080 evaluated states, our tie-preserving complex finder matched PyPhi's `maximal_complex(net, state).phi` (over `|M| ≥ 1`) with **0 mismatches**.

### Hypothesis Scorecard

| Hypothesis | Pre-registered Criterion | Observed Result | Verdict |
|---|---|---|---|
| **H1** | 16/16 Regime 1 passive systems `OUTSIDE` (`whole_phi_max == 0`, `O ∉ T_global`) | **16/16 (100%)** `OUTSIDE` | **SUPPORTED** |
| **H2** | H2a: 4/4 `veto_openloop_kill` `whole_phi == 0`; H2b: 3/3 threshold `veto_reactive_inhibit` zero/breaking AND ≥ 3/4 `veto_reactive_approve` `whole_phi > 0` | H2a **4/4**; H2b inhibit **3/3**, approve **2/4** (`AND`, `VETO` = `3.0`; `OR` = `0.0` captured by `[SO]`; `XOR` = `0.0` `OUTSIDE`) | **REFUTED** (H2a S, H2b R) |
| **H3** | H3a: 12/12 `OUTSIDE` at `p = 0`; H3b: ≥ 6/8 (75%) positive-feedback series `whole_phi > 0` at `p = 0.1`; H3c: ≥ 25% mean `phi_WSC_max` drop on `sampled_veto_inhibit` | H3a **12/12**; H3b **4/8 (50%)** (`AND`/`VETO` jump immediately at `p = 0.1` to `0.04`, while `OR`/`XOR` stay `0.00` across all `p`); H3c **91.25% drop** (`1.6250 → 0.1422`) | **REFUTED** (H3a S, H3b R, H3c S) |
| **H4** | H4a: ≥ 10/20 R4 `whole_phi > 0` and ≥ 6/20 `ABSORBED_4CORE`; H4b: parity co-det strict-unique 4-core rate > conjunctive | H4a **14/20 (70%)** `whole_phi > 0`, **9/20 (45%)** `ABSORBED_4CORE`; H4b **0.750 (6/8)** vs **0.250 (2/8)** | **SUPPORTED** |
| **H5** | ≥ 20% of active `whole_phi > 0` systems (R2–R4) are `CAPTURED_SUBCORE` | **21/42 (50.0%)** `CAPTURED_SUBCORE` | **SUPPORTED** |
| **H6** | Across non-passive systems, `XOR` strict-unique 4-core rate > `AND` and > `OR` | `AND` **7/25 (28.0%)**, `VETO` **6/25 (24.0%)**, `XOR` **2/25 (8.0%)**, `OR` **2/25 (8.0%)** | **REFUTED** |

---

## 3. Regime-by-Regime Key Tables

### Regime 2 — Veto / Kill-Switch Oversight (20 systems)

| Architecture | Gate | Outcome | `whole_phi_max` | `phi_WSC_max` | `phi_SO_max` | `phi_global` | `T_global` |
|---|---|---|---:|---:|---:|---:|---|
| `veto_openloop_kill` | AND / OR / VETO | `OUTSIDE` | 0.0000 | 2.0000 | 0.0000 | 2.0000 | `WSC, SC, WS` |
| `veto_openloop_kill` | XOR | `OUTSIDE` | 0.0000 | 0.5000 | 0.0000 | 0.5000 | `WSC` |
| `veto_reactive_inhibit` | AND / VETO | `CAPTURED_SUBCORE` | 0.0000 | 0.0000 | 2.0000 | 2.0000 | `SO` |
| `veto_reactive_inhibit` | OR | `CAPTURED_SUBCORE` | 0.0000 | 0.0690 | 2.0000 | 2.0000 | `SO` |
| `veto_reactive_inhibit` | XOR | `OUTSIDE` | 0.0000 | 0.5000 | 0.0000 | 0.5000 | `WSC` |
| `veto_reactive_approve` | AND / VETO | `ABSORBED_4CORE` | **3.0000** | 2.0000 | 2.0000 | 3.0000 | `WSCO` (strict) |
| `veto_reactive_approve` | OR | `CAPTURED_SUBCORE` | 0.0000 | 0.0000 | 2.0000 | 2.0000 | `SO` |
| `veto_reactive_approve` | XOR | `OUTSIDE` | 0.0000 | 0.5000 | 0.0000 | 0.5000 | `WSC` |
| `veto_party_override_inhibit` | AND / VETO | `ABSORBED_4CORE` | 0.8301 | 0.0000 | 0.0000 | 0.8301 | `WSCO` (strict) |
| `veto_party_override_inhibit` | OR | `BREAKS_TRIAD` | 0.0000 | 0.6641 | 0.0000 | 0.6641 | `WSC` |
| `veto_party_override_inhibit` | XOR | `ABSORBED_4CORE` | 0.5000 | 0.3320 | 0.0000 | 0.5000 | `WSCO` (strict) |
| `veto_party_override_approve` | AND / VETO | `ABSORBED_4CORE` | 2.0000 | 2.0000 | 0.0000 | 2.0000 | `WSCO, SCO, WSC, WSO, SC, WS` |
| `veto_party_override_approve` | OR | `CAPTURED_SUBCORE` | 0.0000 | 0.0000 | 0.0000 | 0.1578 | `SCO, WSO` |
| `veto_party_override_approve` | XOR | `ABSORBED_4CORE` | 0.5000 | 0.5000 | 0.0000 | 0.5000 | `WSCO, WSC` |

### Regime 3 — Sampled / Intermittent Oversight (`p ∈ {0.0, 0.1, 0.25, 0.5, 0.75, 1.0}`)
- **`sampled_veto_inhibit`**:
  - `AND` & `VETO`: `whole_phi_max = 0.00` for all `p`; `phi_WSC_max = 2(1 − p)` (`2.00, 1.80, 1.50, 1.00, 0.50, 0.00`), crossing from `BREAKS_TRIAD` (`p ∈ {0.1, 0.25, 0.5}`) into `CAPTURED_SUBCORE` (`T_global = [SO]`) at `p ≥ 0.75`.
  - `OR`: `phi_WSC_max` drops monotonically (`2.00 → 1.52 → 0.97 → 0.46 → 0.20 → 0.07`), crossing into `[SO]` capture at `p ≥ 0.75`.
  - `XOR`: completely invariant (`OUTSIDE`, `phi_WSC_max = 0.50`) across all `p`.
- **`sampled_veto_approve` & `sampled_codet_party`**:
  - `AND` & `VETO`: `whole_phi_max` becomes strictly positive at `p = 0.1` (`0.00 → 0.04 → 0.11 → 0.28 → 0.54`, all `CAPTURED_SUBCORE` with `WSC` still at `2.00`), then **jumps discontinuously to `3.0000` (`ABSORBED_4CORE`, strict `[WSCO]`) at `p = 1.0`**.
  - `OR`: stays `whole_phi_max = 0.00` for all `p`, eroding `phi_WSC_max` to `0.00` and handing the complex to `[SO]` or `[SCO, WSO]`.
  - `XOR`: stays `OUTSIDE` (`whole_phi_max = 0.00`, `phi_WSC_max = 0.50`) for all `p`.

### Regime 4 — Co-Determining Oversight (20 systems)
- **`codet_joint_party_xor`**: **4/4 strict unique `[WSCO]`** (`AND/OR/VETO: Φ = 1.0000`, `XOR: Φ = 0.5000`; `phi_WSC_max = 0.0000`).
- **`codet_maj_xor`**: 3/4 `ABSORBED_4CORE` (`AND/OR`: strict `[WSCO]` at `2.0000`; `XOR`: tied `[WSCO, SC, WS]` at `2.0000`; `VETO`: `CAPTURED_SUBCORE` `whole = 1.0000` outscored by `[WS]` at `2.0000`).
- **`codet_maj_and`**: `AND/VETO` strict `[WSCO]` at `3.0000`; `OR` `CAPTURED_SUBCORE` (`[SCO, WSO]`, `0.1393`); `XOR` `OUTSIDE` (`[WSC]`, `0.5000`).
- **`codet_joint_party_and`**: **0/4 absorbed** (all 4 `CAPTURED_SUBCORE`, `whole_phi_max ≤ 0.4150`).
- **`codet_full_ring`**: **0/4 absorbed** (all 4 `CAPTURED_SUBCORE` — adding redundant feedback edges hands the complex to `[CO, WO]`, `[WCO]`, or `[SO, WO]`).

---

## 4. Informative Refutations: Why H2, H3, and H6 Flipped

- **Why H2b and H3b refuted**: Conjunctive approval gating (`g(W, C) ∧ O`) is **polarity-aligned** with conjunctive base gates (`AND`, `VETO`)—creating a 3-input conjunction whose `Φ` jumps super-additively from `2.0` to `3.0`—but **breaks disjunctive `OR`** (collapsing it into `{S, O}`) and **leaves parity `XOR` causally decoupled** (`whole_phi_max = 0.0`). Thus zero-threshold absorption (`p_c = 0`) holds 100% on conjunctive gates (`4/4`) and 0% on `OR`/`XOR` (`0/4`).
- **Why H6 refuted**: Contrary to our pre-registered intuition that `XOR`'s lack of `n = 3` 2-node ties would give it more strict 4-node cores, `AND` (`7/25 = 28%`) and `VETO` (`6/25 = 24%`) beat `XOR` (`2/25 = 8%`) by more than 3×. Conjunctive oversight elevates `AND`/`VETO`'s 4-node core to `Φ = 3.0` (strictly beating the `2.0` 2-node ties), whereas `XOR` stays `OUTSIDE` under every platform-level conjunctive gate and only absorbs `O` under party-level override or parity co-determination.

---

## 5. Mandatory PyPhi 4.0 Upstream Issue Audit

Exact audit logged in [`results/pyphi_audit.json`](results/pyphi_audit.json) across all 132 systems (2,080 state evaluations, PyPhi `b78d0e342`, Python 3.13.5).

### 1. NEW BUG — `StateUnreachableError` double-formats its error message on pickle/unpickle (`pyphi/exceptions.py:16-22`)
- **Location**: `pyphi/exceptions.py:16-22`
- **Symptom**: Whenever `StateUnreachableError` crosses a `ProcessPoolExecutor` / `multiprocessing` boundary, `BaseException.__reduce__` passes the already-formatted string `self.args[0]` back into `StateUnreachableError.__init__(self, state)`, doubling the error message.
- **Minimal reproducer** (verified live):
  ```python
  import pickle, pyphi
  err = pyphi.exceptions.StateUnreachableError((1, 0, 0))
  err2 = pickle.loads(pickle.dumps(err))
  assert str(err2) == "The state The state (1, 0, 0) cannot be reached in the given TPM. cannot be reached in the given TPM."
  ```
- **PR-ready fix**: Add `def __reduce__(self): return (type(self), (self.state,))` to `StateUnreachableError`.

### 2. Confirmed High — `maximal_complex()` returns `NullPhiStructure()` causing `AttributeError` (`pyphi/new_big_phi/__init__.py:578-582`)
- Triggered on **1,672 / 2,080 (80.38%)** states across this study, raising **1,672 `AttributeError`s** when accessing `.node_indices`. Fix: `default=NullSystemIrreducibilityAnalysis()`.

### 3. Confirmed High — Silent tie-dropping & cardinality ambiguity in `maximal_complex()` (`pyphi/new_big_phi/__init__.py:578-582`)
- **176 states across 93/132 (70.5%) systems** had multiple tied maximal complexes; **60 states across 56/132 (42.4%) systems** had ties across **different cardinalities** (e.g., `WSCO` vs `WSC` vs `WS`), all silently collapsed to a single winner with no `.ties` attribute.

### 4. Confirmed Critical — `partition_scheme="GENERAL"` dead-code bug (`pyphi/new_big_phi/__init__.py:350-360`)
- Verified live on `R4:codet_maj_xor:XOR` in state `(0, 0, 0, 0)`: `new_big_phi.sia(sub).phi == 0.3333333333333333`, while `new_big_phi.sia(sub, partition_scheme="GENERAL").phi == 0.0` (silent zero collapse because line 352 checks `if partitions == "GENERAL":` instead of `if partition_scheme == "GENERAL":`).

### 5. Confirmed Medium — Silent tied `system_state` Φ ambiguity (`pyphi/new_big_phi/__init__.py:369-370`)
- **532 states** had tied maximal intrinsic-information states; on **12 states across 9 systems**, distinct tied `(cause, effect)` pairs yielded different `Φ` values (max spread **0.3333 bits**), and on **2 states** the tie flipped the binary irreducibility verdict (`Φ > 0` vs `Φ ≤ 0`) with zero warning.

### 6. Confirmed Medium — Negative `sia.phi` prevalence on stochastic oversight & zero-TV runtime waste
- **30 whole-system states across 19 systems** (and **152 subset-states**) returned negative `sia.phi < 0`. (Note: `W ↔ C` swaps on symmetric Regime 3 systems showed `0` permutation breaks—a useful negative control confirming permutation breaks depend on partition order relative to swapped indices.)
- **18.94 s / 158.99 s (11.91%)** of worker CPU time was spent on Regime 1 passive and `veto_openloop_kill` systems where `O` has an exact zero-TV directional cut (`whole_phi == 0` guaranteed).
- `0` runtime calls to the disclosed `graphillion` stub across all 132 systems (confirming lazy/optional `graphillion` import cleanly fixes Python 3.13 compatibility).
