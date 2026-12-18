# Findings: Hub Star vs. Ring Homotopy (n = 4)

**Study:** `hub_star_vs_ring_homotopy_n4`  
**Date:** 2026-12-18  
**Branch:** `study/dec18-star-vs-ring-n4`  
**Engine:** Exact IIT 4.0 via pinned PyPhi `pyphi-1.2.1.dev1470+gb78d0e342` (`pyphi.new_big_phi.sia()`, `PROGRESS_BARS = False`, `PARALLEL = False`, `--jobs 2`, `0/77` PyPhi `.py` files modified)  
**Scale:** `n = 4` nodes `(H1, H2, A, O)`, **105 unique evaluations** (75 main homotopy x coupling x rule cells at `eps = 0.05` + 30 additional corner noise cells at `c = 1.0`), **18,480** grid `sia()` calls + **3,168** C2 relabeling `sia()` calls = **21,648 exact `sia()` calls** (runtime `110.51 s`; `--quick` runtime `11.52 s`).

---

## 1. Executive Summary & Hypothesis Verdicts (H1–H6)

| ID | Pre-Registered Claim | Observed Exact Value | Verdict |
|---|---|---|---|
| **H1** | At `c = 1.0, eps = 0.05`, `Phi_4(ring) > Phi_4(hybrid) > Phi_4(star)` with `ring - star >= 0.05` | `star = 0.057103`, `hybrid (alpha=0.50) = 0.034530`, `ring = 0.152700`; `ring - star = +0.095598` bits, **but hybrid dips below both endpoints** | **REFUTED** |
| **H2** | Hub skew `S(star) - S(ring) >= 0.10` AND `human_inc(ring) > human_inc(star)` | `S(star) = +0.263889`, `S(ring) = 0.000000` (`diff = +0.263889`); `human_inc` rises from `23.61%` to `39.58%` | **SUPPORTED** |
| **H3** | Full 4-node complex win rate `ring - star >= 0.15` (15 pp) | `star = 10.42%` (`5/48`), `hybrid = 2.08%` (`1/48`), `ring = 18.75%` (`9/48`); `ring - star = +8.33 pp` (`< 15 pp`) | **REFUTED** |
| **H4** | Pooled over `alpha` at `c = 1.0, eps = 0.05`: `XOR > AND > MAJ` (`>= 0.10`, `>= 0.02`) | `AND = 0.133225 > XOR = 0.064404 > MAJ = 0.048763` (`XOR - AND = -0.068821`, `AND - MAJ = +0.084463`) | **REFUTED** |
| **H5** | Monotone non-increasing `Phi_4(eps)` across `eps in {0.0, 0.01, 0.05, 0.15, 0.30, 0.50}` on all 6 star/ring corners, reaching `0.0` at `eps = 0.50` | All 6/6 corner series strictly/weakly monotone non-increasing, all reach `0.000000` at `eps = 0.50` | **SUPPORTED** |
| **H6** | At least 5 distinct PyPhi 4.0 upstream defects reproduced live with `0/77` PyPhi files modified | **8/8** distinct upstream defects reproduced live with exact `file:line` references; `0/77` PyPhi files modified | **SUPPORTED** |

**Core scientific finding:** Decentralizing a 4-node hub-and-spoke organization into a symmetric bidirectional ring multiplies mean whole-system integration `Phi_4` by **2.67x** (`0.057103 -> 0.152700` bits), eliminates algorithmic hub skew (`+26.39 pp -> 0.00 pp`), and raises human inclusion from `23.61%` to `39.58%`. **However, the transition is non-monotone (U-shaped):** a 50/50 hybrid (`alpha = 0.50`) suffers a sharp integration valley (`Phi_4 = 0.034530` bits, full 4-node win rate `2.08%`) while *amplifying* hub `A` dominance to **`+55.73 pp`** (`P(A) = 89.58%` vs `P(H) = 33.85%`). Halfway decentralization—adding peer links without dismantling the hub—produces the worst of both worlds.

---

## 2. Controls (C1–C3) & Environment Disclosure

- **C1 (Null control): PASS.** At `eps = 0.50` (all 6 corner evaluations) and `c = 0.0` (all 15 main-grid evaluations), every subsystem in every state yields exact `0.000000` (`eps05_max_phi = 0.0`, `c0_max_phi = 0.0`).
- **C2 (Node-relabeling invariance): CLAMPED PASS / RAW FAIL.** Permuting `(H1, H2, A, O) -> (O, A, H2, H1)` across 9 representative cells (`alpha in {0.0, 0.5, 1.0}` x `{AND, XOR, MAJ}` at `c = 1.0, eps = 0.05`; `1,584` paired `sia()` calls):
  - **Clamped `max(0.0, sia.phi)`:** `0 / 1,584` mismatches (`max_clamped_diff = 0.000000`).
  - **Raw `sia.phi`:** `177 / 1,584` mismatches (`max_raw_diff = 1.663327` bits), directly caused by PyPhi's `shortcircuit_func=utils.is_falsy` early-stop on the first non-positive partition (Defect D2).
- **C3 (Pinned PyPhi integrity): PASS.** All `77 / 77` `.py` files in `pyphi` match their SHA-256 digests in `pyphi-1.2.1.dev1470+gb78d0e342.dist-info/RECORD` (`0 / 77` modified).
- **Environment disclosure (`graphillion.py` stub):** The shared virtual environment contains a 401-byte stub at `/workspace/obgs-venv/lib/python3.13/site-packages/graphillion.py` because `graphillion` could not be built on this box. Its `setset` class raises `RuntimeError` if called; whole-system `pyphi.new_big_phi.sia()` never invokes `graphillion`, so this stub was completely unused during all 21,648 `sia()` calls.

---

## 3. Homotopy Sweep Results (`c = 1.0, eps = 0.05`)

### 3.1 Pooled Across `{AND, XOR, MAJ}` (48 state-rule instances per `alpha`)

| `alpha` | Topology | Mean `Phi_4` (bits) | Mean Win `Phi` (bits) | Full-4 Win Rate | Hub `A` Inclusion | Human `{H1, H2}` Inclusion | Hub Skew `A - H` |
|---:|---|---:|---:|---:|---:|---:|---:|
| `0.00` | Pure Star Hub | `0.057103` | `0.174852` | `10.42%` | `50.00%` | `23.61%` | `+26.39 pp` |
| `0.25` | Star-leaning Hybrid | `0.063542` | `0.221063` | `6.25%` | `91.67%` | `37.50%` | `+54.17 pp` |
| `0.50` | 50/50 Hybrid | `0.034530` | `0.199777` | `2.08%` | `89.58%` | `33.85%` | `+55.73 pp` |
| `0.75` | Ring-leaning Hybrid | `0.102778` | `0.231361` | `12.50%` | `77.08%` | `47.40%` | `+29.69 pp` |
| `1.00` | Pure Ring | `0.152700` | `0.267626` | `18.75%` | `39.58%` | `39.58%` | `0.00 pp` |

### 3.2 Per-Rule Breakdown at `c = 1.0, eps = 0.05`

| `alpha` | Rule | Mean `Phi_4` | Max `Phi_4` | Mean Win `Phi` | Full-4 Win Rate | Hub `A` Inc | Human Inc | Hub Skew |
|---:|---|---:|---:|---:|---:|---:|---:|---:|
| `0.00` | `AND` | `0.116335` | `1.861354` | `0.281042` | `6.25%` | `50.00%` | `20.83%` | `+29.17 pp` |
| `0.00` | `XOR` | `0.054973` | `0.219893` | `0.054973` | `25.00%` | `25.00%` | `25.00%` | `0.00 pp` |
| `0.00` | `MAJ` | `0.000000` | `0.000000` | `0.188540` | `0.00%` | `75.00%` | `25.00%` | `+50.00 pp` |
| `0.50` | `AND` | `0.058297` | `0.932747` | `0.223771` | `0.00%` | `75.00%` | `20.31%` | `+54.69 pp` |
| `0.50` | `XOR` | `0.030779` | `0.492458` | `0.145405` | `6.25%` | `93.75%` | `56.25%` | `+37.50 pp` |
| `0.50` | `MAJ` | `0.014516` | `0.116128` | `0.230156` | `0.00%` | `100.00%` | `25.00%` | `+75.00 pp` |
| `1.00` | `AND` | `0.182093` | `2.913482` | `0.326446` | `6.25%` | `31.25%` | `31.25%` | `0.00 pp` |
| `1.00` | `XOR` | `0.115111` | `0.460445` | `0.115111` | `25.00%` | `25.00%` | `25.00%` | `0.00 pp` |
| `1.00` | `MAJ` | `0.160897` | `0.643586` | `0.361321` | `25.00%` | `62.50%` | `62.50%` | `0.00 pp` |

### 3.3 Coupling Sweep (`eps = 0.05`, pooled across `{AND, XOR, MAJ}`)

| Coupling `c` | Star (`alpha = 0.0`) `Phi_4` | Hybrid (`alpha = 0.5`) `Phi_4` | Ring (`alpha = 1.0`) `Phi_4` |
|---:|---:|---:|---:|
| `0.00` | `0.000000` | `0.000000` | `0.000000` |
| `0.25` | `0.004621` | `0.004523` | `0.015151` |
| `0.50` | `0.013785` | `0.016348` | `0.045948` |
| `0.75` | `0.028346` | `0.037876` | `0.091541` |
| `1.00` | `0.057103` | `0.034530` | `0.152700` |

Notice an additional non-monotonicity: at `alpha = 0.50`, `Phi_4` actually peaks at `c = 0.75` (`0.037876`) and dips slightly at `c = 1.00` (`0.034530`), whereas both pure endpoints grow smoothly with coupling `c`.

### 3.4 Corner Noise Sweep (`c = 1.0`, H5)

| Corner | `eps = 0.00` | `eps = 0.01` | `eps = 0.05` | `eps = 0.15` | `eps = 0.30` | `eps = 0.50` | Monotone? |
|---|---:|---:|---:|---:|---:|---:|---|
| Star `AND` | `0.187500` | `0.169364` | `0.116335` | `0.051153` | `0.014485` | `0.000000` | Yes |
| Star `XOR` | `0.062500` | `0.060978` | `0.054973` | `0.040447` | `0.019688` | `0.000000` | Yes |
| Star `MAJ` | `0.000000` | `0.000000` | `0.000000` | `0.000000` | `0.000000` | `0.000000` | Yes |
| Ring `AND` | `0.250000` | `0.234978` | `0.182093` | `0.090504` | `0.024231` | `0.000000` | Yes |
| Ring `XOR` | `0.125000` | `0.123162` | `0.115111` | `0.089999` | `0.043308` | `0.000000` | Yes |
| Ring `MAJ` | `0.184461` | `0.179839` | `0.160897` | `0.112002` | `0.045779` | `0.000000` | Yes |

---

## 4. PyPhi 4.0 Upstream Defect Audit (`8/8` Reproduced)

Full machine-readable evidence is recorded in [`results/pyphi_audit.json`](results/pyphi_audit.json).

1. **D1 — Unclamped negative raw `sia.phi`** (`pyphi/new_big_phi/__init__.py:251-256`): **2,147** negative raw `sia.phi` values across the 18,480 grid calls; minimum `-4.307221` bits (`alpha=0, c=1, AND, eps=0.01, state=(0,1,1,1), subset=(H1,H2,A,O)`).
2. **D2 — Short-circuit early-stop breaks raw relabeling invariance** (`pyphi/new_big_phi/__init__.py:115-117,389`): `MapReduce(..., shortcircuit_func=utils.is_falsy)` halts on the first partition with `phi <= 0`, producing **177 / 1,584** raw C2 asymmetries (`max_raw_diff = 1.663327` bits; exhaustive scan on `alpha=0, AND, state=(1,0,1,0)` shows `sia()` returned `-1.663327` vs true minimum `-2.306185` across 150 partitions, 54 non-positive), while clamped `max(0, phi)` has `0 / 1,584` asymmetries.
3. **D3 — Dead-code `if partitions == "GENERAL":` guard** (`pyphi/new_big_phi/__init__.py:350-352`): Inside `if partitions is None:`, line 352 checks `if partitions == "GENERAL":` instead of `partition_scheme == "GENERAL"`, silently skipping `is_disconnecting_partition` (`3 / 64` `GENERAL` partitions on a 3-node triad leave a strongly connected graph).
4. **D4 — Subset `StateUnreachableError` on conditioned `effect_tpm` at `eps = 0.0`** (`pyphi/validate.py:121-132; pyphi/subsystem.py:110-111`): **728** live `StateUnreachableError` exceptions at `eps = 0.0`, including **68** on proper subsets of full-network states that ARE reachable in the network TPM.
5. **D5 — `StateUnreachableError` pickle message doubling** (`pyphi/exceptions.py:13-19`): **728 / 728** live `StateUnreachableError` instances double their error string upon `pickle.loads(pickle.dumps(err))` due to missing `__reduce__`.
6. **D6 — `NullSystemIrreducibilityAnalysis.to_json()` `KeyError: '_ties'`** (`pyphi/new_big_phi/__init__.py:159-165`): Unconditional `del dct["_ties"]` fails with `KeyError: '_ties'` on any `NullSIA` whose `.ties` property was not previously accessed.
7. **D7 — Missing `pyphi.__version__` attribute** (`pyphi/__init__.py:1-50`): Top-level `pyphi.__version__` raises `AttributeError` despite `pyphi-1.2.1.dev1470+gb78d0e342.dist-info` metadata.
8. **D8 — `VALIDATE_SUBSYSTEM_STATES = False` bypassed by `_backward_tpm`** (`pyphi/subsystem.py:110-113; pyphi/tpm.py:699`): Even with `pyphi.config.VALIDATE_SUBSYSTEM_STATES = False`, `Subsystem.__init__` calls `_backward_tpm`, which unconditionally raises `StateUnreachableError` (**528** times across the four `eps = 0.0` `AND`/`XOR` corners).

---

## 5. Reproduction

```bash
# Fast CI check (~11.5 s)
PYPHI_WELCOME_OFF=yes /workspace/obgs-venv/bin/python -m org_frontier.studies.hub_star_vs_ring_homotopy_n4.run --quick --jobs 2

# Full study (~110.5 s)
PYPHI_WELCOME_OFF=yes /workspace/obgs-venv/bin/python -m org_frontier.studies.hub_star_vs_ring_homotopy_n4.run --jobs 2
```
