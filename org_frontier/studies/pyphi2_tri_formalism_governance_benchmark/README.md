# Tri-Formalism Governance Benchmark: IIT 3.0 vs IIT 4.0 (2023) vs IIT 4.0 (2026)

## Question

When we evaluate six canonical governance architectures under all three formalisms supported in PyPhi PR #187 (IIT_3_0, IIT_4_0_2023, and IIT_4_0_2026), where do the formalisms agree on governance rankings and where do they diverge?

## Architecture

We construct six 4-unit governance substrates (controllers [0, 1], workers [2, 3]) matching the campaign's standard update rules:
1. pure_threat: one-way top-down coercive clamping with zero upward feedback.
2. pure_blackmail: state-dependent asymmetric leverage locking workers into compliance when the controller leverage bit is active.
3. pure_inspiration: symmetric conformist Ising alignment on a bidirectional ring with self-coupling.
4. pure_reason: bidirectional deliberative parity cross-checking.
5. majority_consensus: monotone threshold majority voting on each unit's 3-unit neighborhood.
6. mobius_heterarchy: cross-cutting Stark Mobius deliberative network with 10 percent self-blend.

Each architecture is evaluated at both d = 0 (unanimous all-1 state) and d = 1 (single-worker dissent) across all three formalisms, recording whole-system sia().phi, maximal_complex(), and analyze().

## Results (n = 4, 12 Cases)

| Architecture | State | IIT_3_0 sys_phi (mc) | IIT_4_0_2023 sys_phi (mc) | IIT_4_0_2026 sys_phi (mc) |
| --- | --- | --- | --- | --- |
| pure_threat | d = 0 | 0.000000 ([0,1]: 0.185848) | 0.000000 ([0,1]: 0.492974) | 0.000000 ([0,1]: 0.170333) |
| pure_threat | d = 1 | 0.000000 ([0,1]: 0.185848) | 0.000000 ([0,1]: 0.492974) | 0.000000 ([0,1]: 0.170333) |
| pure_blackmail | d = 0 | 0.000000 ([0,1]: 0.188590) | 0.000000 ([0,1]: 0.479928) | 0.000000 ([0,1]: 0.206723) |
| pure_blackmail | d = 1 | 0.000000 ([0,1]: 0.188590) | 0.000000 ([0,1]: 0.479928) | 0.000000 ([0,1]: 0.206723) |
| pure_inspiration | d = 0 | 1.949532 ([0,1,2,3]: 1.949532) | 0.236090 ([0,1,2,3]: 0.236090) | 0.236090 ([0,1,2,3]: 0.236090) |
| pure_inspiration | d = 1 | 0.869871 ([0,1,2,3]: 0.869871) | 0.000000 ([3]: 0.206848) | 0.000000 ([3]: 0.206848) |
| pure_reason | d = 0 | 1.703087 ([0,1,2,3]: 1.703087) | 0.799228 ([0,1,2,3]: 0.799228) | 0.799228 ([0,1,2,3]: 0.799228) |
| pure_reason | d = 1 | 1.703087 ([0,1,2,3]: 1.703087) | 0.799228 ([0,1,2,3]: 0.799228) | 0.799228 ([0,1,2,3]: 0.799228) |
| majority_consensus | d = 0 | 2.006880 ([0,1,2,3]: 2.006880) | 0.000000 ([]: 0.000000) | 0.000000 ([]: 0.000000) |
| majority_consensus | d = 1 | 0.530300 ([0,1,2]: 0.691901) | 0.000000 ([2]: 0.226277) | 0.000000 ([2]: 0.184425) |
| mobius_heterarchy | d = 0 | 1.972473 ([0,1,2,3]: 1.972473) | 1.550215 ([0,1,2,3]: 1.550215) | 0.737698 ([0,1,2,3]: 0.737698) |
| mobius_heterarchy | d = 1 | 1.678325 ([0,1,2,3]: 1.678325) | 1.335966 ([0,1,2,3]: 1.335966) | 1.109354 ([0,1,2,3]: 1.109354) |

## Spearman Rank Correlations and Key Divergences

- Pooled whole-system sys_phi Spearman rho (12 cases): IIT_4_0_2023 vs IIT_4_0_2026 is 0.947598, while IIT_3_0 vs IIT_4_0_2023 is 0.601718 and IIT_3_0 vs IIT_4_0_2026 is 0.529990.
- At d = 0, IIT_3_0 ranks majority_consensus first (2.006880), whereas both IIT 4.0 formalisms assign majority_consensus zero whole-system integration (0.000000) because surplus monotone votes admit a zero-cost directional cut. That difference lowers d = 0 rank correlation to 0.338823 (IIT_3_0 vs 2023) and 0.215614 (IIT_3_0 vs 2026).
- At d = 1, IIT_3_0 keeps pure_inspiration integrated as a whole-system complex (0.869871) and assigns majority_consensus positive phi (0.530300), while both IIT 4.0 formalisms collapse both architectures to zero whole-system integration.
- Between IIT_4_0_2023 and IIT_4_0_2026, there is one ranking inversion across all 12 cases: at d = 0, the 2026 ceiling reduces mobius_heterarchy from 1.550215 to 0.737698, placing pure_reason (0.799228) slightly ahead. At d = 1, 2023 and 2026 agree completely (rho = 1.000000, zero inversions).
- All three formalisms agree completely on coercive capture: pure_threat and pure_blackmail yield sys_phi = 0.000000 and trap maximal_complex() strictly on the controller tier [0, 1] in both states.

## Reproducing

Run:

```bash
python org_frontier/studies/pyphi2_tri_formalism_governance_benchmark/study.py
```
