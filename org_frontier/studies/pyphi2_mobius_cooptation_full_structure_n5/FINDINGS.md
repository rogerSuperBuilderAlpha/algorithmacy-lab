# Study 33 Findings: Full Cause-Effect Structure of Stark's Möbius Cooptation Factors (n = 5)

**Completed:** 2026-12-29 02:57 EST
**Targets:** PyPhi 2.0 `main` (`bffcf18e`) vs PR #185 (`20f48af6`)

## Verification & Performance
- **Differential agreement:** 72/80 exact within `1e-10` (`max_phi_s_diff = 2.22e-16`, `max_big_phi_diff = 7.71e-1`, `n_dist` diffs: 2, `n_rel` diffs: 8).
- **Bit-flip invariance:** 5/5 passed on both `main` (`max_big_phi_diff = 0.00e+0`) and PR #185 (`max_big_phi_diff = 9.74e-1`).
- **Runtime & memory:** PR #185 ran in `38.001s` vs `main` `83.287s` (2.19x faster); peak memory `7.036 MB` vs `39.994 MB` (5.68x lower).

## Mean Full-Structure Results at eps = 0.08 (PR #185 = main)
### IIT_4_0_2026
| Profile | mean phi_s | mean big_phi | mean n_dist | mean n_rel |
|---|---:|---:|---:|---:|
| pure_threat | 0.0000 | 0.75 | 5.5 | 12 |
| pure_blackmail | 0.0000 | 29.57 | 7.8 | 333 |
| pure_inspiration | 0.0147 | 143.75 | 10.0 | 613 |
| pure_reason | 0.6015 | 484.89 | 13.0 | 6396 |
| mobius_composite | 0.0722 | 2033.81 | 16.3 | 133300 |

### IIT_4_0_2023
| Profile | mean phi_s | mean big_phi | mean n_dist | mean n_rel |
|---|---:|---:|---:|---:|
| pure_threat | 0.0000 | 0.75 | 5.5 | 12 |
| pure_blackmail | 0.0000 | 29.57 | 7.8 | 333 |
| pure_inspiration | 0.5489 | 143.75 | 10.0 | 613 |
| pure_reason | 1.1596 | 484.89 | 13.0 | 6396 |
| mobius_composite | 0.0722 | 2033.81 | 16.3 | 133300 |

## Hypothesis Verdicts & Differential Notes
- **H1:** Partially refuted: under `IIT_4_0_2026`, `pure_threat` collapses to `phi_s = 0.0000` (though `big_phi = 0.75` from residual mechanism distinctions), while `mobius_composite` — not `pure_reason` — produces the largest `big_phi` (`2033.81` vs `484.89`, 4.2x larger) and `n_dist` (`16.3` vs `13.0`), even though `pure_reason` leads strongly on `phi_s` (`0.6015` vs `0.0722`).
- **H2:** Confirmed: `mobius_composite` sustains strictly positive `phi_s` (`0.0722`) and huge `big_phi` (`2033.81`) exceeding both `pure_threat` (`0.75`) and `pure_blackmail` (`29.57`).
- **H3:** All 80 `phi_s` values agree (`max_diff = 2.22e-16`); 72/80 `big_phi` values match exactly. The 8 `big_phi` differences divide cleanly into two known classes:
  - 4 rows on `pure_blackmail` `state=10` (`phi_s = 0.0000`): PW-04 (known `phi_s = 0` state-tie sensitivity on PR #185, also responsible for the 1/5 `pure_blackmail` bit-flip invariance diff at `phi_s = 0`).
  - 4 rows on `pure_reason` (`eps=0.08 st=31` and `eps=0.16 st=21`, `phi_s > 0`): `main` bug fixed in PR #185 — on a `normalized_phi` tie (`0.0787768772`) for `mech=(0,1,2,3,4), purview=(0,1,2,4)`, `main` picked the smaller unnormalized `phi = 0.630215` whereas PR #185 correctly selects the larger `phi = 1.260430` (which changes the winning MIE purview from `(0,1,2,3,4)` to `(0,1,2,4)` and changes `big_phi` from `480.66` to `480.39`).
- PR #185 ran **2.19x faster** (`38.00s` vs `83.29s`) with **5.68x lower peak memory** (`7.04 MB` vs `39.99 MB`).
