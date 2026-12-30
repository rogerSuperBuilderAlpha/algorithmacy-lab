# PyPhi 2.0 Study: Triadic vs Dyadic vs Tetradic Relational Primitives (n = 4, 5, 6, 16, 20)

This study asks whether triadic (k = 3) Mobius relational primitives maximize irreducible integrated information compared with dyadic (k = 2) and tetradic (k = 4) architectures, under IIT 4.0 (2026) on PyPhi PR #187 (404a74b81), with calibrated noise epsilon = 0.05.

## Design

- Sizes and solvers: n = 4, 5, 6 with mip_search = "EXACT"; n = 16, 20 with mip_search = "UPPER_BOUND".
- Recorded: phi_s, partition_score, phi_s_per_edge = phi_s / n_edges (n_edges counts every parent link, including self-parents), cut connections, partition parts, and specified_state_certified. At n = 4, 5, 6 and d = 0, exact big_phi, n_distinctions, and n_relations from pyphi.analyze(). The n = 6 structure computation was fast (under 0.5 s per case), so it is included.
- Architectures, parents of unit u:
  1. dyadic_ring (k = 2): (u, (u + 1) mod n), 2n edges.
  2. dyadic_mobius_alternating (k = 2): the primary rule (even u: (u, (u + 1) mod n); odd u: (u, (u + n//2) mod n)) is strongly connected only at n = 6 (not at n = 4, 5, 16, 20). The fallback odd-u rule ((u + 1) mod n, (u + n//2) mod n) is strongly connected at every n and is used at every n, so the architecture is defined the same way at each size. Under this fallback, every odd unit lacks itself as a parent. Exact parent sets and connectivity flags are in architecture_records.
  3. triadic_ring (k = 3): (u, (u - 1) mod n, (u + 1) mod n), 3n edges.
  4. triadic_mobius (k = 3): (u, (u + 1) mod n, (u + n//2) mod n), 3n edges.
  5. tetradic_mobius (k = 4): (u, (u - 1) mod n, (u + 1) mod n, (u + n//2) mod n), 4n edges.
- Mechanisms: deliberative_parity (parity of the parents) and conformist_majority (majority of the parents; for even k a tie goes to the unit's own state u). For odd units of dyadic_mobius_alternating, u is not a parent, so a tie cannot read u; those ties are unbiased, P(next = 1) = 0.5. Setting those ties to 0 or to 1 instead also gives phi_s = 0 at n = 4, 5, 6.
- States: d = 0 (all-1) and d = 1 (unit 0 flipped to 0).
- Scope note: at n = 20, tetradic_mobius (k = 4) is not evaluated. One UPPER_BOUND sia() call on it did not finish within a 200 s timing probe, so n = 20 covers k <= 3 only. Its table entries are null.
- Bonus at n = 5, EXACT, triadic_mobius wiring: 3-way parity a XOR b XOR c, majority(a, b, c), and AND(a, b) XOR c, with a = u, b = (u + 1) mod n, c = (u + n//2) mod n.
- Total: 96 sia() evaluations, 30 exact structure computations, and 6 bonus evaluations.

## Headline Findings

1. All 36/36 large-n evaluations returned specified_state_certified = None, which on PR #187 means every candidate state was compared. All evaluated architectures are strongly connected.
2. Under deliberative parity at d = 0, small systems tie on phi_s and triadic_mobius separates only at large n:
   - n = 4: dyadic_ring, dyadic_mobius_alternating, triadic_ring, triadic_mobius all 0.29600233; tetradic_mobius 0.12499766.
   - n = 5: dyadic_mobius_alternating, triadic_ring, triadic_mobius 0.37000291; dyadic_ring and tetradic_mobius 0.00000000.
   - n = 6: dyadic_ring, triadic_ring, triadic_mobius, tetradic_mobius 0.44400349; dyadic_mobius_alternating 0.00000000.
   - n = 16: triadic_mobius 1.18400930 leads triadic_ring 0.81511408, tetradic_mobius 0.79669589, dyadic_ring 0.68768471, and dyadic_mobius_alternating 0.00000000.
   - n = 20 (k <= 3): triadic_mobius 1.32783102 leads dyadic_mobius_alternating 0.73000525, triadic_ring 0.66391551, and dyadic_ring 0.59194840.
3. Under deliberative parity at d = 1 (single dissent), triadic_mobius is the only architecture with phi_s > 0 at n = 6 (0.44400349), and it leads at n = 16 (1.18400930) and n = 20 (1.32783102), where triadic_ring is the only other positive architecture (0.81511408 and 0.66391551). At n = 4 both triadic architectures give 0.29600233 and all others 0. At n = 5 every architecture gives 0.37000291.
4. Per relational link, dyadic wiring is most efficient at small n whenever it is positive: phi_s_per_edge 0.03700029 for a positive dyadic architecture against 0.02466686 for a triadic one at n = 4, 5, 6 (d = 0), because the tied phi_s is spread over 2n links instead of 3n. At n = 16 (d = 0) triadic_mobius has the highest phi_s_per_edge (0.02466686 vs 0.02149015 for dyadic_ring). At n = 20 (d = 0) triadic_mobius (0.02213052) is above dyadic_mobius_alternating (0.01825013). At d = 1, triadic_mobius has the highest phi_s_per_edge at n = 6, 16, 20.
5. partition_score under deliberative parity is highest for triadic_mobius in every evaluated case where any architecture is positive, at both d = 0 and d = 1. Examples at d = 0: n = 4, 0.2262696942; n = 5, 0.1535401496; n = 6, 0.0972420948; n = 16, 0.0113210289; n = 20, 0.0058238203.
6. Conformist majority gives phi_s = 0.00000000 in all 48 majority evaluations, at every architecture, size, and state.
7. Exact big_phi at d = 0 does not follow phi_s:
   - Deliberative parity: dyadic_ring has the largest big_phi at n = 4 (86.758205) and n = 6 (141713.143152, with 2,696,060 relations). At n = 5 the two triadic architectures tie for the largest (446.557135, 2,047 relations). dyadic_mobius_alternating has big_phi = 0.000000 at n = 4 even though its phi_s is 0.29600233.
   - Conformist majority: although phi_s = 0, big_phi is large. triadic_mobius is largest at n = 4 (1200.791459) and n = 5 (1048997.322343); at n = 6 tetradic_mobius is largest (33448058046.205948, 957,608,517,113 relations) against triadic_mobius 360160617.175555.
8. Bonus, n = 5 triadic_mobius wiring, the irreducibility premium of 3-way parity:
   - d = 0: parity phi_s 0.37000291 (partition_score 0.1535401496); majority 0.00000000; AND(a, b) XOR c 0.00000000. The premium over both is 0.37000291.
   - d = 1: parity 0.37000291 (partition_score 0.1535401496); majority 0.00000000; AND(a, b) XOR c 0.37000291 (partition_score 0.1154232962). Parity keeps the same phi_s as AND XOR under dissent, with a higher partition_score, and keeps its premium over majority.
   - big_phi again diverges from phi_s: majority at d = 0 has big_phi 1048997.322343 with phi_s 0, while parity has 446.557135 (d = 0) and 385.765633 (d = 1).

Overall, triadic_mobius does not uniquely maximize phi_s at n = 4, 5, 6, where several architectures tie. It is the unique maximum at n = 16 and n = 20, and it is the architecture that most consistently keeps phi_s > 0 under single-unit dissent. It maximizes partition_score throughout, and it does not maximize big_phi in general.

## Reproduction

```bash
python org_frontier/studies/pyphi2_triadic_vs_dyadic_primitive_integration/study.py
python ci/run_pyphi2_campaign.py --pattern pyphi2_triadic_vs_dyadic_primitive_integration
```
