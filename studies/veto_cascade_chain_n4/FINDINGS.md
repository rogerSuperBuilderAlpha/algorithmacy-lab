# Findings: `veto_cascade_chain_n4`

**Study:** Serial Veto Gate Cascade vs. Parallel Approval vs. Override Escalation (`n = 4`)
**Branch:** `study/dec18-veto-cascade-n4`
**Date:** 2026-12-18
**Instrument:** Exact IIT 4.0 `pyphi.new_big_phi.sia()` (PyPhi `1.2.1.dev1470+gb78d0e342`, `PARALLEL = False`, `PROGRESS_BARS = False`)
**Scale:** `84` networks (`81` main + `3` C1 null controls), `14,784` exact sweep `sia()` calls + `3,168` C2 permutation `sia()` calls (`17,952` total, `130.46 s` wall time).

---

## 1. Executive Summary

- **Verdict tally:** **2/6 supported (H5, H6); 4/6 refuted (H1, H2, H3, H4).** All three controls pass (**C1, C2, C3 = PASS**; `0/1,584` clamped C2 relabeling asymmetries, max diff `1.55e-15`).
- **The Override Paradox (H4 refuted):** Adding a direct human-to-human escalation bypass `H1 → H2` around a midstream AI veto gate `A` does **not** restore 4-node human-AI integration. Instead, increasing override probability `α` from `0.00` to `0.50` **slashes full-system `Φ_4` by 78.9%** under both `AND` (`0.085389 → 0.018021` bits) and `MIXED` (`0.170778 → 0.036042` bits), while immediately **expelling `A` from the winning complex (`P(A ∈ S*) = 0.0%` for every `α ∈ [0, 1]`)** and supercharging the surviving 3-node human-outcome triad `{H1, H2, O}` (`AND` winning `Φ*`: `0.090743 → 0.181485` bits, `2.13×` above `serial_mid`; `MIXED` winning `Φ*`: `0.430994 → 1.451882` bits, `4.25×` above `serial_mid`).
- **No Selective Upstream Expulsion in a Strict Serial Ring (H2 refuted):** Because a strict serial veto cascade `H1 → A → H2 → O → H1` contains only one directed feedback loop, every proper subset breaks the loop (`Φ_s = 0`). Whenever the cascade integrates at all (`1/16` states under `AND`, `4/16` under `MIXED`, `16/16` under `XOR`), the winning complex is always the full 4-node system `{H1, A, H2, O}` (`P(H1) = P(A) = P(H2) = P(O) = 100.0%`). A midstream AI veto shrinks the *state-space basin* of integration rather than selectively expelling `H1`.
- **Exact Positional Invariance in a Serial Ring (H3 refuted):** Under `MIXED` (`H1, H2 = XOR`, `A = AND`), permuting `A` across `serial_up`, `serial_mid`, and `serial_down` yields identical mean `Φ_4 = 0.341555` bits (relative spread `3.25e-16`). Because `O` is a noisy `COPY` of its single predecessor, shifting `A` around the single 4-cycle shifts the MIP cut (`{H1, A, H2O}` vs `{H1, AH2, O}`) without changing `Φ_4`.
- **Rule-Dependent Reversal Between Parallel and Serial Veto (H1 refuted):** Under homogeneous `AND`, `parallel` beats `serial_mid` by `+37.2%` (`0.117179` vs `0.085389` bits). Under `MIXED`, however, `parallel` **collapses completely to `Φ_4 = 0.000000` bits** across all 16 states and all 3 noise levels (with `P(A ∈ S*) = 0.0%`), whereas `serial_mid` sustains `0.341555` bits. Under `XOR`, `serial_mid` (`1.366220`) doubles `parallel` (`0.683110`, `2.00×`).

---

## 2. Hypothesis Scorecard

| Hypothesis | Verdict | Pre-Registered Criterion | Observed Result |
|---|---|---|---|
| **H1** | **REFUTED** | `parallel > serial_mid` mean `Φ_4` under both `AND` and `MIXED` | `AND`: `0.117179 > 0.085389` (holds); `MIXED`: `0.000000 < 0.341555` (fails — complete collapse) |
| **H2** | **REFUTED** | In `serial_mid`, `P(H1) < P(H2)` and `P(H1) < P(A)` under `AND` and `MIXED` | `P(H1) = P(A) = P(H2) = 100.0%` in both `AND` and `MIXED` (full 4-node complex wins whenever `Φ* > 0`) |
| **H3** | **REFUTED** | Under `MIXED`, `serial_{up,mid,down}` relative spread `> 0.15` with `serial_mid` lowest | `up = 0.341555`, `mid = 0.341555`, `down = 0.341555` (relative spread `3.25e-16`; exact invariance) |
| **H4** | **REFUTED** | In `override_mid`, `α: 0.0 → 0.5` increases both `Φ_4` and `P(H1)` under `AND` and `MIXED` | `Φ_4` drops `-78.9%` in both `AND` (`0.085389 → 0.018021`) and `MIXED` (`0.170778 → 0.036042`); `P(H1) = 100.0%` at both |
| **H5** | **SUPPORTED** | At `α = 1.0`, `max Φ_4 < 1e-12` and `P(A) = 0.0%` across all rules & noises | `max Φ_4 = 0.000000`, `max P(A) = 0.0%` across all 9 `(rule, ε)` cells; `{H1, H2, O}` is the sole winning complex |
| **H6** | **SUPPORTED** | Connected main archs (`α < 1.0`): `XOR > MIXED > AND` and strict noise decay `0.02 > 0.05 > 0.15` | `XOR (0.605851) > MIXED (0.163347) > AND (0.064300)`; strict monotonic decay in all 3 rule families |

---

## 3. Core Quantitative Results (Pooled Across `ε ∈ {0.02, 0.05, 0.15}`)

| Rule | Architecture | Mean `Φ_4` (bits) | Mean Win `Φ*` (bits) | Full-System Win Rate | `P(H1)` | `P(A)` | `P(H2)` | `P(O)` |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| `AND` | `serial_up` / `mid` / `down` | `0.085389` | `0.085389` | `6.3%` | `100.0%` | `100.0%` | `100.0%` | `100.0%` |
| `AND` | `parallel` | `0.117179` | `0.120220` | `4.2%` | `100.0%` | `66.7%` | `66.7%` | `100.0%` |
| `AND` | `override_mid (α=0.00)` | `0.085389` | `0.090743` | `0.0%` | `100.0%` | `0.0%` | `100.0%` | `100.0%` |
| `AND` | `override_mid (α=0.25)` | `0.029232` | `0.090743` | `0.0%` | `100.0%` | `0.0%` | `100.0%` | `100.0%` |
| `AND` | `override_mid (α=0.50)` | `0.018021` | `0.137146` | `0.0%` | `100.0%` | `0.0%` | `100.0%` | `100.0%` |
| `AND` | `override_mid (α=0.75)` | `0.008411` | `0.159293` | `0.0%` | `100.0%` | `0.0%` | `100.0%` | `100.0%` |
| `AND` | `override_mid (α=1.00)` | `0.000000` | `0.181485` | `0.0%` | `100.0%` | `0.0%` | `100.0%` | `100.0%` |
| `MIXED` | `serial_up` / `mid` / `down` | `0.341555` | `0.341555` | `25.0%` | `100.0%` | `100.0%` | `100.0%` | `100.0%` |
| `MIXED` | `parallel` | `0.000000` | `0.174591` | `0.0%` | `66.7%` | `0.0%` | `50.0%` | `100.0%` |
| `MIXED` | `override_mid (α=0.00)` | `0.170778` | `0.430994` | `0.0%` | `100.0%` | `0.0%` | `100.0%` | `100.0%` |
| `MIXED` | `override_mid (α=0.25)` | `0.058465` | `0.491810` | `0.0%` | `100.0%` | `0.0%` | `100.0%` | `100.0%` |
| `MIXED` | `override_mid (α=0.50)` | `0.036042` | `0.906524` | `0.0%` | `100.0%` | `0.0%` | `100.0%` | `100.0%` |
| `MIXED` | `override_mid (α=0.75)` | `0.016822` | `1.260690` | `0.0%` | `100.0%` | `0.0%` | `100.0%` | `100.0%` |
| `MIXED` | `override_mid (α=1.00)` | `0.000000` | `1.451882` | `0.0%` | `100.0%` | `0.0%` | `100.0%` | `100.0%` |
| `XOR` | `serial_up` / `mid` / `down` | `1.366220` | `1.366220` | `100.0%` | `100.0%` | `100.0%` | `100.0%` | `100.0%` |
| `XOR` | `parallel` | `0.683110` | `0.683110` | `100.0%` | `100.0%` | `100.0%` | `100.0%` | `100.0%` |
| `XOR` | `override_mid (α=0.00)` | `0.056812` | `0.411648` | `12.5%` | `100.0%` | `20.0%` | `100.0%` | `100.0%` |
| `XOR` | `override_mid (α=0.50)` | `0.000000` | `0.815348` | `0.0%` | `100.0%` | `0.0%` | `100.0%` | `100.0%` |
| `XOR` | `override_mid (α=1.00)` | `0.000000` | `1.451882` | `0.0%` | `100.0%` | `0.0%` | `100.0%` | `100.0%` |

### Noise Attenuation (H6, Connected Main Architectures `α < 1.0`)

- `AND`: `ε = 0.02 → 0.085235`, `ε = 0.05 → 0.071018`, `ε = 0.15 → 0.036646`
- `MIXED`: `ε = 0.02 → 0.213963`, `ε = 0.05 → 0.180324`, `ε = 0.15 → 0.095753`
- `XOR`: `ε = 0.02 → 0.793786`, `ε = 0.05 → 0.668852`, `ε = 0.15 → 0.354916`

### MIP Cut Structure (`ε = 0.05`)

- In `serial_mid`, the dominant 4-node MIP cut is the 3-part partition `{H1, A, H2O}`, whereas in `serial_down` it shifts to `{H1, AH2, O}` — confirming that moving `A` shifts the weakest causal seam even while leaving `Φ_4` invariant.
- In `override_mid` at `α = 0.50`, the 4-node MIP cut collapses to the 2-part bipartition `{A, H1H2O}`, isolating `A` cleanly from the human-outcome triad.

---

## 4. Controls

- **C1 (Feedforward Null Control — PASS):** `serial_ff` at `ε = 0.05` across `{AND, XOR, MIXED}` yielded `max Φ_4 = 0.000000` across all 48 state evaluations.
- **C2 (Node-Relabeling Invariance — PASS on clamped `Φ_s`):** Under `π = (2, 0, 3, 1)` across `1,584` `(network, state, subset)` pairs, `0/1,584` clamped asymmetries exceeded `1e-6` (`max |ΔΦ_clamped| = 1.554e-15`). Raw unclamped `sia.phi` exhibited `33/1,584` asymmetries up to `1.098801` bits (logged as Defect D2).
- **C3 (TPM Normalization & Conditional Independence — PASS):** All 84 TPMs satisfied `[0, 1]` bounds, PyPhi LOLI state ordering, `max_row_err = 2.22e-16`, and `max_ci_residual = 2.22e-16`.

---

## 5. PyPhi 4.0 Upstream Defect Audit (Read-Only)

All inspections were strictly read-only against `/workspace/obgs-venv/lib/python3.13/site-packages/pyphi/` (`0/77` PyPhi files modified; SHA-256 verified before and after). **9/9** defects reproduced:

| ID | Defect | Source Reference | Reproduction in This Study |
|---|---|---|---|
| **D1** | Negative raw `sia.phi` values | `pyphi/new_big_phi/__init__.py:297` | `430` negative raw values in sweep; `min = -1.779757` bits |
| **D2** | Raw `sia.phi` node-relabeling asymmetry | `pyphi/new_big_phi/__init__.py:297` | `33/1,584` pairs under `π=(2,0,3,1)`; max `1.098801` bits on `serial_mid AND ε=0.05 s=(1,1,1,0)` (`-1.098801` vs `+1.47e-16`); `0/1,584` clamped |
| **D3** | `_cut_matrices(4, symmetric=True)` returns asymmetric matrices | `pyphi/partition.py:721` | `32/63` (`50.8%`) matrices satisfy `m != m.T` |
| **D4** | `StateUnreachableError` at `ε=0` + pickle message doubling | `pyphi/validate.py:121`, `pyphi/exceptions.py:13` | `100` unreachable errors on `serial_mid AND ε=0`; `pickle.loads(pickle.dumps(e))` doubles message length (`58 → 104` chars) |
| **D5** | `VALIDATE_SUBSYSTEM_STATES = False` bypassed by `backward_tpm` | `pyphi/subsystem.py:110`, `pyphi/tpm.py:699` | Still raises `7/16` `StateUnreachableError`s on full 4-node subsystem when validation flag is `False` |
| **D6** | `NullSystemIrreducibilityAnalysis.to_json()` crashes + tie-drop warnings | `pyphi/new_big_phi/__init__.py:168`, `pyphi/warnings.py:21` | Raises `KeyError: '_ties'`; `jsonify.dumps(sia)` emits `16/16` tie-dropping warnings on `parallel AND ε=0.05` |
| **D7** | Dead-code `if partitions == "GENERAL":` branch | `pyphi/new_big_phi/__init__.py:352` | Present verbatim at line 352 |
| **D8** | `copy.deepcopy(Subsystem)` strips `ExplicitTPM` subclassing | `pyphi/tpm.py:157` | `effect_tpm` degrades `ExplicitTPM → ndarray`; `sia(deepcopy(ss))` crashes with `AttributeError: 'numpy.ndarray' object has no attribute 'marginalize_out'` |
| **D9** | Import-time CWD side effect creating `__pyphi_cache__/config` | `pyphi/conf.py:1001` | `PYPHI_MANAGED_CONFIG_PATH.parent.mkdir(parents=True, exist_ok=True)` runs unconditionally on `import pyphi`, crashing with `OSError: [Errno 28] No space left on device` when CWD is on an inode-exhausted filesystem |

### Environment Disclosure
The Python environment contains a 7-line stub at `/workspace/obgs-venv/lib/python3.13/site-packages/graphillion.py` (raising `RuntimeError` if `setset` is instantiated) because `graphillion` could not be built on this Linux box. Whole-system `pyphi.new_big_phi.sia()` does not invoke `graphillion`, so this stub was never called during the study.
