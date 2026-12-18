# Findings: Pure Feedforward Pipeline vs. Closed Global & Local Recurrent Loops (n = 4)

**Study:** `org_frontier/studies/feedforward_vs_recurrent_loop_n4/`  
**Branch:** `study/dec18-feedforward-vs-recurrent-n4`  
**Date:** 2026-12-18  
**Environment:** `/workspace/obgs-venv/bin/python` (PyPhi 4.0 pinned `b78d0e342`; `--jobs 2`).  
**Environment disclosure:** An unused `graphillion` stub is present in the environment at `/workspace/obgs-venv/lib/python3.13/site-packages/graphillion.py`; this study does not import or call `graphillion`. All 77 `site-packages/pyphi/**/*.py` files were verified unmodified before and after execution (combined SHA-256: `7bf48781b0d3824a22e93ccb03957901f06c507b8601e7a3fa5380a96e94a011`).

**Pre-registration:** `hypotheses.md` was pushed alone as Commit 1 (`4dc6d153a`) before any PyPhi code was written or run.

---

## 1. Executive Summary

We placed an Input Sensor `I`, an Algorithm `A`, a Human Reviewer `H`, and an Outcome `O` in a 4-stage feedforward pipeline `I → A → H → O` (with skip-forward links `I → H` and `A → O`), and swept a **global closing feedback edge `O → I`** (`fb`) against a **local internal feedback edge `H → A`** (`sc`).

Across **105 unique 4-node networks** and **19,888 exact `pyphi.new_big_phi.sia()` calls** (runtime: **110.77 s**; `--quick --jobs 2`: **22.55 s**), all **3/3 controls passed**, **3 hypotheses were supported** (`H1`, `H3`, `H6`), and **3 were refuted** (`H2`, `H4`, `H5`):

1. **The feedforward theorem holds exactly (H1 supported):** at `(fb = 0.0, sc = 0.0, eps = 0.05)`, clamped `Phi = 0.000000` for all 11 multi-node subsets x 16 states under `AND`, `XOR`, and `MAJ` (528/528 calls). It also stays exactly `0.000000` at every noise level `eps in {0.0, ..., 0.50}`.
2. **A full local `XOR` loop with no global feedback integrates nothing (H2 refuted):** at `(fb = 0.0, sc = 1.0)`, `AND` and `MAJ` do confine the winner to the `{A, H}` dyad (8/8 positive-`Phi` states, `I = O = 0.0%`), but `XOR` gives `Phi = 0.000000` on **every** subset and state (0/16 positive states). Under `XOR`, `{A, H}` wins 16/16 only at *partial* local feedback `(fb = 0.0, sc = 0.50)` (`mean winning Phi = 0.111445` bits).
3. **Global closure integrates the whole pipeline only under `XOR`, and not monotonically in the winning complex (H3 supported on its registered criteria):** `mean clamped Phi_4` at `sc = 0` rises monotonically with `fb` for every rule (`XOR`: `0 → 0.153752 → 0.333209 → 0.534346 → 1.508465`; `AND`/`MAJ`: `0 → 0.038438 → 0.066274 → 0.085897 → 0.106692`). At `(fb = 1.0, sc = 0.0)`, `XOR` makes `{I, A, H, O}` the unique winner on 16/16 states. But under `XOR` the human reviewer `H` is **excluded** at intermediate closure (`{I, A, O}` wins 16/16 at `fb = 0.50` and `0.75`), and under `AND`/`MAJ` the 4-node system never uniquely wins (winners `{I, H, O}` 8/12 and `{I, A, O}` 4/12).
4. **Adding the local loop on top of global closure cuts `XOR` 4-node integration by 71% (H4 refuted only on rule ordering):** under `XOR`, `mean clamped Phi_4(fb = 1.0)` drops from `1.508465` (`sc = 0.0`) to `0.436225` (`sc = 1.0`), with `{I, A, H, O}` still unique winner on 8/8 positive states. Grand means order `XOR (0.269263) > AND (0.063687) = MAJ (0.063687)`: `AND` and `MAJ` are identical to `2.2e-16` across all 105 networks, because the 2-input `MAJ` (OR) is the bit-complement dual of `AND`.
5. **Noise does not decay monotonically from `eps = 0.0` (H5 refuted):** all 12/12 `mean clamped Phi_4` curves are monotone, but 6/12 `mean winning Phi` curves jump upward from `eps = 0.0` to `0.01`, where `1,140` deterministic `StateUnreachableError`s depress the `eps = 0.0` mean; all curves then decay to `0.0` at `eps = 0.50`.
6. **PyPhi 4.0 audit (H6 supported):** 8/10 upstream defects reproduced.

---

## 2. Scale & Control Results

- **Unique 4-node networks:** `105` (`45` main-grid cells at `eps = 0.05` + `60` additional noise-sweep cells: 4 corners x 3 rules x 5 additional `eps`).
- **Exact `sia()` calls:** `19,888` (`18,480` sweep + `1,408` C2 paired relabeling calls).
- **Runtime:** `110.77 s` full (`--jobs 2`); `22.55 s` quick (`--quick --jobs 2`, 15 networks, 2,992 `sia()` calls).

| Control | Status | Exact Measurement |
|---|---|---|
| **C1** (Pure-feedforward & `eps = 0.50` zero-`Phi`) | **PASS** | `max clamped Phi = 0.000000` over the 3 pure-feedforward networks (`fb = 0, sc = 0, eps = 0.05`; 528 `sia()` calls) and across all 12 `eps = 0.50` networks (2,112 `sia()` calls). |
| **C2** (Node-relabeling invariance) | **PASS** (clamped) | 704 paired `(I,A,H,O) <-> (O,H,A,I)` checks: **0/704** clamped asymmetries; **9/704** raw asymmetries (max `0.630140` bits, logged under `PYPHI-02`). |
| **C3** (TPM integrity & PyPhi SHA-256) | **PASS** | 105/105 TPMs valid `(16, 4)` in `[0, 1]`; 77/77 `site-packages/pyphi/**/*.py` files unchanged (SHA-256 `7bf48781b0d3824a22e93ccb03957901f06c507b8601e7a3fa5380a96e94a011`). |

---

## 3. Pre-Registered Hypothesis Verdicts (H1–H6)

| ID | Verdict | Exact Quantitative Summary |
|---|---|---|
| **H1** | **SUPPORTED** | `(fb=0, sc=0, eps=0.05)`: `max clamped Phi = 0.000000` across all 11 subsets x 16 states for `AND`, `XOR`, `MAJ`; 0/16 positive-`Phi` states each. |
| **H2** | **REFUTED** | `(fb=0, sc=1, eps=0.05)`: `AND` and `MAJ` — `{A,H}` unique winner 8/8, `I = O = 0.0%`, `Phi_4 = 0.000000`; **`XOR` — 0/16 positive-`Phi` states, every subset `Phi = 0.000000`**, so `{A,H}` unique-win share is 0%. |
| **H3** | **SUPPORTED** | `sc=0`: `Phi_4 = 0` at `fb=0` and monotone non-decreasing in `fb` for all 3 rules; `XOR` at `(1.0, 0.0)` has `{I,A,H,O}` unique winner on **100% (16/16)** and `mean Phi_4 = 1.508465` bits. |
| **H4** | **REFUTED** | First clause holds: `XOR` `Phi_4` `1.508465 → 0.436225` from `sc=0` to `sc=1` at `fb=1`. Rule ordering fails strictness: grand means `XOR (0.269263) > AND (0.063687) = MAJ (0.063687)` (tie within `1e-12`). |
| **H5** | **REFUTED** | 12/12 `Phi_4` curves monotone to `0.0`; only **6/12** `mean winning Phi` curves monotone from `eps = 0.0`. All 6 violations are the `eps = 0.0 → 0.01` step, tied to `1,140` `StateUnreachableError`s at `eps = 0.0`. |
| **H6** | **SUPPORTED** | **8/10** PyPhi 4.0 defects reproduced with `file:line` references; 0/77 `site-packages/pyphi` files modified. |

*Note:* in `--quick` mode H4 checks only its first clause (the grand-mean ordering needs the full grid), so quick prints `H4: SUPPORTED`; the full-run verdict is `REFUTED`.

---

## 4. Main-Grid Results (`eps = 0.05`)

### `XOR` main grid (`eps = 0.05`)
| `fb` | `sc` | `mean Phi_4` | `mean win Phi` | Pos states | `I`% | `A`% | `H`% | `O`% | Unique winners |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 0.00 | 0.00 | 0.000000 | 0.000000 | 0/16 | 0.0 | 0.0 | 0.0 | 0.0 | — (all Phi = 0) |
| 0.25 | 0.00 | 0.153752 | 0.153752 | 16/16 | 100.0 | 100.0 | 100.0 | 100.0 | `IAHO`:16 |
| 0.50 | 0.00 | 0.333209 | 0.720794 | 16/16 | 100.0 | 100.0 | 0.0 | 100.0 | `IAO`:16 |
| 0.75 | 0.00 | 0.534346 | 0.969747 | 16/16 | 100.0 | 100.0 | 0.0 | 100.0 | `IAO`:16 |
| 1.00 | 0.00 | 1.508465 | 1.508465 | 16/16 | 100.0 | 100.0 | 100.0 | 100.0 | `IAHO`:16 |
| 0.00 | 0.50 | 0.000000 | 0.111445 | 16/16 | 0.0 | 100.0 | 100.0 | 0.0 | `AH`:16 |
| 0.25 | 0.50 | 0.028170 | 0.163345 | 16/16 | 50.0 | 75.0 | 75.0 | 50.0 | `AH`:8, `IAO`:4, `IHO`:4 |
| 0.50 | 0.50 | 0.061050 | 0.377803 | 16/16 | 100.0 | 25.0 | 100.0 | 100.0 | `IAHO`:4, `IHO`:12 |
| 0.75 | 0.50 | 0.219725 | 0.616213 | 16/16 | 100.0 | 25.0 | 100.0 | 100.0 | `IAHO`:4, `IHO`:12 |
| 1.00 | 0.50 | 0.276377 | 0.726124 | 16/16 | 100.0 | 25.0 | 100.0 | 100.0 | `IAHO`:4, `IHO`:12 |
| 0.00 | 1.00 | 0.000000 | 0.000000 | 0/16 | 0.0 | 0.0 | 0.0 | 0.0 | — (all Phi = 0) |
| 0.25 | 1.00 | 0.044463 | 0.044463 | 8/16 | 100.0 | 100.0 | 100.0 | 100.0 | `IAHO`:8 |
| 0.50 | 1.00 | 0.096359 | 0.096359 | 8/16 | 100.0 | 100.0 | 100.0 | 100.0 | `IAHO`:8 |
| 0.75 | 1.00 | 0.346808 | 0.346808 | 8/16 | 100.0 | 100.0 | 100.0 | 100.0 | `IAHO`:8 |
| 1.00 | 1.00 | 0.436225 | 0.436225 | 8/16 | 100.0 | 100.0 | 100.0 | 100.0 | `IAHO`:8 |

### `AND` main grid (`eps = 0.05`) — `MAJ` is identical to `AND` (max difference `2.2e-16`)
| `fb` | `sc` | `mean Phi_4` | `mean win Phi` | Pos states | `I`% | `A`% | `H`% | `O`% | Unique winners |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 0.00 | 0.00 | 0.000000 | 0.000000 | 0/16 | 0.0 | 0.0 | 0.0 | 0.0 | — (all Phi = 0) |
| 0.25 | 0.00 | 0.038438 | 0.112779 | 12/16 | 100.0 | 50.0 | 66.7 | 100.0 | `IAHO`:2, `IAO`:4, `IHO`:6 |
| 0.50 | 0.00 | 0.066274 | 0.189286 | 12/16 | 100.0 | 33.3 | 66.7 | 100.0 | `IAO`:4, `IHO`:8 |
| 0.75 | 0.00 | 0.085897 | 0.486525 | 12/16 | 100.0 | 33.3 | 66.7 | 100.0 | `IAO`:4, `IHO`:8 |
| 1.00 | 0.00 | 0.106692 | 0.607898 | 12/16 | 100.0 | 33.3 | 66.7 | 100.0 | `IAO`:4, `IHO`:8 |
| 0.00 | 0.50 | 0.000000 | 0.087937 | 8/16 | 0.0 | 100.0 | 100.0 | 0.0 | `AH`:8 |
| 0.25 | 0.50 | 0.019219 | 0.124520 | 14/16 | 42.9 | 71.4 | 85.7 | 42.9 | `AH`:8, `IAO`:2, `IHO`:4 |
| 0.50 | 0.50 | 0.035975 | 0.327055 | 14/16 | 71.4 | 50.0 | 78.6 | 71.4 | `AH`:4, `IAO`:3, `IHO`:7 |
| 0.75 | 0.50 | 0.072984 | 0.479272 | 14/16 | 71.4 | 50.0 | 78.6 | 71.4 | `AH`:4, `IAO`:3, `IHO`:7 |
| 1.00 | 0.50 | 0.160884 | 0.596990 | 14/16 | 78.6 | 50.0 | 78.6 | 78.6 | `AH`:3, `IAHO`:1, `IAO`:3, `IHO`:7 |
| 0.00 | 1.00 | 0.000000 | 0.336798 | 8/16 | 0.0 | 100.0 | 100.0 | 0.0 | `AH`:8 |
| 0.25 | 1.00 | 0.062105 | 0.370634 | 14/16 | 42.9 | 78.6 | 78.6 | 42.9 | `AH`:8, `IAO`:2, `IHO`:2 |
| 0.50 | 1.00 | 0.080118 | 0.484549 | 14/16 | 57.1 | 75.0 | 75.0 | 57.1 | `AH`:6, `IAHO`:1, `IAO`:3, `IHO`:3 |
| 0.75 | 1.00 | 0.101890 | 0.594230 | 14/16 | 57.1 | 71.4 | 71.4 | 57.1 | `AH`:6, `IAO`:3, `IHO`:3 |
| 1.00 | 1.00 | 0.124833 | 0.499757 | 14/16 | 42.9 | 78.6 | 78.6 | 42.9 | `AH`:8, `IAO`:2, `IHO`:2 |

### Noise curves
| Curve | metric | 0.00 | 0.01 | 0.05 | 0.15 | 0.30 | 0.50 |
|---|---|---:|---:|---:|---:|---:|---:|
| `fb=0.0_sc=0.0_AND` | win | 0.000000 | 0.000000 | 0.000000 | 0.000000 | 0.000000 | 0.000000 |
| `fb=0.0_sc=0.0_AND` | Phi_4 | 0.000000 | 0.000000 | 0.000000 | 0.000000 | 0.000000 | 0.000000 |
| `fb=0.0_sc=0.0_XOR` | win | 0.000000 | 0.000000 | 0.000000 | 0.000000 | 0.000000 | 0.000000 |
| `fb=0.0_sc=0.0_XOR` | Phi_4 | 0.000000 | 0.000000 | 0.000000 | 0.000000 | 0.000000 | 0.000000 |
| `fb=0.0_sc=0.0_MAJ` | win | 0.000000 | 0.000000 | 0.000000 | 0.000000 | 0.000000 | 0.000000 |
| `fb=0.0_sc=0.0_MAJ` | Phi_4 | 0.000000 | 0.000000 | 0.000000 | 0.000000 | 0.000000 | 0.000000 |
| `fb=0.0_sc=1.0_AND` | win | 0.382863 | 0.414361 | 0.336798 | 0.202494 | 0.079027 | 0.000000 |
| `fb=0.0_sc=1.0_AND` | Phi_4 | 0.000000 | 0.000000 | 0.000000 | 0.000000 | 0.000000 | 0.000000 |
| `fb=0.0_sc=1.0_XOR` | win | 0.000000 | 0.000000 | 0.000000 | 0.000000 | 0.000000 | 0.000000 |
| `fb=0.0_sc=1.0_XOR` | Phi_4 | 0.000000 | 0.000000 | 0.000000 | 0.000000 | 0.000000 | 0.000000 |
| `fb=0.0_sc=1.0_MAJ` | win | 0.382863 | 0.414361 | 0.336798 | 0.202494 | 0.079027 | 0.000000 |
| `fb=0.0_sc=1.0_MAJ` | Phi_4 | 0.000000 | 0.000000 | 0.000000 | 0.000000 | 0.000000 | 0.000000 |
| `fb=1.0_sc=0.0_AND` | win | 0.500000 | 0.756338 | 0.607898 | 0.336141 | 0.119797 | 0.000000 |
| `fb=1.0_sc=0.0_AND` | Phi_4 | 0.140320 | 0.133046 | 0.106692 | 0.057527 | 0.017296 | 0.000000 |
| `fb=1.0_sc=0.0_XOR` | win | 2.000000 | 1.893336 | 1.508465 | 0.799228 | 0.233102 | 0.000000 |
| `fb=1.0_sc=0.0_XOR` | Phi_4 | 2.000000 | 1.893336 | 1.508465 | 0.799228 | 0.233102 | 0.000000 |
| `fb=1.0_sc=0.0_MAJ` | win | 0.500000 | 0.756338 | 0.607898 | 0.336141 | 0.119797 | 0.000000 |
| `fb=1.0_sc=0.0_MAJ` | Phi_4 | 0.140320 | 0.133046 | 0.106692 | 0.057527 | 0.017296 | 0.000000 |
| `fb=1.0_sc=1.0_AND` | win | 0.507863 | 0.612042 | 0.499757 | 0.299018 | 0.138116 | 0.000000 |
| `fb=1.0_sc=1.0_AND` | Phi_4 | 0.166259 | 0.157195 | 0.124833 | 0.066315 | 0.032034 | 0.000000 |
| `fb=1.0_sc=1.0_XOR` | win | 0.500000 | 0.487673 | 0.436225 | 0.297553 | 0.109540 | 0.000000 |
| `fb=1.0_sc=1.0_XOR` | Phi_4 | 0.500000 | 0.487673 | 0.436225 | 0.297553 | 0.109540 | 0.000000 |
| `fb=1.0_sc=1.0_MAJ` | win | 0.507863 | 0.612042 | 0.499757 | 0.299018 | 0.138116 | 0.000000 |
| `fb=1.0_sc=1.0_MAJ` | Phi_4 | 0.166259 | 0.157195 | 0.124833 | 0.066315 | 0.032034 | 0.000000 |

### Reading the grid
- **Local feedback alone (`fb = 0`):** `{A, H}` is the unique winner whenever there is any positive `Phi` (`AND`/`MAJ` at `sc = 0.50, 1.00`; `XOR` at `sc = 0.50`). The full local `XOR` loop `sc = 1.00` is the exception: zero `Phi` everywhere.
- **Global feedback alone (`sc = 0`):** `I` and `O` are always in the winning complex once `fb > 0`. Under `XOR`, `H` drops out at `fb = 0.50` and `0.75` (`{I, A, O}` 16/16) and returns at `fb = 1.00`. Under `AND`/`MAJ`, the winners are the triads `{I, H, O}` and `{I, A, O}`, each leaving out one of `A` or `H`.
- **Both loops:** under `XOR` with `sc = 1.00`, `{I, A, H, O}` wins 8/8 positive states for every `fb >= 0.25`, but at much lower `Phi_4` than global-only full closure. With `sc = 0.50`, the triad `{I, H, O}` dominates (12/16) for `fb >= 0.50`, excluding the algorithm `A` (inclusion 25.0%). Under `AND`/`MAJ`, `{A, H}` remains a frequent winner (e.g. 8/14 at `(1.0, 1.0)`).

---

## 5. PyPhi 4.0 Upstream Software-Engineering Audit (`results/pyphi_audit.json`)

| Probe ID | Location (`site-packages/pyphi/`) | Reproduced? | Empirical Observation |
|---|---|---|---|
| `PYPHI-01` | `new_big_phi/__init__.py:297-413` | **YES** | **296 / 18,480** sweep `sia()` calls returned negative raw `sia.phi` (minimum `-1.781884` bits). |
| `PYPHI-02` | `new_big_phi/__init__.py:297-413` | **YES** | **9 / 704** C2 paired relabelings had raw `sia.phi` asymmetry up to `0.630140` bits (`0/704` clamped). |
| `PYPHI-03` | `tpm.py:478` | No | `0 / 45` main-grid networks mutated by `ExplicitTPM(tpm).infer_cm()`. |
| `PYPHI-04` | `network.py:58-75` | No | `Network(tpm, cm=None)` runtime ratio `0.999x` (`5.4924 s` vs `5.4985 s`), `0` clamped drift. |
| `PYPHI-05` | `tpm.py:478` | **YES** | Adding `1e-9` to a single TPM entry made `ExplicitTPM.infer_cm()` add **+4 false edges**. |
| `PYPHI-06` | `new_big_phi/__init__.py:578` | **YES** | `maximal_complex()` over 48 probed states returned **10/48** `NullPhiStructure` and **2/48** node-relabeling winner flips (0 singletons). |
| `PYPHI-07` | `new_big_phi/__init__.py:519` | **YES** | `NullPhiStructure` lacks `.node_indices` and raises `AttributeError` (10 live occurrences). |
| `PYPHI-08` | `tpm.py:329` | **YES** | `ExplicitTPM(tpm).conditionally_independent()` raised `ValueError: operands could not be broadcast together with shapes (16,4) (2,2,2,2,4)` on a valid 2D state-by-node TPM. |
| `PYPHI-09` | `exceptions.py:13` | **YES** | `StateUnreachableError` fired **1,140 times** live at `eps = 0.0`; **1,140/1,140** pickle round-trips doubled the message (`58 → 104` chars on direct probe). |
| `PYPHI-10` | `partition.py:721` | **YES** | `_cut_matrices(4, symmetric=True)` returned **32 / 63** asymmetric matrices. |

**Ergonomics note:** `Network(tpm, cm=None)` (`PYPHI-04`) showed no slowdown here, unlike in earlier studies; it is reported as not reproduced on this topology.

---

## 6. Reproducibility

```bash
# Fast CI check (< 30 s)
PYPHI_WELCOME_OFF=yes /workspace/obgs-venv/bin/python -m org_frontier.studies.feedforward_vs_recurrent_loop_n4.study --quick --jobs 2

# Full study (~110 s, writes results/summary.json and results/pyphi_audit.json)
PYPHI_WELCOME_OFF=yes /workspace/obgs-venv/bin/python -m org_frontier.studies.feedforward_vs_recurrent_loop_n4.study --jobs 2
```
