# Findings: Algorithmic Polarization & Epistemic Echo Chambers (n = 5)

**Study:** `org_frontier/studies/epistemic_echo_chamber_polarization_n5/`  
**Branch:** `study/dec18-echo-chamber-n5`  
**Date:** 2026-12-18  
**Instrument:** Exact IIT 4.0 via PyPhi 4.0 (`b78d0e342`) on `/workspace/obgs-venv/bin/python` (`--jobs 2`; stub `graphillion` on box, unused on exact `sia()` path).  
**Scale:** **84** unique `n = 5` configurations × **32** states × **26** non-trivial subsets = **69,888** exact `pyphi.new_big_phi.sia()` evaluations in **623.33 s**.

---

## 1. Executive Summary

We modeled a symmetric 5-node public sphere—two Left-bloc users (`L1, L2`), two Right-bloc users (`R1, R2`), and an algorithmic feed (`F`)—across homophily `h ∈ {0.0, 0.25, 0.50, 0.75, 1.0}`, feed mediation weight `f ∈ {0.0, 0.25, 0.50, 0.75, 1.0}`, and four symmetric feed rules (`Engagement_Amplifier`, `Consensus_Bridge`, `Majority_Feed`, `Contrarian_XOR_Feed`).

- **All 4 controls passed** (`C1–C4`).
- **5 of 6 pre-registered hypotheses were supported (`H1, H2, H4, H5, H6`); `H3` was refuted informatively.**
- **Core structural discovery:** Across the entire 84-configuration grid, **all three non-parity feeds (`Engagement_Amplifier`, `Consensus_Bridge`, `Majority_Feed`) win `WHOLE_5` exclusion on `0.0%` of positive states** (0 of 63 configurations). Even Community-Notes-style cross-bloc bridging (`Consensus_Bridge`, `AND(OR(L1, L2), OR(R1, R2))`) fails to unify the public sphere under high homophily because within-bloc `OR` redundancy lets echo-chamber dyads (`38.28%` pooled share) and bloc-plus-feed triads (`11.10%` pooled share) outcompete `WHOLE_5`. Only **`Contrarian_XOR_Feed`**—where every user in both blocs is causally pivotal in every state—ever wins `WHOLE_5` exclusion (13 of 16 mediated configs; **`100.0%`** of positive states at pure algorithmic star mediation `f = 1.0`), beating `Majority_Feed` by **3.49×** and `Consensus_Bridge` by **3.30×** on pooled `mean_whole_phi_pos`.

---

## 2. Control Verdicts

| Control | Check | Measured Result | Verdict |
|---|---|---|---|
| **C1** | Decoupled feed sink (`f = 0.0, h = 1.0`, 4 configs) | `max_whole_phi_pos = 0.000000`, `min_echo_dyad_frac_share = 1.0000` | **PASS** |
| **C2** | Pure algorithmic star (`f = 1.0`, 4 configs) | `max_non_feed_phi = 0.000000` across all non-`F` subsets | **PASS** |
| **C3** | Exact inter-bloc symmetry `(L1, L2) ↔ (R1, R2)` | `max_tpm_err = 0.0`, **0** `Φ > 0` breaks (`12,174` `Φ ≤ 0` breaks logged in `PYPHI-EC-01`) | **PASS** |
| **C4** | Exact intra-bloc symmetry `L1 ↔ L2`, `R1 ↔ R2` | `max_tpm_err = 0.0`, **0** `Φ > 0` breaks (`7,242` `Φ ≤ 0` breaks logged in `PYPHI-EC-01`) | **PASS** |

---

## 3. Pre-Registered Hypothesis Verdicts

| Hypothesis | Pre-Registered Bar | Measured Exact Result | Verdict |
|---|---|---|---|
| **H1** | `Engagement_Amplifier` at `h = 1.0, f ∈ {0.25, 0.50}`: partisan (`ECHO_DYAD + BLOC_FEED_TRIAD`) share `≥ 60%`, `WHOLE_5 < 25%` | Partisan share = **93.75%** (`100.0%` at `f = 0.25`; `75.0% + 12.5% = 87.5%` at `f = 0.50`); `WHOLE_5` = **0.00%** | **SUPPORTED** |
| **H2** | `Contrarian_XOR_Feed` highest pooled mediated `mean_whole_phi_pos` and `≥ 1.5×` both `Majority_Feed` and `Consensus_Bridge` | `Contrarian_XOR_Feed = 0.016810` bits vs `Majority_Feed = 0.004822` (**3.49×**), `Consensus_Bridge = 0.005089` (**3.30×**), `Engagement_Amplifier = 0.004262` (**3.94×**) | **SUPPORTED** |
| **H3** | High-homophily (`h ∈ {0.75, 1.0}, f ∈ {0.25, 0.50, 0.75}`): `Consensus_Bridge > Engagement_Amplifier` on `mean_whole_phi_pos` and `WHOLE_5` win rate | `Consensus_Bridge = 0.005545` bits vs `Engagement_Amplifier = 0.005732` bits; `WHOLE_5` win rate = **0.00%** vs **0.00%** | **REFUTED** |
| **H4** | Non-monotonic feed weight peak: intermediate `f ∈ {0.25, 0.50, 0.75}` beats `f = 1.0` for `≥ 3/4` rules | **4 / 4** rules peak at intermediate `f` (`f = 0.25` for Engagement, Bridge, Majority; `f = 0.50` for Contrarian XOR) | **SUPPORTED** |
| **H5** | Dropping `h = 1.0 → 0.0` at `f = 0.50` cuts `ECHO_DYAD` win share by `≥ 25 pp` (or to `0%`) across all 4 rules | **4 / 4** rules drop to **0.0%** (`-75.0 pp` Engagement, `-87.5 pp` Bridge, `-87.5 pp` Majority, `-75.0 pp` Contrarian XOR) | **SUPPORTED** |
| **H6** | `Engagement_Amplifier` at `h = 1.0, f ∈ {0.50, 0.75}`: `BLOC_FEED_TRIAD` positive on `≥ 25%` states and `mean_phi_pos > WHOLE_5` | Positive on **51.56%** of states (`43.75%` at `f = 0.50`, `59.38%` at `f = 0.75`); `mean_bloc_feed_phi_pos = 0.097233` vs `WHOLE_5 = 0.004004` (**24.28×**) | **SUPPORTED** |

---

## 4. Detailed Structural Findings

### 4.1 Pooled Mediated Performance by Feed Rule (`f ∈ {0.25, 0.50, 0.75, 1.0}`)

| Feed Rule | Mean `WHOLE_5 Φ+` (bits) | Peak `WHOLE_5 Φ+` (bits) | `WHOLE_5` Win Share | `ECHO_DYAD` Win Share | `BLOC_FEED_TRIAD` Win Share |
|---|---:|---:|---:|---:|---:|
| `Contrarian_XOR_Feed` | **0.016810** | **0.832209** | **10.16%** | 32.23% | 0.39% |
| `Consensus_Bridge` | 0.005089 | 0.349341 | 0.00% | 38.28% | **11.10%** |
| `Majority_Feed` | 0.004822 | 0.190859 | 0.00% | 32.81% | 6.25% |
| `Engagement_Amplifier` | 0.004262 | 0.311696 | 0.00% | 37.11% | 4.30% |

### 4.2 Why H3 Was Refuted: Bridging Without Pivotality Still Fractures
Under high homophily (`h ∈ {0.75, 1.0}`, `f ∈ {0.25, 0.50, 0.75}`), `Consensus_Bridge` (`AND(OR(L1, L2), OR(R1, R2))`) slightly *trailed* `Engagement_Amplifier` on `mean_whole_phi_pos` (`0.005545` vs `0.005732` bits) and matched it at `0.00%` `WHOLE_5` exclusion wins. Because `OR(L1, L2)` is internally redundant whenever both Left users agree on `1`, a single bloc-plus-feed triad or intra-bloc echo dyad retains far higher intrinsic integration than the full 5-node sphere. In contrast, `Engagement_Amplifier` is non-monotone (it turns *off* on cross-bloc unanimity `(1,1,1,1)`), which actually creates slightly more cross-bloc sensitivity at `h = 0.75–1.0` than monotone bridging—though still nowhere near enough to prevent echo-chamber fracture.

### 4.3 Pure Algorithmic Mediation (`f = 1.0`): Star Collapse vs Parity Unification
When direct peer-to-peer links are removed completely (`f = 1.0`), the public sphere becomes a pure star centered on `F`:
- `Engagement_Amplifier`: `WHOLE_5 = 0.000000` bits; shatters into 1-user + feed spokes (`USER_FEED_DYAD = 80.00%`, `CROSS_FEED_TRIAD = 16.67%`, `FOUR_NODE_WITH_F = 3.33%`).
- `Consensus_Bridge`: `WHOLE_5 = 0.000000` bits; shatters into `USER_FEED_DYAD = 64.29%`, `BLOC_FEED_TRIAD = 21.43%`, `CROSS_FEED_TRIAD = 14.29%`.
- `Majority_Feed`: `WHOLE_5 = 0.000000` bits; shatters **100.00%** into `USER_FEED_DYAD` spokes.
- `Contrarian_XOR_Feed`: `WHOLE_5 = 0.013745` bits; wins **100.00%** of positive states as an irreducible 5-node public sphere.

### 4.4 Non-Monotonic Feed Weight Curves (`H4`)
Averaged over `h`, `mean_whole_phi_pos` across `f ∈ {0.0, 0.25, 0.50, 0.75, 1.0}`:
- `Engagement_Amplifier`: `0.000000 → 0.005983 (peak) → 0.005285 → 0.002371 → 0.000000`
- `Consensus_Bridge`: `0.000000 → 0.009632 (peak) → 0.004920 → 0.001734 → 0.000000`
- `Majority_Feed`: `0.000000 → 0.008654 (peak) → 0.004966 → 0.001809 → 0.000000`
- `Contrarian_XOR_Feed`: `0.000000 → 0.017974 → 0.018050 (peak) → 0.015019 → 0.013745`

Eliminating direct peer-to-peer ties (`f → 1.0`) weakens `WHOLE_5` integration for all four feed designs—and destroys it completely for every non-parity rule.

---

## 5. PyPhi 4.0 Upstream Audit Summary (`results/pyphi_audit.json`)

Full structured audit with minimal reproducers is saved in `results/pyphi_audit.json` (PyPhi `b78d0e342`; stub `graphillion` disclosed and unused on exact `sia()` path):

1. **`PYPHI-EC-01` [High] (`pyphi/new_big_phi/__init__.py:297-413`):** `21,479 / 69,888` (**30.73%**) exact `sia()` calls returned negative `sia.phi < -1e-12` (worst **`-0.750657` bits**). This drove **`12,174`** inter-bloc (`max_diff = 0.750657`) and **`7,242`** intra-bloc (`4,590` `L1↔L2` + `2,652` `R1↔R2`, `max_diff = 0.686956`) permutation-invariance breaks on `Φ ≤ 0`, with **`0`** breaks on `Φ > 0`.
2. **`PYPHI-EC-02` [High] (`pyphi/new_big_phi/__init__.py:578-582`):** `maximal_complex()` silently dropped exact symmetric `{L1, L2}` vs `{R1, R2}` ties on **`12 / 12` (100%)** tested states (always returning `{R1, R2}`) and flipped its winner on **`12 / 12` (100%)** states under `(L1, L2) ↔ (R1, R2)` node relabeling.
3. **`PYPHI-EC-03` [Medium] (`pyphi/new_big_phi/__init__.py:32-62`):** `system_intrinsic_information()` produced cause/effect ties on **`113 / 256` (44.14%)** audited `WHOLE_5` states; **`45 / 113`** diverged in `sia.phi` across tied `(cause, effect)` pairs (max spread **`0.111211` bits** on `Engagement_Amplifier`, `h = 0.50, f = 0.50`, state `(0,0,1,1,1)`), with **`0`** flips of binary `Φ > 0` irreducibility.
4. **`PYPHI-EC-04` [High] (`pyphi/new_big_phi/__init__.py:199-228`):** Profiling 32 `WHOLE_5` `n = 5` `sia()` calls (`22.594 s`) showed `evaluate_partition` consumes **77.02%** of `sia()` time and `Subsystem.apply_cut` consumes **51.38%** (**`11,368`** calls—called twice redundantly per partition in `integration_value()`).
5. **`PYPHI-EC-05` [Medium] (`pyphi/network.py:15-200`, `pyphi/tpm.py:478-488`):** Default `cm=None` (25-edge all-ones CM) caused a **49.64×** slowdown on the sparse decoupled sink topology (`f = 0.0, h = 1.0`, `216.16 ms` vs `4.35 ms`, `0.0` diff on `Φ > 0`). `ExplicitTPM.infer_cm()` produced **`0`** spurious edges across all 84 configs.

---

## 6. Reproducibility

```bash
# Quick CI check (~23s, 5 configs, 4,160 exact sia calls)
PYPHI_WELCOME_OFF=yes /workspace/obgs-venv/bin/python -m org_frontier.studies.epistemic_echo_chamber_polarization_n5.run_experiment --quick --jobs 2

# Full study (~623s, 84 configs, 69,888 exact sia calls + PyPhi audit)
PYPHI_WELCOME_OFF=yes /workspace/obgs-venv/bin/python -m org_frontier.studies.epistemic_echo_chamber_polarization_n5.run_experiment --jobs 2
```
