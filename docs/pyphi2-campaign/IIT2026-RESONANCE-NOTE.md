# IIT 4.0 (2026) System-Level Stochastic Resonance: Analytical Characterization

Date: 2026-12-29
PyPhi target: wmayner/pyphi PR #185 (review/package-2.0, commit 20f48af6) and main (bffcf18e)

## Summary

Across Studies 54 and 66 through 71, system integrated information (phi_s) under the default IIT_4_0_2026 formalism exhibits a pronounced non-monotonic peak at intermediate unit noise (stochastic resonance), whereas phi_s under IIT_4_0_2023 declines monotonically with noise. At the same time, big_phi (the sum of distinction and relation phi values) is identical between IIT_4_0_2026 and IIT_4_0_2023 at every noise level and declines monotonically from eps = 0. Independent brute-force verification (exp_152, 28 checks, max diff 4.44e-16) and exact rational checks on minimal n=2 and n=3 systems (exp_153) confirm that this behavior is an exact mathematical consequence of the 2026 formalism, and it is already documented in PR #185.

## Exact Source and Documentation in PR #185

PR #185 implements IIT_4_0_2026 in pyphi/formalism/iit4/formalism.py (lines 499 to 512) and pyphi/conf/presets.py (lines 169 to 198), citing Mayner, Marshall, and Tononi (2026), "Intrinsic cause-effect power: the tradeoff between differentiation and specification," Entropy 28(4): 410 (docs/pyphi.bib, lines 33 to 43).

The single difference between the two presets is system_phi_measure:
- IIT_4_0_2023 (Albantakis et al. 2023, Eq. 21): phi_s = min(phi_c, phi_e), with system_phi_measure = "GENERALIZED_INTRINSIC_DIFFERENCE".
- IIT_4_0_2026 (Mayner et al. 2026, Eq. 23): phi_s = min(phi_c, phi_e, ii(s)), with system_phi_measure = "INTRINSIC_INFORMATION".
- Both presets keep mechanism_phi_measure = "GENERALIZED_INTRINSIC_DIFFERENCE" and specification_measure = "GENERALIZED_INTRINSIC_DIFFERENCE".

PR #185 documents both deterministic phi_s = 0 and unchanged big_phi explicitly:
- pyphi/formalism/iit4/formalism.py (lines 502 to 506): "The requirement is the only difference from IIT4_2023Formalism. It applies to systems: the phi of a mechanism is that of Albantakis et al. (2023), Eqs. 41 and 44."
- docs/theory/intrinsic-information.md (Deterministic networks section): "In a deterministic network, the current state leaves only one possible next state. The effect differentiation is zero, and therefore so is ii(s), for every state and every set of units. System integrated information can't be higher than ii(s), so it is zero as well."
- docs/theory/intrinsic-information.md: "The requirement applies only to phi_s. Distinctions, relations and Phi are computed in the same way as for any other system, and can be compared between networks."
- docs/howto/landscape.md (lines 55 to 57): "Only the first point is lower than the next: without any errors in A, the pair has fewer alternatives, and they limit phi_s there."
- changelog.d/phi-near-zero.fix.md (line 1): "As in rc4, phi_s of the 2026 version is also 0 if the cause or effect state of the system is certain, or uncertain by less than about 10^-13."

## Analytical Derivation

Under Mayner, Marshall, and Tononi (2026, Eq. 13), intrinsic information is the minimum of four quantities:

  ii(s) = min(i_diff^c(s), i_spec^c(s), i_diff^e(s), i_spec^e(s))

where intrinsic differentiation in each direction is i_diff(s) = -log_2 p(s' | s) (Eqs. 4 and 6).

Consider any n-unit conditionally independent network where each unit independently attains its deterministic target state with probability 1 - eps and flips with probability eps (0 <= eps < 1/2). For the specified next state s', the joint transition probability is p(s' | s) = (1 - eps)^n. Therefore the effect differentiation has the exact closed form:

  i_diff^e(s) = -log_2((1 - eps)^n) = -n * log_2(1 - eps)

Three consequences follow immediately:

1. Exact collapse at eps = 0: When eps = 0, p(s' | s) = 1, so i_diff^e(s) = 0, ii(s) = 0, and phi_s = 0 for every deterministic network regardless of how strongly coupled its units are.
2. Linear rise at small eps > 0: Expanding around eps = 0 gives i_diff^e(s) = (n / ln 2) * eps + O(eps^2). At low noise, i_diff^e(s) is strictly smaller than phi_s^(2023)(eps), so phi_s^(2026)(eps) tracks -n * log_2(1 - eps) directly. This single formula reproduces every low-noise measurement across our studies: at eps = 0.01, -n * log_2(0.99) gives 0.02900 (n=2, exp_153), 0.04350 (n=3, exp_153 and Study 69), 0.05800 (n=4, Study 68), 0.07250 (n=5, Study 66), and 0.08700 (n=6, Study 70).
3. Unique resonance peak and upper-branch behavior: Because i_diff^e(s) increases strictly from 0 while phi_s^(2023)(eps) decreases from a positive value toward 0, their minimum phi_s^(2026)(eps) must achieve an interior maximum at the crossover eps* where the rising differentiation branch meets the falling specification or integration branch. On bijective networks (such as the 2-unit swap in exp_153), phi_s^(2026)(eps) = min(phi_s^(2023)(eps), -n * log_2(1 - eps)) holds to machine precision (max error 2.22e-16 across all 13 rational noise levels), and the two formalisms coincide identically for eps >= eps*. On non-bijective (many-to-one) networks such as the 3-unit parity ring in exp_153, cause intrinsic specification i_spec^c(s) can also bind below phi_s^(2023) at moderate noise (at eps = 0.20, phi_s^(2023) = 0.856512 while phi_s^(2026) = 0.737715).

## Minimal Rational Verification (exp_153)

2-unit swap (u0' = u1, u1' = u0, state (1, 0), exact rational eps = k/100):
- eps = 0.00: phi_s(2023) = 2.000000, -2*log2(1-eps) = 0.000000, phi_s(2026) = 0.000000, big_phi = 4.000000 (diff 0.00e+0)
- eps = 0.01: phi_s(2023) = 1.931778, -2*log2(1-eps) = 0.028999, phi_s(2026) = 0.028999, big_phi = 3.902582 (err 1.73e-17)
- eps = 0.08: phi_s(2023) = 1.489166, -2*log2(1-eps) = 0.240588, phi_s(2026) = 0.240588, big_phi = 3.237317 (err 5.55e-17)
- eps = 0.20: phi_s(2023) = 0.867932, -2*log2(1-eps) = 0.643856, phi_s(2026) = 0.643856, big_phi = 2.169830 (err 2.22e-16)
- eps = 0.25: phi_s(2023) = 0.658083, -2*log2(1-eps) = 0.830075, phi_s(2026) = 0.658083 (peak), big_phi = 1.749576
- eps = 0.30: phi_s(2023) = 0.475718, -2*log2(1-eps) = 1.029146, phi_s(2026) = 0.475718, big_phi = 1.359195

3-unit parity ring (u_i' = u_{i-1} XOR u_{i+1}, state (0, 0, 0), exact rational eps = k/100):
- eps = 0.00: phi_s(2023) = 1.500000, phi_s(2026) = 0.000000, big_phi = 9.500000
- eps = 0.01: phi_s(2023) = 1.477798, phi_s(2026) = 0.043499 (-3*log2(0.99), err 9.02e-17), big_phi = 9.214565
- eps = 0.15: phi_s(2023) = 1.050188, phi_s(2026) = 0.703396 (-3*log2(0.85), err 1.11e-16), big_phi = 5.548492
- eps = 0.20: phi_s(2023) = 0.856512, phi_s(2026) = 0.737715 (peak, limited by i_spec), big_phi = 4.396761
- eps = 0.30: phi_s(2023) = 0.469459, phi_s(2026) = 0.440607, big_phi = 2.409889

## Practical Consequences for Algorithmacy-Lab Studies

1. Decoupling of phi_s and big_phi at low noise: In Study 68 (n=4 mobius_reason), phi_s jumped 19.7x from eps = 0.01 (0.0580) to eps = 0.18 (1.1452) while big_phi fell monotonically from 35.323 to 15.1. Comparing networks by phi_s at very small eps measures only their transition uncertainty -n*log2(1-eps), while big_phi still reflects full mechanism structure.
2. Regime-ranking inversions in Ising networks: In Study 71 (n=7 Ising), strongly coupled reason had higher transition certainty than inspiration at T = 0.5, so i_diff^e capped reason at 0.0043 while inspiration scored 0.0362 (8.4x higher). At T = 0.9, reason cleared the differentiation cap, jumped 5.9x to 0.0253, and led inspiration by 2.5x to 3.9x across T = 0.9..1.8. Any comparative study under IIT_4_0_2026 should sweep noise or temperature across both sides of eps* (or report both IIT_4_0_2026 and IIT_4_0_2023).

## Upstream Assessment

No PyPhi bug exists here. The implementation matches Mayner, Marshall, and Tononi (2026) Eqs. 13 and 23 to machine precision, and PR #185 already documents deterministic phi_s = 0, unchanged big_phi, and the low-noise dip in docs/theory/intrinsic-information.md and docs/howto/landscape.md. Nothing needs to be filed upstream; we should treat this as an internal algorithmacy-lab methodology guideline when designing PyPhi 2.0 experiments.
