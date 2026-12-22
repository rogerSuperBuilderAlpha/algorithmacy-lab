# Findings: Multi-Human Single-Algorithm Hub Scaling (n = 3..6, IIT 4.0 2026)

- **PyPhi:** `wmayner/pyphi` `main` `929093f0d152741ae2c10ad6af809eaf34753a51`; formalism `IIT_4_0_2026`; epsilon = 0.05.
- **Pure star:** each human H_i copies S; hub S aggregates H_1..H_k with AND, OR, MAJ, XOR or QUORUM_2. n = k + 1 in {3, 4, 5, 6}.
- **MAJ threshold:** sum >= ceil(k/2), ties to 1: k = 2 -> >= 1 (equals OR); k = 3 -> >= 2 (equals QUORUM_2); k = 4 -> >= 2 (equals QUORUM_2); k = 5 -> >= 3. QUORUM_2 equals AND for k = 2.
- **Star + peer ring:** each human's pre-noise probability of 1 is 0.5*S + 0.5*H_(i+1 mod k), then epsilon noise. n in {3, 4, 5}.
- **Complexes:** `sub.complexes(state, formalism="IIT_4_0_2026")`; complexes with phi > 1e-12; largest complex size = max size among them. tri / dyad / empty = pi-mass where the largest complex has size 3 / 2 / 0.
- **Full CES:** exact over all states for n in {3, 4} and pure-star n = 5. For n = 6 and ring n = 5, full CES was computed only on the top-8 stationary states because relation counts explode (up to 2,147,483,648 relations in one n = 6 AND state); those Phi values are sampled, not exact stationary averages.

## Results (35 systems)

| Topology | n | Rule | E_pi[phi_s full] | E_pi[phi top complex] | E_pi[largest size] | full-n complex | tri | dyad | empty | S in complex | Phi |
|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| star | 3 | AND | 0.01482 | 0.02874 | 0.396 | 6.9% | 6.9% | 9.5% | 83.6% | 16.4% | 4.1230 |
| star | 3 | OR | 0.01482 | 0.02874 | 0.396 | 6.9% | 6.9% | 9.5% | 83.6% | 16.4% | 4.0526 |
| star | 3 | MAJ | 0.01482 | 0.02874 | 0.396 | 6.9% | 6.9% | 9.5% | 83.6% | 16.4% | 4.0526 |
| star | 3 | XOR | 0.20091 | 0.20091 | 2.715 | 90.5% | 90.5% | 0.0% | 9.5% | 90.5% | 2.3227 |
| star | 3 | QUORUM_2 | 0.01482 | 0.02874 | 0.396 | 6.9% | 6.9% | 9.5% | 83.6% | 16.4% | 4.1230 |
| star | 4 | AND | 0.01222 | 0.01485 | 0.236 | 4.1% | 0.0% | 3.5% | 92.3% | 7.7% | 10.1930 |
| star | 4 | OR | 0.01222 | 0.01485 | 0.236 | 4.1% | 0.0% | 3.5% | 92.3% | 7.7% | 10.1930 |
| star | 4 | MAJ | 0.00000 | 0.01130 | 0.427 | 0.0% | 14.2% | 0.0% | 85.8% | 14.2% | 23.3485 |
| star | 4 | XOR | 0.18856 | 0.18856 | 3.430 | 85.8% | 0.0% | 0.0% | 14.2% | 85.8% | 1.9360 |
| star | 4 | QUORUM_2 | 0.00000 | 0.01130 | 0.427 | 0.0% | 14.2% | 0.0% | 85.8% | 14.2% | 23.3485 |
| star | 5 | AND | 0.01057 | 0.01211 | 0.208 | 2.9% | 0.0% | 3.3% | 93.9% | 6.1% | 591.9493 |
| star | 5 | OR | 0.01057 | 0.01211 | 0.208 | 2.9% | 0.0% | 3.3% | 93.9% | 6.1% | 591.9437 |
| star | 5 | MAJ | 0.00000 | 0.00279 | 0.178 | 0.0% | 1.4% | 0.0% | 95.2% | 4.8% | 1883.9197 |
| star | 5 | XOR | 0.08957 | 0.08957 | 4.073 | 81.5% | 0.0% | 0.0% | 18.5% | 81.5% | 1.4953 |
| star | 5 | QUORUM_2 | 0.00000 | 0.00279 | 0.178 | 0.0% | 1.4% | 0.0% | 95.2% | 4.8% | 1883.9197 |
| star | 6 | AND | 0.00932 | 0.01045 | 0.193 | 2.1% | 0.0% | 3.4% | 94.5% | 5.5% | sampled 1.304e+07 (8 states, 89.5% mass) |
| star | 6 | OR | 0.00932 | 0.01045 | 0.193 | 2.1% | 0.0% | 3.4% | 94.5% | 5.5% | sampled 1.304e+07 (8 states, 89.5% mass) |
| star | 6 | MAJ | 0.00000 | 0.00025 | 0.090 | 0.0% | 0.0% | 0.0% | 97.7% | 2.3% | sampled 5.51e+06 (8 states, 81.5% mass) |
| star | 6 | XOR | 0.04254 | 0.04254 | 4.643 | 77.4% | 0.0% | 0.0% | 22.6% | 77.4% | sampled 1.781 (8 states, 81.5% mass) |
| star | 6 | QUORUM_2 | 0.00000 | 0.00218 | 0.205 | 0.0% | 1.0% | 0.0% | 95.5% | 4.5% | sampled 8.385e+07 (8 states, 82.9% mass) |
| ring | 3 | AND | 0.11991 | 0.18534 | 2.714 | 71.4% | 71.4% | 28.6% | 0.0% | 71.4% | 5.7328 |
| ring | 3 | OR | 0.11991 | 0.18534 | 2.714 | 71.4% | 71.4% | 28.6% | 0.0% | 71.4% | 5.6505 |
| ring | 3 | MAJ | 0.11991 | 0.18534 | 2.714 | 71.4% | 71.4% | 28.6% | 0.0% | 71.4% | 5.6505 |
| ring | 3 | XOR | 0.08721 | 0.24641 | 2.393 | 39.3% | 39.3% | 60.7% | 0.0% | 54.7% | 8.2036 |
| ring | 3 | QUORUM_2 | 0.11991 | 0.18534 | 2.714 | 71.4% | 71.4% | 28.6% | 0.0% | 71.4% | 5.7328 |
| ring | 4 | AND | 0.03521 | 0.24297 | 3.012 | 1.2% | 98.8% | 0.0% | 0.0% | 1.2% | 53.7529 |
| ring | 4 | OR | 0.03521 | 0.24297 | 3.012 | 1.2% | 98.8% | 0.0% | 0.0% | 1.2% | 53.7844 |
| ring | 4 | MAJ | 0.08408 | 0.26297 | 2.909 | 0.0% | 90.9% | 9.1% | 0.0% | 9.1% | 154.9903 |
| ring | 4 | XOR | 0.11917 | 0.28315 | 3.173 | 40.3% | 36.8% | 22.9% | 0.0% | 63.2% | 85.0228 |
| ring | 4 | QUORUM_2 | 0.08408 | 0.26297 | 2.909 | 0.0% | 90.9% | 9.1% | 0.0% | 9.1% | 154.9903 |
| ring | 5 | AND | 0.01040 | 0.16202 | 4.003 | 0.3% | 0.0% | 0.0% | 0.0% | 0.3% | sampled 4508 (8 states, 89.5% mass) |
| ring | 5 | OR | 0.01040 | 0.16202 | 4.003 | 0.3% | 0.0% | 0.0% | 0.0% | 0.3% | sampled 4508 (8 states, 89.5% mass) |
| ring | 5 | MAJ | 0.04678 | 0.16990 | 3.772 | 0.0% | 5.0% | 8.9% | 0.0% | 13.9% | sampled 3.345e+05 (8 states, 81.4% mass) |
| ring | 5 | XOR | 0.05911 | 0.23774 | 3.333 | 16.0% | 14.2% | 34.2% | 0.0% | 64.4% | sampled 1.186e+04 (8 states, 48.5% mass) |
| ring | 5 | QUORUM_2 | 0.04678 | 0.16990 | 3.772 | 0.0% | 5.0% | 8.9% | 0.0% | 13.9% | sampled 3.345e+05 (8 states, 81.4% mass) |

## Interpretation

1. **Pure star: XOR preserves integration; the other rules fracture it.** XOR keeps the full n-node complex on 90.5% -> 85.8% -> 81.5% -> 77.4% of stationary mass (n = 3..6), with full-system phi_s 0.2009 -> 0.0425. AND/OR full-complex mass falls 6.9% -> 2.1%, and most mass has no complex at all (empty 94.5% at n = 6).
2. **MAJ and QUORUM_2 never make the full system the complex for n >= 4** (full-n mass 0%); their complexes are proper subsets such as H2H3S (n = 4) or H3H4H5S (n = 6 MAJ).
3. **Adding a direct human peer ring shifts the complex onto the humans.** At n = 4 ring AND the dominant complex is H1H2H3 on 98.8% of mass, and S is in a complex on only 1.2%. At n = 5 ring AND/OR the dominant complex is H1H2H3H4 on 99.7%. The algorithm is excluded from the main complex once humans interact directly, except for XOR (S in complex 64.4% at ring n = 5).
4. **Peer ring raises largest-complex phi relative to the pure star** for AND/OR/MAJ (n = 4 AND 0.0148 star vs 0.2430 ring), but the extra integration is human-human, not hub-mediated.
5. **Phi grows explosively with n for non-XOR rules** (star AND 4.123 -> 10.193 -> 591.9 for n = 3, 4, 5) because relation counts grow combinatorially, while XOR Phi stays small (2.323 -> 1.495). Phi and phi_s therefore scale in opposite directions.

## Timing and PyPhi 2.0 audit

| Group | states | sia total (per state) | complexes total (per state) | full CES total s | max peak RSS MB |
|---|---:|---|---|---:|---:|
| star_n3 | 40 | 0.39 (0.0097/state) | 0.56 (0.014/state) | 0.5 | 73.9 |
| star_n4 | 80 | 0.66 (0.0083/state) | 2.55 (0.0319/state) | 1.47 | 74.9 |
| star_n5 | 160 | 5.42 (0.0339/state) | 25.91 (0.1619/state) | 11.48 | 77.9 |
| star_n6 | 320 | 22.43 (0.0701/state) | 149.36 (0.4668/state) | 10.14 | 87.6 |
| ring_n3 | 40 | 0.38 (0.0095/state) | 1.11 (0.0278/state) | 1.98 | 78.0 |
| ring_n4 | 80 | 0.99 (0.0124/state) | 5.13 (0.0641/state) | 12.42 | 78.8 |
| ring_n5 | 160 | 2.2 (0.0138/state) | 16.84 (0.1052/state) | 20.53 | 105.8 |

- complexes on n = 6 costs about 0.47 s per state on the rerun (0.28 s on the first run; both runs shared the box with other workers), under the 1 s threshold, so complexes ran on all 64 states of every n = 6 system.
- No exceptions, warnings, or non-finite values: 0 errors. Peak memory <= 105.8 MB.
- Very large Phi (e.g. 2,626,498 at ring n = 5 MAJ state (0,0,0,0,0) with 33,611,259 relations; about 1.1e8 at star n = 6 AND) comes from summing phi over combinatorially many relations, each small; recorded as a scaling/performance observation, not a correctness bug.
- `Relations.degree_spectrum()` works on these large relation sets, but iterating `Relations` raises `TypeError` when the set is too large to enumerate; this is intended API behavior.
