# PyPhi 2.0 Study: Epistemic Echo Chambers, Inter-Bloc Polarization & Bridge Nodes (n = 6, 16, 20)

This study asks when two opinion blocs form separate echo chambers and when cross-bloc bridges join them into one integrated public sphere, under exact IIT 4.0 (2026) on PyPhi PR #187 (404a74b81). Two equal blocs, Bloc A = {0 .. n/2 - 1} and Bloc B = {n/2 .. n - 1}, are linked by five bridge architectures. Every unit has constant fan-in = 3, so the comparison is not confounded by degree.

## Design

- Sizes and solvers: n = 6 with mip_search = "EXACT" (blocs of 3), and n = 16, 20 with mip_search = "UPPER_BOUND" (blocs of 8 and 10), all under IIT_4_0_2026.
- Intra-bloc wiring: each bloc is a 3-parent Mobius ring {i, (i + 1) mod m, (i + m/2) mod m}. For m = 3 this is the full bloc {0, 1, 2}.
- Bridge rule: a bridge replaces a unit's intra-bloc antipodal parent (i + m/2) mod m with its cross-bloc partner, which keeps fan-in = 3.
  1. isolated_chambers: no cross-bloc links (0 cross-bloc links).
  2. one_way_propaganda_bridge: b0 <- a0 and b_mid <- a_mid, so Bloc A feeds Bloc B and Bloc A has no parent in Bloc B (2 cross-bloc links).
  3. single_reciprocal_bridge: a0 <-> b0 (2 cross-bloc links).
  4. double_reciprocal_bridge: a0 <-> b0 and a_mid <-> b_mid (4 cross-bloc links).
  5. mobius_cross_woven: the full n-unit 3-parent Mobius {u, (u + 1) mod n, (u + n/2) mod n} (8, 18 and 22 cross-bloc links at n = 6, 16, 20).
- Mechanisms, calibrated noise epsilon = 0.05:
  - conformist_ising: noisy majority of the 3 parents (echo-chamber reinforcement).
  - deliberative_parity: noisy odd parity of the 3 parents (cross-cutting reason).
- States: consensus (all-1), polarized (Bloc A all-0, Bloc B all-1), and dissent_1 (unit 0 flipped to 0).
- Recorded: whole-system phi_s, partition_score, cut connections, partition parts, and specified_state_certified. At n = 6, maximal_complex() and complexes() for all 5 x 2 x 3 = 30 conditions, with each condition classified as split_two_chambers, split_fragmented_chambers, partial_bridge, unified_public_sphere, single_chamber_only, or no_complex.
- Total: 90 whole-system sia() evaluations.

## Headline Findings

1. All 90/90 evaluations returned specified_state_certified = None, which on PR #187 means every candidate state was compared, so none is uncertified. The n = 16, 20 certification count is 60/60.
2. Under deliberative parity, whole-system phi_s is identical across consensus, polarized, and dissent_1 for every architecture and size. One reciprocal bridge is enough to integrate the blocs, and each added reciprocal bridge pair doubles phi_s:
   - isolated_chambers and one_way_propaganda_bridge: phi_s = 0.00000000 at every size and state.
   - single_reciprocal_bridge: 0.20777591 (n = 6), 0.40755704 (n = 16), 0.33195776 (n = 20).
   - double_reciprocal_bridge: 0.44400349 (n = 6), 0.81511408 (n = 16), 0.66391551 (n = 20), exactly 2.00x the single bridge at n = 16 and n = 20.
   - mobius_cross_woven: 0.44400349 (n = 6), 1.18400930 (n = 16), 1.32783102 (n = 20).
3. Under conformist majority, whole-system phi_s = 0.00000000 in 42/45 evaluations. The only positive cases are mobius_cross_woven in the polarized state: 0.06534037 (n = 6), 0.17127447 (n = 16), 0.21409308 (n = 20). Consensus and single-unit dissent stay at 0.00000000 for every architecture.
4. The one-way propaganda bridge never integrates the whole system (phi_s = 0 in 18/18 evaluations). It has the same number of cross-bloc links as the single reciprocal bridge (2), yet at n = 6 under deliberative parity the single reciprocal bridge unifies all 6 units (phi_s = 0.20777591) while the one-way bridge leaves only the source chamber [0, 1, 2] (phi = 0.22200174) as a complex at consensus and polarized, and no complex at dissent_1. Direction, not link count, decides integration.
5. At n = 6, the complex structure shows the split-to-unified transition directly:
   - Deliberative parity, isolated_chambers: two separate local complexes [0, 1, 2] and [3, 4, 5] (each phi = 0.22200174) at consensus and polarized. At dissent_1 only [3, 4, 5] survives, because the flipped unit 0 lies in Bloc A.
   - Deliberative parity, single_reciprocal_bridge, double_reciprocal_bridge, and mobius_cross_woven: one complex spanning all 6 units in all 9 conditions (9/15 deliberative conditions unified).
   - Conformist majority: 0/15 conditions unified. Consensus yields no complex in any architecture. Polarized and dissent_1 yield only singleton or pair fragments inside one bloc, except mobius_cross_woven polarized, whose maximal complex [2, 5] (phi = 0.14800116) pairs one unit from each bloc.
6. Large-n partition records for deliberative parity are state-invariant: single bridge partition_score 0.0032091105 (n = 16) and 0.0016681294 (n = 20) with 127 and 199 cut connections; double bridge 0.0063680787 and 0.0033195776 with 128 and 200 cut connections and 4 parts; cross-woven 0.0113210289 and 0.0058238203 with 144 and 228 cut connections.

## Reproduction

```bash
python org_frontier/studies/pyphi2_epistemic_echo_chamber_polarization/study.py
python ci/run_pyphi2_campaign.py --pattern pyphi2_epistemic_echo_chamber_polarization
```
