# PyPhi 2.0 Study: Adversarial Byzantine Fault Tolerance of Integrated Information (n = 6, 16, 20)

This study measures how whole-system integrated information (phi_s, partition_score) and the surviving maximal complex respond to f compromised nodes, under exact IIT 4.0 (2026) on PyPhi PR #187 (404a74b81). The healthy baseline is deliberative_parity, noisy odd parity with epsilon = 0.05.

## Design

- Topologies:
  1. mobius_heterarchy: 3-parent {u, (u + 1) mod n, (u + n/2) mod n}.
  2. flat_ring: 3-parent {u, (u - 1) mod n, (u + 1) mod n}.
  3. coercive_hierarchy: one-way controller control. Unit 0 copies itself, and every other unit u reads {0, u - 1, u}.
- Fault models for the f compromised nodes:
  - A, frozen_censor: the compromised node ignores all parents, keeps only itself as a parent, and outputs 0 with probability 1 - epsilon.
  - B, byzantine_collusion_majority: the compromised node keeps its exact healthy topology and switches from odd parity to conformist majority. A majority tie keeps its own state.
  - B2, byzantine_adversary_and: a tie-free behavioral adversary. The compromised node keeps its exact healthy topology and switches to the conjunction (AND) of its parents, an asymmetric rule biased toward 0.
  - C, degraded_noise_fault: the compromised node keeps its exact topology and parity rule, with noise raised to epsilon_fault = 0.45.
- Placement: spaced faults at indices round(i * n / f) mod n for i = 0 .. f - 1. At n = 16 a contiguous cluster {0 .. f - 1} is also run.
- Scales:
  - n = 6, mip_search = "EXACT", f in {0, 1, 2, 3, 4, 5, 6}, Models A, B, B2 and C. Records whole-system sia() and maximal_complex(), including |M*|, phi_s(M*), and the fraction of healthy nodes retained in M*.
  - n = 16, mip_search = "UPPER_BOUND", f in {0, 1, 2, 3, 4, 5, 6, 8, 12, 16}, Models B2 and C, spaced and contiguous.
  - n = 20, mip_search = "UPPER_BOUND", f in {0, 1, 2, 4, 6, 7, 10, 14, 20}, Models B2 and C, spaced. Here f = 6 is 30 percent, below the classical 1/3 bound, and f = 7 is 35 percent, above it.
- States: d = 0 (all-1) and d = 1 (the lowest-index healthy node flipped to 0, or node 0 when every node is compromised).
- Total: 516 whole-system sia() evaluations, 168 at n = 6 and 348 at n = 16 and n = 20.

## Why Model B stops at n = 6

On symmetric Model B, several n = 16 Mobius cases put the system in an exact specified-state tie. PyPhi PR #187 then escalates the tie to composition, the Phi of the cause-effect structure, through _escalate_state_tie_to_composition, which computes the distinctions of the system. A stack dump of n = 16 Mobius, spaced f = 1, d = 0, taken after 25 s, sat inside _all_candidates under compute_distinctions. These cases did not return within a 12 s per-case limit:

- spaced: f = 1 (d = 0 and d = 1), f = 3 (d = 0)
- contiguous: f = 1, 2 and 3 (both states), f = 6 (d = 0)

Changing the adversary noise to 0.10 or 0.20, or biasing majority ties toward 0, did not remove the slowdown on the spaced f = 1 case. Model B is therefore reported exactly at n = 6, and the tie-free Model B2 carries behavioral subversion to n = 16 and n = 20. At n = 6 the two rules agree on where whole-system phi_s first reaches 0 for Mobius at d = 0 (never exactly, for B2, which leaves a residual below 0.005) and differ in degree: majority drops Mobius d = 0 from 0.444004 to 0.173085 at f = 1 and to 0 at f = 2, while AND drops it to 0.184370 at f = 1 and 0.155639 at f = 2.

## Headline Findings

1. Certification: all 516 evaluations returned specified_state_certified = None, which on PR #187 means every candidate state was compared. The n = 16 and n = 20 count is 348/348.
2. Model A, frozen censor, breaks strong connectivity. One censored node drops whole-system phi_s to 0 on both deliberative topologies (f_c / n = 1/6 at n = 6), with null reason NO_STRONG_CONNECTIVITY. The surviving complex differs by topology. On Mobius at f = 1 the five healthy nodes remain one complex, [1, 2, 3, 4, 5], phi = 0.279376, retaining 100 percent of healthy nodes. At f = 2 the complex is [2, 5], phi = 0.148001, retaining 50 percent, and at f >= 3 no complex remains. On the flat ring no complex survives any f >= 1.
3. Model B, collusive majority, at n = 6 keeps the graph strongly connected and still collapses whole-system integration. Mobius d = 0 falls from 0.444004 to 0.173085 at f = 1 and to 0 at f = 2 (f_c / n = 2/6 = 0.333). Mobius d = 1 falls to 0 at f = 1. The flat ring at d = 0 is unchanged at f = 1 (0.444004) and reaches 0 at f = 2. The flat ring at d = 1 already has phi_s = 0 with no faults.
4. Model B2, AND adversary, degrades integration without a clean zero at d = 0, and the dissent state is the fragile one.
   - n = 16 Mobius d = 0, spaced: 1.184009, 0.924376, 0.895645, 0.392642, 0.607281, 0.070292, 0.317495, 0.024835, 0.013233, 0.003481 for f = 0, 1, 2, 3, 4, 5, 6, 8, 12, 16. The curve is not monotone. Half the baseline is first crossed at f = 3 (f / n = 0.1875).
   - n = 16 Mobius d = 1, spaced: 0.579183 at f = 1 and f = 2, 0 at f = 3, back to 0.579183 at f = 4, then 0 from f = 5 onward (f_c / n = 5/16 = 0.3125). Contiguous placement holds 0.329710 at f = 5 and reaches 0 from f = 6 (6/16 = 0.375).
   - n = 20 Mobius d = 0: 1.327831, 1.220378, 1.191647, 0.903283, 0.614919, 0.071433, 0.031044, 0.018986, 0.004352 for f = 0, 1, 2, 4, 6, 7, 10, 14, 20. Half the baseline is first crossed at f = 7 (0.35). At f = 6 (0.30) the value is still 0.614919.
   - n = 20 Mobius d = 1: 0.471748 at f = 1 and 2, 0.903283 at f = 4, then 0 from f = 6 (f_c / n = 0.30), just below 1/3.
   - Flat ring d = 0 decays smoothly and stays positive: n = 16 spaced 0.815114 at f = 0, 0.348430 at f = 1, 0.024564 at f = 6, 0.003561 at f = 16. Flat ring d = 1 is 0 from f = 1 at n = 16 and n = 20.
5. Model C, degraded noise, is the most damaging fault that leaves the rule and the wiring intact. One noisy node cuts Mobius phi_s from 1.184009 to 0.035037 at n = 16 (a 33.8x drop) and from 1.327831 to 0.028538 at n = 20 (a 46.5x drop). Half-decay is at f = 1 in every deliberative large-n curve, f / n = 0.0625 at n = 16 and 0.05 at n = 20. phi_s stays positive but tiny when every node is noisy: 0.000039 (Mobius) and 0.000019 (flat ring) at n = 16, and 0.000004 and 0.000002 at n = 20. At n = 6, Model C leaves the whole Mobius complex intact for f >= 3 (all 6 units, phi falling from 0.058843 to 0.011419), while f = 1 and f = 2 shrink it to 5 units and to the pair [2, 5].
6. Spaced versus contiguous placement at n = 16 matters for the AND adversary and less for noise. For Mobius B2 d = 0, contiguous placement declines steadily (0.771113, 0.623560, 0.476610, 0.329710, 0.182813 at f = 2..6), while spaced placement jumps (0.895645, 0.392642, 0.607281, 0.070292, 0.317495). For flat-ring B2 d = 0, contiguous faults are less damaging than spaced ones from f = 2 onward (0.186037 vs 0.119612 at f = 2, 0.089207 vs 0.024564 at f = 6). For Model C the two placements agree at f = 1 through 4 and differ at f = 5, 6 and 8: Mobius spaced 0.007873, 0.009116, 0.003055 versus contiguous 0.019681, 0.013673, 0.001528.
7. The coercive hierarchy control has whole-system phi_s = 0 at every f, model and state, because it is not strongly connected. Its n = 6 maximal complex is a single unit throughout, for example [5] at f = 0 with phi = 0.074001.
8. Comparison with the classical 1/3 bound. Structural censoring (Model A) and degraded noise (Model C) remove nearly all whole-system phi_s at f = 1, far below 1/3. Behavioral subversion is more tolerant at d = 0: at n = 20, Mobius B2 keeps 0.614919 at f = 6 (30 percent) and falls to 0.071433 at f = 7 (35 percent). Under single-node dissent, Mobius B2 reaches 0 at f = 6 of 20 (30 percent), and the flat ring reaches 0 at f = 1.

## Reproduction

```bash
python org_frontier/studies/pyphi2_adversarial_byzantine_fault_tolerance/study.py
python ci/run_pyphi2_campaign.py --pattern pyphi2_adversarial_byzantine_fault_tolerance
```
