# Findings: Study 39 (Triadic Mediation and Algorithmacy, n=5)

**Executed:** 2026-12-29 EST
**Targets:** `wmayner/pyphi` `main` (`bffcf18e`) vs PR #185 (`20f48af6`)
**Workload:** 48 full `pyphi.analyze()` calls (`n = 5`, `iit4_2026`) + 6 unit-permutation invariance checks

## Hypothesis Outcomes

- **H1 (Transparent mediation exceeds cooptive mediation): PARTIALLY CONFIRMED.** Under `iit4_2026`, `moderated_literacy` achieves strictly higher mean `phi_s` (`0.1638`) than both `dyadic_oracy` (`0.1324`) and `cooptive_algorithmacy` (`0.0000`, collapsed to zero across all 4 noise levels and all 4 states). However, un-gated `big_phi` (sum of distinctions and relations computed on the `phi_s = 0` substrate) is larger for `cooptive_algorithmacy` (`57,800.05`) than `moderated_literacy` (`1,355.01`) and `dyadic_oracy` (`86.98`), illustrating why system-level irreducibility (`phi_s > 0`) must gate structure comparisons.
- **H2 (Platform centrality under cooptation): REFUTED.** Mean share of distinction `phi` on mechanisms containing unit M (unit 2) is `0.7300` for `moderated_literacy`, `0.6711` for `dyadic_oracy`, and `0.4968` for `cooptive_algorithmacy`. Asymmetric override suppresses M's integrated participation relative to transparent symmetric mediation.
- **H3 (Cross-version parity and invariance): CONFIRMED (modulo known PW-04 `phi_s = 0` tie case).** `phi_s` matches to `1.11e-16` across all 48/48 evaluations. On `big_phi`, 44/48 match to relative precision `<= 1e-15`; the only 4 genuine differences are `dyadic_oracy` at state `(1, 1, 1, 1, 1)` where `phi_s = 0` and tied states select different `big_phi` (`rel = 15` on PR #185 vs `14` on `main`, diff `~0.08`, known PW-04 / #162 behavior). Permutation invariance passes 6/6 on both versions (`max_diff = 1.78e-15`).

## Performance (PR #185 vs `main`)

- **Runtime:** `16.45 s` (PR #185) vs `49.62 s` (`main`) -> **3.02x faster**.
- **Peak traced memory:** `7.62 MB` (PR #185) vs `38.51 MB` (`main`) -> **5.05x less memory**.
