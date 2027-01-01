# Findings — PyPhi 2.0 Invariance & PR #185 Readiness Audit

**Study path:** `org_frontier/studies/pyphi2_invariance_and_pr185_audit/`
**Date:** 2026-12-28
**Run command:** `python -m org_frontier.studies.pyphi2_invariance_and_pr185_audit.study`

## Summary

This study verifies PyPhi 2.0 (`bffcf18e`) and cross-checks upstream PR #185 (`review/package-2.0`, `20f48af6`) on the lab's 28 published controls, state-relabeling invariance at `phi_s > 0`, mixed-alphabet `(2, 3, 2)` permutation and `ANALYTICAL` vs `CONCRETE` relation parity, `pyphi.timescale` input validation, and public API surface changes.

| Check | `main` (`bffcf18e`) | PR #185 (`20f48af6`) |
|---|---|---|
| 28 lab controls (`org_frontier.pyphi2.controls`) | 28/28 match (0 diffs) | 28/28 match (0 diffs) |
| 3-unit noisy AND ring (`p = 0.1`) state relabeling (`phi_s > 0`) | FAIL (`phi_s` 3.466313 -> 2.310875, `big_phi` 19.950726 -> 17.116243) | PASS (exact match) |
| Mixed-alphabet `(2, 3, 2)` permutation & `ANALYTICAL == CONCRETE` | PASS | PASS |
| `pyphi.timescale.dense_time` / `sparse_time` input validation | FAIL (accepts `-1` and `True`) | FAIL (accepts `-1` and `True`) |
| Removed top-level symbols in PR #185 | present (`JointTPM`, `estimate`, `weight_axis`) | removed; added `inference`, `condensation.find_complexes` |
