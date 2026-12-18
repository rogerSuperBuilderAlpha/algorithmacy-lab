# Findings: Open-Source Maintainer, Contributor, AI Coding Agent & CI Gate Coordination (n = 4)

**Study**: `org_frontier/studies/oss_maintainer_ai_agent_ci_n4`  
**Branch**: `study/dec18-oss-maintainer-ai-n4`  
**Date**: 2026-12-18  
**Instrument**: Exact IIT 4.0 via pinned PyPhi (`1.2.1.dev1470+gb78d0e342`, `PRECISION = 13`; the unused `graphillion` helper is replaced by a stub, disclosed).  
**Scale**: 75 main-grid cells (`5 alpha x 5 rho x 3 rules`, `eps = 0.05`) + 45 flaky-CI sweep cells (`eps in {0.01, 0.05, 0.15, 0.30, 0.50}` at 3 `(alpha, rho)` points x 3 rules; 9 overlap the main grid) + 9 relabeled networks (C2) + 7 PyPhi 4.0 upstream audit probes. **7,488** main-grid + **3,264** sweep + **288** C2 = **11,040** exact `sia` evaluations. Full wall-clock runtime **103.09 s** (`--jobs 2`).

---

## Executive Summary

**Verdict tally**: `H1 S, H2 R, H3 R, H4 S, H5 R, H6 S`  
**Controls**: `C1 PASS, C2 PASS, C3 PASS`

- **An AI PR flood with no direct maintainer–contributor review expels the human contributor (H1 supported).** At `alpha = 1.0, rho = 0.0`, Human Contributor `C` is in the maximal complex on **0.0%** of states in all 3 rules, and the automated dyads `{G, I}` + `{M, I}` are the unique maximal complex on **100%** (`AND`, 2/2), **75%** (`XOR`, 12/16) and **100%** (`MAJ`, 12/12) of positive-`Phi` states.
- **Decoupling starts early but is not monotone (H2 refuted).** At `rho = 0`, joint `{M, C}` inclusion halves by `alpha = 0.25` in every rule, but it rebounds at `alpha = 0.75` in `AND` (`0.00 -> 0.33`) and `MAJ` (`0.00 -> 0.14`). In `XOR`, `C` inclusion itself *rises* from `50%` (`alpha = 0`) to `100%` (`alpha = 0.25`) and `87.5%` (`alpha = 0.5`) before falling to `0%` at `alpha = 1`.
- **Mandatory `M <-> C` coupling does not restore 4-node integration (H3 refuted).** At `alpha = 1.0, rho = 1.0`, the unique 4-node win rate is `0%` (`AND`), `25%` (`XOR`) and `0%` (`MAJ`). `AND` and `MAJ` instead split into the human dyad `{M, C}` (`6.25%` and `37.5%` unique wins) plus automated dyads; only `XOR` brings `C` back strongly (`C` inclusion `0% -> 75%`), mostly inside `{M, C, I}` (8/16 states).
- **Only parity merges ever integrate all four nodes (H4 supported).** `{M, C, G, I}` is the unique maximal complex only under `XOR` (16 states across 4 cells: `alpha in {0.75, 1.0}`, `rho in {0.75, 1.0}`, 25% of states each). It never happens under `AND` or `MAJ`. Interior mean `mean_pos_phi_4`: `XOR 0.034801 > AND 0.012684 > MAJ 0.000000` bits.
- **Flaky CI erodes integration where integration exists (H5 refuted on the letter).** `AND` and `XOR` decay monotonically to `0` at `eps = 0.50`, but `MAJ` has `mean_pos_phi_4 = 0` at every `eps` at `(0.5, 0.5)`, so the strict-decrease clause fails.

---

## 1. Controls (C1–C3)

| Control | Specification | Result | Exact measurement |
|---|---|---|---|
| **C1** | Zero-AI human baseline `alpha = 0` (15 cells) | **PASS** | `G` row and column of `cm` zero, `G` inclusion `0.0%`, 4-node wins `0`, `max(0, Phi_4) = 0` in all 15 cells |
| **C2** | Cyclic relabeling `perm = (1, 2, 3, 0)` (9 networks, 144 pairs) | **PASS** | 13 untied positive pairs invariant to `max_diff = 1.11e-16`; 0 tied positive pairs; 68/73 negative pairs break invariance, max diff `1.762852` bits (logged as `PYPHI-OSS-02`) |
| **C3** | Flaky-CI collapse `eps = 0.50` (9 cells) | **PASS** | TPM all `0.5`, `cm` all zero, 0 positive states, `max abs(sia.phi) = 0` |

---

## 2. Pre-Registered Hypothesis Verdicts (H1–H6)

### H1 — AI slop flood fractures integration and expels `C`: **SUPPORTED (`S`)**
At `rho = 0.0, alpha = 1.0`:

| Rule | `C` inclusion | `{G, I}` unique | `{M, I}` unique | `{M, G, I}` unique | `{G,I}+{M,I}` share of positive states | positive states |
|---|---|---|---|---|---|---|
| `AND` | 0.0% | 0 | 2 | 0 | 100.0% | 2 |
| `XOR` | 0.0% | 6 | 6 | 4 | 75.0% | 16 |
| `MAJ` | 0.0% | 4 | 8 | 0 | 100.0% | 12 |

`mean_pos_phi_4 = 0` in all 3 rules at this point: the whole never integrates when CI only sees AI PRs and the maintainer only reads CI.

### H2 — Critical `alpha*` crossover for maintainer–contributor decoupling: **REFUTED (`R`)**
Joint `{M, C}` inclusion (share of positive states) at `rho = 0`, `alpha = 0, 0.25, 0.5, 0.75, 1.0`:
- `AND`: `1.000, 0.000, 0.000, 0.333, 0.000` (rebounds at `0.75`)
- `XOR`: `1.000, 0.250, 0.125, 0.125, 0.000` (monotone)
- `MAJ`: `0.333, 0.000, 0.000, 0.143, 0.000` (rebounds at `0.75`)

`alpha* = 0.25` in all 3 rules, inside the interior as predicted, but the non-increasing clause fails in `AND` and `MAJ`. `C` inclusion at `rho = 0` by `alpha`: `AND 0.125, 0, 0, 0.0625, 0`; `XOR 0.50, 1.00, 0.875, 0.125, 0`; `MAJ 0.50, 0.25, 0.125, 0.125, 0`.

### H3 — Mandatory `M <-> C` coupling restores `{M, C, G, I}`: **REFUTED (`R`)**
At `alpha = 1.0`, unique 4-node win rate from `rho = 0` to `rho = 1`: `AND 0 -> 0`, `XOR 0 -> 0.25`, `MAJ 0 -> 0`. At `(1.0, 1.0)`:
- `AND`: unique `{M, C}` 6.25%, `{G, I}` 6.25%, 1 tied state; `C` inclusion 12.5%.
- `XOR`: unique `{M, C, G, I}` 25% (4/16), `{M, C, I}` 50% (8/16), `{G, I}` 25% (4/16); `C` inclusion 75%.
- `MAJ`: unique `{M, C}` 37.5% (6/16), `{M, I}` 12.5%, `{M, C, I}` 12.5%; `C` inclusion 50%; `mean_pos_phi_4 = 0`.

No rule reaches the 50% 4-node threshold, and `AND` shows no increase from `rho = 0` to `rho = 1`. Coupling does raise `mean_pos_phi_4` at `alpha = 1` for `AND` (`0 -> 0.0471`) and `XOR` (`0 -> 0.1342`), but not for `MAJ` (`0 -> 0`).

### H4 — `XOR` integrates the four nodes best: **SUPPORTED (`S`)**
Interior grid (`alpha, rho in {0.25, 0.5, 0.75}`, 9 cells per rule):

| Rule | mean `mean_pos_phi_4` | mean unique 4-node win rate |
|---|---|---|
| `AND` | 0.012684 | 0.000000 |
| `XOR` | 0.034801 | 0.027778 |
| `MAJ` | 0.000000 | 0.000000 |

Across the full 25-cell grid per rule, `{M, C, G, I}` unique wins total `0` (`AND`), `16` (`XOR`) and `0` (`MAJ`); `MAJ` is dominated by the maintainer–CI dyad `{M, I}` (194 unique wins).

### H5 — Flaky-CI noise monotonically erodes integration: **REFUTED (`R`)**
`mean_pos_phi_4` at `(alpha, rho) = (0.5, 0.5)`, `eps = 0.01, 0.05, 0.15, 0.30, 0.50`:
- `AND`: `0.014480, 0.013069, 0.009326, 0.003337, 0.000000`
- `XOR`: `0.021268, 0.018955, 0.013212, 0.005547, 0.000000`
- `MAJ`: `0.000000, 0.000000, 0.000000, 0.000000, 0.000000`

`AND` and `XOR` satisfy every clause; `MAJ` is flat at zero, so it is not strictly lower at `eps = 0.50` than at `eps = 0.01`. At `(1.0, 1.0)` the same pattern holds: `AND 0.059167 -> 0`, `XOR 0.159888 -> 0`, `MAJ 0` throughout.

### H6 — PyPhi 4.0 upstream audit: **SUPPORTED (`S`)**
6 of 7 logged issues reproduced (at least 3 required).

---

## 3. PyPhi 4.0 Upstream Audit Log (`results/pyphi_audit.json`)

All runs used unmodified pinned PyPhi `1.2.1.dev1470+gb78d0e342`; SHA-256 of all **77/77** `pyphi/**/*.py` files is identical before and after the run.

1. **`PYPHI-OSS-01`** (`pyphi/network.py:93-105`, `_build_cm`): `Network(tpm, cm=None)` defaults to an all-ones CM. With the AI agent switched off (`alpha = 0`, `AND`, `rho = 0.5`) it is **35.26x** slower than the inferred CM and returns nonzero `Phi_4` on a disconnected 4-node system (8 negative states, max abs `0.354942` bits) where the inferred CM gives `0`; `MAJ alpha = 0, rho = 1`: **24.04x**, max abs `0.348173`; fully flaky CI (`eps = 0.50`, `XOR`): **14.18x**, values `0`. **Reproduced.**
2. **`PYPHI-OSS-02`** (`pyphi/new_big_phi/__init__.py:381-410`, `sia` MapReduce with `shortcircuit_func=utils.is_falsy`): negative `sia.phi` on **24.82%** (`2,669 / 10,752`) of grid + sweep calls, worst `-2.569330` bits; **68/73** negative relabeled pairs break invariance, max diff `1.762852` bits; untied positive pairs invariant to `1.11e-16`. **Reproduced.**
3. **`PYPHI-OSS-03`** (`pyphi/new_big_phi/__init__.py:578-582`, `maximal_complex`; line 519, `NullPhiStructure`): over 144 probed states, `maximal_complex()` returns `NullPhiStructure` without `.node_indices` on **48** (33.3%), and Python `max()` silently drops a tied runner-up complex on **3** positive states (21 tied maximal-complex states across the grid + sweep). Its winner did not change under relabeling on the 96 positive probed states. **Reproduced.**
4. **`PYPHI-OSS-04`** (`pyphi/tpm.py:446-476`, `ExplicitTPM.infer_edge`, exact `!=` at line 473): an `alpha = 1e-6` ghost AI volume adds 3 CM edges (8 -> 11) and slows the 16-state 4-node evaluation **43.18x** (`AND`), **59.74x** (`XOR`), **31.01x** (`MAJ`). In `XOR` the result is at most `2.34e-07` bits. **Reproduced.**
5. **`PYPHI-OSS-05`** (`pyphi/data_structures/pyphi_float.py:33`; `pyphi/metrics/distribution.py:282`; `pyphi/conf.py` `PRECISION`): at `alpha = 1e-6, rho = 0`, `PRECISION = 6` vs `13` changes `Phi_4` by at most `5.9e-07` (`XOR`) and `6.1e-07` (`MAJ`) bits but flips the positive/non-positive verdict on **6** `XOR` states (2 -> 8 positive) and **4** `MAJ` states (0 -> 4 positive): false-positive irreducibility at ghost coupling. **Reproduced.**
6. **`PYPHI-OSS-06`** (`pyphi/new_big_phi/__init__.py:32-61`, `system_intrinsic_information`): arbitrary cause/effect state tie-break. **Not reproduced here**: the C2 probe found 0 tied positive pairs in this model.
7. **`PYPHI-OSS-07`** (`pyphi/new_big_phi/__init__.py:350-353`, `sia`): dead code — `if partitions == "GENERAL":` sits inside `if partitions is None:`, so the `GENERAL` disconnecting-partition filter is never installed. Confirmed by source inspection. **Reproduced (static).**

Minimal reproducers are the probe functions in `run_study.py` (`run_pyphi_audit`, `run_control_c2`).

---

## 4. Quick Mode (CI)

`--quick --jobs 2` uses `alpha, rho in {0.0, 0.5, 1.0}` (27 cells), the flaky-CI sweep at `(0.5, 0.5)` and reduced audit probes. H2 is `N` (needs `alpha in {0.25, 0.75}`); H4 is `R` in quick mode because the restricted interior leaves `XOR` and `AND` tied at `0` unique 4-node wins. Quick tally: `H1 S, H2 N, H3 R, H4 R, H5 R, H6 S`.

## 5. Artifacts & Reproduction

- Code: `model.py`, `run_study.py`
- Pre-registration: `hypotheses.md` (Commit 1, pushed before running experiments)
- Data: `results/grid_results.csv`, `results/summary.json`, `results/pyphi_audit.json`
- Quick CI check: `python ci/reproduce.py oss-maintainer-ai-agent-ci-n4-quick`
