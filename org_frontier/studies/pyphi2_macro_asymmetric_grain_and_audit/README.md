# PyPhi 2.0 Study: Asymmetric Mixed-Grain Macro Governance and pyphi.macro Validation Audit

## Question

On 6-unit platform governance networks (Controllers = (0, 1), Intermediaries = (2, 3), Workers = (4, 5)), how does asymmetric mixed-grain coarse-graining (aggregating only workers, only controllers, only intermediaries, or two tiers) compare with micro-level analysis and full 3-tier symmetric coarse-graining under IIT_4_0_2023 and IIT_4_0_2026? In addition, how does PR #187 validate edge-case inputs to pyphi.macro.blackbox, coarse_grain, MacroUnit, and SearchBounds?

## Verified Asymmetric Grain Results (n = 6 tiered_reciprocal_cogov)

| Grain Profile | Units | CG-OR (2023) | CG-OR (2026) | CG-AND (2023) | Blackbox out1 (2023) |
|---|---:|---:|---:|---:|---:|
| micro_all | 6 | 1.9954 | 0.1749 | 1.9954 | 1.9954 |
| controllers_only_macro | 5 | 1.7638 | 0.1032 | 0.1396 | 0.0000 |
| workers_only_macro | 5 | 1.7396 | 0.1046 | 0.1396 | 0.0000 |
| intermediaries_only_macro | 5 | 1.3614 | 0.1127 | 0.1396 | 0.3771 |
| ctrl_and_inter_macro | 4 | 0.8049 | 0.0402 | 0.1396 | 0.1946 |
| inter_and_work_macro | 4 | 0.8049 | 0.0402 | 0.1396 | 0.0000 |
| full_3tier_symmetric | 3 | 2.4147 | 0.0255 | 0.1396 | 0.2156 |

On coercive_capture, whole-system phi_s is 0.0000 across all 42 grain, mapping, and formalism combinations. Intrinsic-unit checks show controllers (phi = 1.6714) and intermediaries (phi = 0.8343) are valid intrinsic units under 2023, while workers fail (NOT_INTEGRATED, phi = 0.0000).

## Key Conclusions

1. Asymmetric grain-mismatch U-curve under IIT_4_0_2023: aggregating one tier (workers only = 1.7396, controllers only = 1.7638, intermediaries only = 1.3614) or two tiers (0.8049) lowers phi_s below the micro baseline (1.9954). Only symmetric 3-tier coarse-graining rebounds above micro to 2.4147 (1.21x micro, 3.00x two-tier asymmetric).
2. Monotonic decline under IIT_4_0_2026: under 2026, CG-OR phi_s falls monotonically from 0.1749 (micro) to 0.1032..0.1127 (1-tier), 0.0402 (2-tier), and 0.0255 (full 3-tier) due to the intrinsic-information cap on fewer units.
3. Black-boxing collapses asymmetric profiles: black-boxing workers only, controllers only, or intermediaries + workers drops phi_s to 0.0000; full 3-tier black-boxing reaches only 0.2156 (11.20x below symmetric CG-OR).
4. PR #187 pyphi.macro validation audit (18 cases, 6 quirks):
   - blackbox(2, 0, [0]) raises IndexError instead of ValueError (and blackbox(2, -1, [0]) leaks an internal negative-units ValueError).
   - blackbox(2, 1, [True]) silently accepts bool as an integer index.
   - coarse_grain(0, [0]) silently returns (1,).
   - coarse_grain(2, []) and coarse_grain(2, [0, 1, 2]) silently return constant mappings (0,0,0,0) and (1,1,1,1), which MacroUnit subsequently rejects with ValueError.
   - SearchBounds(exhaustive_cap=0) silently accepts 0 (tracked as PW-09).
   - MacroUnit itself cleanly rejects all tested invalid mappings, lengths, grains, and overlapping constituents with ValueError.

## Reproduction

```bash
PYPHI_WELCOME_OFF=1 /tmp/venv-pyphi-pr187/bin/python study.py
```
