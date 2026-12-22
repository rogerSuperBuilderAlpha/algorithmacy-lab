# Findings: Algorithmic Personalization vs Broadcast

Wave 149, IIT 4.0 (2026), PyPhi 2.0 `929093f0`, `ε = 0.05`. All numbers come from `results/summary.json`. γ runs over 0.0, 0.33, 0.67, 1.0. Masses are stationary percentages.

## Q1. Echo-chamber fragmentation (`ECHO_PERSONALIZATION`)

Yes. At γ = 1, every gate is 100% in the split state where both echo dyads `{W, S_W}` and `{C, S_C}` are the complexes, and the full 4-node complex has mass 0. The both-echo mass becomes the majority at γ* = 0.33 for `AND`, `OR` and `MAJ`, and at γ* = 0.67 for `LITERACY` and `XOR`.

At γ = 0 the shared broadcast is not a single 4-node complex for every gate: `XOR` has full-4 mass 90.5% and `LITERACY` 59.6%, but `AND`/`OR` have only 0.2% (78.1% no complex) and `MAJ` 4.0%.

| Gate | full4 by γ | both echo dyads by γ | P(W=C) by γ | P(S_W≠S_C) by γ | E_π[Φ] by γ |
|---|---|---|---|---|---|
| LITERACY | 59.6, 57.2, 47.9, 0.0 | 40.4, 42.8, 52.1, 100.0 | 0.7441, 0.7297, 0.6723, 0.5000 | 0.1986, 0.2164, 0.2873, 0.5000 | 3.087, 3.768, 5.665, 7.038 |
| AND | 0.2, 0.6, 1.7, 0.0 | 4.5, 99.4, 98.3, 100.0 | 0.8280, 0.7805, 0.6932, 0.5000 | 0.0950, 0.1537, 0.2615, 0.5000 | 3.547, 3.820, 5.479, 7.038 |
| OR | 0.2, 0.6, 1.7, 0.0 | 4.5, 99.4, 98.3, 100.0 | 0.8280, 0.7805, 0.6932, 0.5000 | 0.0950, 0.1537, 0.2615, 0.5000 | 3.514, 3.820, 5.479, 7.038 |
| XOR | 90.5, 69.4, 10.8, 0.0 | 0.0, 30.6, 89.2, 100.0 | 0.8280, 0.7063, 0.5667, 0.5000 | 0.0950, 0.2452, 0.4177, 0.5000 | 1.597, 1.897, 4.365, 7.038 |
| MAJ | 4.0, 6.0, 9.1, 0.0 | 7.2, 94.0, 90.9, 100.0 | 0.7757, 0.7308, 0.6568, 0.5000 | 0.1597, 0.2151, 0.3064, 0.5000 | 15.533, 7.957, 6.547, 7.038 |

Human alignment falls to 0.5 (chance) at full personalization for every gate and every architecture. Feed divergence rises to 0.5.

## Q2. Cross-surveillance and shared backbone vs echo

| Architecture, γ = 1 | full4 | both echo dyads | E_π[Φ] | α_(S_W+S_C) | P(W=C) |
|---|---:|---:|---:|---:|---:|
| ECHO_PERSONALIZATION (all gates) | 0.0 | 100.0 | 7.0376 | 0.5000 | 0.5000 |
| CROSS_SURVEILLANCE (all gates) | 100.0 | 0.0 | 4.3985 | 0.5000 | 0.5000 |
| SHARED_BACKBONE_WRAPPER (all gates) | 70.6 | 26.8 | 6.0097 | 0.6060 | 0.5000 |

- `CROSS_SURVEILLANCE` never fragments: at γ = 1 the full 4-node complex has mass 100% for every gate. Its both-echo mass is at most 43.2% (`XOR`, γ = 0.67). It reaches full4 = 100% from γ = 0.33 for `LITERACY` and from γ = 0.67 for `AND`, `OR` and `MAJ`.
- `SHARED_BACKBONE_WRAPPER` partly integrates: full4 = 70.6% at γ = 1, with `{S_W, S_C}` as a complex in 2.5% of mass. Its stack share is the highest of the three, 0.6060 at γ = 1 (echo and cross 0.5000).
- Alignment P(W=C) is identical across architectures at the same γ for most gates and always ends at 0.5; personalization type does not change the final alignment.
- E_π[Φ] of the 4-node system rises with echo personalization (to 7.04) even though the 4-node set stops being a complex. Φ here is computed on the 4-node system, not on the complexes.
- Anomaly: `SHARED_BACKBONE_WRAPPER` + `MAJ` gives E_π[Φ] = 286.766 at γ = 0.33 and 160.141 at γ = 0.67. At γ = 0.33 the states (0,0,0,0) and (1,1,1,1), each with π ≈ 0.319, have Φ ≈ 445.69, and the complex there is `{S_W, S_C}`. At γ = 0.67 the same states have Φ ≈ 275.37 and are full 4-node complexes. These are finite values with no error or warning; they are reported as computed.

## Q3. Does personalization ever free humans?

No. Across all 60 systems, `{W, C}` is never a complex (maximum mass 0.0). The complexes that occur are `{W, S_W, S_C, C}`, `{W, S_W}`, `{S_C, C}`, `{S_W, S_C}`, `{S_W}` and `{S_C}`. Echo personalization replaces collective algorithmic capture with dyadic human-AI capture; cross-surveillance and the shared backbone keep or restore the 4-node complex. Every complex that contains a human also contains that human's feed.

## Q4. PyPhi 2.0 audit

- 60 systems: 0 errors, 0 non-finite values, 0 non-legacy warnings. Maximum stationary residual 1.11e-16; every chain has one unit eigenvalue; smallest stationary probability 0.002149.
- `cm = ones(4, 4)` vs minimal `cm` at γ = 1.0: the minimal `cm` differs from the full one in all 15 systems, but no result differs: φ_s, Φ, complexes and shares are identical.
- No new PyPhi bug was found and no reproducer was added.

## All systems

# Wave 149

| Arch | Gate | γ | P(W=C) | P(S_W≠S_C) | φ_s | Φ | full4 | both echo | one echo | {W,C} complex | none | α_W | α_S_W | α_S_C | α_C | α_S_W+S_C |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| ECHO_PERSONALIZATION | LITERACY | 0.0 | 0.7441 | 0.1986 | 0.1765 | 3.0872 | 59.6% | 40.4% | 0.0% | 0.0% | 0.0% | 0.2672 | 0.2328 | 0.2328 | 0.2672 | 0.4655 |
| ECHO_PERSONALIZATION | LITERACY | 0.33 | 0.7297 | 0.2164 | 0.1693 | 3.7680 | 57.2% | 42.8% | 0.0% | 0.0% | 0.0% | 0.2640 | 0.2360 | 0.2360 | 0.2640 | 0.4720 |
| ECHO_PERSONALIZATION | LITERACY | 0.67 | 0.6723 | 0.2873 | 0.0749 | 5.6650 | 47.9% | 52.1% | 0.0% | 0.0% | 0.0% | 0.2570 | 0.2430 | 0.2430 | 0.2570 | 0.4860 |
| ECHO_PERSONALIZATION | LITERACY | 1.0 | 0.5000 | 0.5000 | 0.0000 | 7.0376 | 0.0% | 100.0% | 0.0% | 0.0% | 0.0% | 0.2500 | 0.2500 | 0.2500 | 0.2500 | 0.5000 |
| ECHO_PERSONALIZATION | AND | 0.0 | 0.8280 | 0.0950 | 0.0003 | 3.5474 | 0.2% | 4.5% | 17.2% | 0.0% | 78.1% | 0.2673 | 0.2327 | 0.2327 | 0.2673 | 0.4654 |
| ECHO_PERSONALIZATION | AND | 0.33 | 0.7805 | 0.1537 | 0.0012 | 3.8196 | 0.6% | 99.4% | 0.0% | 0.0% | 0.0% | 0.2632 | 0.2368 | 0.2368 | 0.2632 | 0.4737 |
| ECHO_PERSONALIZATION | AND | 0.67 | 0.6932 | 0.2615 | 0.0043 | 5.4788 | 1.7% | 98.3% | 0.0% | 0.0% | 0.0% | 0.2566 | 0.2434 | 0.2434 | 0.2566 | 0.4869 |
| ECHO_PERSONALIZATION | AND | 1.0 | 0.5000 | 0.5000 | 0.0000 | 7.0376 | 0.0% | 100.0% | 0.0% | 0.0% | 0.0% | 0.2500 | 0.2500 | 0.2500 | 0.2500 | 0.5000 |
| ECHO_PERSONALIZATION | OR | 0.0 | 0.8280 | 0.0950 | 0.0003 | 3.5144 | 0.2% | 4.5% | 17.2% | 0.0% | 78.1% | 0.2673 | 0.2327 | 0.2327 | 0.2673 | 0.4654 |
| ECHO_PERSONALIZATION | OR | 0.33 | 0.7805 | 0.1537 | 0.0012 | 3.8196 | 0.6% | 99.4% | 0.0% | 0.0% | 0.0% | 0.2632 | 0.2368 | 0.2368 | 0.2632 | 0.4737 |
| ECHO_PERSONALIZATION | OR | 0.67 | 0.6932 | 0.2615 | 0.0043 | 5.4788 | 1.7% | 98.3% | 0.0% | 0.0% | 0.0% | 0.2566 | 0.2434 | 0.2434 | 0.2566 | 0.4869 |
| ECHO_PERSONALIZATION | OR | 1.0 | 0.5000 | 0.5000 | 0.0000 | 7.0376 | 0.0% | 100.0% | 0.0% | 0.0% | 0.0% | 0.2500 | 0.2500 | 0.2500 | 0.2500 | 0.5000 |
| ECHO_PERSONALIZATION | XOR | 0.0 | 0.8280 | 0.0950 | 0.2679 | 1.5973 | 90.5% | 0.0% | 0.0% | 0.0% | 9.5% | 0.2478 | 0.2522 | 0.2522 | 0.2478 | 0.5044 |
| ECHO_PERSONALIZATION | XOR | 0.33 | 0.7063 | 0.2452 | 0.2421 | 1.8968 | 69.4% | 30.6% | 0.0% | 0.0% | 0.0% | 0.2408 | 0.2592 | 0.2592 | 0.2408 | 0.5184 |
| ECHO_PERSONALIZATION | XOR | 0.67 | 0.5667 | 0.4177 | 0.0319 | 4.3651 | 10.8% | 89.2% | 0.0% | 0.0% | 0.0% | 0.2449 | 0.2551 | 0.2551 | 0.2449 | 0.5102 |
| ECHO_PERSONALIZATION | XOR | 1.0 | 0.5000 | 0.5000 | 0.0000 | 7.0376 | 0.0% | 100.0% | 0.0% | 0.0% | 0.0% | 0.2500 | 0.2500 | 0.2500 | 0.2500 | 0.5000 |
| ECHO_PERSONALIZATION | MAJ | 0.0 | 0.7757 | 0.1597 | 0.0072 | 15.5330 | 4.0% | 7.2% | 8.0% | 0.0% | 65.6% | 0.2315 | 0.2685 | 0.2685 | 0.2315 | 0.5370 |
| ECHO_PERSONALIZATION | MAJ | 0.33 | 0.7308 | 0.2151 | 0.0148 | 7.9567 | 6.0% | 94.0% | 0.0% | 0.0% | 0.0% | 0.2366 | 0.2634 | 0.2634 | 0.2366 | 0.5267 |
| ECHO_PERSONALIZATION | MAJ | 0.67 | 0.6568 | 0.3064 | 0.0257 | 6.5469 | 9.1% | 90.9% | 0.0% | 0.0% | 0.0% | 0.2426 | 0.2574 | 0.2574 | 0.2426 | 0.5148 |
| ECHO_PERSONALIZATION | MAJ | 1.0 | 0.5000 | 0.5000 | 0.0000 | 7.0376 | 0.0% | 100.0% | 0.0% | 0.0% | 0.0% | 0.2500 | 0.2500 | 0.2500 | 0.2500 | 0.5000 |
| CROSS_SURVEILLANCE | LITERACY | 0.0 | 0.7441 | 0.1986 | 0.1765 | 3.0872 | 59.6% | 40.4% | 0.0% | 0.0% | 0.0% | 0.2672 | 0.2328 | 0.2328 | 0.2672 | 0.4655 |
| CROSS_SURVEILLANCE | LITERACY | 0.33 | 0.7297 | 0.2164 | 0.2930 | 3.1101 | 100.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.2640 | 0.2360 | 0.2360 | 0.2640 | 0.4720 |
| CROSS_SURVEILLANCE | LITERACY | 0.67 | 0.6723 | 0.2873 | 0.3758 | 3.8132 | 100.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.2570 | 0.2430 | 0.2430 | 0.2570 | 0.4860 |
| CROSS_SURVEILLANCE | LITERACY | 1.0 | 0.5000 | 0.5000 | 0.2960 | 4.3985 | 100.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.2500 | 0.2500 | 0.2500 | 0.2500 | 0.5000 |
| CROSS_SURVEILLANCE | AND | 0.0 | 0.8280 | 0.0950 | 0.0003 | 3.5474 | 0.2% | 4.5% | 17.2% | 0.0% | 78.1% | 0.2673 | 0.2327 | 0.2327 | 0.2673 | 0.4654 |
| CROSS_SURVEILLANCE | AND | 0.33 | 0.7805 | 0.1537 | 0.1242 | 3.4066 | 66.1% | 1.2% | 21.9% | 0.0% | 10.8% | 0.2632 | 0.2368 | 0.2368 | 0.2632 | 0.4737 |
| CROSS_SURVEILLANCE | AND | 0.67 | 0.6932 | 0.2615 | 0.3468 | 3.7002 | 100.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.2566 | 0.2434 | 0.2434 | 0.2566 | 0.4869 |
| CROSS_SURVEILLANCE | AND | 1.0 | 0.5000 | 0.5000 | 0.2960 | 4.3985 | 100.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.2500 | 0.2500 | 0.2500 | 0.2500 | 0.5000 |
| CROSS_SURVEILLANCE | OR | 0.0 | 0.8280 | 0.0950 | 0.0003 | 3.5144 | 0.2% | 4.5% | 17.2% | 0.0% | 78.1% | 0.2673 | 0.2327 | 0.2327 | 0.2673 | 0.4654 |
| CROSS_SURVEILLANCE | OR | 0.33 | 0.7805 | 0.1537 | 0.1242 | 3.4066 | 66.1% | 1.2% | 21.9% | 0.0% | 10.8% | 0.2632 | 0.2368 | 0.2368 | 0.2632 | 0.4737 |
| CROSS_SURVEILLANCE | OR | 0.67 | 0.6932 | 0.2615 | 0.3468 | 3.7002 | 100.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.2566 | 0.2434 | 0.2434 | 0.2566 | 0.4869 |
| CROSS_SURVEILLANCE | OR | 1.0 | 0.5000 | 0.5000 | 0.2960 | 4.3985 | 100.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.2500 | 0.2500 | 0.2500 | 0.2500 | 0.5000 |
| CROSS_SURVEILLANCE | XOR | 0.0 | 0.8280 | 0.0950 | 0.2679 | 1.5973 | 90.5% | 0.0% | 0.0% | 0.0% | 9.5% | 0.2478 | 0.2522 | 0.2522 | 0.2478 | 0.5044 |
| CROSS_SURVEILLANCE | XOR | 0.33 | 0.7063 | 0.2452 | 0.1780 | 1.6027 | 69.4% | 30.6% | 0.0% | 0.0% | 0.0% | 0.2408 | 0.2592 | 0.2592 | 0.2408 | 0.5184 |
| CROSS_SURVEILLANCE | XOR | 0.67 | 0.5667 | 0.4177 | 0.1482 | 2.8095 | 56.8% | 43.2% | 0.0% | 0.0% | 0.0% | 0.2449 | 0.2551 | 0.2551 | 0.2449 | 0.5102 |
| CROSS_SURVEILLANCE | XOR | 1.0 | 0.5000 | 0.5000 | 0.2960 | 4.3985 | 100.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.2500 | 0.2500 | 0.2500 | 0.2500 | 0.5000 |
| CROSS_SURVEILLANCE | MAJ | 0.0 | 0.7757 | 0.1597 | 0.0072 | 15.5330 | 4.0% | 7.2% | 8.0% | 0.0% | 65.6% | 0.2315 | 0.2685 | 0.2685 | 0.2315 | 0.5370 |
| CROSS_SURVEILLANCE | MAJ | 0.33 | 0.7645 | 0.1735 | 0.1289 | 7.7987 | 64.5% | 0.0% | 11.9% | 0.0% | 0.0% | 0.2388 | 0.2612 | 0.2612 | 0.2388 | 0.5225 |
| CROSS_SURVEILLANCE | MAJ | 0.67 | 0.6857 | 0.2708 | 0.3135 | 5.2605 | 100.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.2440 | 0.2560 | 0.2560 | 0.2440 | 0.5120 |
| CROSS_SURVEILLANCE | MAJ | 1.0 | 0.5000 | 0.5000 | 0.2960 | 4.3985 | 100.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.2500 | 0.2500 | 0.2500 | 0.2500 | 0.5000 |
| SHARED_BACKBONE_WRAPPER | LITERACY | 0.0 | 0.7441 | 0.1986 | 0.1765 | 3.0872 | 59.6% | 40.4% | 0.0% | 0.0% | 0.0% | 0.2672 | 0.2328 | 0.2328 | 0.2672 | 0.4655 |
| SHARED_BACKBONE_WRAPPER | LITERACY | 0.33 | 0.6841 | 0.2727 | 0.1377 | 4.8843 | 40.6% | 59.4% | 0.0% | 0.0% | 0.0% | 0.2459 | 0.2541 | 0.2541 | 0.2459 | 0.5082 |
| SHARED_BACKBONE_WRAPPER | LITERACY | 0.67 | 0.6420 | 0.3247 | 0.1466 | 5.1375 | 44.0% | 41.6% | 0.0% | 0.0% | 0.0% | 0.2242 | 0.2758 | 0.2758 | 0.2242 | 0.5515 |
| SHARED_BACKBONE_WRAPPER | LITERACY | 1.0 | 0.5000 | 0.5000 | 0.2090 | 6.0097 | 70.6% | 26.8% | 0.0% | 0.0% | 0.0% | 0.1970 | 0.3030 | 0.3030 | 0.1970 | 0.6060 |
| SHARED_BACKBONE_WRAPPER | AND | 0.0 | 0.8280 | 0.0950 | 0.0003 | 3.5474 | 0.2% | 4.5% | 17.2% | 0.0% | 78.1% | 0.2673 | 0.2327 | 0.2327 | 0.2673 | 0.4654 |
| SHARED_BACKBONE_WRAPPER | AND | 0.33 | 0.7786 | 0.1560 | 0.0523 | 4.8712 | 1.1% | 76.8% | 22.1% | 0.0% | 0.0% | 0.2413 | 0.2587 | 0.2587 | 0.2413 | 0.5173 |
| SHARED_BACKBONE_WRAPPER | AND | 0.67 | 0.6933 | 0.2614 | 0.1047 | 4.6610 | 53.3% | 46.7% | 0.0% | 0.0% | 0.0% | 0.2191 | 0.2809 | 0.2809 | 0.2191 | 0.5618 |
| SHARED_BACKBONE_WRAPPER | AND | 1.0 | 0.5000 | 0.5000 | 0.2090 | 6.0097 | 70.6% | 26.8% | 0.0% | 0.0% | 0.0% | 0.1970 | 0.3030 | 0.3030 | 0.1970 | 0.6060 |
| SHARED_BACKBONE_WRAPPER | OR | 0.0 | 0.8280 | 0.0950 | 0.0003 | 3.5144 | 0.2% | 4.5% | 17.2% | 0.0% | 78.1% | 0.2673 | 0.2327 | 0.2327 | 0.2673 | 0.4654 |
| SHARED_BACKBONE_WRAPPER | OR | 0.33 | 0.7786 | 0.1560 | 0.0523 | 4.8712 | 1.1% | 76.8% | 22.1% | 0.0% | 0.0% | 0.2413 | 0.2587 | 0.2587 | 0.2413 | 0.5173 |
| SHARED_BACKBONE_WRAPPER | OR | 0.67 | 0.6933 | 0.2614 | 0.1047 | 4.6610 | 53.3% | 46.7% | 0.0% | 0.0% | 0.0% | 0.2191 | 0.2809 | 0.2809 | 0.2191 | 0.5618 |
| SHARED_BACKBONE_WRAPPER | OR | 1.0 | 0.5000 | 0.5000 | 0.2090 | 6.0097 | 70.6% | 26.8% | 0.0% | 0.0% | 0.0% | 0.1970 | 0.3030 | 0.3030 | 0.1970 | 0.6060 |
| SHARED_BACKBONE_WRAPPER | XOR | 0.0 | 0.8280 | 0.0950 | 0.2679 | 1.5973 | 90.5% | 0.0% | 0.0% | 0.0% | 9.5% | 0.2478 | 0.2522 | 0.2522 | 0.2478 | 0.5044 |
| SHARED_BACKBONE_WRAPPER | XOR | 0.33 | 0.6919 | 0.2631 | 0.2487 | 1.6373 | 73.7% | 26.3% | 0.0% | 0.0% | 0.0% | 0.2300 | 0.2700 | 0.2700 | 0.2300 | 0.5401 |
| SHARED_BACKBONE_WRAPPER | XOR | 0.67 | 0.5665 | 0.4179 | 0.0602 | 2.9650 | 20.2% | 22.8% | 13.9% | 0.0% | 0.0% | 0.2120 | 0.2880 | 0.2880 | 0.2120 | 0.5760 |
| SHARED_BACKBONE_WRAPPER | XOR | 1.0 | 0.5000 | 0.5000 | 0.2090 | 6.0097 | 70.6% | 26.8% | 0.0% | 0.0% | 0.0% | 0.1970 | 0.3030 | 0.3030 | 0.1970 | 0.6060 |
| SHARED_BACKBONE_WRAPPER | MAJ | 0.0 | 0.7757 | 0.1597 | 0.0072 | 15.5330 | 4.0% | 7.2% | 8.0% | 0.0% | 65.6% | 0.2315 | 0.2685 | 0.2685 | 0.2315 | 0.5370 |
| SHARED_BACKBONE_WRAPPER | MAJ | 0.33 | 0.7635 | 0.1746 | 0.0593 | 286.7664 | 2.3% | 14.8% | 16.4% | 0.0% | 0.0% | 0.2185 | 0.2815 | 0.2815 | 0.2185 | 0.5631 |
| SHARED_BACKBONE_WRAPPER | MAJ | 0.67 | 0.7174 | 0.2316 | 0.1089 | 160.1405 | 57.3% | 42.7% | 0.0% | 0.0% | 0.0% | 0.2093 | 0.2907 | 0.2907 | 0.2093 | 0.5813 |
| SHARED_BACKBONE_WRAPPER | MAJ | 1.0 | 0.5000 | 0.5000 | 0.2090 | 6.0097 | 70.6% | 26.8% | 0.0% | 0.0% | 0.0% | 0.1970 | 0.3030 | 0.3030 | 0.1970 | 0.6060 |
