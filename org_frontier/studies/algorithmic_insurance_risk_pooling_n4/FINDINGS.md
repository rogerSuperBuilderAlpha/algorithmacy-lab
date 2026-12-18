# Findings: Algorithmic Insurance Underwriting, Hyper-Personalization & Risk-Pool Unraveling (n = 4)

**Study**: `org_frontier/studies/algorithmic_insurance_risk_pooling_n4`  
**Branch**: `study/dec18-insurance-pooling-n4`  
**Date**: 2026-12-18  
**Instrument**: Exact IIT 4.0 via pinned PyPhi (`1.2.1.dev1470+gb78d0e342`, `PRECISION = 13`; unused `graphillion` helper replaced by a stub, disclosed).  
**Scale**: 75 main-grid cells (`5 sigma x 5 m x 3 rules`, `eps = 0.05`) + 72 additional noise-sweep cells (`eps in {0.01, 0.15, 0.30, 0.50}` x 6 anchors x 3 rules) = **147** cells; **19,488** exact `sia` evaluations; full wall-clock runtime **160.11s** (`--jobs 2`).

---

## Executive Summary

**Verdict tally**: `H1 R, H2 S, H3 R, H4 S, H5 R, H6 S`  
**Controls**: `C1 PASS, C2 PASS, C3 PASS`.

- **Hyper-personalization does expel the high-risk insured, and it does so sharply (`H2` supported), but the pool unravels into a low-risk dyad, not a cherry-picking underwriter (`H1` refuted on destination).** At `(sigma = 1, m = 0)`, `H` inclusion is `0.0%` in all 3 rules (from `68.75%` `AND`, `81.25%` `XOR`, `75.0%` `MAJ` at `sigma = 0`). But the plurality maximal complex is the **`{L, P}` low-risk/pool dyad**: `81.25%` (`AND`), `56.25%` (`XOR`), `86.67%` (`MAJ`) of positive states. The predicted cherry-pick complexes `{L, U}` + `{U, P}` reach only `12.5%` (`AND`), `50.0%` (`XOR`) and `6.67%` (`MAJ`).
- **Sharp threshold at `sigma* = 0.25` (`H2`)**: at `m = 0`, moving `sigma` from `0` to `0.25` removes `81.8%` (`AND`), `61.5%` (`XOR`) and `83.3%` (`MAJ`) of the total drop in `H` inclusion; `H` is fully excluded (`0.0%`) by `sigma = 0.75` in all 3 rules.
- **Community rating keeps both insureds in, but as separate dyads, not a joint pool (`H3` refuted)**: at `m = 1`, `H` and `L` inclusion are `>= 68.75%` in every rule and `m = 1` restores `H` at `sigma = 1` (`0% -> 68.75%` `AND`, `0% -> 81.25%` `XOR`, `0% -> 75.0%` `MAJ`). Yet joint solidarity complexes `{H, L, P}` + `{H, L, U, P}` win only `6.25%` (`AND`), `12.5%` (`XOR`), `0.0%` (`MAJ`) of positive states; the pool splits into parallel `{H, P}`/`{L, P}` (or `{H, U}`/`{L, U}`) dyads.
- **`XOR` parity leads under mutual pooling (`H4` supported)**: over the 9 mutual-pooling cells per rule, `mean_pos_phi_4` = `0.085033` (`XOR`) > `0.064387` (`AND`) > `0.025476` (`MAJ`); unique 4-node win rate `12.5%` vs `6.25%` vs `0.0%`.
- **Noise is nearly, not strictly, monotone (`H5` refuted)**: 17 of 18 rule x anchor sequences fall monotonically to `0` at `eps = 0.50`; the exception is `MAJ` at `(sigma = 0.5, m = 0.5)`, where `mean_pos_phi_4` rises `0.009019 -> 0.011638` from `eps = 0.01` to `0.05`.

---

## 1. Controls (C1–C3)

| Control | Specification | Result | Exact Measurement |
|---|---|---|---|
| **C1** | `H`-excluded unraveling boundary `sigma = 1, m = 0` (3 cells, 48 states) | **PASS** | `cm[:, 0] == 0`, `H` inclusion `0.0%`, no maximal complex contains `H` |
| **C2** | `H <-> L` symmetry at pure community rating `sigma = 0, m = 1` (3 networks, 48 state pairs) | **PASS** | TPM identical under swap; `9/9` untied positive `Phi_4` pairs invariant (`max_diff = 0.0`); `0` tied positive breaks; `4/7` negative pairs break (max `0.063656` bits, logged as `PYPHI-INS-02`) |
| **C3** | High-noise collapse `eps = 0.50` (18 cells, 288 states) | **PASS** | `cm` all zeros, no positive maximal complex in any state |

---

## 2. Pre-Registered Hypothesis Verdicts (H1–H6)

### H1 — Hyper-personalization unravels mutual pooling into `{L, U}` / `{U, P}`: **REFUTED (`R`)**
- Exclusion part holds: `H` inclusion at `(1, 0)` is `0.0%` in all 3 rules, down from `68.75%` (`AND`), `81.25%` (`XOR`), `75.0%` (`MAJ`) at `(0, 0)`.
- Destination part fails: `cherry_share` (`{L,U}` + `{U,P}`) is `12.5%` (`AND`), `50.0%` (`XOR`), `6.67%` (`MAJ`), so only `XOR` reaches the pre-registered `50%` bar (`1` of `3` rules, need `2`). The plurality winner at `(1, 0)` is `{L, P}` in all 3 rules (`81.25%`, `56.25%`, `86.67%`). Solidarity share is `0.0%` in all 3 rules, and `{L, U, P}` reaches `6.25%` (`AND`), `0.0%` (`XOR`), `6.67%` (`MAJ`).

### H2 — Sharp unraveling threshold `sigma*`: **SUPPORTED (`S`)**
| Rule | `H` inclusion by `sigma` at `m = 0` | `sigma*` | Step fraction at `sigma*` |
|---|---|---|---|
| `AND` | `0.6875, 0.1250, 0.0625, 0.0000, 0.0000` | `0.25` | `81.8%` |
| `XOR` | `0.8125, 0.3125, 0.1250, 0.0000, 0.0000` | `0.25` | `61.5%` |
| `MAJ` | `0.7500, 0.1250, 0.0625, 0.0000, 0.0000` | `0.25` | `83.3%` |

### H3 — Community rating preserves 4-node or `{H, L, P}` solidarity: **REFUTED (`R`)**
- Inclusion part holds: at `m = 1`, minimum `H` and `L` inclusion across `sigma` is `68.75%` (`AND`), `81.25%` (`XOR`), `75.0%` (`MAJ`); `m = 1` raises `H` inclusion at `sigma = 1` above `m = 0` in all 3 rules.
- Solidarity part fails: `solidarity_share` at `(1, 1)` is `6.25%` (`AND`), `12.5%` (`XOR`), `0.0%` (`MAJ`) — `0` of `3` rules reach `50%`. Plurality winners at `(1, 1)`: `{H, P}` (`AND`, tied with `{L, P}`, 8 each), `{H, L, U}` (`XOR`, 5), `{H, U}` (`MAJ`, tied with `{L, U}`, 5 each). Partial mandates do little at `sigma = 1`: `H` inclusion at `m = 0.75` is only `12.5%` (`AND`), `31.25%` (`XOR`), `12.5%` (`MAJ`).

### H4 — `XOR` parity underwriting dominance under mutual pooling: **SUPPORTED (`S`)**
- Over 9 mutual-pooling cells per rule (`sigma = 0` or `m = 1`): `mean_pos_phi_4` `XOR 0.085033` > `AND 0.064387` > `MAJ 0.025476`; unique 4-node win rate `XOR 0.125` > `AND 0.0625` > `MAJ 0.0`.

### H5 — Noise monotonicity: **REFUTED (`R`)**
- `17/18` sequences non-increasing and `0` at `eps = 0.50`. One violation: `MAJ` at `(0.5, 0.5)`: `0.009019, 0.011638, 0.008560, 0.003931, 0.000000` across `eps = 0.01, 0.05, 0.15, 0.30, 0.50`.
- At the unraveling boundary `(1, 0)`, `mean_pos_phi_4 = 0` at every `eps` in all rules (the 4-node system is not strongly connected).

### H6 — PyPhi 4.0 upstream audit (standing rule): **SUPPORTED (`S`)**
- `6` of `7` logged issues reproduced (`PYPHI-INS-06` did not reproduce).

---

## 3. PyPhi 4.0 Upstream Audit Log (`results/pyphi_audit.json`)

All experiments ran on unmodified pinned PyPhi `1.2.1.dev1470+gb78d0e342` (`PRECISION = 13`); SHA-256 over `site-packages/pyphi/*.py` was identical before and after the runs.

1. **`PYPHI-INS-01`** (`pyphi/network.py:94-106`, `_build_cm`): `Network(tpm, cm=None)` defaults to all-ones, bypassing `is_strong()`. Slowdown `17.76x` (`AND`), `20.11x` (`XOR`), `15.24x` (`MAJ`) at the `H`-excluded boundary, and `15.18x`, `5.06x`, `10.92x` at `eps = 0.50`. At the boundary, the all-ones CM also yields a spurious negative `Phi_4 = -0.229799` on 1 state each in `AND` and `MAJ` (explicit `cm` gives `0`).
2. **`PYPHI-INS-02`** (`pyphi/new_big_phi/__init__.py:385-396`, `shortcircuit_func=utils.is_falsy`): negative `sia.phi` on **`18.27%` (`3,561 / 19,488`)** of evaluations (worst `-0.518474` bits); `H <-> L` swap breaks invariance on `4/7` negative C2 pairs (max `0.063656` bits), while untied positive pairs are invariant (`0.0`).
3. **`PYPHI-INS-03`** (`pyphi/new_big_phi/__init__.py:578-582`, `maximal_complex`): silently keeps one tied complex via `max()` on `16/96` tested states (e.g. `AND (0,0)`, state `0000`: `{H,P}` and `{L,P}` tie, returns `{L,P}`), returns `NullPhiStructure` without `.node_indices` on `1/96`, and changes its winner under `H <-> L` swap on `15` states at `(sigma = 0, m = 0)`, where the two insureds are symmetric. `287` tied maximal-complex states across all 147 cells.
4. **`PYPHI-INS-04`** (`pyphi/tpm.py:470-476`, `ExplicitTPM.infer_edge`, exact `!=`): a ghost mutualization `mu = 1e-6` (`sigma = 1 - 1e-6`, `m = 0`) adds `H`'s 2 incoming edges (CM edges `8 -> 11`) and slows the 4-node `sia` sweep by `46.00x` (`AND`), `65.03x` (`XOR`), `38.16x` (`MAJ`), returning at most `1.78e-7` bits.
5. **`PYPHI-INS-05`** (`pyphi/conf.py`, `PRECISION`; `pyphi/new_big_phi/__init__.py:297-415`): at the same ghost point, `PRECISION = 6` vs `13` differs by up to `0.108848` bits and flips positivity on `2` (`AND`), `3` (`XOR`), `2` (`MAJ`) states (`1 -> 3`, `1 -> 4`, `1 -> 3` positive states).
6. **`PYPHI-INS-06`** (`pyphi/new_big_phi/__init__.py:32-61`, `system_intrinsic_information`): probed for arbitrary cause/effect state tie-breaks under `H <-> L` swap at pure community rating — **not reproduced** (`0` tied positive breaks).
7. **`PYPHI-INS-07`** (`pyphi/conf.py:375-388`, `on_change_distinction_phi_normalization`): `config.override(PRECISION=6)` and even `config.override(PROGRESS_BARS=False)` emit a spurious `PyPhiWarning` about `DISTINCTION_PHI_NORMALIZATION` caching on exit, although that option is never changed (1 warning each). Ergonomics issue: noisy logs and misleading diagnostics.

---

## 4. Artifacts & Reproduction

- Code: `model.py`, `run_study.py`
- Pre-registration: `hypotheses.md` (commit `73594e6`, pushed before running experiments)
- Data: `results/grid_results.csv`, `results/summary.json`, `results/pyphi_audit.json`
- Quick CI check: `python ci/reproduce.py algorithmic-insurance-risk-pooling-n4-quick`. The quick subset uses `sigma, m in {0, 1}` and noise anchors `(0,0)`, `(1,0)`, so it does not include the `MAJ (0.5, 0.5)` noise case; its tally reads `H1 R, H2 S, H3 R, H4 S, H5 S, H6 S`, while the full run gives `H5 R`.
