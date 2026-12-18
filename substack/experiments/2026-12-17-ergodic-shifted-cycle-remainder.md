# Why the finite-horizon ergodicity gap survives even when every cycle divides the horizon

**Study:** [`org_frontier/studies/ergodic_shifted_cycle_remainder/`](../../org_frontier/studies/ergodic_shifted_cycle_remainder/)  
**Pre-registration:** `hypotheses.md` locked at Commit 1 (`ef2d1f48e`) before running any code.  
**Verdict:** H0, H1, H2, H6 **SUPPORTED**; H3, H4, H5 **REFUTED**.

In our previous O14 study (`ergodic_transient_excess`), we found that the basin-mode Equality-of-Averages (EoA) gap separates irreducibly triadic Boolean coordination forms (`Φ > 0` under exact IIT 4.0) from dyadic ones out of sample — yet pure off-attractor transient excess (`gap_trans`) could not absorb the signal. The post-hoc clue was simple: even when an attractor cycle of length `p` divides the observation horizon `T`, a trajectory that spends `τ(x)` steps on a transient enters the cycle with `(T − τ(x)) mod p` steps left on the cycle, not `T mod p`.

We pre-registered a multi-horizon test across `T ∈ {32, 60, 64, 120, 128}` — mixing powers of 2 with `60 = lcm(1..6)` and `120 = lcm(1..6, 8, 10, 12)` — on four deterministic anchor controls, the frozen 42-form Panel A, 100 fresh `n = 3` forms (seed `20261218`), and 80 fresh `n = 4` forms (seed `20261219`), all classified with exact IIT-4.0 PyPhi (`b78d0e342`).

## What held up

- **Exact three-way algebra across 1,110 form-horizon cells (H1 SUPPORTED).** Both the exact L1 decomposition `gap_party = gap_trans + gap_cyc_shifted + gap_interf` (max error `1.821e-17`) and the exact L2 variance-covariance identity hold everywhere. Even at `T = 120`, where almost every cycle period divides `T`, shifted cycle remainders remain nonzero on **23/42** period-divisible forms on Panel A, **50/98** on fresh `n = 3`, and **38/78** on fresh `n = 4`.
- **The `n = 3` triadic signal is completely horizon-invariant (H2 SUPPORTED).** `gap_party(T)` separates triadic from dyadic forms at every single horizon `T ∈ {32, 60, 64, 120, 128}` on both Panel A (`AUC 0.7035–0.7529, p ≤ 0.0195`) and fresh `n = 3` Panel B_new (`AUC 0.6946–0.7275, p ≤ 0.0025`).
- **Tie-robustness holds (H6 SUPPORTED).** Requiring every tied maximal intrinsic-information state in PyPhi to yield `Φ > 0` keeps `T = 64` AUC at **0.7294** (Panel A) and **0.6829** (Panel B_new).

## What got refuted — and what it taught us

- **Why H3 failed only at `T = 64`.** On fresh `n = 3`, the shifted-cycle contribution `Δ_shift = gap_party − gap_trans` passed every pre-registered criterion at `T = 60` and `T = 120` (`AUC = 0.6623, p = 0.0115`; bivariate logistic `β = +1.578, p = 0.0102`). At `T = 64`, `Δ_shift` was still positive and significant (`AUC = 0.6245, p = 0.0460; β = +0.806, p = 0.0030`), just shy of the `0.65` bar, while unshifted `64 mod 3 = 1` remainders slightly outperformed `gap_party` (`0.7201` vs `0.6946`).
- **Phase misalignment alone is NOT the mechanism (H4 REFUTED).** Pure `τ(x) mod p` misalignment and within-basin phase dispersion carry zero positive triadic signal (`AUC 0.38–0.49`) and do not shrink `gap_party` when controlled for (partial `ρ = 0.313` at `T = 64`, `0.356` at `T = 120`). Instead, the exact L2 covariance `Cov_basin(D_trans, D_cyc)` is positively associated with triadic `Φ > 0` (`AUC = 0.6871, p = 0.0155` on Panel A at `T = 64`; `0.6362, p = 0.0290` on Panel B_new at `T = 60, 120`): triadic `n = 3` forms have **constructive sign alignment** between transient excess and cycle-entry polarity.
- **Size boundary at `n = 4` (H5 REFUTED).** On 80 fresh `n = 4` mixed 2/3-input forms, `gap_party` weakened to borderline (`AUC = 0.6440, p = 0.0750` at `T = 64`) and `Δ_shift` disappeared (`AUC = 0.4736–0.5410`), while state-level Φ localization still replicated (`ρ_trans = 0.2508, p = 0.0325` vs `ρ_attr = 0.0228, p = 0.8490`).

## PyPhi upstream audit

Across 226 forms (39.98s PyPhi compute), we logged five empirically verified upstream PyPhi issues in `results/pyphi_audit.json`, including a live wrong-result reproducer for the dead-code bug `if partitions == "GENERAL":` (`pyphi/new_big_phi/__init__.py:352`), 5 forms whose binary irreducibility verdict flips under PyPhi's silent state-tie choice (including 3 of 80 fresh `n = 4` forms), and an `n = 4` tie-cache bottleneck where up to 11 tied state pairs on a single state trigger repeated cache clears.
