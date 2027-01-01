# Findings — 7-Node Federated Platform Governance and Scalability under PyPhi 2.0 (n = 7)

**Study:** `org_frontier/studies/pyphi2_federated_platform_n7/`
**Date:** 2026-12-28
**PyPhi targets:** `main` `bffcf18e` (`2.0.0rc5.dev338+gbffcf18ea`) and PR #185 `20f48af6` (`2.0.0rc5.dev1306+g20f48af6b`).

## Hypothesis Verdicts

- **H1 (Regime ordering at `n = 7` under 2026):** CONFIRMED. At `eps = 0.10`, `parity_federation` achieves `mean phi_s = 1.06402165` (`1.21678287` under `IIT_4_0_2023`), while `majority_federation` and `conjunctive_federation` both yield `0.0` across the 16 stratified states.
- **H2 (2026 compression at `n = 7`):** CONFIRMED across all 9 networks (0 violations).
- **H3 (PR #185 parity and memory/speed gain at `n = 7`):** CONFIRMED. 0/18 grid discrepancies between `main` and PR #185; PR #185 runs 2.05x faster with 2.27x lower peak traced memory.

## Performance Comparison (`main` vs PR #185)

| Target | Wall Time | Peak Traced Memory | Grid Diffs |
|---|---:|---:|---:|
| `main` (`bffcf18e`) | 23.653 s | 24.84 MB | baseline |
| PR #185 (`20f48af6`) | 11.527 s (2.05x faster) | 10.94 MB (2.27x lower) | 0 |
