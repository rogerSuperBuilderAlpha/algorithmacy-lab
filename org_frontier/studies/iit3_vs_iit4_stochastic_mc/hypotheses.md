# IIT 3.0 vs IIT 4.0 Major-Complex & Non-Binding Disagreements Under Execution Noise — Pre-Registered Hypotheses

**Locked before any study code is written or run.** Follow-up to `org_frontier/studies/iit3_vs_iit4_4096` (PR #1571).

## Question

In PR #1571 (`iit3_vs_iit4_4096`), deterministic evaluation (`ε = 0.0`) across all 4,096 three-node Boolean wiring forms (112 orbits under `S_3 × Z_2^3`) revealed three sharp structural divergences between IIT 3.0 (PyPhi 1.2.0) and IIT 4.0 (PyPhi `b78d0e342`):

1. **0/40 strict major-complex overlap on the 40 all-links-live strict-mediation forms:** IIT 3.0 selects the 16 aligned AND/OR forms (orbits 53 and 99) as strict 3-node major complexes and rejects the 8 XOR/XNOR forms (orbit 106); IIT 4.0 selects the 8 XOR/XNOR forms as strict 3-node major complexes and produces exact 3-node vs 2-node ties at `Φ = 2.0` on the 16 aligned AND/OR forms.
2. **240 forms (7 orbits) with exact 3-node vs 2-node major-complex ties in IIT 4.0:** Orbits `53 (307)`, `59 (313)`, `86 (364)`, `99 (460)`, `103 (854)`, `107 (870)`, and `108 (873)` exhibit exact ties between `(0, 1, 2)` and a 2-node subset at `Φ = 2.0`.
3. **288 strongly connected non-binding forms (7 orbits) that are IIT-3.0-only whole-system triadic:** Orbits `41 (279)`, `52 (295)`, `62 (316)`, `63 (317)`, `64 (318)`, `72 (333)`, and `88 (392)` have `Φ_3 > 0` and `Φ_4 = 0`.

Do these deterministic disagreements survive uniform execution noise `ε > 0`, or are they fragile zero-noise artifacts?

## Experimental Design

### Noise model & reachability
For a deterministic 3-node state-by-node TPM `T_0 ∈ {0, 1}^{8 × 3}` and connectivity matrix `CM`, uniform independent bit-flip execution noise at rate `ε` defines:
`T_ε(s, j) = (1 - ε) * T_0(s, j) + ε * (1 - T_0(s, j))` for all `s ∈ {0..7}`, `j ∈ {0, 1, 2}`, with `CM` unchanged.

- At `ε = 0.0`, only deterministic reachable states are evaluated (exact match to PR #1571).
- At `ε > 0.0`, every bit flips with probability `ε > 0`, so all 8 states `{0..7}` are strictly reachable. We report primary verdicts over all reachable states (all 8 states for `ε > 0`) and also log deterministic-reachable-only summaries to separate state-reachability expansion from TPM smoothing.
- Triadic / irreducible threshold: `Φ > 1e-9`. Major-complex tie tolerance: `|Φ - Φ_max| ≤ 1e-9`.

### Instruments
- **IIT 3.0:** PyPhi `1.2.0` (Python 3.9, default EMD config, `/workspace/iit3-venv/bin/python`), evaluating whole-system `compute.phi` and all complexes via `compute.complexes` (cross-checked against `compute.major_complex`).
- **IIT 4.0:** PyPhi `1.2.1.dev1470+gb78d0e342` (Python 3.13, `/workspace/obgs-venv/bin/python`, stub `graphillion` disclosed), evaluating whole-system `new_big_phi.sia` and all complexes via `new_big_phi.all_complexes`.

### Panels
- **Panel A (Strict-mediation all-links-live, 40 forms across 4 orbits):** Orbits `53` (8 forms, aligned AND/OR), `62` (16 forms, non-binding AND/OR), `99` (8 forms, aligned AND/OR), `106` (8 forms, XOR/XNOR) across `ε ∈ {0.0, 0.001, 0.01, 0.05, 0.10, 0.20}`. At `ε = 0.0`, all 40 forms are evaluated directly; at `ε > 0`, orbit representatives plus a second distinct member per orbit (for orbit-invariance auditing) are evaluated in both versions (and all 40 forms directly in IIT 4.0 if runtime permits).
- **Panel B (25 representative orbits from the 112-orbit 4,096-wiring family)** across `ε ∈ {0.0, 0.01, 0.05, 0.10}`:
  - **7 strongly connected non-binding orbits (288 forms):** `41 (279)`, `52 (295)`, `62 (316)`, `63 (317)`, `64 (318)`, `72 (333)`, `88 (392)`.
  - **3 IIT-4.0-only strict-MC orbits (120 forms):** `74 (342)`, `76 (345)`, `106 (869)`.
  - **7 IIT-4.0 tied 3-node/2-node MC orbits (240 forms):** `53 (307)`, `59 (313)`, `86 (364)`, `99 (460)`, `103 (854)`, `107 (870)`, `108 (873)`.
  - **8 control orbits:**
    - 3 agreeing strict 3-node MC controls: `40 (278)`, `50 (293)`, `60 (314)`.
    - 3 IIT-3.0-only strict 3-node MC controls (both whole-triadic, IIT 4.0 strict <3-node): `37 (273)`, `38 (274)`, `46 (286)`.
    - 2 non-strongly-connected controls: `1 (1)` (MC=0) and `6 (17)` (MC=2-node).

## Pre-Registered Hypotheses

- **H1 (IIT 4.0 tie-breaking favors 2-node dyads under small noise):** Across all 7 IIT-4.0 tied orbits (240 forms), at `ε = 0.01`, at least 5 of 7 orbits have zero 3-node-vs-2-node major-complex ties (`mc_tied_3v2_states == 0`), AND among the orbits whose ties break, strictly more than half resolve in favor of a **2-node dyad** (`mc_strict_whole == False`) rather than the 3-node triad (`mc_strict_whole == True`).
- **H2 (Strict-mediation 40-form major-complex disjointness persists under noise):** Across the 40 all-links-live strict-mediation forms, strict 3-node major-complex overlap between IIT 3.0 and IIT 4.0 remains `≤ 8 / 40` (≤ 20%) at every `ε ∈ {0.001, 0.01, 0.05, 0.10, 0.20}`.
- **H3 (Small noise rescues IIT 4.0 whole-system Φ on strongly connected non-binding orbits):** Across the 7 strongly connected non-binding orbits (288 forms), at `ε = 0.01`, at least 5 of 7 orbits (≥ 200 / 288 forms) flip from `Φ_4 = 0` to `Φ_4 > 1e-9`, while IIT 3.0 remains `Φ_3 > 1e-9` on all 7 of 7 orbits.
- **H4 (IIT-4.0-only XOR strict-MC orbits remain version-divergent at small noise):** Across the 3 IIT-4.0-only strict-MC orbits (`74`, `76`, `106`), at `ε = 0.01`, IIT 4.0 retains `mc_strict_whole == True` on all 3 of 3 orbits while IIT 3.0 retains `mc_strict_whole == False` on at least 2 of 3 orbits.
- **H5 (Control stability):**
  - (a) Non-strongly-connected control orbits (`1`, `6`) remain `whole_phi == 0` (`≤ 1e-9`) in both IIT 3.0 and IIT 4.0 at every `ε ∈ {0.0, 0.01, 0.05, 0.10}`.
  - (b) Agreeing strict 3-node MC control orbits (`40`, `50`, `60`) remain `mc_strict_whole == True` in both versions at `ε = 0.01`.
- **H6 (Monotonic noise attenuation from `ε = 0.01` to `ε = 0.20`):** Across all 4 strict-mediation orbits (`53`, `62`, `99`, `106`), peak whole-system `Φ` is non-increasing (within `1e-6`) across `ε ∈ {0.01, 0.05, 0.10, 0.20}` in both IIT 3.0 and IIT 4.0, and `Φ(0.20) < 0.5 * Φ(0.01)` on all 3 deterministic-triadic strict-mediation orbits (`53`, `99`, `106`) in both versions.

## Controls

- **C1 (Deterministic baseline match to PR #1571):** At `ε = 0.0`, all 40 strict-mediation forms and all 25 Panel B orbit representatives match PR #1571 (`iit3_vs_iit4_4096`) with `max |ΔΦ| < 1e-6` and 100% agreement on `whole_triadic`, `mc_strict_whole`, `mc_weak_whole`, and `mc_sizes_seen`.
- **C2 (Orbit invariance under noise):** For all 4 strict-mediation orbits across all 6 `ε` values, evaluating a second distinct orbit member in both IIT 3.0 and IIT 4.0 yields `max |ΔΦ| < 1e-6` and identical major-complex verdicts (any discrepancy is logged as a PyPhi symmetry-breaking bug in `results/pyphi_audit.json`).

## Standing Rule: PyPhi Upstream Issue Audit

Both PyPhi `1.2.0` and PyPhi `b78d0e342` will be audited on noisy TPMs for bugs, edge cases, silent tie-breaking, permutation-symmetry violations, negative `sia.phi` anomalies, warnings, and performance bottlenecks, with exact file/line references and minimal reproducers logged in `FINDINGS.md` and `results/pyphi_audit.json`.
