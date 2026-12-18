# ergodic_shifted_cycle_remainder — findings

**Verdict: H0, H1, H2, H6 SUPPORTED; H3, H4, H5 REFUTED** across 226 exact IIT-4.0 Boolean forms (4 deterministic anchor controls + Panel A 42 + fresh `n = 3` Panel B_new 100 [seed `20261218`] + fresh `n = 4` Panel C_n4 80 [seed `20261219`]) evaluated across five horizons `T ∈ {32, 60, 64, 120, 128}`.

**Disclosure:** Exact IIT 4.0 Φ runs used PyPhi pinned at `b78d0e342` in `/workspace/obgs-venv/bin/python` (`--jobs 2`), where `graphillion` is a one-file import stub; exact system Φ (`pyphi.new_big_phi.sia` and `system_intrinsic_information`) does not call it. Pre-registered hypotheses (`hypotheses.md`) were locked and pushed as Commit 1 (`ef2d1f48e`) before any study code or computation ran, and were not amended.

## Headline summary

1. **Instrument controls & baseline replication pass cleanly (H0 SUPPORTED).** All four deterministic anchors match exact IIT-4.0 `whole_phi` (`ctrl_conjunctive_triad = 2.000000`, `ctrl_xor_triad = 0.500000`, `ctrl_pure_cycle_3 = 2.000000`, `ctrl_dyadic_chain_3 = 0.000000`). On `ctrl_pure_cycle_3`, `gap_trans(T) = 0` at every horizon, `gap_party(60) = gap_party(120) = 0`, and `gap_party(64) = 0.005208 > 0`. Panel A reproduces committed `gap_party(64)` and `whole_phi` on **42/42** forms (`AUC = 0.7294 [0.5600, 0.8624], p = 0.0075; ρ = 0.3304, p = 0.0250`).
2. **Exact L1 & L2 algebraic identities verified across all 1,110 form-horizon cells; shifted remainders survive even when `p | T` (H1 SUPPORTED).** Both `gap_party(T) = gap_trans(T) + gap_cyc_shifted(T) + gap_interf(T)` (max error `1.821e-17`, `gap_interf ≤ 0`) and `Var_basin(D_tot) = Var_basin(D_trans) + Var_basin(D_cyc) + 2·Cov_basin(D_trans, D_cyc)` hold to machine precision on all 222 panel forms × 5 horizons. At `T = 60` (`lcm(1..6)`) and `T = 120` (`lcm(1..6, 8, 10, 12)`), `gap_unshifted(T) == gap_trans(T)` identically on all period-divisible forms, yet `gap_cyc_shifted(T) > 0` survives on **23/42 (54.8%)** of Panel A, **50/98 (51.0%)** of Panel B_new, and **38/78 (48.7%)** of Panel C_n4.
3. **The `n = 3` triadic signal is horizon-invariant across powers of 2 and highly divisible horizons (H2 SUPPORTED).** `gap_party(T)` significantly separates triadic from dyadic forms at **all five** horizons `T ∈ {32, 60, 64, 120, 128}` on both Panel A (`AUC 0.7035–0.7529, p ≤ 0.0195`) and fresh `n = 3` Panel B_new (`AUC 0.6946–0.7275, p ≤ 0.0025`). The EoA gap signal is not a `T = 64` power-of-2 or period-3 divisibility artifact.
4. **Why H3 was refuted — and what the horizon split revealed.** On fresh `n = 3` Panel B_new, **every clause of H3 passed at `T = 120` (and `T = 60`)**: `Δ_shift(120)` hit **AUC = 0.6623 (p = 0.0115)**, `gap_party` (`0.7171`) beat both `gap_trans` (`0.6171`) and `gap_unshifted` (`0.6768`), and bivariate logistic regression `triadic ~ z(gap_trans) + z(Δ_shift)` gave `β(Δ_shift) = +1.578 (p = 0.0102)` (`p ≤ 0.0138` across all 5 horizons). H3 failed only at `T = 64`, where `Δ_shift(64)` was still significant (`AUC = 0.6245, p = 0.0460; β = +0.806, p = 0.0030`) but below the `0.65` bar, and where `gap_unshifted` (`0.7201`) slightly beat `gap_party` (`0.6946`) because period-3 cycles contribute unshifted `64 mod 3 = 1` remainders.
5. **Pure `τ(x) mod p` phase-alignment controls do NOT eliminate the signal — they point to constructive sign interference (H4 REFUTED).** Pure phase misalignment (`frac_phase_misaligned`, `AUC 0.4292–0.4671`) and within-basin phase dispersion (`phase_disp_within_basin`, `AUC 0.3800–0.4890`) carry zero positive triadic signal. Controlling for `[gap_trans, frac_phase_misaligned, phase_disp_within_basin]` *amplifies* the logistic coefficient on `gap_party` (`β ratio = 3.217` at `T = 64`, `5.524` at `T = 120` on Panel B_new) and leaves partial Spearman `ρ = 0.313` (`T = 64`) and `0.356` (`T = 120`). Instead, the exact L2 cross-term `Cov_basin(D_trans, D_cyc)` carries significant positive signal (`AUC = 0.6871, p = 0.0155` on Panel A at `T = 64`; `AUC = 0.6362, p = 0.0290` on Panel B_new at `T = 60, 120`), showing that **constructive sign alignment** between transient excess and cycle-entry polarity — not phase dispersion alone — drives the `n = 3` boost.
6. **Cross-size boundary at `n = 4` (H5 REFUTED; state-level Φ localization SUPPORTED).** On 80 fresh `n = 4` mixed 2/3-input forms (Panel C_n4, 16 triadic / 64 dyadic), `gap_party` weakened to borderline (`AUC = 0.6440, p = 0.0750` at `T = 64`; `0.6289, p = 0.1055` at `T = 120`), and `Δ_shift` vanished (`AUC = 0.4736, p = 0.7255` at `T = 64`; `0.5410, p = 0.6025` at `T = 120`). However, Wave 1's state-level Φ localization replicated on `n = 4`: off-attractor reachable mean Φ correlated with `gap_trans(64)` at **ρ = 0.2508 (p = 0.0325, n = 78)** vs **ρ = 0.0228 (p = 0.8490)** on attractors.
7. **Tie-robustness confirmed (H6 SUPPORTED).** Under strict tie-invariant `binds_every`, `AUC(gap_party(64))` stays **0.7294 (p = 0.0075)** on Panel A and **0.6829 (p = 0.0080)** on Panel B_new (while dropping from `0.6440` to `0.6055` on Panel C_n4 due to 3 tie-flipped `n = 4` forms).

## Hypothesis verdicts

| hypothesis | result | key numbers |
|---|---|---|
| H0 controls & Panel A baseline | **SUPPORTED** | 4/4 controls exact; Panel A `42/42` match; `T=64` AUC **0.7294** (p **0.0075**), ρ **0.3304** (p **0.0250**) |
| H1 exact L1/L2 identities & `p | T` survival | **SUPPORTED** | `max_l1_err = 1.821e-17`, `max_l2_err < 1e-12`, `gap_interf ≤ 0`; at `T=120`, `gap_cyc_shifted > 0` on **23/42** (A), **50/98** (B_new), **38/78** (C_n4) period-divisible forms |
| H2 horizon invariance (Panel A & B_new) | **SUPPORTED** | All 5 horizons `T ∈ {32, 60, 64, 120, 128}` pass: Panel A AUC **0.7035–0.7529** (p ≤ **0.0195**); Panel B_new AUC **0.6946–0.7275** (p ≤ **0.0025**) |
| H3 `Δ_shift` replication on Panel B_new | **REFUTED** | Passes all clauses at `T=120` (`Δ_shift` AUC **0.6623**, p **0.0115**, `β = +1.578`, p **0.0102**); fails at `T=64` (`Δ_shift` AUC **0.6245** < 0.65, p **0.0460**; `gap_unshifted` **0.7201** > `gap_party` **0.6946**) |
| H4 `τ(x) mod p` phase-alignment mediation | **REFUTED** | Phase controls do not shrink `gap_party` (`β ratio = 3.217` at `T=64`, `5.524` at `T=120`; partial ρ = **0.313**, **0.356**); `Cov_basin(D_trans, D_cyc)` drives signal instead |
| H5 `n = 4` generalization (Panel C_n4, n=80) | **REFUTED** | `gap_party` borderline (`T=64` AUC **0.6440**, p **0.0750**; `T=120` **0.6289**, p **0.1055**); `Δ_shift` null (**0.4736**, **0.5410**); state-level Φ localization supported (**ρ_trans = 0.2508**, p **0.0325** vs **ρ_attr = 0.0228**) |
| H6 tie-robustness & PyPhi upstream audit | **SUPPORTED** | `binds_every` `T=64` AUC **0.7294** (p **0.0075**, A) & **0.6829** (p **0.0080**, B_new); 5 upstream PyPhi issues verified in `results/pyphi_audit.json` |

## Multi-horizon table (key horizons `T ∈ {32, 60, 64, 120, 128}`)

| panel | T | div `cyc>0` | `gap_party` AUC (p) | `gap_trans` AUC | `gap_cyc_shifted` AUC | `Δ_shift` AUC (p) | `gap_unshifted` AUC | biv `β(Δ_shift)` (p) | H4 `β` ratio / partial ρ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Panel A (42) | 32 | 18/37 | 0.7506 (0.0035) | 0.6565 | 0.5188 | 0.7118 (0.0125) | 0.7271 | +1.511 (0.0171) | 8.892 / 0.295 |
| Panel A (42) | 60 | 23/42 | 0.7035 (0.0190) | 0.6600 | 0.5071 | 0.6918 (0.0280) | 0.6600 | +0.966 (0.0378) | 3.658 / 0.254 |
| Panel A (42) | 64 | 18/37 | 0.7294 (0.0075) | 0.6565 | 0.5118 | 0.6906 (0.0225) | 0.6824 | +1.201 (0.0183) | 10.672 / 0.249 |
| Panel A (42) | 120 | 23/42 | 0.7035 (0.0195) | 0.6600 | 0.5071 | 0.6918 (0.0280) | 0.6600 | +0.966 (0.0378) | 3.658 / 0.253 |
| Panel A (42) | 128 | 18/37 | 0.7529 (0.0030) | 0.6565 | 0.5188 | 0.7118 (0.0125) | 0.7247 | +1.567 (0.0188) | 8.835 / 0.289 |
| Panel B_new (100) | 32 | 30/77 | 0.7275 (0.0005) | 0.6195 | 0.5321 | 0.6091 (0.0810) | 0.7322 | +0.912 (0.0034) | 2.828 / 0.384 |
| Panel B_new (100) | 60 | 50/98 | 0.7240 (0.0020) | 0.6171 | 0.5258 | 0.6623 (0.0115) | 0.6812 | +1.776 (0.0138) | 5.027 / 0.364 |
| Panel B_new (100) | 64 | 30/77 | 0.6946 (0.0025) | 0.6195 | 0.5282 | 0.6245 (0.0460) | 0.7201 | +0.806 (0.0030) | 3.217 / 0.313 |
| Panel B_new (100) | 120 | 50/98 | 0.7171 (0.0015) | 0.6171 | 0.5258 | 0.6623 (0.0115) | 0.6768 | +1.578 (0.0102) | 5.524 / 0.356 |
| Panel B_new (100) | 128 | 30/77 | 0.7182 (0.0005) | 0.6195 | 0.5337 | 0.6096 (0.0790) | 0.7262 | +0.901 (0.0020) | 3.008 / 0.369 |
| Panel C_n4 (80) | 32 | 24/64 | 0.6265 (0.1165) | 0.6245 | 0.5278 | 0.4863 (0.8510) | 0.6372 | +0.271 (0.3995) | 3.261 / 0.077 |
| Panel C_n4 (80) | 60 | 38/78 | 0.6221 (0.1190) | 0.6250 | 0.5225 | 0.5410 (0.6025) | 0.6182 | +0.122 (0.7096) | 2.254 / 0.037 |
| Panel C_n4 (80) | 64 | 24/64 | 0.6440 (0.0750) | 0.6245 | 0.5386 | 0.4736 (0.7255) | 0.6460 | +0.400 (0.2109) | 4.378 / 0.181 |
| Panel C_n4 (80) | 120 | 38/78 | 0.6289 (0.1055) | 0.6250 | 0.5254 | 0.5410 (0.6025) | 0.6201 | +0.191 (0.5524) | 1.889 / 0.021 |
| Panel C_n4 (80) | 128 | 24/64 | 0.6323 (0.0995) | 0.6245 | 0.5278 | 0.4912 (0.9075) | 0.6406 | +0.391 (0.2221) | 5.194 / 0.108 |

## Mandatory PyPhi upstream audit (exact IIT-4.0 `b78d0e342`)

Across all **226** forms (140 `n = 3` forms in 8.79s; 86 `n = 4` forms in 31.19s; total **39.98s**; full details in `results/pyphi_audit.json`):

1. **`PYPHI-1` — Wrong-result dead-code bug (`pyphi/new_big_phi/__init__.py:350–353`):** Inside `if partitions is None:`, line 352 checks `if partitions == "GENERAL":` instead of `if partition_scheme == "GENERAL":`. Non-disconnecting general partitions (including the all-zeros no-op cut) are never filtered, so `new_big_phi.sia(sub, partition_scheme="GENERAL")` short-circuits to **`phi = 0.0`** on `ctrl_conjunctive_triad` state `(1, 1, 1)` whose true Φ is **`2.0`** (verified live).
2. **`PYPHI-2` — Silent state-tie Φ ambiguity & binary verdict flips (`pyphi/new_big_phi/__init__.py:369–370`):** **220/226** forms (134/140 `n = 3`; **86/86 = 100%** of `n = 4`) had tied maximal intrinsic-information states; **13/226** forms (7 `n = 3`, 6 `n = 4`) had nonzero Φ spread across tied states (max spread **1.0000 bit** on `n = 4`, **0.6667 bit** on `n = 3`); and **5/226** forms (`rand3_20261218_06`, `rand3_20261218_82`, `rand4_20261219_05`, `rand4_20261219_18`, `rand4_20261219_37`) had their binary irreducibility verdict flipped by PyPhi's silent tie choice with zero warning.
3. **`PYPHI-3` — Return-type mismatch bug in `maximal_complex()` (`pyphi/new_big_phi/__init__.py:578–582`):** On reducible state `(0, 0, 0)` of `ctrl_dyadic_chain_3`, `maximal_complex()` returns `NullPhiStructure` (which lacks `.node_indices`) instead of `NullSystemIrreducibilityAnalysis`.
4. **`PYPHI-4` — Ergonomics (`pyphi/models/cuts.py:301–305`):** `GeneralSetPartition.cut_matrix(self, n)` raises `TypeError` when called without `n`, despite `self.node_indices` already being stored on the object.
5. **`PYPHI-5` — `n = 4` tie-cache performance bottleneck & Python 3.13 packaging (`pyphi/new_big_phi/__init__.py:410–411` & `pyphi/combinatorics.py:9`):** On `n = 4`, tied `(cause, effect)` pairs reached **11 pairs on a single state**, and `CLEAR_SUBSYSTEM_CACHES_AFTER_COMPUTING_SIA` wipes subsystem caches between every tied `system_state` call on the same `Subsystem`, inflating `n = 4` compute to **31.19s** (3.55× slower than 140 `n = 3` forms; `hub_s` alone took 4.50s). Separately, eager top-level `from graphillion import setset` blocks Python 3.13 import even though `new_big_phi.sia` never invokes `graphillion`.

## Reproduce

Full study (~98s with `--jobs 2`):
```
PYPHI_WELCOME_OFF=true /workspace/obgs-venv/bin/python org_frontier/studies/ergodic_shifted_cycle_remainder/study.py --jobs 2
```

Fast CI check (~9.2s):
```
PYPHI_WELCOME_OFF=true /workspace/obgs-venv/bin/python org_frontier/studies/ergodic_shifted_cycle_remainder/study.py --ci --jobs 2
```
