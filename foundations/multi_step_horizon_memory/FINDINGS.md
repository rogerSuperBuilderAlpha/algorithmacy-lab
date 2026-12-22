# Findings: Temporal Coarse-Graining T^k in Algorithmic Triads

Wave 131, IIT 4.0 (2026), PyPhi 2.0 `929093f0`, `eps = 0.05`. All numbers come from `results/summary.json`. TM s/l are strict and lenient `TRUE_MACRO` stationary mass in percent. `n/a` causal shares mean `actual.account` found no causal links (the k-step marginal TPM is constant).

## Takeaways

1. **Temporal causal emergence appears only in `MAJ` and `NAND`.**
   - `MAJ`: `E_π[Φ]` rises from 13.6016 at k = 1 to 16.4219 at k = 2; `E_π[φ_s]` rises from 0.0555 at k = 1 to 0.0959 at k = 3 and 0.0818 at k = 5.
   - `NAND`: `E_π[Φ]` rises from 3.4148 at k = 1 to 3.8176 at k = 2; `E_π[φ_s]` rises from 0.0486 at k = 1 to 0.1461 at k = 3 and 0.0966 at k = 5.
   - For `ORACY`, `LITERACY`, `AND`, `OR`, `XOR`, and `W_AND_NOT_C`, both `φ_s` and `Φ` peak at k = 1.
2. **Mediator triads alternate between even and odd horizons.** For `AND`, `OR`, `XOR`, `MAJ`, and `NAND`, `E_π[φ_s] = 0` at every even k (2, 4, 8). At odd k ≥ 3, `φ_s` is positive for `AND`/`OR` (0.0121, 0.0122), `MAJ` (0.0959, 0.0818), and `NAND` (0.1461, 0.0966). The connectivity alternates too: at odd k the mediator topology (`W→S`, `C→S`, `S→W`, `S→C`) returns, while at even k the humans couple directly to each other.
3. **`XOR` and `W_AND_NOT_C` collapse from k = 3 on.** Their k-step marginal TPM is constant, so `Φ = 0`, `EI = 0`, `cm` is all zeros, and `actual.account` finds no links. `XOR` keeps `TRUE_MACRO` at 82.8% at k = 2 before collapsing.
4. **`ORACY` does not show even/odd revival in stationary observables.** `P_π(W=C) = 0.5000` at every k, `φ_s = 0`, and `TRUE_MACRO = 0`. The even/odd alternation shows up in the connectivity (odd k: `W` and `C` swap; even k: each copies itself) and in `Δφ_s` (0.1480, 0.1440, 0.4201, 0.2722, 0.6611, 0.3694). `Φ` decays monotonically: 5.2782, 4.6480, 4.0974, 3.6159, 3.1944, 2.2165. `T^k` stays conditionally independent for `ORACY` at every k (`D_CI = 0`).
5. **`TRUE_MACRO` co-option mostly vanishes at longer horizons, with exceptions.**
   - `XOR`: 90.5% → 82.8% → 0 from k = 3.
   - `W_AND_NOT_C`: 95.2% → 0 from k = 2.
   - `AND`/`OR`: 16.4% at k = 1, 0 at even k, 15.9% at k = 3, 21.4% at k = 5 (above the k = 1 value), 0 at k = 8.
   - `LITERACY`: 0 except 17.7% at k = 5, with dominant macro partition `((0, 2),)` (the `W`–`C` pair).
   - `MAJ`: 9.5% → 15.9% at k = 2, then 0. `NAND`: 32.1% → 0 → 11.7% → 0 → 18.6% → 0.
6. **EI falls with k and disagrees with IIT about where the peak is.** `EI(T^k)` decreases monotonically with k for every triad. For example, `MAJ` goes 1.4583, 1.1268, 0.9187, 0.7541, 0.6317, 0.3834, even though its `Φ` peaks at k = 2. The factorized `EI(M^(k))` is at least `EI(T^k)` for k > 1 in the non-CI cases, for example `MAJ` k = 8: 0.5386 vs 0.3834.
7. **`D_CI(k)` grows with k except where the dynamics collapse.** It is 0 at k = 1 for all triads and 0 for `ORACY` throughout. It reaches 0.11156 for `NAND` and 0.09804 for `MAJ` at k = 8. For `XOR` it levels off at 0.06068 from k = 3, and for `W_AND_NOT_C` at 0.03982.
8. **Stationary check.** `π` of `T^k` matches `π` of `T` to at most 3.14e-10. The stationary distribution of the factorized dynamics of `M^(k)` differs from `π` of `T` by up to 0.169 (`NAND`, k = 4), because marginalizing breaks the correlations between nodes. The IIT expectations are weighted by the stationary distribution of the substrate being analyzed, `M^(k)`.

## All systems

| Triad | k | φ_s | Φ | Δφ_s | TM s | TM l | CG* | W | S | C | P(W=C) | D_CI | EI(T^k) | EI(M^k) | nonCI max |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ORACY | 1 | 0.0000 | 5.2782 | 0.1480 | 0.0 | 0.0 | None | 0.3333 | 0.3333 | 0.3333 | 0.5000 | 0.00000 | 2.1408 | 2.1408 | 0.0000 |
| ORACY | 2 | 0.0000 | 4.6480 | 0.1440 | 0.0 | 0.0 | None | 0.3333 | 0.3333 | 0.3333 | 0.5000 | 0.00000 | 1.6412 | 1.6412 | 0.0000 |
| ORACY | 3 | 0.0000 | 4.0974 | 0.4201 | 0.0 | 0.0 | None | 0.3333 | 0.3333 | 0.3333 | 0.5000 | 0.00000 | 1.2830 | 1.2830 | 0.0000 |
| ORACY | 4 | 0.0000 | 3.6159 | 0.2722 | 0.0 | 0.0 | None | 0.3333 | 0.3333 | 0.3333 | 0.5000 | -0.00000 | 1.0136 | 1.0136 | 0.0000 |
| ORACY | 5 | 0.0000 | 3.1944 | 0.6611 | 0.0 | 0.0 | None | 0.3333 | 0.3333 | 0.3333 | 0.5000 | -0.00000 | 0.8060 | 0.8060 | 0.0000 |
| ORACY | 8 | 0.0000 | 2.2165 | 0.3694 | 0.0 | 0.0 | None | 0.3333 | 0.3333 | 0.3333 | 0.5000 | 0.00000 | 0.4144 | 0.4144 | 0.0000 |
| LITERACY | 1 | 0.0000 | 4.5863 | 0.1110 | 0.0 | 0.0 | None | 0.2474 | 0.5052 | 0.2474 | 0.7381 | 0.00000 | 1.5087 | 1.5087 | 0.0000 |
| LITERACY | 2 | 0.0000 | 3.0303 | 0.1451 | 0.0 | 0.0 | None | 0.2412 | 0.5176 | 0.2412 | 0.7413 | 0.00506 | 1.1385 | 1.1625 | 0.0663 |
| LITERACY | 3 | 0.0000 | 2.4656 | 0.3053 | 0.0 | 0.0 | None | 0.2370 | 0.5260 | 0.2370 | 0.7394 | 0.01033 | 0.8857 | 0.9262 | 0.1078 |
| LITERACY | 4 | 0.0000 | 2.0778 | 0.2751 | 0.0 | 0.0 | None | 0.2336 | 0.5328 | 0.2336 | 0.7354 | 0.01505 | 0.6981 | 0.7501 | 0.1323 |
| LITERACY | 5 | 0.0000 | 1.7712 | 0.3417 | 17.7 | 17.7 | ((0, 2),) | 0.2308 | 0.5385 | 0.2308 | 0.7306 | 0.01926 | 0.5548 | 0.6132 | 0.1453 |
| LITERACY | 8 | 0.0000 | 1.0791 | 0.3694 | 0.0 | 0.0 | None | 0.2241 | 0.5518 | 0.2241 | 0.7153 | 0.02943 | 0.2866 | 0.3433 | 0.1620 |
| AND | 1 | 0.0148 | 4.1230 | 0.0790 | 16.4 | 34.5 | ((0, 1, 2),) | 0.2735 | 0.4531 | 0.2735 | 0.9050 | 0.00000 | 1.4423 | 1.4423 | 0.0000 |
| AND | 2 | 0.0000 | 2.6398 | 0.0936 | 0.0 | 0.0 | None | 0.3034 | 0.3933 | 0.3034 | 0.8280 | 0.01879 | 1.0585 | 1.1647 | 0.0365 |
| AND | 3 | 0.0121 | 2.4080 | 0.0822 | 15.9 | 27.2 | ((1, 2),) | 0.2766 | 0.4467 | 0.2766 | 0.8028 | 0.03138 | 0.8430 | 0.9938 | 0.0873 |
| AND | 4 | 0.0000 | 1.8682 | 0.1679 | 0.0 | 0.0 | None | 0.3059 | 0.3883 | 0.3059 | 0.7641 | 0.04989 | 0.6600 | 0.7837 | 0.1074 |
| AND | 5 | 0.0122 | 1.7090 | 0.1211 | 21.4 | 30.9 | ((0, 1),) | 0.2794 | 0.4412 | 0.2794 | 0.7338 | 0.05920 | 0.5356 | 0.6816 | 0.1323 |
| AND | 8 | 0.0000 | 1.0846 | 0.2780 | 0.0 | 0.0 | None | 0.3147 | 0.3706 | 0.3147 | 0.6833 | 0.08727 | 0.2788 | 0.3564 | 0.1586 |
| OR | 1 | 0.0148 | 4.0526 | 0.0790 | 16.4 | 34.5 | ((0, 1, 2),) | 0.2735 | 0.4531 | 0.2735 | 0.9050 | 0.00000 | 1.4423 | 1.4423 | 0.0000 |
| OR | 2 | 0.0000 | 2.5791 | 0.0936 | 0.0 | 0.0 | None | 0.3034 | 0.3933 | 0.3034 | 0.8280 | 0.01879 | 1.0585 | 1.1647 | 0.0365 |
| OR | 3 | 0.0121 | 2.4080 | 0.0822 | 15.9 | 27.2 | ((1, 2),) | 0.2766 | 0.4467 | 0.2766 | 0.8028 | 0.03138 | 0.8430 | 0.9938 | 0.0873 |
| OR | 4 | 0.0000 | 1.8682 | 0.1679 | 0.0 | 0.0 | None | 0.3059 | 0.3883 | 0.3059 | 0.7641 | 0.04989 | 0.6600 | 0.7837 | 0.1074 |
| OR | 5 | 0.0122 | 1.7090 | 0.1211 | 21.4 | 30.9 | ((0, 1),) | 0.2794 | 0.4412 | 0.2794 | 0.7338 | 0.05920 | 0.5356 | 0.6816 | 0.1323 |
| OR | 8 | 0.0000 | 1.0846 | 0.2780 | 0.0 | 0.0 | None | 0.3147 | 0.3706 | 0.3147 | 0.6833 | 0.08727 | 0.2788 | 0.3564 | 0.1586 |
| XOR | 1 | 0.2009 | 2.3227 | 0.1508 | 90.5 | 90.5 | ((0, 1, 2),) | 0.2530 | 0.4941 | 0.2530 | 0.9050 | 0.00000 | 1.5938 | 1.5938 | 0.0000 |
| XOR | 2 | 0.0000 | 1.3184 | 0.2623 | 82.8 | 82.8 | ((0, 2),) | 0.5000 | 0.0000 | 0.5000 | 0.8280 | 0.01879 | 0.6363 | 0.7563 | 0.0333 |
| XOR | 3 | 0.0000 | 0.0000 | 0.0000 | 0.0 | 0.0 | None | n/a | n/a | n/a | 0.7152 | 0.06068 | 0.0000 | 0.0000 | 0.0820 |
| XOR | 4 | 0.0000 | 0.0000 | 0.0000 | 0.0 | 0.0 | None | n/a | n/a | n/a | 0.7152 | 0.06068 | 0.0000 | 0.0000 | 0.0820 |
| XOR | 5 | 0.0000 | 0.0000 | 0.0000 | 0.0 | 0.0 | None | n/a | n/a | n/a | 0.7152 | 0.06068 | 0.0000 | 0.0000 | 0.0820 |
| XOR | 8 | 0.0000 | 0.0000 | 0.0000 | 0.0 | 0.0 | None | n/a | n/a | n/a | 0.7152 | 0.06068 | 0.0000 | 0.0000 | 0.0820 |
| MAJ | 1 | 0.0555 | 13.6016 | 0.0309 | 9.5 | 9.5 | ((0,), (1, 2)) | 0.2537 | 0.4925 | 0.2537 | 0.9050 | 0.00000 | 1.4583 | 1.4583 | 0.0000 |
| MAJ | 2 | 0.0000 | 16.4219 | 0.1178 | 15.9 | 15.9 | ((0, 2),) | 0.3044 | 0.3912 | 0.3044 | 0.8280 | 0.01902 | 1.1268 | 1.2412 | 0.0400 |
| MAJ | 3 | 0.0959 | 10.0958 | 0.0615 | 0.0 | 0.0 | None | 0.2575 | 0.4850 | 0.2575 | 0.8012 | 0.03201 | 0.9187 | 1.0590 | 0.0899 |
| MAJ | 4 | 0.0000 | 12.1864 | 0.2326 | 0.0 | 0.0 | None | 0.3001 | 0.3997 | 0.3001 | 0.7490 | 0.05178 | 0.7541 | 0.9115 | 0.1068 |
| MAJ | 5 | 0.0818 | 6.1478 | 0.1060 | 0.0 | 0.0 | None | 0.2612 | 0.4777 | 0.2612 | 0.7276 | 0.06250 | 0.6317 | 0.7967 | 0.1378 |
| MAJ | 8 | 0.0000 | 6.5388 | 0.3135 | 0.0 | 0.0 | None | 0.2941 | 0.4117 | 0.2941 | 0.6462 | 0.09804 | 0.3834 | 0.5386 | 0.1682 |
| W_AND_NOT_C | 1 | 0.0000 | 1.2330 | 0.2284 | 95.2 | 95.2 | ((0, 1), (2,)) | 0.2827 | 0.4869 | 0.2304 | 0.9050 | 0.00000 | 1.4423 | 1.4423 | 0.0000 |
| W_AND_NOT_C | 2 | 0.0000 | 0.3780 | 0.1273 | 0.0 | 0.0 | None | 0.5747 | 0.0000 | 0.4253 | 0.8280 | 0.01879 | 0.5008 | 0.6070 | 0.0349 |
| W_AND_NOT_C | 3 | 0.0000 | 0.0000 | 0.0000 | 0.0 | 0.0 | None | n/a | n/a | n/a | 0.7687 | 0.03982 | 0.0000 | 0.0000 | 0.0618 |
| W_AND_NOT_C | 4 | 0.0000 | 0.0000 | 0.0000 | 0.0 | 0.0 | None | n/a | n/a | n/a | 0.7687 | 0.03982 | 0.0000 | 0.0000 | 0.0618 |
| W_AND_NOT_C | 5 | 0.0000 | 0.0000 | 0.0000 | 0.0 | 0.0 | None | n/a | n/a | n/a | 0.7687 | 0.03982 | 0.0000 | 0.0000 | 0.0618 |
| W_AND_NOT_C | 8 | 0.0000 | 0.0000 | 0.0000 | 0.0 | 0.0 | None | n/a | n/a | n/a | 0.7687 | 0.03982 | 0.0000 | 0.0000 | 0.0618 |
| NAND | 1 | 0.0486 | 3.4148 | 0.1090 | 32.1 | 56.9 | ((0, 1, 2),) | 0.2749 | 0.4502 | 0.2749 | 0.9050 | 0.00000 | 1.4423 | 1.4423 | 0.0000 |
| NAND | 2 | 0.0000 | 3.8176 | 0.1580 | 0.0 | 0.0 | None | 0.3719 | 0.2563 | 0.3719 | 0.8280 | 0.01879 | 1.0585 | 1.1647 | 0.0365 |
| NAND | 3 | 0.1461 | 2.2463 | 0.1194 | 11.7 | 33.6 | ((0,), (1, 2)) | 0.2750 | 0.4500 | 0.2750 | 0.7696 | 0.04179 | 0.8222 | 0.9731 | 0.0873 |
| NAND | 4 | 0.0000 | 2.6627 | 0.2604 | 0.0 | 0.0 | None | 0.3274 | 0.3451 | 0.3274 | 0.6829 | 0.06102 | 0.6280 | 0.7637 | 0.0992 |
| NAND | 5 | 0.0966 | 1.6283 | 0.1286 | 18.6 | 40.9 | ((0, 1), (2,)) | 0.2762 | 0.4476 | 0.2762 | 0.6757 | 0.07716 | 0.5079 | 0.6536 | 0.0961 |
| NAND | 8 | 0.0000 | 1.6656 | 0.3984 | 0.0 | 0.0 | None | 0.3382 | 0.3235 | 0.3382 | 0.5772 | 0.11156 | 0.2541 | 0.3315 | 0.1232 |

## PyPhi 2.0 audit

- 0 exceptions and 0 non-finite values across the 48 systems.
- `Substrate(T^k)` with the non-CI state-by-state matrix, 40 systems with k > 1:
  - 5 systems (`ORACY`, where `T^k` is conditionally independent) were accepted by default.
  - 35 systems were rejected by default with `ConditionallyDependentError`.
  - With `validate_conditional_independence=False`, all 40 were accepted, stored as a `FactoredTPM`, and produced no warning. The state-(0,0,0) `φ_s` then equals the value from the marginal `M^(k)`, so the correlations are dropped silently.
- This is the known Wave 100 issue (`repros/repro_wave100_timescale_sbs_ci_mismatch.py`), not a new bug, so no new reproducer was written.
- One implementation pitfall, not a PyPhi bug: `convert.state_by_state2state_by_node` returns a multidimensional array in Fortran memory order. A plain `reshape(8, 3)` scrambles `ORACY`, `LITERACY`, and `W_AND_NOT_C`. The first run showed this as `D_CI(1) = 0.44` for `ORACY`; reshaping with `order="F"` fixes it.
