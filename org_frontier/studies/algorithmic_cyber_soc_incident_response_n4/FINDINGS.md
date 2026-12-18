# Findings: Automated Cyber SOC & Autonomous Containment Triad (n = 4)

**Study:** `org_frontier/studies/algorithmic_cyber_soc_incident_response_n4/`  
**Date:** 2026-12-18  
**Scale:** 135 unique cells (75 main grid + 48 noise sweep + 12 deterministic anchors) × 16 states × 11 multi-node subsystems = **23,760 exact IIT 4.0 `sia()` calls** (`90.07 s`, `--jobs 2`).  
**Software & Integrity:** PyPhi pinned `b78d0e342`; unused `graphillion` stub disclosed (whole-system `sia()` never invokes `graphillion.setset`); `site-packages/pyphi/**/*.py` (77 files) unmodified and SHA-256 verified before and after runs (`cefe174c4b2a5828138a52d5a1f3d8bd39575ba248944625003c5bbd7a970b52`).  
**Controls:** 3/3 passed (`C1 = PASS`, `C2 = PASS`, `C3 = PASS`).  
**Hypotheses:** 6/6 supported (`H1–H6` all **SUPPORTED**).

---

## Plain-Language Summary

When a security operations center delegates endpoint containment to an autonomous SOAR/EDR engine (`A`) without a human-in-the-loop veto, the engine and the CISO / Incident Commander (`C`) rapidly lock into a closed two-party loop `{A, C}`. That loop shuts out both the Tier-2 Security Analyst (`H`) and the Endpoint / Service Owner (`O`)—not only at full automation (`a = 1.0`), but already at `a = 0.50` under `XOR` and `MAJ` and `a = 0.75` under `AND`.

Turning on a full human-in-the-loop veto (`a = 1.0, v = 1.0`) brings the Tier-2 Analyst (`H`) back into the winning complex above 50% of positive states across all three decision rules (`100.0%` `XOR`, `55.56%` `MAJ`, `53.85%` `AND`). Yet veto authority alone does not automatically produce a unified four-party decision system: under consensus (`AND`) and majority (`MAJ`) rules, the system achieves **0.0%** unique four-node `{O, H, A, C}` wins and leaves the Service Owner (`O`) outside the core most of the time (`38.46%` `AND`, `22.22%` `MAJ`). Only a difference-sensitive rule (`XOR`), where each party's disagreement changes the containment decision, binds all four roles into a unique four-node complex on **100.0%** (`8/8`) of positive states (`mean Φ_4 = 0.436225` bits).

---

## 1. Controls Verification (3/3 Passed)

| Control | Check | Exact Result | Status |
|---|---|---|---|
| **C1** | TPM validity (`(16, 4)`, finite in `[0, 1]`), zero CM edges at `eps = 0.50`, max-noise null | `eps_050_max_phi = 0.0` across all 12 anchor cells (192 states) | **PASS** |
| **C2** | Node-permutation invariance `(O,H,A,C) -> (C,A,H,O)` on `(0.5, 0.5)` & `(1.0, 1.0)` (`eps = 0.05`) | `max_clamped_phi4_diff = 2.22e-16` (44 raw negative-`sia.phi` relabeling asymmetries up to `1.111812` bits logged in audit) | **PASS** |
| **C3** | Exact deterministic boundaries at `eps = 0.0` | At `(1,0)`: `O,H` have 0 edges into `{A,C}`, `Φ_4 = 0.0`, `{A,C}` wins `100%` of reachable states (`6/6` AND, `8/8` XOR, `10/10` MAJ). At `(0,0)`: `A` has 0 outgoing edges, `Φ_4 = 0.0`. | **PASS** |

---

## 2. Pre-Registered Hypothesis Verdicts (6/6 Supported)

| Hypothesis | Pre-Registered Criterion | Exact Empirical Result | Verdict |
|---|---|---|---|
| **H1** | At `(a=1.0, v=0.0, eps=0.05)`, `{A,C}` uniquely wins 100% of positive states across all 3 rules; `O` and `H` inclusion = `0.0%` | `AND`: `{A,C} = 100.0%` (16/16), `O = 0.0%`, `H = 0.0%`; `XOR`: `{A,C} = 100.0%` (16/16), `O = 0.0%`, `H = 0.0%`; `MAJ`: `{A,C} = 100.0%` (16/16), `O = 0.0%`, `H = 0.0%` | **SUPPORTED** |
| **H2** | At `(a=1.0, v=1.0, eps=0.05)`, `H` any-winner inclusion `> 50%` across all 3 rules | `AND`: `53.85%` (7/13); `XOR`: `100.00%` (8/8); `MAJ`: `55.56%` (5/9) (strict inclusion equals any-winner in all three) | **SUPPORTED** |
| **H3** | At `(a=1.0, v=1.0, eps=0.05)`, `XOR` unique 4-node `>= 50%` and `MAJ` unique 4-node `< 50%` | `XOR`: `100.00%` (`mean Φ_4 = 0.436225` bits); `AND`: `0.00%` (`0.086841` bits); `MAJ`: `0.00%` (`0.000000` bits) | **SUPPORTED** |
| **H4** | Main-grid (75 cells, `eps=0.05`) mean clamped `Φ_4` orders `XOR > AND > MAJ` | `XOR (0.076064)` > `AND (0.032722)` > `MAJ (0.000612)` bits | **SUPPORTED** |
| **H5** | Monotonic non-increasing `Φ_4` across `eps ∈ {0.01, 0.05, 0.15, 0.30, 0.50}` to `0.0` at `eps = 0.50` for all 6 curves | 6/6 curves monotonically non-increasing and equal `0.0` at `eps = 0.50` | **SUPPORTED** |
| **H6** | Reproduce `>= 6` concrete upstream PyPhi 4.0 (`b78d0e342`) issues with `file:line` and minimal reproducers | **8/8** upstream issues reproduced in `results/pyphi_audit.json` | **SUPPORTED** |

---

## 3. Anchor Regimes (`eps = 0.05`)

| Anchor `(a, v)` | Rule | Mean `Φ_4` (bits) | Unique 4-node | Unique `{A,C}` | `O` incl. | `H` incl. | `A` incl. | `C` incl. | Winner Distribution |
|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| Human SOC `(0.0, 0.0)` | `AND` | 0.000000 | 0.0% | 0.0% | 78.6% | 78.6% | 0.0% | 71.4% | `OH:4, HC:3, OC:3, HC\|OC:2, OHC:2` |
| Human SOC `(0.0, 0.0)` | `XOR` | 0.000000 | 0.0% | 0.0% | 100.0% | 100.0% | 0.0% | 0.0% | `OH:16` |
| Human SOC `(0.0, 0.0)` | `MAJ` | 0.000000 | 0.0% | 0.0% | 66.7% | 66.7% | 0.0% | 66.7% | `HC:4, OC:4, OH:4` |
| Auto, No Veto `(1.0, 0.0)` | `AND` | 0.000000 | 0.0% | 100.0% | 0.0% | 0.0% | 100.0% | 100.0% | `AC:16` |
| Auto, No Veto `(1.0, 0.0)` | `XOR` | 0.000000 | 0.0% | 100.0% | 0.0% | 0.0% | 100.0% | 100.0% | `AC:16` |
| Auto, No Veto `(1.0, 0.0)` | `MAJ` | 0.000000 | 0.0% | 100.0% | 0.0% | 0.0% | 100.0% | 100.0% | `AC:16` |
| Hybrid `(0.50, 0.50)` | `AND` | 0.065156 | 6.25% | 56.25% | 31.3% | 43.8% | 62.5% | 81.3% | `AC:9, OH:3, HC:2, OHC:1, OHAC:1` |
| Hybrid `(0.50, 0.50)` | `XOR` | 0.034337 | 6.25% | 18.75% | 56.3% | 62.5% | 37.5% | 68.8% | `OH:4, OC:3, AC:3, HC:2, HA:1, HAC:1, OHC:1, OHAC:1` |
| Hybrid `(0.50, 0.50)` | `MAJ` | 0.000000 | 0.0% | 62.50% | 12.5% | 37.5% | 62.5% | 87.5% | `AC:10, HC:4, OH:2` |
| Auto + Full Veto `(1.0, 1.0)` | `AND` | 0.086841 | 0.0% | 46.15% | 38.5% | 53.8% | 61.5% | 84.6% | `AC:6, OHC:5, HA:2` |
| Auto + Full Veto `(1.0, 1.0)` | `XOR` | 0.436225 | 100.0% | 0.0% | 100.0% | 100.0% | 100.0% | 100.0% | `OHAC:8` |
| Auto + Full Veto `(1.0, 1.0)` | `MAJ` | 0.000000 | 0.0% | 44.44% | 22.2% | 55.6% | 77.8% | 66.7% | `AC:4, HA:3, OHC:2` |

### Delegation Threshold Without Veto (`v = 0.0, eps = 0.05`)
- **`AND`:** `{A, C}` unique wins rise `0.0% -> 26.7% -> 87.5% -> 100.0% -> 100.0%` across `a ∈ {0, 0.25, 0.50, 0.75, 1.0}`, while `H` drops `78.6% -> 60.0% -> 12.5% -> 0.0% -> 0.0%`.
- **`XOR`:** `{A, C}` jumps directly from `0.0%` at `a = 0.25` to `100.0%` at `a = 0.50`, dropping `H` and `O` from `100.0%` to `0.0%`.
- **`MAJ`:** `{A, C}` rises `0.0% -> 28.6% -> 100.0% -> 100.0% -> 100.0%`, dropping `H` and `O` to `0.0%` by `a = 0.50`.

### Noise Sweep (`eps ∈ {0.01, 0.05, 0.15, 0.30, 0.50}`)
- **Hybrid `(0.50, 0.50)` mean clamped `Φ_4`:**
  - `AND`: `0.072666 -> 0.065156 -> 0.035826 -> 0.010622 -> 0.000000`
  - `XOR`: `0.039264 -> 0.034337 -> 0.022301 -> 0.008031 -> 0.000000`
  - `MAJ`: `0.000000 -> 0.000000 -> 0.000000 -> 0.000000 -> 0.000000`
- **Auto + Full Veto `(1.0, 1.0)` mean clamped `Φ_4`:**
  - `AND`: `0.108420 -> 0.086841 -> 0.046677 -> 0.013959 -> 0.000000`
  - `XOR`: `0.487673 -> 0.436225 -> 0.297553 -> 0.109540 -> 0.000000`
  - `MAJ`: `0.000000 -> 0.000000 -> 0.000000 -> 0.000000 -> 0.000000`

---

## 4. PyPhi 4.0 Upstream Audit (`results/pyphi_audit.json`, 8/8 Reproduced)

Every issue below was reproduced directly on this study's Cyber SOC networks under pinned PyPhi `b78d0e342`:

1. **`PYPHI-SOC-01` (`pyphi/new_big_phi/__init__.py:297-413`)**: `3,588` of `23,760` exact `sia()` calls returned negative raw `sia.phi` (min `-1.494593` bits on `MAJ, a=0, v=0, eps=0.01, state=(1,0,1,1), subsystem=OH`), accompanied by `44` C2 raw relabeling asymmetries up to `1.111812` bits.
2. **`PYPHI-SOC-02` (`pyphi/network.py:58-75`)**: Passing `cm=None` defaults to a dense all-ones CM, causing a **`20.32x` slowdown** (`0.0094 s` vs `0.1918 s` on 16 states of `AND, a=1, v=0, eps=0.05`, 6 true edges) and `0.661528`-bit raw `phi` drift.
3. **`PYPHI-SOC-03` (`pyphi/tpm.py:478-488`)**: A single `1e-9` floating-point perturbation in one TPM entry injects 3 ghost edges in `ExplicitTPM.infer_cm()` (`6 -> 9` edges) and causes a **`20.87x` slowdown** (`0.0094 s` vs `0.1969 s`).
4. **`PYPHI-SOC-04` (`pyphi/convert.py:278-391`, `218-275` -> `pyphi/tpm.py:478-488`)**: Round-tripping `sbn2sbs -> sbs2sbn` introduces `2.22e-16` float drift that mutates **`73/75`** main-grid networks in `infer_cm()`, injecting **`273` false edges**.
5. **`PYPHI-SOC-05` (`pyphi/new_big_phi/__init__.py:578-582`)**: `maximal_complex()` returned **`21`** 1-node singletons across 96 tested anchor states and flipped tied winning complexes on **`10/96`** states under node relabeling.
6. **`PYPHI-SOC-06` (`pyphi/tpm.py:329-347`)**: `ExplicitTPM(tpm_16x4).conditionally_independent()` raises `ValueError: operands could not be broadcast together with shapes (16,4) (2,2,2,2,4)` on valid 2D state-by-node TPMs.
7. **`PYPHI-SOC-07` (`pyphi/new_big_phi/__init__.py:519-526`)**: `maximal_complex()` returns `NullPhiStructure` on zero-`Φ` states, and `NullPhiStructure` lacks the `.node_indices` attribute expected by callers.
8. **`PYPHI-SOC-08` (`pyphi/exceptions.py:13-19`)**: `StateUnreachableError` doubles its message text when round-tripped through `pickle.loads(pickle.dumps(...))`.

---

## 5. Reproduction

```bash
# Full study (135 cells, 23,760 exact sia() calls, ~90 s)
PYPHI_WELCOME_OFF=true python -m org_frontier.studies.algorithmic_cyber_soc_incident_response_n4.study --jobs 2

# Fast CI verification (21 cells, 3,696 exact sia() calls, ~17 s)
PYPHI_WELCOME_OFF=true python -m org_frontier.studies.algorithmic_cyber_soc_incident_response_n4.study --quick
```
