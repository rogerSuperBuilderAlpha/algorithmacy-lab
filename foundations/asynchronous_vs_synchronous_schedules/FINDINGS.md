# Findings: Asynchrony and Clock-Speed Mismatch in Triads

Wave 106 | PyPhi `929093f0` | `IIT_4_0_2026` | `eps = 0.05` | 72 exact cells | 0 errors.

## Part A — Symmetric async dial

| Triad | p_update | E_π[φ_s] | E_π[Φ] | E_π[\|D\|] | E_π[φ_s^macro] | TM/8 | π_TM | Dominant macro unit |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| oracy_ring | 0.20 | 0.0000 | 5.5248 | 3.94 | 0.0320 | 4 | 94.0% | ((0, 2),) |
| oracy_ring | 0.333 | 0.0000 | 5.1706 | 3.93 | 0.0605 | 4 | 93.0% | ((0, 2),) |
| oracy_ring | 0.50 | 0.0000 | 6.2060 | 3.73 | 0.1108 | 4 | 91.1% | ((0, 2),) |
| oracy_ring | 0.70 | 0.0000 | 4.8609 | 3.87 | 0.1621 | 4 | 86.8% | ((0, 2),) |
| oracy_ring | 0.85 | 0.0000 | 5.0521 | 3.79 | 0.1515 | 4 | 79.3% | ((0, 2),) |
| oracy_ring | 1.00 | 0.0000 | 5.2782 | 3.00 | 0.1480 | 0 | 0.0% | none |
| literacy_moderator | 0.20 | 0.0000 | 5.9049 | 5.02 | 0.0253 | 2 | 46.9% | ((0, 2),) |
| literacy_moderator | 0.333 | 0.0000 | 5.9213 | 5.01 | 0.0485 | 2 | 46.4% | ((0, 2),) |
| literacy_moderator | 0.50 | 0.0000 | 6.1674 | 4.89 | 0.0886 | 2 | 45.5% | ((0, 2),) |
| literacy_moderator | 0.70 | 0.0000 | 9.5235 | 4.77 | 0.1440 | 2 | 43.5% | ((0, 2),) |
| literacy_moderator | 0.85 | 0.0000 | 8.0094 | 4.80 | 0.1234 | 2 | 40.2% | ((0, 2),) |
| literacy_moderator | 1.00 | 0.0000 | 4.5863 | 3.34 | 0.1110 | 0 | 0.0% | none |
| AND | 0.20 | 0.0075 | 6.6292 | 5.86 | 0.0339 | 2 | 9.8% | ((1, 2),) |
| AND | 0.333 | 0.0119 | 7.5768 | 5.82 | 0.0615 | 2 | 9.9% | ((1, 2),) |
| AND | 0.50 | 0.0168 | 15.4913 | 5.43 | 0.1052 | 2 | 9.9% | ((0, 1),) |
| AND | 0.70 | 0.0208 | 9.7547 | 5.37 | 0.1090 | 0 | 0.0% | none |
| AND | 0.85 | 0.0213 | 5.2384 | 5.42 | 0.0997 | 4 | 12.5% | ((0,), (1, 2)) |
| AND | 1.00 | 0.0148 | 4.1230 | 3.15 | 0.0498 | 5 | 16.4% | ((0, 1, 2),) |
| MAJ | 0.20 | 0.0000 | 7.3314 | 6.56 | 0.0313 | 4 | 12.0% | ((1, 2),) |
| MAJ | 0.333 | 0.0000 | 8.3396 | 6.54 | 0.0550 | 4 | 12.0% | ((1, 2),) |
| MAJ | 0.50 | 0.0000 | 22.8601 | 6.18 | 0.0935 | 4 | 12.0% | ((0, 1),) |
| MAJ | 0.70 | 0.0253 | 23.2815 | 6.24 | 0.1022 | 0 | 0.0% | none |
| MAJ | 0.85 | 0.0254 | 16.4924 | 6.22 | 0.1193 | 4 | 11.6% | ((0, 1),) |
| MAJ | 1.00 | 0.0555 | 13.6017 | 5.21 | 0.0864 | 4 | 9.5% | ((0,), (1, 2)) |
| XOR | 0.20 | 0.0273 | 7.2494 | 6.16 | 0.0578 | 0 | 0.0% | none |
| XOR | 0.333 | 0.0453 | 8.2094 | 6.13 | 0.1249 | 0 | 0.0% | none |
| XOR | 0.50 | 0.0674 | 19.2313 | 5.53 | 0.2096 | 0 | 0.0% | none |
| XOR | 0.70 | 0.1467 | 9.2197 | 5.71 | 0.2222 | 2 | 14.3% | ((0, 1, 2),) |
| XOR | 0.85 | 0.2144 | 5.4694 | 5.62 | 0.2469 | 1 | 4.8% | ((0, 1, 2),) |
| XOR | 1.00 | 0.2009 | 2.3227 | 1.90 | 0.3517 | 4 | 90.5% | ((0, 1, 2),) |
| W_AND_NOT_C | 0.20 | 0.0000 | 5.9882 | 5.72 | 0.1339 | 2 | 78.4% | ((0, 1),) |
| W_AND_NOT_C | 0.333 | 0.0000 | 6.6109 | 5.66 | 0.2449 | 2 | 77.7% | ((0, 1),) |
| W_AND_NOT_C | 0.50 | 0.0000 | 11.1432 | 5.18 | 0.4003 | 2 | 76.5% | ((0, 1),) |
| W_AND_NOT_C | 0.70 | 0.0000 | 4.6355 | 4.40 | 0.2684 | 2 | 77.3% | ((0, 1),) |
| W_AND_NOT_C | 0.85 | 0.0000 | 2.2620 | 4.49 | 0.1916 | 4 | 89.9% | ((0, 1), (2,)) |
| W_AND_NOT_C | 1.00 | 0.0000 | 1.2330 | 2.00 | 0.2284 | 6 | 95.2% | ((0, 1), (2,)) |

## Part B — Clock-speed grid

| Triad | p_H | p_S | E_π[φ_s] | E_π[Φ] | E_π[\|D\|] | E_π[φ_s^macro] | TM/8 | π_TM | Dominant macro unit |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| AND | 0.25 | 0.25 | 0.0092 | 6.8199 | 5.85 | 0.0435 | 2 | 9.8% | ((0, 1),) |
| AND | 0.25 | 0.50 | 0.0092 | 6.1778 | 5.72 | 0.0957 | 2 | 11.7% | ((1, 2),) |
| AND | 0.25 | 1.00 | 0.0095 | 4.7858 | 5.19 | 0.0781 | 2 | 14.0% | ((1, 2),) |
| AND | 0.50 | 0.25 | 0.0181 | 17.3130 | 5.65 | 0.0892 | 2 | 8.4% | ((0, 1),) |
| AND | 0.50 | 0.50 | 0.0168 | 15.4913 | 5.43 | 0.1052 | 2 | 9.9% | ((0, 1),) |
| AND | 0.50 | 1.00 | 0.0116 | 6.3906 | 5.10 | 0.1179 | 2 | 12.8% | ((1, 2),) |
| AND | 1.00 | 0.25 | 0.0194 | 5.7948 | 5.20 | 0.0630 | 2 | 6.9% | ((0, 1),) |
| AND | 1.00 | 0.50 | 0.0405 | 9.4555 | 5.05 | 0.1151 | 2 | 6.9% | ((1, 2),) |
| AND | 1.00 | 1.00 | 0.0148 | 4.1230 | 3.15 | 0.0498 | 5 | 16.4% | ((0, 1, 2),) |
| MAJ | 0.25 | 0.25 | 0.0000 | 7.6987 | 6.55 | 0.0397 | 4 | 12.0% | ((1, 2),) |
| MAJ | 0.25 | 0.50 | 0.0000 | 7.8575 | 6.46 | 0.0606 | 4 | 13.4% | ((1, 2),) |
| MAJ | 0.25 | 1.00 | 0.0000 | 19.4560 | 6.12 | 0.0719 | 4 | 15.0% | ((1, 2),) |
| MAJ | 0.50 | 0.25 | 0.0000 | 19.3010 | 6.45 | 0.0816 | 4 | 10.8% | ((0, 1),) |
| MAJ | 0.50 | 0.50 | 0.0000 | 22.8601 | 6.18 | 0.0935 | 4 | 12.0% | ((0, 1),) |
| MAJ | 0.50 | 1.00 | 0.0217 | 22.5056 | 5.95 | 0.1099 | 6 | 19.8% | ((1, 2),) |
| MAJ | 1.00 | 0.25 | 0.0046 | 6.1702 | 5.66 | 0.0320 | 4 | 9.5% | ((1, 2),) |
| MAJ | 1.00 | 0.50 | 0.0099 | 11.1236 | 5.59 | 0.0689 | 4 | 9.5% | ((1, 2),) |
| MAJ | 1.00 | 1.00 | 0.0555 | 13.6017 | 5.21 | 0.0864 | 4 | 9.5% | ((0,), (1, 2)) |
| XOR | 0.25 | 0.25 | 0.0341 | 7.5979 | 6.15 | 0.0804 | 0 | 0.0% | none |
| XOR | 0.25 | 0.50 | 0.0391 | 6.7650 | 5.64 | 0.2026 | 2 | 16.1% | ((0, 1),) |
| XOR | 0.25 | 1.00 | 0.0535 | 6.1273 | 4.86 | 0.1693 | 1 | 5.9% | ((0, 1, 2),) |
| XOR | 0.50 | 0.25 | 0.0585 | 22.1411 | 5.84 | 0.1420 | 2 | 5.2% | ((0, 1),) |
| XOR | 0.50 | 0.50 | 0.0674 | 19.2313 | 5.53 | 0.2096 | 0 | 0.0% | none |
| XOR | 0.50 | 1.00 | 0.0816 | 10.1127 | 4.47 | 0.2618 | 1 | 6.6% | ((0, 1, 2),) |
| XOR | 1.00 | 0.25 | 0.0415 | 1.9501 | 2.48 | 0.3786 | 2 | 78.2% | ((0, 1, 2),) |
| XOR | 1.00 | 0.50 | 0.1291 | 2.1812 | 2.52 | 0.4027 | 3 | 83.5% | ((0, 1, 2),) |
| XOR | 1.00 | 1.00 | 0.2009 | 2.3227 | 1.90 | 0.3517 | 4 | 90.5% | ((0, 1, 2),) |
| W_AND_NOT_C | 0.25 | 0.25 | 0.0000 | 6.0256 | 5.71 | 0.1734 | 2 | 78.2% | ((0, 1),) |
| W_AND_NOT_C | 0.25 | 0.50 | 0.0000 | 5.3327 | 5.61 | 0.3601 | 2 | 76.4% | ((0, 1),) |
| W_AND_NOT_C | 0.25 | 1.00 | 0.0000 | 2.5132 | 3.45 | 0.2925 | 2 | 69.0% | ((0, 1),) |
| W_AND_NOT_C | 0.50 | 0.25 | 0.0000 | 13.2544 | 5.38 | 0.3736 | 2 | 79.1% | ((0, 1),) |
| W_AND_NOT_C | 0.50 | 0.50 | 0.0000 | 11.1432 | 5.18 | 0.4003 | 2 | 76.5% | ((0, 1),) |
| W_AND_NOT_C | 0.50 | 1.00 | 0.0000 | 2.8992 | 3.16 | 0.4100 | 3 | 76.0% | ((0, 1),) |
| W_AND_NOT_C | 1.00 | 0.25 | 0.0000 | 1.4009 | 2.82 | 0.2766 | 3 | 82.5% | ((0, 1),) |
| W_AND_NOT_C | 1.00 | 0.50 | 0.0000 | 1.4658 | 2.71 | 0.3235 | 3 | 82.5% | ((0, 1),) |
| W_AND_NOT_C | 1.00 | 1.00 | 0.0000 | 1.2330 | 2.00 | 0.2284 | 6 | 95.2% | ((0, 1), (2,)) |

## 4× mismatch comparison

| Triad | Fast algo / slow humans (0.25, 1.0): π_TM, Φ | Slow batch algo / fast humans (1.0, 0.25): π_TM, Φ | π_TM ratio fast-algo / fast-humans |
|---|---|---|---:|
| AND | 14.0%, 4.786 | 6.9%, 5.795 | 2.02× |
| MAJ | 15.0%, 19.456 | 9.5%, 6.170 | 1.57× |
| XOR | 5.9%, 6.127 | 78.2%, 1.950 | 0.076× |
| W_AND_NOT_C | 69.0%, 2.513 | 82.5%, 1.401 | 0.84× |

## Takeaways

1. **Asynchrony resurrects macro emergence in the dyadic forms.** `oracy_ring` and `literacy_moderator` have `π_TM = 0%` when synchronous, but 79–94% and 40–47% under lazy updates, with the human pair `(W, C)` as the dominant macro unit.
2. **Asynchrony destroys XOR's whole-triad macro emergence.** XOR falls from `π_TM = 90.5%` (synchronous) to 0% for `p_update ≤ 0.50`. Its macro unit needs the mediator to change in step with the humans.
3. **Veto is robust.** `W_AND_NOT_C` keeps `π_TM` between 76.5% and 95.2% across the whole dial.
4. **Full-CES Φ peaks at intermediate asynchrony.** For AND, MAJ, XOR and veto, `E_π[Φ]` peaks around `p_update = 0.50–0.70` (MAJ 23.28 at 0.70, XOR 19.23 at 0.50) and is lowest at synchronous update for XOR (2.32) and veto (1.23).
5. **Clock-speed mismatch is gate-dependent.** A fast algorithm with slow humans raises `π_TM` for AND (14.0% vs 6.9%) and MAJ (15.0% vs 9.5%). For XOR the reverse holds strongly: fast humans with a slow batch algorithm give 78.2% vs 5.9%. Veto slightly favours fast humans (82.5% vs 69.0%).
6. **Micro structure and macro co-option move differently.** The fast-algorithm regime gives higher Φ for MAJ, XOR and veto, even where it gives lower `π_TM` (XOR, veto).

## PyPhi 2.0 audit

- No crashes, NaNs, or non-unique stationary distributions across 72 cells, nor in probes down to `p_update = 0` and clock ratios with a frozen side (`p = 0`).
- `pyphi.compute` does not exist as a module in this build; SIA is reached through `pyphi.analyze(..., compute="sia")`, which agreed with the `compute="full"` SIA in every probed state.
- Lazy updates add self-dependence. PyPhi correctly rejects the original connectivity matrix ("under-specified ... 0 -> 0"), so self-edges were added. With `validate_connectivity=False`, the omitted self-edges give a **different and sometimes larger** φ_s (for lazy XOR at p=0.2: state (0,1,0) gives 0.047503 without self-edges vs 0.0 with them). The validator's message says omissions would "under-count" φ; here they over-count. This is a documentation/diagnostic wording issue that only appears when validation is disabled, not a wrong default result.
