# Quorum and Veto-Rule Integration Law (n = 4, 5, 6 exact; n = 14, 18, 22 UPPER_BOUND)

Sweeps `q`-of-`k` threshold voting rules (`single_trigger`, `simple_majority`, `supermajority`, `unanimity`) across all-to-all small councils (`n = 4, 5, 6`, both `IIT_4_0_2023` and `IIT_4_0_2026`, with full `big_phi` at `n = 4` and CES distinctions at `n = 5`) and local 4-parent large councils (`n = 14, 18, 22` under PR #187 `UPPER_BOUND`), with and without a controller veto unit.

## Key Results

1. **Strict Unanimity Selection Law across all 6 sizes (`n = 4, 5, 6, 14, 18, 22`):** At unanimous consensus (`d = 0`), every sub-unanimous threshold rule (`single_trigger`, `simple_majority`, `supermajority`) yields `phi_s = 0.000000` because surplus votes create zero-cost single-unit cuts. Only `unanimity` (`q = k`), where every member is strictly pivotal, achieves positive whole-system `phi_s > 0`:
   - All-to-all small `n` (`IIT_4_0_2026`): `0.001237` (`n = 4`), `0.000222` (`n = 5`), `0.000039` (`n = 6`), collapsing to `0.000000` under a single dissenter (`d = 1`).
   - Local `k = 4` councils at scale (`UPPER_BOUND`): `0.001268` (`n = 14`), `0.001614` (`n = 18`), `0.001956` (`n = 22`, `specified_state_certified = True`).
2. **Unilateral unaccountable controller veto collapses `phi_s = 0.000000` across 100% of quorum rules and 100% of sizes (`n = 4..22`):** Because controller `0` ignores the council, cutting `0 -> rest` is a one-way partition with zero reverse cost.
3. **Reciprocal council veto:** When controller `0` still participates in the council quorum, unanimity (`q = n`) is equivalent to every member already holding a mutual veto, whereas any unilateral veto privilege in a sub-unanimous rule remains zero at consensus.

## Reproduce

```bash
/tmp/venv-pyphi-pr187/bin/python org_frontier/studies/pyphi2_quorum_threshold_governance_scaling/study.py
```
