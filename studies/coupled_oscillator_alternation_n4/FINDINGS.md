# Findings: Coupled Oscillator Alternation (`n = 4`)

**Study:** `studies/coupled_oscillator_alternation_n4`  
**Branch:** `study/dec18-oscillator-alternation-n4`  
**Date:** 2026-12-18  
**Instrument:** Exact IIT 4.0 via `pyphi.new_big_phi.sia()` (`162` networks, `28,512` exact `sia()` calls) and `pyphi.new_big_phi.phi_structure(..., relations_kwargs={"relation_computation": "ANALYTICAL"})` (`48` networks, `702` reachable states evaluated; `66` unreachable deterministic states skipped cleanly, `0` runtime errors). Total runtime: `933.60 s` with `--jobs 2`.

---

## 1. Executive Summary & Hypothesis Verdicts

**Bottom line:** **H3 supported; H1, H2, H4, H5, H6 refuted.** Controls **C1–C3 pass** (`0/384` clamped relabeling asymmetries, `0/77` PyPhi files modified).

Dynamic turn-taking oscillators (`ALT = {NOT, XOR, XNOR}`) do achieve higher grand-mean full-system integration than synchronous lockstep (`SYNC = {COPY, MAJ, AND}`), `0.213731` vs. `0.182312` bits (`+17.2%`, ratio `1.1723×`), and lower state-by-state variance (`CV = 2.2377` vs. `2.5242` at `eps = 0.05`), **but** the relationship is far richer than "alternation beats lockstep":

1. **System `Φ_4` and Φ-structure (`|D|`, `|R|`, `Φ_structure`) dissociate sharply:** Pure unidirectional 1-input rings (`NOT` and `COPY` at `b = 0.0, m = 0.0, eps = 0.05`) maximize `Φ_4` at `1.508465` bits (`2.000000` bits deterministic) with `CV = 0.0000` and `16/16` full-system wins, yet produce sparse Φ-structures (`|D| = 4.00`, `|R| = 1.00`, `big_phi = 4.3985`). By contrast, synchronous `MAJ` at `b = 0.5, m = 0.0, eps = 0.05` has `13.7×` lower `Φ_4` (`0.109681` bits) yet generates `876.13` relations (`|D| = 5.00`, `big_phi = 98.4406`). Across the `eps = 0.05` Φ-structure slice, `SYNC` (`|D| = 4.97`, `|R| = 207.74`) beats `ALT` (`|D| = 4.87`, `|R| = 178.32`).
2. **Exact even-ring gauge symmetry between `NOT` and `COPY`:** On a 4-node ring, `NOT` and `COPY` are mathematically conjugate for **all** `(b, m, eps)` under the staggered bit-flip map `g(x) = (x_0, 1 - x_1, x_2, 1 - x_3)` (max TPM conjugacy error `1.11e-16`). Self-inertia `m = 0.25` shifts *which* states peak—`(0,1,0,1)/(1,0,1,0)` in `NOT` (`0.623790` vs. `0.499398`) versus `(0,0,0,0)/(1,1,1,1)` in `COPY` (`0.623790` vs. `0.499398`)—while leaving state-averaged `Φ_4` strictly identical (`|Δ| = 1.90e-16`).
3. **New PyPhi 4.0 upstream bug (`D9`):** At `b = 0.0, m = 0.50, eps = 0.05`, where `NOT` and `COPY` are still exact gauge conjugates (`1.11e-16`), PyPhi 4.0 returns **clamped `Φ_4 = 0.092697` for `NOT` vs. `0.070701` for `COPY` (`+23.73%`)**, violating binary state-label invariance on `8/16` states (max clamped error `0.175963` bits). Root cause: `system_intrinsic_information()` (`pyphi/new_big_phi/__init__.py:370`) breaks ties in maximal cause/effect states lexicographically / by floating-point rounding, and `sia()` evaluates partitions only against that single tie-broken `system_state`.

| Hypothesis | Pre-Registered Criterion | Observed Result | Verdict |
|---|---|---|---|
| **H1** | `mean(Φ_4 | ALT) / mean(Φ_4 | SYNC) >= 1.25` | `0.213731 / 0.182312 = 1.1723×` (`+17.2%`, below `1.25×`) | **Refuted** |
| **H2** | `NOT = COPY` at `m=0` AND `>= 10%` divergence at `m=0.25, 0.50` | `|Δ| = 0.0` at `m=0`; `1.90e-16` at `m=0.25` (exact gauge symmetry); `23.73%` at `m=0.50` is PyPhi bug D9 | **Refuted** |
| **H3** | `CV(ALT) < CV(SYNC)` at `eps=0.05` AND `NOT(m=0.25)` alt > hom states | `CV = 2.2377 < 2.5242` AND `0.623790 > 0.499398` (`+24.9%`) | **Supported** |
| **H4** | `mean(|D| | ALT) > SYNC` AND `mean(|R| | ALT) > SYNC` (`eps=0.05`) | `|D|: 4.87 vs. 4.97`; `|R|: 178.32 vs. 207.74` (`MAJ` drives `SYNC` lead) | **Refuted** |
| **H5** | `b: 0 → 1` (`m=0, eps=0.05`) increases `XOR, XNOR, MAJ` and decreases `NOT, COPY` | `NOT, COPY` drop (`-1.347568`); `MAJ` rises (`+0.293484`), `AND` rises (`+0.087814`); **`XOR, XNOR` drop `-74.7%`** (`0.455427 → 0.115111`) | **Refuted** |
| **H6** | `2-2` MIP share `ALT > SYNC` AND human vs. AI/out inclusion within `±5 pp` | Inclusion gap is `0.00 pp` across all 6 rules, but `2-2` share is `26.35%` in `ALT` vs. `42.37%` in `SYNC` (`ALT` cuts via `1-1-2` `56.71%`) | **Refuted** |

---

## 2. Per-Rule Summary Across the 162-Network Grid & Φ-Structure Slice

| Rule | Family | Grand Mean `Φ_4` | Mean Winning `Φ` | Full 4-Node Win Rate | Mean `CV` (`eps=0.05`) | Mean `|D|` (`eps=0.05`) | Mean `|R|` (`eps=0.05`) | Mean `big_phi` (`eps=0.05`) |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| `NOT` | `ALT` | `0.334646` | `0.392731` | `59.49%` | `1.1857` | `5.03` | `103.60` | `12.4922` |
| `COPY` | `SYNC` | `0.331897` | `0.389982` | `58.87%` | `1.2279` | `5.03` | `103.60` | `12.4922` |
| `XOR` | `ALT` | `0.153274` | `0.186865` | `50.00%` | `2.7637` | `4.79` | `206.98` | `22.3626` |
| `XNOR` | `ALT` | `0.153274` | `0.186865` | `50.00%` | `2.7637` | `4.79` | `224.39` | `23.5626` |
| `AND` | `SYNC` | `0.114855` | `0.185843` | `21.02%` | `3.7822` | `4.43` | `122.16` | `22.5547` |
| `MAJ` | `SYNC` | `0.100184` | `0.238121` | `32.08%` | `2.5625` | `5.46` | `397.47` | `49.5377` |

### Key Structural Mechanisms
- **Why `XOR`/`XNOR` collapse under bidirectional cross-coupling (`b = 0 → 1`, `m = 0, eps = 0.05`):** At `b = 0`, `XOR(u, s)` couples each node to both its upstream neighbor and itself, yielding `Φ_4 = 0.455427`, `|D| = 6.00`, `|R| = 241.81`, `big_phi = 45.2810`. At `b = 1`, `XOR(u, v)` connects node `i` only to opposite-parity neighbors `(i-1, i+1)`—turning the 4-ring into a bipartite `K_{2,2}` without self-loops, slashing `Φ_4` by `74.7%` (`0.115111`) and collapsing `|D|` to `1.00` and `|R|` to `1.00`. By contrast, 3-input `MAJ(u, v, s)` retains `s` inside its quorum vote, jumping `+415.1%` (`0.070701 → 0.364185`).
- **MIP Cut Topology:** Across positive-`Φ_4` full-system states, `ALT` partitions into `1-1-2` (`241/425 = 56.71%`), `2-2` (`112/425 = 26.35%`), `1-1-1-1` (`72/425 = 16.94%`), and `1-3` (`0/425 = 0.00%`). `SYNC` partitions into `1-1-2` (`165/354 = 46.61%`), `2-2` (`150/354 = 42.37%`), `1-1-1-1` (`33/354 = 9.32%`), and `1-3` (`6/354 = 1.69%`).

---

## 3. Controls (C1–C3)

- **C1 (Disconnected / Null Baselines): PASS.** Independent noise (`P = 0.5`) yields `max Φ_4 = 0.000000`; disconnected self-copy (`eps = 0.05`) yields `max Φ_4 = 0.000000` across all 16 states.
- **C2 (Node-Relabeling Invariance): PASS.** Across `384` paired checks (cyclic rotation `(1,2,3,0)` and reversal `(3,2,1,0)` on `12` networks `× 16` states), clamped `Φ_4` shows `0 / 384` asymmetries (`max |ΔΦ_4| = 6.66e-16`). Raw signed `sia.phi` shows `80 / 384` asymmetries up to `0.788385` bits (logged as D3).
- **C3 (PyPhi On-Disk Integrity): PASS.** Pre- and post-run SHA-256 checksums of all `77` `.py` files under `/workspace/obgs-venv/lib/python3.13/site-packages/pyphi/` match `100%` (`0` files modified).

### Environment Disclosure: `graphillion.py` Stub
An unused 401-byte stub exists at `/workspace/obgs-venv/lib/python3.13/site-packages/graphillion.py` (SHA-256: `9a83063404b8821364a844e6fd9ee815cb512361a266071abe72d961ff30e65f`) because `graphillion` could not be compiled on this box. Whole-system `sia()` never touches it. Calling `phi_structure()` with PyPhi's default `RELATION_COMPUTATION="CONCRETE"` raises `RuntimeError: graphillion stub: setset is not available` at `pyphi/relations.py:232`. Passing PyPhi's built-in exact `relations_kwargs={"relation_computation": "ANALYTICAL"}` bypasses `graphillion` completely and computes exact IIT 4.0 relation counts `|R|` and `sum_phi_relations`.

---

## 4. PyPhi 4.0 Upstream Defect Audit (`8/9` Reproduced, Read-Only)

Full machine-readable reproducer log: `results/pyphi_audit.json`.

| ID | Defect | Location (`file:line`) | Reproduced? | Exact Observation |
|---|---|---|---|---|
| **D1** | Bijective-subset `StateUnreachableError` | `pyphi/validate.py:121-132`; `pyphi/subsystem.py:110-111` | **Yes** | On exact `16×16` permutation TPMs (`NOT` & `COPY` at `b=0, m=0, eps=0`), `0/16` full states are unreachable yet **`88/160` (55.0%)** subset calls raise `StateUnreachableError` for each rule (`176/320` total). |
| **D2** | Negative raw `sia.phi` | `pyphi/new_big_phi/__init__.py:310-370` | **Yes** | **`8,677 / 28,512` (30.43%)** exact `sia()` calls returned negative raw `sia.phi` (min `-1.321928` bits). |
| **D3** | Raw `sia.phi` node-relabeling asymmetry | `pyphi/new_big_phi/__init__.py:310-370`; `pyphi/partition.py` | **Yes** | **`80 / 384`** paired rotation/reversal checks showed raw `sia.phi` asymmetry (max `0.788385` bits), while clamped `Φ_4` had `0 / 384`. |
| **D4** | `_cut_matrices(4, symmetric=True)` asymmetry | `pyphi/partition.py:721-745` | **Yes** | **`32 / 63` (50.79%)** returned matrices are asymmetric despite `symmetric=True`. |
| **D5** | `StateUnreachableError` pickle message doubling | `pyphi/exceptions.py:13-19` | **Yes** | `pickle.loads(pickle.dumps(err))` doubles the wrapper text (`"The state The state (0, 1, 0, 1) cannot be reached... cannot be reached..."`). |
| **D6** | `VALIDATE_SUBSYSTEM_STATES = False` bypass | `pyphi/subsystem.py:110-113`; `pyphi/tpm.py:699` | **No** (on `NOT` subset `(0,1)`) | Not triggered on `NOT` subset `(0,1)` because the backward TPM for that subset remained non-singular; remains a known bug on singular backward TPMs. |
| **D7** | Serialization, `deepcopy`, and `CONCRETE` relations | `pyphi/new_big_phi/__init__.py:159-168`; `pyphi/relations.py:232,359,385` | **Yes** | `NullSystemIrreducibilityAnalysis().to_json()` raises `KeyError: '_ties'`; `sia(copy.deepcopy(sub))` raises `AttributeError: 'numpy.ndarray' object has no attribute 'marginalize_out'`; `jsonify.dumps(sia)` emits `7` tie-loss warnings; default `CONCRETE` relations fail on `graphillion` stub. |
| **D8** | Dead-code `if partitions == "GENERAL":` | `pyphi/new_big_phi/__init__.py:352` | **Yes** | Unreachable branch inside `sia()` after `partitions` has already been converted to an iterable of partition objects. |
| **D9** | **NEW: State-value gauge-symmetry violation in clamped `Φ_4`** | `pyphi/new_big_phi/__init__.py:370` | **Yes** | `NOT` and `COPY` at `b=0, m=0.5, eps=0.05` are exact gauge conjugates (`g(x) = (x_0, 1-x_1, x_2, 1-x_3)`, max TPM error `1.11e-16`), yet PyPhi returns different **clamped** `Φ_4` on **`8/16` states** (max `|ΔΦ_4| = 0.175963` bits; e.g. `NOT(0000) = 0.000000` vs. `COPY(0101) = 0.107812`), inflating mean `Φ_4` by `+23.73%` (`0.092697` vs. `0.070701`). |

---

## 5. Reproduction

```bash
# Fast CI verification (< 20 s):
PYPHI_WELCOME_OFF=yes /workspace/obgs-venv/bin/python studies/coupled_oscillator_alternation_n4/run_study.py --quick

# Full 162-network + 48-network phi_structure study (~15.5 min):
PYPHI_WELCOME_OFF=yes /workspace/obgs-venv/bin/python studies/coupled_oscillator_alternation_n4/run_study.py --jobs 2
```
