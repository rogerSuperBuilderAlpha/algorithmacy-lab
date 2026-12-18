# Findings: Human-AI Delegation Spectrum & Automation Complacency (`n = 4`)

**Study:** `org_frontier/studies/asymmetric_agency_automation_n4`  
**Date:** 2026-12-18  
**Runtime:** 189.2s (`--jobs 2`, 159 cells, 25,872 exact IIT-4.0 `sia` calls on the main 2D grid)  
**Instrument:** PyPhi 4.0 pinned at `b78d0e342` (`PRECISION = 13`, stub `graphillion`, operational noise `ε = 0.05`)

---

## 1. Executive Summary

We mapped exact IIT 4.0 integrated information (`Φ_4`) across all 16 states and all 11 non-trivial subsets (`|S| ≥ 2`) of a 4-node human-AI service organization `(Human H, AI A, Platform P, Client C)` over a 7 × 7 phase grid of delegation share `d ∈ [0, 1]` and human vigilance `v ∈ [0, 1]` across three task-decision rules (`AND`, `XOR`, `MAJ`).

- **Controls:** **3 / 3 PASS** (`C1` human-only vs. full-AI symmetry `max_diff = 6.66e-16`; `C2` decoupled client `max_whole = 0.0`, `C` inclusion `0.0%`; `C3` node-relabeling invariance on positive states `max_diff = 5.55e-17`).
- **Hypothesis Tally:** **H3 Supported, H6 Supported; H1 Refuted, H2 Refuted, H4 Refuted, H5 Refuted** (`H1 R, H2 R, H3 S, H4 R, H5 R, H6 S`).

### Core Scientific Takeaways
1. **Automation complacency expels the human cleanly, but what replaces the human depends on the decision rule.** At full delegation with zero vigilance `(d = 1.0, v = 0.0)`, Human `H` drops to **0.0%** maximal-complex inclusion in all 3 rules. Under complementary `XOR`, the autonomous AI triad `{A, P, C}` captures **16 / 16 (100%)** states. Under conjunctive `AND` and majority `MAJ`, `{A, P, C}` captures only **3 / 8 (37.5%)** and **4 / 12 (33.3%)** of positive states—the rest collapse to the 2-node platform-client dyad `{P, C}` whenever `A` is gated off or outvoted.
2. **Even moderate vigilance fails to keep the human inside the main complex under high delegation.** At `d = 1.0`, Human `H` has **0.0%** main-complex inclusion across all `v ≤ 0.50` in both `AND` and `XOR`, and only **14.3%** in `MAJ` (`v ∈ {0.1, 0.2, 0.3}`). Under `XOR`, full vigilance `(d = 1.0, v = 1.0)` actually causes `H` and `A` to read the same client signal `C` and cancel out in `H ⊕ A ⊕ C`, dropping `H` inclusion to `0.0%` while peaking at **43.75%** at `v = 0.75`.
3. **Splitting routing evenly (`d = 0.5`) creates a fragile integration trough (H3 Supported).** At full vigilance `v = 1.0`, `d = 0.5` fails to produce a unique 4-node maximal complex on a majority of states in all 3 rules (**0.0%** `AND`, **0.0%** `XOR`, **14.3%** `MAJ`) and reduces peak `Φ_4(HAPC)` relative to `(d = 1.0, v = 1.0)` by **-69.9%** (`AND`: `0.2270` vs `0.7542`), **-57.9%** (`XOR`: `0.1755` vs `0.4167`), and **-89.5%** (`MAJ`: `0.1576` vs `1.5085`).
4. **Shadow AI at `(d = 0.0, v = 0.0)` creates a 1.5085-bit 4-node relay.** When the platform nominally routes 100% through the human (`d = 0.0`) but the human blindly rubber-stamps the AI (`v = 0.0`), the unacknowledged relay `P → C → A → H → P` generates `max Φ_4 = 1.508465` bits across all 3 rules—winning **16 / 16 (100%)** states as the unique 4-node maximal complex in `XOR` and **4 / 16 (25%)** states in `AND` and `MAJ` (vs. `0.0000` at `(d = 1.0, v = 0.0)`).
5. **Complementary `XOR` drives the strongest autonomous `{A, P, C}` triad capture under complacency.** Across the high-delegation, low-vigilance interior `(d ∈ {0.6, 0.8, 1.0}, v ∈ {0.1, 0.2, 0.3})`, mean `{A, P, C}` unique capture is **61.11%** for `XOR` vs. **19.05%** for `MAJ` and **16.76%** for `AND` (`-42.06 pp` reversal of H5).

---

## 2. Controls Verification

| Control | Criterion | Observed | Status |
|---|---|---|---|
| **C1** Human-only `(0,1)` vs Full-AI `(1,0)` | `max |Φ_3(HPC) - Φ_3(APC)| < 1e-12`, `Φ_4 = 0`, inactive inclusion `0%` | `max_diff = 6.66e-16`, `Φ_4 = 0.0`, `0.0%` | **PASS** |
| **C2** Decoupled Client `C` | `Φ_4(HAPC) = 0`, `C` inclusion `0%` across 3 rules | `max_whole = 0.00e+00`, `C` inclusion `0.0%` | **PASS** |
| **C3** Node-Relabeling `(H,A,P,C)→(P,C,H,A)` | Positive `Φ_4` invariant within `1e-12` at `(0.5, 0.5)` | `max_pos_diff = 5.55e-17` | **PASS** |

---

## 3. Hypothesis Verdicts

| ID | Pre-Registered Claim | Key Quantitative Result | Verdict |
|---|---|---|---|
| **H1** | At `d = 1.0`, `H` inclusion decreases monotonically to `0%` and `{A,P,C}` uniquely captures `100%` at `v = 0` in all 3 rules | `H` drops to `0.0%` in 3/3 rules, but `{A,P,C}` unique capture is `100%` only in `XOR` (`37.5%` `AND`, `33.3%` `MAJ`; rest `{P,C}`); `XOR` and `MAJ` are non-monotone in `v` | **Refuted (R)** |
| **H2** | At `d = 1.0`, `v*_XOR < v*_AND` and `XOR` beats `AND` on mean positive `Φ_4` for `v ∈ {0.1, 0.2, 0.3, 0.5}` | `v*_AND = 1.0`, `v*_XOR = None`, `v*_MAJ = None`; `AND` slightly exceeds `XOR` on mean positive `Φ_4` at all 4 interior `v` (`0.0345`–`0.2337` vs `0.0342`–`0.2001`) | **Refuted (R)** |
| **H3** | At `v = 1.0`, `d = 0.5` has `< 50%` unique `HAPC` wins in `≥ 2/3` rules and lower `max Φ_4` than `(1.0, 1.0)` in `3/3` rules | Unique `HAPC` wins at `(0.5, 1.0)`: `0.0%` `AND`, `0.0%` `XOR`, `14.3%` `MAJ` (`3/3`); `max Φ_4` strictly lower in `3/3` rules (`-57.9%` to `-89.5%`) | **Supported (S)** |
| **H4** | Shadow-AI 4-cycle `(0.0, 0.0)` has `Φ_4 > 0` on `≥ 8/16` states in all 3 rules and exceeds `(1.0, 0.0)` | Exceeds `(1.0, 0.0)` in `3/3` rules (`max Φ_4 = 1.5085`), with `16/16` positive states in `XOR`, but only `4/16` positive states in `AND` and `MAJ` | **Refuted (R)** |
| **H5** | In `d ∈ {0.6, 0.8, 1.0}, v ∈ {0.1, 0.2, 0.3}`, `MAJ` beats `XOR` on `{A,P,C}` unique capture by `≥ +20 pp` | Reversed: `XOR = 61.11%`, `MAJ = 19.05%`, `AND = 16.76%` (`MAJ - XOR = -42.06 pp`) | **Refuted (R)** |
| **H6** | Probing `v ∈ {1e-2, 1e-4, 1e-6, 0}` reproduces `≥ 2` distinct PyPhi 4.0 upstream anomalies | **5** distinct upstream anomalies reproduced (`PYPHI-AUTO-01` through `PYPHI-AUTO-05`) | **Supported (S)** |

---

## 4. Phase-Space Boundary Tables (`H` Inclusion Rate Across `(d, v)`)

### Conjunctive Safety Gate (`AND`) — `h_in_top_any_rate`
| `d \ v` | `0.0` | `0.1` | `0.2` | `0.3` | `0.5` | `0.75` | `1.0` |
|---|---:|---:|---:|---:|---:|---:|---:|
| `0.0` | 0.400 | 0.400 | 0.400 | 0.300 | 0.250 | 0.250 | 0.500 |
| `0.2` | 0.250 | 0.250 | 0.333 | 0.250 | 0.200 | 0.100 | 0.375 |
| `0.4` | 0.000 | 0.000 | 0.000 | 0.000 | 0.100 | 0.100 | 0.375 |
| `0.5` | 0.000 | 0.000 | 0.000 | 0.000 | 0.100 | 0.100 | 0.375 |
| `0.6` | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.100 | 0.375 |
| `0.8` | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.333 |
| `1.0` | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.500 |

### Complementary Division of Labor (`XOR`) — `h_in_top_any_rate`
| `d \ v` | `0.0` | `0.1` | `0.2` | `0.3` | `0.5` | `0.75` | `1.0` |
|---|---:|---:|---:|---:|---:|---:|---:|
| `0.0` | 1.000 | 1.000 | 1.000 | 0.000 | 0.000 | 1.000 | 1.000 |
| `0.2` | 0.750 | 0.750 | 0.938 | 0.438 | 0.313 | 0.875 | 1.000 |
| `0.4` | 0.250 | 0.375 | 0.250 | 0.438 | 0.563 | 0.500 | 0.750 |
| `0.5` | 0.000 | 0.000 | 0.000 | 0.333 | 0.500 | 0.667 | 1.000 |
| `0.6` | 0.000 | 0.000 | 0.000 | 0.188 | 0.188 | 0.125 | 0.750 |
| `0.8` | 0.000 | 0.000 | 0.000 | 0.000 | 0.063 | 0.563 | 0.500 |
| `1.0` | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.438 | 0.000 |

### Majority Consensus (`MAJ`) — `h_in_top_any_rate`
| `d \ v` | `0.0` | `0.1` | `0.2` | `0.3` | `0.5` | `0.75` | `1.0` |
|---|---:|---:|---:|---:|---:|---:|---:|
| `0.0` | 0.400 | 0.500 | 0.500 | 0.333 | 0.333 | 0.333 | 0.333 |
| `0.2` | 0.167 | 0.167 | 0.333 | 0.286 | 0.286 | 0.286 | 0.286 |
| `0.4` | 0.143 | 0.143 | 0.143 | 0.143 | 0.143 | 0.143 | 0.143 |
| `0.5` | 0.143 | 0.143 | 0.143 | 0.143 | 0.000 | 0.143 | 0.286 |
| `0.6` | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.143 | 0.286 |
| `0.8` | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.143 | 0.429 |
| `1.0` | 0.000 | 0.143 | 0.143 | 0.143 | 0.000 | 0.143 | 0.333 |

---

## 5. Mandatory PyPhi 4.0 Upstream Audit (`results/pyphi_audit.json`)

Probing PyPhi 4.0 (`b78d0e342`) across the main sweep (25,872 `sia` calls) and the near-rubber-stamp ladder `v ∈ {0, 1e-6, 1e-4, 1e-2}` uncovered **5** concrete, empirically grounded upstream issue candidates:

1. **`PYPHI-AUTO-01` (High) — `Network(tpm, cm=None)` all-ones CM defeats `is_strong()` and produces spurious negative `sia.phi`** (`pyphi/network.py:94-106`, `pyphi/new_big_phi/__init__.py:330-332`):  
   At `(d = 1.0, v = 0.0)`, `H` has zero outgoing edges (`h_out_degree = 0`). Passing `cm=None` builds an all-ones CM, bypassing `connectivity.is_strong()` for a **10.7×–24.2× slowdown** (`AND`: `0.2146s` vs `0.0089s`, **24.2×**; `MAJ`: **12.9×**; `XOR`: **10.7×**) and returning **6 spurious negative `sia.phi` states** (worst `-0.767692` bits on `AND`) on a disconnected system whose true `Φ_4` is identically `0.0`.
2. **`PYPHI-AUTO-02` (Medium) — `backward_tpm()` ULP drift on strictly read-only sink node** (`pyphi/tpm.py:675-709`):  
   Marginalizing the read-only `H` node at `v = 0.0` inside `backward_tpm()` introduces `1.11e-16` (0.5 ULP) drift in `proper_cause_tpm` and `sia.phi` on `AND` relative to the exact standalone 3-node `{A, P, C}` network (`0.0` on `XOR` and `MAJ`).
3. **`PYPHI-AUTO-03` (High) — `PRECISION = 6` quantizes vanishing `O(v)` `normalized_phi`, causing `0.379`-bit error, MIP switches, and false-positive `Φ_4 > 0`** (`pyphi/new_big_phi/__init__.py:290-295`):  
   At `d = 1.0, v = 1e-6`, lowering `PRECISION` from `13` to `6` triggers **6 MIP partition switches** (`4` on `XOR`, `2` on `MAJ`), an error of up to **`0.379008` bits** on `XOR`, a sign flip on `XOR` state `(1,1,0,0)` (`+3.219e-7` vs `-5.566e-7`), and **false-positive irreducibility** on `AND` state `(1,0,1,0)` (`+1.579e-7` vs `0.0`) and `MAJ` state `(0,1,1,1)` (`+3.212e-7` vs `0.0`).
4. **`PYPHI-AUTO-04` (High) — Negative `sia.phi` breaks node-permutation invariance** (`pyphi/new_big_phi/__init__.py:350-415`):  
   Across the 147-cell main sweep, **2,063 / 25,872 (7.97%)** evaluations across **138 / 147 (93.9%)** cells returned negative `sia.phi` (worst `-1.663327` bits). Relabeling `(H, A, P, C) → (P, C, H, A)` at `(d = 0.5, v = 0.5)` broke permutation invariance on **15 / 48** states (`7` `AND` up to `0.633017` bits; `2` `XOR` up to `0.047671` bits; `6` `MAJ` up to `0.179851` bits), whereas positive `sia.phi` remained invariant to `≤ 5.55e-17`.
5. **`PYPHI-AUTO-05` (Medium) — `ExplicitTPM.infer_edge()` exact `!=` triggers 76×–186× ghost-edge slowdown** (`pyphi/tpm.py:470-489`):  
   Because `infer_edge()` checks exact float inequality, a `v = 1e-6` rubber-stamp causal weight marks `H → P` as active and triggers full 4-node partition enumeration: **76.2×** mean slowdown across the 3 rules (`1.072s` vs `0.014s`, peaking at **186.1×** on `XOR`: `1.709s` vs `0.0092s`) to return `max Φ_4 = 3.22e-7` bits (plus 12 negative `sia.phi` states).

---

## 6. Reproduction

```bash
python -m org_frontier.studies.asymmetric_agency_automation_n4.study --jobs 2
python ci/reproduce.py asymmetric-agency-automation-n4-quick
```

All raw data live in `results/grid_results.csv`, `results/summary.json`, and `results/pyphi_audit.json`.
