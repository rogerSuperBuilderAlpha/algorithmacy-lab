# Adversarial Robustness and Formalism Audit of the Algorithmacy Claims

Updated: Tuesday, December 29, 2026, 8:56 AM ET

## 1. Qualified Summary of the Core Claims

Across 145 pre-registered studies (Studies 1 through 113 in the initial campaign plus 32 adversarial robustness studies, Studies 114 through 145, cross-checked between main bffcf18e and PR #185 20f48af6), the core algorithmacy claims hold only in a sharply qualified form.

1. Unidirectional cooptation collapses whole-system phi_s to zero everywhere tested. Across every one-way topology evaluated (deterministic and stochastic, binary and ternary, Ising, noisy XOR, noisy majority, mixed Boolean, common-cause external confounders, multi-step Markov powers P^t for t in 1, 2, 3, 4, 8, and 77 random one-way graphs spanning n=5 to n=10), whole-system phi_s is 0.000000 under both IIT_4_0_2023 and IIT_4_0_2026. This follows structurally from the existence of a zero-cost directed cut from the upstream party to the downstream party.
2. Whole-system phi_s = 0 does not automatically extinguish internal user integration, yet strong misaligned one-way cooptation can extinguish it indirectly via background conditioning. When coopted users retain internal recurrence at weak downward coupling, Substrate.maximal_complex(state) finds a strictly positive autonomous user complex on 25/25 random one-way n=5 graphs (Study 130) and 10/10 full-structure n=5 graphs (mean user big_phi = 4.04, Study 133). Raising downward coupling w_down from 0.2 to 2.5 suppresses the autonomous user complex monotonically and, under a misaligned platform state (1,1), extinguishes maximal_complex() to 0.000000 on 15/15 (100 percent) random n=5 graphs (Studies 142 and 143). Calling pyphi.analyze() on a reducible whole system also returns positive whole-system big_phi from internal mechanisms even while phi_s = 0.0, including higher mean big_phi for one-way than reciprocal ternary triads (2.364 vs 1.911 in Study 141) and 1.21 million in Study 127.
3. Reciprocity is necessary for whole-system phi_s > 0, yet insufficient on its own. Four adversarial constructions refuted naive versions of the reciprocity claim:
   a. Uninformative return channels fail (Studies 115, 125, 129). A 50/50 random noise return channel, a clamped return bias (p = 0.999), and a redundant self-echo return all yield phi_s = 0.000000. Adding a uniform external propaganda bias field h = 2.0 to a reciprocal Ising network cuts phi_s 665x (0.001329 to 0.000002, Study 125). Reciprocity requires state-differentiating return causation.
   b. Antagonistic and frustrated feedback collapses multi-input Ising reciprocity via exact linear input cancellation (Studies 116, 118, 121, 140). In an Ising unit u with logit input h_u(s) = sum_j w_{ju} (2 s_j - 1), when an excitatory parent (+w) and an inhibitory parent (-alpha * w) converge on the same unit in an aligned state (s_j = s_k), their net field is (1 - alpha) * w * (2 s_j - 1). At alpha = 1.0, the two inputs cancel identically (h_u = 0), destroying cause-effect specificity on aligned states. Study 121 confirmed that single-input antagonistic (+w, -w) n=2 pairs (0.543049 on 4/4 states) and n=3 directed cycles (0.318933 on 8/8 states) match cooperative (+w, +w) coupling identically. Study 140 swept alpha from 0.0 to 1.5 on a 4-unit ring with opposing chords: positive states stay at 16/16 for alpha <= 0.75, then drop discontinuously at alpha = 1.0 to 2/16, where aligned (0,0,0,0) hits 0.000000 and only the two antiferromagnetic alternating states (0,1,0,1) and (1,0,1,0) (where +w and -w reinforce) survive (0.185803). When antagonistic return avoids linear cancellation, as in ternary modular subtraction (s1 - s2) mod 3 (Studies 129 and 141), it achieves 27/27 positive states.
   c. Ferromagnetic Ising state-space coverage shrinks exponentially as roughly 3 / 2^n (Studies 117, 119, 122, 132, 134, 135, 139, 144, 145). Exhaustive sweeps across random strongly connected reciprocal Ising graphs yield positive phi_s on 4.0/64 states (6.25 percent) at n=6, 2.5/128 (1.95 percent) at n=7, 3.0/256 (1.17 percent) at n=8, 2/512 (0.39 percent) at n=9, and 4/1024 (0.39 percent) at n=10. Uniform 64-state averaging reverses the canonical 4-state ordering between inspiration and reason on n=6 Ising (Study 117). Non-Ising Boolean ensembles (Study 135, 30 n=5 graphs x 32 states) prove this sparsity is specific to consensus rules (noisy majority 3.1 percent; mixed 28.1 percent) compared with parity and bijective rules (noisy XOR 100.0 percent; cyclic shift 100.0 percent in Study 122).
   d. Cross-tier macro coarse-graining fabricates false reciprocity (Studies 124 and 131). Across 25 random strictly one-way n=6 DAGs (0/25 micro positive), tier-respecting coarse-graining {(0,1),(2,3),(4,5)} gives 0/25 false positives, while cross-tier grouping {(0,5),(1,2),(3,4)} produces 25/25 (100 percent) false-positive macro phi_s > 0 (mean 0.03742).

## 2. Multi-Step Markov Power Artifact Under IIT_4_0_2026 (Studies 136, 137, 138)

Taking Markov powers P^t (t in 1, 2, 3, 4, 8) of a strictly one-way system preserves block-triangular causal structure and keeps whole-system phi_s = 0.000000 at every timescale under both 2023 and 2026 (Study 136). On near-deterministic reciprocal systems, however, IIT_4_0_2026 introduces a timescale-selection artifact driven by its deterministic-collapse rule (i_diff^e(s) = -n * log_2(1 - eps)).

In Studies 136 and 138 (n=5 odd-ring reciprocal noisy XOR at eps around 0.02), multi-step mixing noise lifts IIT_4_0_2026 phi_s 4.94x from t=1 (0.180049) through t=2 (0.559502) to t=3 (0.889988), whereas IIT_4_0_2023 phi_s peaks at t=1 (1.695057) and drops at t=2 (1.181677) and t=3 (1.319281). Full phi-structure analysis in Study 138 shows that big_phi is identical between 2023 and 2026 at every timescale and falls 15.1x from t=1 (142.160) through t=2 (126.711) to t=3 (9.429). Under IIT_4_0_2026, phi_s and big_phi select opposing optimal timescales on near-deterministic systems. On even-ring bipartite n=4 Ising (Study 137), P^2 and P^4 also decouple even and odd sublattices (phi_s = 0.0) while big_phi stays positive (2.854 at t=2, 0.815 at t=4).

## 3. Complete 2023 vs 2026 Dependency Audit of Studies 1 Through 113

All 113 prior campaign studies were partitioned into 56 dual-formalism studies, 49 IIT_4_0_2026-only studies, and 8 actual-causation or non-IIT4 studies. All 49 IIT_4_0_2026-only studies were replicated under IIT_4_0_2023 (exp_168, exp_180, exp_182): 35/49 produced bit-for-bit identical results (max_diff = 0.000, covering every moderate-temperature Ising study with T >= 0.7), and 14/49 differed numerically. Combining those 14 with the 5 dual-formalism studies whose headline phenomenon exists solely under IIT_4_0_2026 gives 19 studies sensitive to the 2023 vs 2026 choice.

### A. Formalism-Dependent Conclusions (6 Studies; Headline Result Changes Under 2023)

1. pyphi2_algorithmacy_triad_timescale_n4 (replicated from 2026-only): 29 of 64 evaluations collapse to phi_s = 0.0 under IIT_4_0_2026 while reaching up to 3.000 under IIT_4_0_2023. Zero-integration claims at low noise depend on 2026.
2. pyphi2_iit2026_noise_cooptation_ranking_n5 (dual): deterministic collapse at eps = 0 and the interior noise peak occur only under 2026; 2023 decays monotonically from eps = 0.
3. pyphi2_iit2026_oversight_rigidity_collapse_n6 (dual): collapse of rigid deterministic oversight to phi_s = 0 occurs only under 2026; 2023 stays strongly positive.
4. pyphi2_iit2026_federated_noise_asymmetry_n7 (dual): rescue of a 7-unit deterministic federation by one stochastic federal unit occurs only under 2026.
5. pyphi2_iit2026_temporal_emergence_n5 (dual): macro timescale t=2,3 exceeding micro t=1 on shift_deliberation at eps = 0.01 occurs only under 2026 (the multi-step resonance artifact proven in Studies 136 and 138).
6. pyphi2_noise_resonance_cooptation_n5 (dual): non-monotonic stochastic resonance peak exists only under 2026.

### B. Quantitative Compression Only (13 Studies; Regime Orderings and Zero vs Positive Signs Preserved)

7. pyphi2_algorithmacy_cooptation_ising_temperature_n6 (max_diff = 0.507, 0 collapses)
8. pyphi2_algorithmacy_deterministic_limit_n2_n3_n4 (max_diff = 2.000, explicitly studied the deterministic limit)
9. pyphi2_algorithmacy_mobius_dyadic_vs_triadic_structure_n5 (max_diff = 0.866, 0 collapses)
10. pyphi2_algorithmacy_nonbinary_cooptation_modes_n3 (max_diff = 3.061, 0 collapses)
11. pyphi2_algorithmacy_nondegenerate_triad_structure_n5 (max_diff = 2.008, 0 collapses)
12. pyphi2_algorithmacy_timescale_cooptation_n5 (max_diff = 0.068, 0 collapses)
13. pyphi2_algorithmacy_triadic_competencies_n6 (max_diff = 0.345, 0 collapses)
14. pyphi2_algorithmacy_triadic_irreducibility_n5 (max_diff = 0.625, 0 collapses)
15. pyphi2_algorithmacy_triadic_mediation_n5 (max_diff = 0.982, 0 collapses)
16. pyphi2_algorithmacy_complex_search_cooptation_n5 (max_diff = 1.349, 0 collapses)
17. pyphi2_mobius_cooptation_escalation_n7 (max_diff = 4.537, 0 collapses)
18. pyphi2_oversight_bandwidth_bottleneck_n7 (max_diff = 4.437, 0 collapses)
19. pyphi2_macro_timescale_cooptation_n4 (max_diff = 4.199, 0 collapses)

## 4. Adopted Lab Methodology Rules

The concrete operational rules derived from this audit are recorded in /workspace/pyphi-campaign-2026-12/LAB-METHODS-RULES.md.
