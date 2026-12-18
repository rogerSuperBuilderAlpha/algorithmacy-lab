# Findings: Air Traffic Flow Management & Automated Conflict-Resolution Triad (`n = 4`)

**Study ID:** `algorithmic_air_traffic_flow_management_n4`  
**Branch:** `study/dec18-air-traffic-n4`  
**Date:** 2026-12-18  
**Environment:** `/workspace/obgs-venv/bin/python` (pinned PyPhi 4.0 `b78d0e342`, `--jobs 2`)

---

## 1. Execution Scale, Environment Integrity & Stub Disclosure

- **Total unique cells evaluated:** `118` (`75` main-grid cells at `eps = 0.05`, `24` additional noise-sweep cells across `eps in {0.01, 0.15, 0.30, 0.50}`, `12` deterministic `eps = 0.0` corners, `1` C1 decoupled null cell, `6` C2 node-relabeled anchor cells).
- **Total exact `pyphi.new_big_phi.sia()` calls:** `19,597` (all `11` multi-node subsystems `|S| >= 2` across all reachable states; unreachable states on deterministic `eps = 0.0` corners raise `StateUnreachableError` and are counted separately).
- **Wall-clock runtime:** `155.32 s` (`--jobs 2`).
- **PyPhi on-disk integrity:** `77/77` `site-packages/pyphi/**/*.py` files hashed before and after execution:
  - Pre-run SHA-256: `7bf48781b0d3824a22e93ccb03957901f06c507b8601e7a3fa5380a96e94a011`
  - Post-run SHA-256: `7bf48781b0d3824a22e93ccb03957901f06c507b8601e7a3fa5380a96e94a011` (`pyphi_untouched_on_disk = True`).
- **Unused `graphillion` stub disclosure:** The environment contains a minimal `site-packages/graphillion.py` stub whose `setset` raises `RuntimeError` because `graphillion` could not be built on this Linux box. Whole-system `pyphi.new_big_phi.sia()` and `maximal_complex()` never invoke `graphillion` (which is only called by concrete relation combinatorics inside `phi_structure()`), so every exact `Phi` and complex result in this study is completely unaffected.

---

## 2. Controls (3/3 Passed)

| Control | Check | Result | Exact Measurement |
|---|---|---|---|
| **C1 (Decoupled Null)** | All-`0.5` 4-node TPM | **PASS** | `0/16` positive states, `mean Phi_4 = 0.000000` bits |
| **C2 (Node-Relabeling Invariance)** | `(P,C,A,D) -> (D,A,C,P)` on `6` anchor cells (`96` states) | **PASS** | `0/96` clamped `Phi_4` asymmetries (`max |dPhi_clamped| = 4.44e-16` bits); `41/96` raw `sia.phi` asymmetries logged as `PYPHI-ATFM-10` |
| **C3 (Maximal-Noise Collapse)** | `eps = 0.50` on `6` anchor cells | **PASS** | `0/16` positive states on all `6/6` cells, `max Phi_4 = 0.000000` bits |

---

## 3. Hypothesis Verdicts (H1–H6)

| ID | Pre-Registered Claim | Verdict | Exact Numbers & Explanation |
|---|---|---|---|
| **H1** | At `(a=1.0, v=0.0, eps=0.05)`, `{A, D}` uniquely wins `16/16` states across all 3 rules, expelling `P` and `C` to `0.0%` | **REFUTED** | `P = C = 0.0%` and `mean Phi_4 = 0.0` hold across all 3 rules, and `{A, D}` uniquely wins **100.0% of all positive-`Phi` states** — but not `16/16` of all states: `AND = 4/16`, `XOR = 8/16`, `MAJ = 12/16` positive states. |
| **H2** | At `(a=1.0, v=1.0, eps=0.05)`, full controller tactical veto recovers `P >= 50%` and `C >= 50%` across all 3 rules | **SUPPORTED** | `XOR`: `P = 100.0%, C = 100.0%` (`16/16` positive, `mean Phi_4 = 2.262697` bits); `AND`: `P = 100.0%, C = 100.0%` (`1/1` positive, `mean Phi_4 = 0.188558` bits); `MAJ`: `P = 66.67%, C = 66.67%` (`6/16` positive, `mean Phi_4 = 0.158807` bits). |
| **H3** | At `(a=1.0, v=1.0, eps=0.05)`, `XOR` achieves `100.0%` unique 4-node wins while `AND` and `MAJ` are `< 100.0%` | **REFUTED** | `XOR = 100.0%` (`16/16`) and `MAJ = 33.33%` (`2/6` positive states), but `AND` is also `100.0%` of positive states (`1/1`, state `(1,1,1,1)`, `1/16 = 6.25%` of all states). |
| **H4** | Main-grid mean clamped `Phi_4` orders `XOR > AND > MAJ` and manual `a=0.0` has `16/16` unique `{P,C}` across `15/15` cells | **REFUTED** | Rule ordering **holds**: `XOR (0.145445) > AND (0.020690) > MAJ (0.009680)` bits, and `{P, C}` wins `100.0%` of positive states (`A = D = 0.0%`) across all `15/15` `a = 0.0` cells — but `0/15` cells hit `16/16` all-states (`4/16` `AND`, `8/16` `XOR`, `12/16` `MAJ` positive). |
| **H5** | Monotonic noise decay across `eps in {0.01, 0.05, 0.15, 0.30, 0.50}` to `0.0` at `eps = 0.50` on all `6` anchor curves | **SUPPORTED** | `6/6` curves decay monotonically to `0.000000` bits at `eps = 0.50` (`XOR (1,1)`: `2.840003 -> 2.262697 -> 1.198842 -> 0.349653 -> 0.0`). |
| **H6** | Standing PyPhi 4.0 upstream audit reproduces `>= 6` concrete defects with exact `file:line` locations | **SUPPORTED** | `9/10` probes reproduced with exact `file:line` references in `results/pyphi_audit.json`. |

---

## 4. Key Empirical Dynamics

### Automation Sweep Without Controller Veto (`v = 0.0, eps = 0.05`)
As automation weight `a` rises from `0.0` to `1.0` without controller tactical veto (`v = 0.0`), human inclusion (`P` and `C`) drops monotonically to `0.0%` across all three rules while `mean Phi_4` stays identically `0.0` bits:
- **`XOR`:** `100% -> 67% -> 33% -> 20% -> 0%`
- **`AND`:** `100% -> 57% -> 43% -> 20% -> 0%`
- **`MAJ`:** `100% -> 80% -> 20% -> 14% -> 0%`

### Automation Sweep With Full Controller Veto (`v = 1.0, eps = 0.05`)
With active controller tactical veto (`v = 1.0`), the 4-node complex `{P, C, A, D}` emerges strongly once automation weight reaches `a >= 0.75`:
- **`XOR`:** `mean Phi_4` climbs `0.0000 -> 0.0050 -> 0.0230 -> 0.3937 -> 2.2627` bits, with unique 4-node wins jumping from `0%` at `a <= 0.50` to `81.25%` at `a = 0.75` and `100.0%` (`16/16`) at `a = 1.0`. Notice a non-monotonic dip in human inclusion at `a = 0.50` (`P = C = 13%`) before full 4-node integration locks in at `a >= 0.75`.
- **`AND`:** `P = C = 100%` across all `a`, with `mean Phi_4` rising `0.0000 -> 0.0077 -> 0.0231 -> 0.0501 -> 0.1886` bits; at `a = 1.0`, integration concentrates entirely in the single all-active state `(1, 1, 1, 1)` (`1/1` positive state).
- **`MAJ`:** `mean Phi_4` remains `0.0000` for `a <= 0.50` and reaches `0.0646` bits (`17%` 4-node) at `a = 0.75` and `0.1588` bits (`33.33%` 4-node, `P = C = 66.67%`) at `a = 1.0`, where `{P, C}` and `{A, D}` still compete with the 4-node whole.

### Deterministic Corners (`eps = 0.0`)
At `eps = 0.0` and `(a = 1.0, v = 1.0)`, `XOR` reaches `mean Phi_4 = 3.000000` bits (`8` reachable states, `8/8` unique `PCAD`), `AND` reaches `2.000000` bits (`1/1` positive state `PCAD`), and `MAJ` drops to `0.000000` bits (pure `{P, C}` vs `{A, D}` ties, `P = C = A = D = 50%`).

---

## 5. Standing PyPhi 4.0 Upstream Audit (`9/10` Probes Reproduced)

All reproduced issues are logged in `results/pyphi_audit.json`:

1. **`PYPHI-ATFM-01` (`pyphi/new_big_phi/__init__.py:297`):** `2,904` negative raw `sia.phi` calls across the 75-cell main grid (minimum `-1.687811` bits at `AND (a=1.0, v=1.0, eps=0.05)`, state `(0,1,1,1)`, subset `PCAD`).
2. **`PYPHI-ATFM-02` (`pyphi/convert.py:278`; `pyphi/tpm.py:478`):** `sbn2sbs -> sbs2sbn` round-trip floating-point drift (`max |diff| = 2.22e-16`) injects `201` false edges across `59/75` main-grid networks when passed to `ExplicitTPM.infer_cm()`.
3. **`PYPHI-ATFM-03` (`pyphi/network.py:58`):** Omitting `cm` (`cm=None`) defaults to a dense 16-edge matrix on sparse cell `(1.0, 0.0, XOR, eps=0.05)` (`6` true edges), causing a `16.56x` slowdown (`0.0131 s -> 0.2176 s`) and `0.414094`-bit raw `sia.phi` drift.
4. **`PYPHI-ATFM-04` (`pyphi/tpm.py:478`):** A single `1e-9` TPM perturbation injects `2` false edges (`6 -> 8`) via `ExplicitTPM.infer_cm()`, causing a `21.74x` slowdown (`0.0131 s -> 0.2857 s`).
5. **`PYPHI-ATFM-05` (`pyphi/new_big_phi/__init__.py:519`):** `maximal_complex()` returns `NullPhiStructure` (which lacks `.node_indices`) on `16/16` zero-`Phi` states (`eps = 0.50`), breaking polymorphic callers expecting `SystemIrreducibilityAnalysis`.
6. **`PYPHI-ATFM-06` (`pyphi/tpm.py:329`):** `ExplicitTPM.conditionally_independent()` raises `ValueError: operands could not be broadcast together with shapes (16,4) (2,2,2,2,4)` on valid 2D state-by-node TPMs.
7. **`PYPHI-ATFM-07` (`pyphi/exceptions.py:13`):** `StateUnreachableError` pickle round-trip doubles its message (`58 -> 104` chars); also triggered live across `ProcessPoolExecutor` workers during `eps = 0.0` runs.
8. **`PYPHI-ATFM-08` (`pyphi/new_big_phi/__init__.py:578`):** `maximal_complex()` returned `50/96` 1-node singletons and flipped `8/96` winning complexes under node reversal `(P,C,A,D) -> (D,A,C,P)`.
9. **`PYPHI-ATFM-10` (`pyphi/new_big_phi/__init__.py:297`):** `new_big_phi.sia()` broke raw `sia.phi` node-relabeling invariance on `41/96` anchor states (up to `1.230154` bits), while clamped `Phi_4` remained invariant to `4.44e-16` bits.
*(Probe `PYPHI-ATFM-09` did not reproduce because `pyphi.new_big_phi.system_cuts` is not an importable submodule in pinned `b78d0e342`.)*

---

## 6. Reproduction

```bash
PYPHI_WELCOME_OFF=true /workspace/obgs-venv/bin/python -m org_frontier.studies.algorithmic_air_traffic_flow_management_n4.study --quick
PYPHI_WELCOME_OFF=true /workspace/obgs-venv/bin/python -m org_frontier.studies.algorithmic_air_traffic_flow_management_n4.study --jobs 2
```
