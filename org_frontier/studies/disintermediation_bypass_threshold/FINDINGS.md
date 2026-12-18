# Findings — Disintermediation Bypass Threshold (`disintermediation_bypass_threshold`)

**Run date:** 2026-12-17 | **Pre-registration:** [`hypotheses.md`](hypotheses.md) (Commit `2bc85b79`, pushed before study code).
**Engine:** Exact IIT-4.0 PyPhi pinned at `b78d0e342` on Python 3.13 (`/workspace/obgs-venv/bin/python`), with the one-file `graphillion` stub (`new_big_phi.sia` never invokes `graphillion`).
**Scope:** 205 exact IIT-4.0 network evaluations (62.79s at `--jobs 2`): `n = 3` (`{W, S, C}`) and `n = 4` (`{P1, P2, P3, S}`) across 5 platform gates (`AND`, `OR`, `ASYM`, `XOR`, `XNOR`), 11 two-way bypass weights `γ ∈ {0.0, 0.1, ..., 1.0}` at `ε = 0.01`, deterministic endpoints (`ε = 0.0, γ ∈ {0.0, 1.0}`), `n = 3` one-way bypass control (`C2`), and `n = 3` fine-grid refinement (step `0.02`) around each crossing.

## 1. Summary Verdict Tally

**`H1 S, H2 R, H3 R, H4 S, H5 S, H6 R`** | **`C1 PARTIAL (FAIL on n=4 parity duality)`, `C2 PASS`**

| ID | Pre-registered claim | Result | Verdict |
|---|---|---|---|
| **C1** | Deterministic endpoints (`γ=0` triadic, `γ=1` bypassed) & exact `AND/OR` and `XOR/XNOR` duality | Endpoints **10/10 PASS**; `n=3 AND/OR` (`5.55e-16`), `n=3 XOR/XNOR` (`4.44e-16`), `n=4 AND/OR` (`2.22e-15`) exact; **`n=4 XOR vs XNOR` differs by `1.303`** (mathematical self-duality of odd-arity parity; see §2) | **FAIL** (informative) |
| **C2** | One-way bypass (`n=3, ε=0.01`) never expels `S` | **0/5** gates expelled; `max Φ({W,C}) = 0.000000`; `XOR` `whole_phi` jumps **3.92×** (`0.4878 → 1.9125`) | **PASS** |
| **H1** | Universal single-crossing threshold `γ* ∈ [0.1, 1.0]` (10/10) | **10/10** systems expel `S` cleanly with zero re-entry | **SUPPORTED** |
| **H2** | Parity bifurcates strictly earliest on 0.1 grid (`XOR=XNOR < AND=OR`) | At `n=3`, all 5 gates share coarse `γ* = 0.6` (fine: `0.5341` vs `0.5522`); at `n=4`, `XOR` matches `AND/OR` at `γ* = 0.8` (`0.7556` vs `0.7729`) while `XNOR` crosses at `0.7` (`0.6374`) | **REFUTED** |
| **H3** | `γ*(ASYM) < γ*(AND)` at both `n=3` and `n=4` on 0.1 grid | Holds at `n=4` (`0.7 < 0.8`, interp `0.6350 < 0.7729`) and on fine `0.02` grid at `n=3` (`0.5136 < 0.5522`), but ties at `γ* = 0.6` on `n=3` `0.1` grid due to `W+S/S+C` dyad shielding | **REFUTED** |
| **H4** | `0/10` monotone non-decreasing `whole_phi`; expulsion precedes collapse (`whole_phi(γ*) > 0`) in `≥8/10` | **0/10** monotone non-decreasing; **9/10** expel `S` while `whole_phi(γ*) > 0` (only `n=4 XNOR` hits `0.0000` at `γ* = 0.7`) | **SUPPORTED** |
| **H5** | `γ*(n=4) ≥ γ*(n=3)` for 5/5 gates and `>` for `≥3/5` | **5/5** strictly higher (`0.6 → 0.7` for `ASYM/XNOR`; `0.6 → 0.8` for `AND/OR/XOR`) | **SUPPORTED** |
| **H6** | At `n=4, γ=1.0, ε=0.01`, unique maximal complex is `P1+P2+P3` for 5/5 gates | **0/5** — 2-peer dyads strictly beat `P1+P2+P3` in all 5 gates (`0.5115` vs `0.4627` for `AND/OR`; `0.5095` for `XOR/XNOR`; **`0.8041`** for `ASYM` via passive-observer conditioning) | **REFUTED** |

---

## 2. Bifurcation Thresholds & Full Quantitative Results

### 2.1 Master Threshold Table (`ε = 0.01`, two-way bypass)

| `n` | Gate | Grid `γ*` | Fine / Interp `γ*` | `whole_phi(0)` | Peak `whole_phi` (`@ γ`) | `whole_phi(γ*)` | `peer_phi(γ*)` | Maximal complex at `γ*` |
|---:|---|---:|---:|---:|---:|---:|---:|---|
| 3 | `AND` | 0.6 | 0.5522 (`(0.54, 0.56]`) | 1.898808 | 1.898808 (`0.0`) | 0.463014 | 0.651586 | `W+C` |
| 3 | `OR` | 0.6 | 0.5522 (`(0.54, 0.56]`) | 1.898808 | 1.898808 (`0.0`) | 0.463014 | 0.651586 | `W+C` |
| 3 | `ASYM` | 0.6 | 0.5136 (`(0.50, 0.52]`) | 1.898808 | 1.898808 (`0.0`) | 0.398005 | 0.651586 | `W+C` |
| 3 | `XOR` | 0.6 | 0.5341 (`(0.52, 0.54]`) | 0.487773 | **1.051838 (`0.4`)** | 0.413852 | 0.633989 | `W+C` |
| 3 | `XNOR` | 0.6 | 0.5341 (`(0.52, 0.54]`) | 0.487773 | **1.051838 (`0.4`)** | 0.413852 | 0.633989 | `W+C` |
| 4 | `AND` | 0.8 | 0.7729 | 2.709829 | **2.792762 (`0.2`)** | 0.294219 | 0.320531 (`peer2=0.3588`) | `P1+P2; P1+P3; P2+P3` |
| 4 | `OR` | 0.8 | 0.7729 | 2.709829 | **2.792762 (`0.2`)** | 0.294219 | 0.320531 (`peer2=0.3588`) | `P1+P2; P1+P3; P2+P3` |
| 4 | `ASYM` | 0.7 | 0.6350 | 2.709829 | 2.709829 (`0.0`) | 0.051296 | 0.294295 (`peer2=0.5211`) | `P1+P2` |
| 4 | `XOR` | 0.8 | 0.7556 | 0.243886 | **1.362403 (`0.6`)** | 0.255785 | 0.314046 (`peer2=0.3501`) | `P1+P2; P1+P3; P2+P3` |
| 4 | `XNOR` | 0.7 | 0.6374 | 0.243886 | 0.346495 (`0.1`) | 0.000000 | 0.232279 (`peer2=0.2694`) | `P1+P2; P1+P3; P2+P3` |

### 2.2 Four Structural Mechanisms Discovered

1. **Moderate peer bypass amplifies parity-platform whole-system Φ before expelling the platform (refuting H2):**
   - At `n = 3`, `XOR`/`XNOR` start at `whole_phi = 0.487773` (3.9× below `AND`/`OR`'s `1.898808`), yet adding moderate peer bypass `γ = 0.4` **more than doubles** `whole_phi` to **`1.051838`** (2.16×).
   - At `n = 4`, `XOR` jumps **5.59×** from `0.243886` (`γ = 0.0`) to **`1.362403`** (`γ = 0.6`) before cliffing to `0.3951` at `γ = 0.7` and losing the maximal complex at `γ* = 0.8`.
   - Even `n = 4 AND`/`OR` show a mild initial hump (`2.709829 → 2.792762` at `γ = 0.2`) before cliffing between `γ = 0.5` (`2.5553`) and `γ = 0.6` (`0.9867`).

2. **Intermediate platform-party sub-complexes shield `S` from early expulsion in `ASYM` and `n = 4 XNOR` (refuting H3 on the 0.1 grid):**
   - At `n = 3 ASYM`, `whole_phi` drops to `0.398005` by `γ = 0.5` (already below `peer_phi = 0.440871`), yet `S` stays in the maximal complex because the platform-party dyads `W+S` and `S+C` hold `0.480858`. On the fine `0.02` grid, `W+C` overtakes `W+S/S+C` between `0.50` and `0.52` (`interp = 0.5136`), giving the exact fine-grid ordering `ASYM (0.5136) < XOR=XNOR (0.5341) < AND=OR (0.5522)`.
   - At `n = 4 ASYM`, `P1+P2+S` shields `S` across `γ = 0.1..0.6` (`1.7265 → 0.4577`) even as `whole_phi` hits `0.0000` at `γ = 0.5`, before `P1+P2` takes over at `γ* = 0.7` (`0.5211 > 0.3082`).
   - At `n = 4 XNOR`, `P1+S, P2+S, P3+S` shield `S` across `γ = 0.4..0.6` before expulsion at `γ* = 0.7`.

3. **Why `C1` failed `n = 4 XOR vs XNOR` duality (odd-arity parity self-duality):**
   - Under global bit-flip `x → 1 - x`, `XOR` on an **even** number of peers (`n = 3, m = 2`) flips to `XNOR` (`max_diff = 4.44e-16`).
   - On an **odd** number of peers (`n = 4, m = 3`), `¬(¬P1 ⊕ ¬P2 ⊕ ¬P3) = P1 ⊕ P2 ⊕ P3`, so `XOR` and `XNOR` are each **self-dual**, not dual to each other: `n = 4 XOR` has fixed points `(0,0,0,0)` and `(1,1,1,1)` (allowing peer bypass to reinforce the mediated cycle up to `1.3624`), while `n = 4 XNOR` is a 2-cycle oscillator that clashes with peer alignment (`peak = 0.3465`, collapsing to `0.0` at `γ = 0.7`).

4. **Passive platform surveillance alters the maximal peer complex even after complete disintermediation (refuting H6):**
   - At `n = 4, γ = 1.0`, pairwise peer averaging (`0.5 P_j + 0.5 P_k`) yields `Φ({P1,P2,P3}) = 0.4627` (`0.4743` at `ε = 0`), which is strictly beaten by 2-peer dyads in **5/5** gates (`0.5115` for `AND/OR`, `0.5095` for `XOR/XNOR`, **`0.8041`** uniquely on `{P1, P2}` for `ASYM`).
   - Although `S` has **zero outgoing causal power** at `γ = 1.0` (`max |TPM_AND[:,:3] - TPM_ASYM[:,:3]| = 0.0`), `S` still passively observes `{P1, P2, P3}`. In IIT 4.0, PyPhi's background conditioning on `S_t = 1` modifies `cause_tpm` (`max diff = 0.4610`): for `ASYM` at state `(1,1,1,1)`, observing `S = 1` retrodicts `(P1,P2,P3)_{t-1} = (1,1,0)`, lifting `cause_ii({P1,P2})` from `0.3630` (`AND`) to **`1.5688`** (`ASYM`) and `Φ({P1,P2})` from `0.3630` to **`0.8041`**.

---

## 3. PyPhi Upstream Issue Audit (Standing Rule)

Full structured output in [`results/pyphi_audit.json`](results/pyphi_audit.json).

1. **Node-relabeling symmetry breaking on negative `sia.phi` (`pyphi/new_big_phi/__init__.py:381–394`)**:
   - Observed **3,354** negative `sia.phi` events across **160/205** networks (min raw `phi = -4.307221`).
   - On exact `W ↔ C`-symmetric stochastic TPMs (`n = 3 AND, ε = 0.01`), mirror states `(1, s, 0)` and `(0, s, 1)` returned different negative `sia.phi` values at **3** tested points (`γ ∈ {0.3, 0.7, 0.9}`), with max spread **`0.546234 bits`** at `γ = 0.7` (`state (1,1,0): -0.092745` vs `state (0,1,1): -0.638979`), because `MapReduce(..., shortcircuit_func=utils.is_falsy)` stops at the first non-positive partition in list order.
2. **Dead-code silent-zero bug in `partition_scheme="GENERAL"` (`pyphi/new_big_phi/__init__.py:352`)**:
   - Confirmed live on our `n = 3 AND` mediated baseline (`γ = 0.0, ε = 0.0, state=(1,1,1)`): `new_big_phi.sia(sub).phi == 2.0`, while `new_big_phi.sia(sub, partition_scheme="GENERAL").phi == 0.0` because line 352 checks `if partitions == "GENERAL":` instead of `if partition_scheme == "GENERAL":`.
3. **Return-type mismatch & `repr()` crash in `maximal_complex()` (`pyphi/new_big_phi/__init__.py:578–582, 179–191`)**:
   - On reducible state `(0,0,0)` of `n = 3 AND` (`γ = 0, ε = 0`), `maximal_complex()` returns `NullPhiStructure` (lacking `.node_indices`), and `repr(mc)` raises `AttributeError: 'NoneType' object has no attribute 'coerce_to_labels'`.
4. **Silent tie-breaking in `maximal_complex()` (`pyphi/new_big_phi/__init__.py:578–582`)**:
   - Observed **265** per-state complex ties across the sweep (including `n = 3` mediated baselines where `W+S, S+C, W+S+C` tie at `2.0`, and `n = 4` bypassed endpoints where `P1+P2, P1+P3, P2+P3` tie at `0.5115`). `maximal_complex()` returns a single winner without exposing `.ties`.
5. **`StateUnreachableError` ergonomics on deterministic TPMs (`pyphi/subsystem.py`)**:
   - Observed **1,186** `StateUnreachableError` exceptions across the 20 deterministic endpoint networks when looping over `2^n` states via `Subsystem(net, state, k)`.
6. **Python 3.13 eager `graphillion` import (`pyphi/combinatorics.py:9`, `pyphi/relations.py:9`)**:
   - Zero calls to `graphillion` across all 205 exact IIT-4.0 network evaluations; making the import lazy removes the Python 3.13 installation blocker.
7. **Precision check (`pyphi.config.PRECISION = 13`)**:
   - Verified no false quantization at `Δγ = 1e-7` (`raw_float_diff = 1.99e-7`, `pyphi_float_equal = False`).

---

## 4. Reproduce

```bash
# Full study (~63s at --jobs 2)
PYPHI_WELCOME_OFF=true /workspace/obgs-venv/bin/python \
  org_frontier/studies/disintermediation_bypass_threshold/study.py --jobs 2

# Quick CI check (~38s at --jobs 2)
PYPHI_WELCOME_OFF=true /workspace/obgs-venv/bin/python \
  org_frontier/studies/disintermediation_bypass_threshold/study.py --quick --jobs 2 --no-write
```
