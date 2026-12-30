# Findings — Full Phi-Structure of 5-Node Möbius Cooptation under PyPhi 2.0 (n = 5)

**Study:** `org_frontier/studies/pyphi2_full_structure_cooptation_n5/`
**Date:** 2026-12-28
**PyPhi targets:** `main` `bffcf18e` (`2.0.0rc5.dev338+gbffcf18e`) and PR #185 `20f48af6` (`2.0.0rc5.dev1306+g20f48af6b`).

## Hypothesis Verdicts

- **H1 (Full structure regime ordering at `eps = 0.10` under 2026):** CONFIRMED. Mean `big_phi` across the 6 canonical governance states: `reason_xor` (`0.30863763`) > `blackmail_asym` (`0.03568234`, 8.65x) > `inspiration_maj` (`0.02315832`, 13.33x) > `threat_and` (`0.01265491`, 24.39x).
- **H2 (Relations dominance when `n_dist >= 4`):** FALSIFIED (`54/84` states passed). Under `IIT_4_0_2026` at higher noise or sparser mechanisms, systems with 4 or more distinctions can have `sum_phi_r <= sum_phi_d`.
- **H3 (2026 structural compression):** CONFIRMED across all 12 networks (`mean big_phi(2026) <= mean big_phi(2023)`).
- **H4 (PR #185 exact parity and speedup):** CONFIRMED. 0/24 grid discrepancies between `main` and PR #185 across all 144 full n=5 structures.

## Performance Comparison (`main` vs PR #185)

| Target | Wall Time | Peak Traced Memory | Grid Diffs |
|---|---:|---:|---:|
| `main` (`bffcf18e`) | 165.989 s | 43.53 MB | baseline |
| PR #185 (`20f48af6`) | 65.706 s (2.53x faster) | 8.69 MB (5.01x lower) | 0 |
