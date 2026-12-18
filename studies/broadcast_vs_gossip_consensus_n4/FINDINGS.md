# Findings: Centralized Broadcast vs. Peer-to-Peer Gossip Consensus (`n = 4`)

**Study ID:** `broadcast_vs_gossip_consensus_n4`  
**Branch:** `study/dec18-broadcast-gossip-n4`  
**Date:** 2026-12-18  
**Instrument:** Exact IIT 4.0 via `pyphi.new_big_phi.sia()` (pinned PyPhi `b78d0e342`, `PROGRESS_BARS = False`, `PARALLEL = False`, `--jobs 2`)  
**Scale:** `128` unique networks (`108` main grid + `20` fine feedback-scan points), `22,335` exact `sia()` calls (including `768` C2 relabeling calls), runtime `294.4 s`.

## Executive Summary

Centralized 1-to-3 algorithmic broadcasting (`A -> {H1, H2, O}`) achieves **100.00% absorbing consensus** at `eps = 0.0` under both `MAJORITY` and `COPY_WEIGHTED`, yet destroys whole-system integrated information completely (`Phi_4 = 0.000000`, `Phi_max = 0.000000`). Even when full 3-follower return feedback is added (`r = 1.00`, `6` cross-edges), peer-to-peer gossip topologies average **`3.06x`** higher whole-system `Phi_4` (`0.340417` vs. `0.111338` bits), and exact-fan-in-matched decentralized `gossip_asymmetric` (`6` cross-edges) beats `broadcast_r1.00` (`6` cross-edges) by **`1.87x`** (`0.423856` vs. `0.226639` bits). Under `MAJORITY`, centralized broadcast **never** recovers whole-system integration at any feedback level `r in [0.00, 1.00]` (`Phi_4 = 0.000000` everywhere), fragmenting into hub-anchored sub-complexes with a **`+31.38 pp`** broadcaster inclusion skew, whereas static `gossip_ring` sustains `Phi_4 = 1.000000` (`eps = 0.0`) and `0.364185` (`eps = 0.05`) with **`0.00 pp`** skew.

## Hypothesis Scorecard (Pre-Registered in Commit 1)

| Hypothesis | Verdict | Key Exact Numbers |
|---|---|---|
| **H1** (Pure broadcast `r=0` yields `Phi_4=0` despite `>=99%` consensus) | **SUPPORTED** | `broadcast_r0.00` max `Phi_4 = 0.000000` across all 12 networks; `eps = 0.0` consensus = `100.00%` (`MAJORITY`: `1.000000`, `COPY_WEIGHTED`: `1.000000`). |
| **H2** (P2P gossip out-integrates broadcast with feedback & matched fan-in) | **SUPPORTED** | Pooled gossip `Phi_4 = 0.340417` vs. broadcast(`r>0`) `0.111338` (**`3.06x`**); matched 6-cross-edge `gossip_asymmetric` `0.423856` vs. `broadcast_r1.00` `0.226639` (**`1.87x`**). |
| **H3** (Broadcast requires `r >= 0.25` for 50% recovery & is monotonic across all 4 rules) | **REFUTED** | `COPY_WEIGHTED` (`r_50 = 0.50`), `OR` (`r_50 = 0.75`), and `XOR` (`r_50 = 0.75`) are strictly monotonic and delayed, **but `MAJORITY` stays `Phi_4 = 0.000000` for all `r in [0.00, 1.00]`** (`r_50 = None`, non-recovering). |
| **H4** (Broadcast skew `>= +15 pp` vs. symmetric gossip `|skew| <= 1 pp`) | **SUPPORTED** | Broadcast(`r>0`) mean skew = **`+31.38 pp`** (`+27.78 pp` at `r=0.25` to `+37.50 pp` at `r=1.00`); `gossip_ring` = **`0.00 pp`**, `gossip_pairwise` = **`-0.21 pp`**. |
| **H5** (Connected rule order `XOR > OR > MAJORITY > COPY_WEIGHTED`) | **REFUTED** | Actual pooled order on connected topologies: **`XOR (0.616153) > OR (0.115360) > COPY_WEIGHTED (0.093042) > MAJORITY (0.078954)`** (`COPY_WEIGHTED` beats `MAJORITY` by `+17.8%`). |
| **H6** (Random `gossip_pairwise` beats static `gossip_ring` at `eps = 0.15`) | **REFUTED** | At `eps = 0.15`, static `gossip_ring` (`0.281383`) beats random `gossip_pairwise` (`0.016101`) by **`17.48x`** across all 4 rules individually (causal dilution). |

## Controls (C1–C3)

- **C1 (Feedforward & Disconnected Zero Control) — PASS:** `disconnected_control` max `Phi_4 = 0.000000`; `broadcast_r0.00` max `Phi_4 = 0.000000` across all 12 networks (`<= 1e-12`).
- **C2 (Node-Relabeling Invariance on Clamped `Phi`) — PASS:** Across `384` permutation checks (`8` stratified broadcast/gossip configs x `3` non-trivial `S_4` permutations x `16` states), clamped `max(0.0, sia.phi)` had **`0/384` asymmetries** (`max |Delta Phi_clamped| = 1.46e-15`). Raw `sia.phi` exhibited `127/384` (`33.1%`) asymmetries up to `1.043656` bits (logged as PyPhi defect D2).
- **C3 (Stochasticity & Absorbing Consensus Conservation) — PASS:** Max Markov row-sum error across all `108` main networks = `2.22e-16`; all `18/18` `eps = 0.0` `MAJORITY` and `COPY_WEIGHTED` networks preserve `M[0, 0] = M[15, 15] = 1.000000`.

## Main Results

### 1. Pooled Comparison by Topology (4 Rules x 3 Noise Levels)

| Topology | Cross-Edges | Mean `Phi_4` (bits) | Mean `Phi_max` (bits) | Full-System Win Rate | Mean `P_consensus` | Broadcaster Skew |
|---|---:|---:|---:|---:|---:|---:|
| `broadcast_r0.00` | 3 | 0.000000 | 0.000000 | 0.0% | 49.0% | 0.00 pp |
| `broadcast_r0.25` | 6 | 0.013858 | 0.031934 | 9.9% | 55.0% | +27.78 pp |
| `broadcast_r0.50` | 6 | 0.059164 | 0.105133 | 17.2% | 55.1% | +29.32 pp |
| `broadcast_r0.75` | 6 | 0.145689 | 0.234255 | 24.5% | 54.5% | +30.90 pp |
| `broadcast_r1.00` | 6 | 0.226639 | 0.402049 | 18.1% | 53.3% | +37.50 pp |
| `gossip_directed_ring` | 4 | 0.329131 | 0.329131 | 49.3% | 61.3% | 0.00 pp |
| `gossip_asymmetric` | 6 | 0.423856 | 0.519154 | 34.7% | 51.7% | 0.00 pp |
| `gossip_ring` | 8 | 0.585091 | 0.761991 | 37.8% | 52.6% | 0.00 pp |
| `gossip_pairwise` | 12 (active 2/step) | 0.023590 | 0.160637 | 7.3% | 62.5% | -0.21 pp |

Key structural insight: Even the sparsest peer-to-peer topology — `gossip_directed_ring` with only **`4` cross-edges** — beats full-feedback `broadcast_r1.00` (`6` cross-edges) by **`+45.2%`** (`0.329131` vs. `0.226639`) and achieves a **`49.3%`** full-system win rate vs. `18.1%`. Conversely, random `gossip_pairwise` attains the highest mean consensus (`62.5%`) but suffers severe causal dilution (`Phi_4 = 0.023590`), proving that high consensus accuracy and high causal integration are orthogonal design dimensions.

### 2. Identical Consensus Accuracy, Divergent Integration (`eps = 0.0`)

| Rule | Topology | `P_consensus` | Mean Pairwise Agreement | Mean `Phi_4` | Mean `Phi_max` |
|---|---|---:|---:|---:|---:|
| `MAJORITY` | `broadcast_r0.00` | 100.00% | 100.00% | 0.000000 | 0.000000 |
| `MAJORITY` | `broadcast_r1.00` | 100.00% | 100.00% | 0.000000 | 0.223482 |
| `MAJORITY` | `gossip_directed_ring` | 100.00% | 100.00% | 0.069610 | 0.069610 |
| `MAJORITY` | `gossip_pairwise` | 100.00% | 100.00% | 0.019113 | 0.173075 |
| `MAJORITY` | `gossip_asymmetric` | 83.33% | 88.89% | 0.062500 | 0.156034 |
| `MAJORITY` | `gossip_ring` | 62.50% | 75.00% | 1.000000 | 2.000000 |
| `COPY_WEIGHTED` | `broadcast_r0.00` | 100.00% | 100.00% | 0.000000 | 0.000000 |
| `COPY_WEIGHTED` | `broadcast_r1.00` | 100.00% | 100.00% | 0.016721 | 0.231617 |
| `COPY_WEIGHTED` | `gossip_directed_ring` | 100.00% | 100.00% | 0.731822 | 0.731822 |
| `COPY_WEIGHTED` | `gossip_ring` | 100.00% | 100.00% | 0.093991 | 0.273900 |
| `COPY_WEIGHTED` | `gossip_asymmetric` | 100.00% | 100.00% | 0.068170 | 0.252545 |
| `COPY_WEIGHTED` | `gossip_pairwise` | 100.00% | 100.00% | 0.027197 | 0.221129 |

### 3. Fine Feedback Threshold Scan (`broadcast(r)`, `eps = 0.05`)

| `r` | `MAJORITY` | `COPY_WEIGHTED` | `OR` | `XOR` |
|---:|---:|---:|---:|---:|
| 0.00 | 0.000000 | 0.000000 | 0.000000 | 0.000000 |
| 0.05 | 0.000000 | 0.000266 | 0.003109 | 0.007041 |
| 0.10 | 0.000000 | 0.000545 | 0.006355 | 0.014256 |
| 0.15 | 0.000000 | 0.000839 | 0.009752 | 0.021652 |
| 0.20 | 0.000000 | 0.001148 | 0.013313 | 0.029239 |
| 0.25 | 0.000000 | 0.004244 | 0.017056 | 0.037027 |
| 0.35 | 0.000000 | 0.006073 | 0.025167 | 0.053252 |
| 0.50 | 0.000000 | 0.008163 | 0.039310 | 0.201767 |
| 0.75 | 0.000000 | 0.011131 | 0.071393 | 0.527267 |
| 1.00 | 0.000000 | 0.014898 | 0.129684 | 0.754232 |

- **Why `MAJORITY` never recovers under broadcast:** Under 3-follower majority feedback into `A`, any 2 followers suffice to determine `A`'s next state, so cutting the third follower incurs zero irreducible loss on the 4-node boundary. Integration collapses into 3-node hub-anchored triads (`Phi_max = 0.181156` at `r = 1.00, eps = 0.05`), excluding one human peer per state (`skew = +33.33 pp`, rising to `+50.00 pp` at `eps = 0.15`).
- **Sharp recovery knees:** `COPY_WEIGHTED` jumps `3.70x` between `r = 0.20` (`0.001148`) and `r = 0.25` (`0.004244`), reaching `r_50 = 0.50`. `XOR` jumps `3.79x` between `r = 0.35` (`0.053252`) and `r = 0.50` (`0.201767`), reaching `r_50 = 0.75`. `OR` rises super-linearly with `r_50 = 0.75`.

### 4. Why H6 Failed: Causal Dilution in Random Pairwise Gossip (`eps = 0.15`)

| Rule | `gossip_pairwise` (`eps = 0.15`) | `gossip_ring` (`eps = 0.15`) | Ratio (`ring / pairwise`) |
|---|---:|---:|---:|
| `MAJORITY` | 0.011920 | 0.181009 | 15.19x |
| `COPY_WEIGHTED` | 0.017308 | 0.054793 | 3.17x |
| `OR` | 0.020847 | 0.090504 | 4.34x |
| `XOR` | 0.014328 | 0.799228 | 55.78x |
| **Pooled Mean** | **0.016101** | **0.281383** | **17.48x** |

Uniformly randomizing gossip partners at every step averages out each individual link's causal specificity (`1/3` weight per partner), collapsing cause-effect intrinsic information even though steady-state agreement remains high.

## PyPhi 4.0 Upstream Defect Audit (Read-Only)

- **PyPhi integrity check:** **`0/77`** files modified in `/workspace/obgs-venv/lib/python3.13/site-packages/pyphi/` (SHA-256 before & after: `6e3afdb93d0738ecf0fbc784fee8d62133ff70ad49e1404e52fb8d9f03b5a138`).
- **Environment disclosure:** The virtual environment contains an unused stub file at `/workspace/obgs-venv/lib/python3.13/site-packages/graphillion.py` (401 bytes); it is not invoked by `pyphi.new_big_phi.sia()` in this study.
- **Reproduced defects (`9/9`):**
  1. **D1 — Negative raw `sia.phi` (`pyphi/new_big_phi/__init__.py`):** `4,961` negative raw `sia.phi` values observed across the `22,335` calls (minimum raw `sia.phi = -1.687811`).
  2. **D2 — Raw node-relabeling asymmetry (`pyphi/new_big_phi/__init__.py`):** `127/384` (`33.1%`) raw `sia.phi` asymmetries under `S_4` node permutations (max `|Delta| = 1.043656` bits), while clamped `max(0.0, sia.phi)` had `0/384` asymmetries (`max |Delta| = 1.46e-15`).
  3. **D3 — `StateUnreachableError` pickle message doubling (`pyphi/exceptions.py:13-19`):** `961` live `StateUnreachableError`s raised across deterministic `eps = 0.0` networks; `961/961` double their error message on `pickle.loads(pickle.dumps(exc))` (`58 -> 104` chars) because `__init__(self, state)` formats `self.args[0]` again on unpickling.
  4. **D4 — `_cut_matrices(4, symmetric=True)` asymmetry (`pyphi/partition.py:721-745`):** `32/63` (`50.8%`) generated matrices are not symmetric (`not np.array_equal(m, m.T)`) because `np.triu_indices` and `np.tril_indices` fill in different row-major orders.
  5. **D5 — `VALIDATE_SUBSYSTEM_STATES = False` bypassed (`pyphi/subsystem.py:110-113`; `pyphi/tpm.py:699`):** Setting `pyphi.config.VALIDATE_SUBSYSTEM_STATES = False` skips `validate.state_reachable(self)`, yet `_backward_tpm` immediately raises `StateUnreachableError` (`"The state (1, 0, 0, 0) cannot be reached in the given TPM."`).
  6. **D6 — `NullSystemIrreducibilityAnalysis.to_json()` crash (`pyphi/new_big_phi/__init__.py:159-165`):** Calling `new_big_phi.NullSystemIrreducibilityAnalysis().to_json()` raises `KeyError: '_ties'`.
  7. **D7 — `jsonify.dumps(sia)` tie-dropping warnings (`pyphi/jsonify.py:186`):** `1,626` `PyPhiWarning` tie-dropping warnings emitted when serializing sampled full-system `sia` objects.
  8. **D8 — Dead-code `partitions == "GENERAL"` branch (`pyphi/new_big_phi/__init__.py:352`):** Unreachable string comparison branch confirmed at line `352`.
  9. **D9 — `copy.deepcopy(Subsystem)` strips `ExplicitTPM` (`pyphi/subsystem.py`; `pyphi/tpm.py`):** Calling `new_big_phi.sia(copy.deepcopy(sub))` crashes with `AttributeError: 'numpy.ndarray' object has no attribute 'marginalize_out'`.

## Reproduction

```bash
# Fast exact CI check (~27 s)
PYPHI_WELCOME_OFF=yes /workspace/obgs-venv/bin/python studies/broadcast_vs_gossip_consensus_n4/run_study.py --ci-check

# Full exact study (128 networks, 22,335 sia() calls, ~294 s)
PYPHI_WELCOME_OFF=yes /workspace/obgs-venv/bin/python studies/broadcast_vs_gossip_consensus_n4/run_study.py --jobs 2
```
