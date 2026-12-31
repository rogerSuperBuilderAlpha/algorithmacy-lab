# Algorithmacy-Lab PyPhi 2.0 Methodology Rules

Updated: Tuesday, December 29, 2026, 8:56 AM ET

These eight rules distill the empirical findings and failure modes uncovered across 145 pre-registered studies and 210 verification experiments on PyPhi 2.0 (main bffcf18e and PR #185 20f48af6). Every new study submitted to algorithmacy-lab should follow them.

## Rule 1. Report Both IIT_4_0_2023 and IIT_4_0_2026 Near Determinism

Under IIT_4_0_2026, system integrated information is bounded above by intrinsic information ii(s), whose effect differentiation for n conditionally independent units with uniform flip rate eps is i_diff^e(s) = -n * log_2(1 - eps) (IIT2026-RESONANCE-NOTE.md). Every deterministic system (eps = 0) gets phi_s(2026) = 0.0, while big_phi stays identical to IIT_4_0_2023. Moderate-temperature Ising models (T >= 0.7) are invariant between 2023 and 2026 (35/49 replicated studies matched bit-for-bit). Whenever any unit has eps < 0.1 or Ising temperature T < 0.5, run and report both IIT_4_0_2023 and IIT_4_0_2026 side by side so formalism-dependent zeros are never mistaken for structural collapse.

## Rule 2. Do Not Read IIT_4_0_2026 Multi-Step Timescale Peaks as Macro Emergence

Taking Markov powers P^t of a near-deterministic reciprocal network adds effective mixing noise at t = 2 and t = 3, relieving the 2026 deterministic-collapse bound and lifting phi_s(2026) sharply even while causal specificity falls. In Study 138 (n=5 odd-ring noisy XOR at eps around 0.02), phi_s(2026) rose 4.94x from t=1 (0.180) to t=3 (0.890) while big_phi fell 15.1x (142.16 to 9.43) and phi_s(2023) peaked at t=1 (1.695). Any claim that a macro timescale t > 1 beats micro t = 1 must hold under both IIT_4_0_2023 and IIT_4_0_2026 and must be checked against big_phi.

## Rule 3. Report Both Whole-System phi_s and maximal_complex(), and Gate big_phi on phi_s > 0

Calling pyphi.analyze() on a reducible whole system (whole-system phi_s = 0.0) still computes distinctions and relations for internal mechanisms and can return large positive whole-system big_phi (up to 1.21 million with 24.78 million relations in Study 127, and higher mean big_phi for one-way than reciprocal triads in Study 141: 2.364 vs 1.911). Every governance study must report whole-system phi_s first, treat whole-system big_phi as valid only when whole-system phi_s > 0, and run Substrate.maximal_complex(state) to track whether an autonomous user sub-complex survives or is extinguished by strong misaligned platform background conditioning (Studies 142 and 143).

## Rule 4. Restrict Macro Coarse-Graining Searches to Tier-Respecting Partitions

Grouping an upstream platform unit and a downstream user unit into the same macro unit fabricates bidirectional macro feedback from a strictly one-way micro DAG. Across 25 random one-way n=6 DAGs (Study 131), cross-tier coarse-graining {(0,5),(1,2),(3,4)} produced 25/25 (100 percent) false-positive macro phi_s > 0 (mean 0.03742), while tier-respecting coarse-graining {(0,1),(2,3),(4,5)} produced 0/25. All macro emergence studies must restrict candidate partitions to tier-respecting groupings and report micro and macro results together.

## Rule 5. Report State-Space Coverage on Ising Models and Test Non-Cancelling Dynamics for Antagonism

On ferromagnetic Ising governance graphs, positive phi_s concentrates on the 2 to 4 globally aligned states, shrinking exponentially as roughly 3 / 2^n (6.25 percent at n=6, 1.95 percent at n=7, 1.17 percent at n=8, 0.39 percent at n=9 and n=10; Studies 132, 134, 139, 144, 145). Always state whether summary metrics cover aligned states or the full 2^n state space, because uniform averaging can invert canonical regime rankings (Study 117). When testing antagonistic or inhibitory feedback, pair multi-input Ising models with non-cancelling rules (such as ternary modular subtraction or noisy parity), because linear input cancellation (+w - w = 0) at a multi-input Ising unit collapses aligned-state phi_s to zero at exact balance alpha = 1.0 even when antagonism itself supports full integration (Studies 121, 129, 140).

## Rule 6. Use Exact or Rational TPMs for Multi-Step Powers and Symmetric Tie Boundaries

Floating-point rounding when forming multi-step Markov powers P^t or symmetric TPMs breaks exact partition ties unpredictably (PW-14). In exp_211 (96 exact-rational vs float64 P^t checks across t=1..4 on symmetric n=3 networks), float64 matrix powers matched scalar phi_s to 1.53e-15 yet flipped the reported MIP partition cut on 16/96 (16.7 percent) evaluations. Build multi-step powers or symmetric benchmark TPMs in exact rational arithmetic (Python fractions.Fraction) or verify that 1e-12 perturbations do not flip the reported MIP or regime ordering.

## Rule 7. Pin PyPhi Version, Commit Hash, and Formalism Preset in Every Result Artifact

Record pyphi.__version__, the git commit hash, the full pyphi.config.iit_version value (IIT_4_0_2023 or IIT_4_0_2026), mip_search (EXACT or UPPER_BOUND), and relation_computation (ANALYTICAL or CONCRETE) inside every results JSON. Do not mix results across PyPhi 1.x, main (bffcf18e), and PR #185 (20f48af6) without an explicit parity note, especially on edge cases affected by PW-10, PW-11, or PW-12. mip_search="UPPER_BOUND" only takes effect above 12 units, and passing formalism= to sia() or analyze() resets it to EXACT; set it after the preset, as in pyphi.config.override(pyphi.iit4_2026, mip_search="UPPER_BOUND"), and check the mip_search field of the result.

On the current pin 4abcfc99e, passing formalism= while a mip_search override is active also emits a warning (upstream #192). See [the migration notes](LAB-MIGRATION-PR187.md).

## Rule 8. State Relation Counts as Analytical Combinatorial Counts

Under PyPhi 2.0's default relation_computation = ANALYTICAL, AnalyticalRelations computes num_relations() and sum_phi() by combinatorial face counting without enumerating individual relation objects. This lets n=5 and n=6 systems report millions to quadrillions of relations (such as 4.51 quadrillion in Study 103) in seconds. Always label reported relation counts as analytical combinatorial counts, note the evaluated state alongside any multi-state mean, and spot-check ANALYTICAL against CONCRETE on n <= 4 substrates (verified 315/315 with 0.000e+00 error in exp_178 and exp_189).
