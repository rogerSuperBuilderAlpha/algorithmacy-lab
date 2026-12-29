# Findings: Study 41 (Federated Ising Coalitions and Cooptive Capture, n=7)

**Executed:** 2026-12-29 EST
**Targets:** `wmayner/pyphi` `main` (`bffcf18e`) vs PR #185 (`20f48af6`)
**Workload:** 42 `System.sia()` calls (`n = 7`, `iit4_2026`) + 3 permutation invariance checks

## Hypothesis Outcomes

- **H1 (Symmetric federation exceeds captured star):** `frustrated_ring_federation` mean `phi_s` is `0.0000` at `T = 0.75` and `0.0000` at `T = 1.15`, vs `captured_platform_star` at `0.0003` (`T = 0.75`) and `0.0003` (`T = 1.15`).
- **H2 (Brokered coalitions remain integrated):** `brokered_coalitions` mean `phi_s` is `0.0191` at `T = 0.75` and `0.0076` at `T = 1.15`.
- **H3 (Invariance and cross-version parity): CONFIRMED.** 42/42 `phi_s` evaluations match between `main` and PR #185 to `1.01e-16`, with 0/3 permutation invariance failures (PR #185 `max_diff = 1.39e-17`, `main` `max_diff = 2.78e-17`).

## Performance (PR #185 vs `main`)

- **Runtime:** `2.237 s` (PR #185) vs `2.766 s` (`main`) -> **1.24x faster**.
- **Peak traced memory:** `8.997 MB` (PR #185) vs `16.076 MB` (`main`) -> **1.79x less memory**.
