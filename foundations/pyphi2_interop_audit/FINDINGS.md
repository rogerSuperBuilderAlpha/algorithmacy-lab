# FINDINGS — PyPhi 2.0 Interoperability, Automorphism Verification, & Throughput Benchmarks

## Verified Benchmarks (`results/pyphi2_interop_and_performance_benchmark.json`)
1. **1.27M-Relation Serialization Round-Trip (`0.62s`):** Full JSON and msgpack round-trip of `d=1 majority_ring_n5` (`~1.27M` relations) completes in `0.62s` with exact numeric and structural equality.
2. **Exact Automorphism Collapse ($D_5 \to \mathbb{Z}_2$):** PyPhi 2.0 verifies `10` causal automorphisms for symmetric `majority_ring_n5` ($d=0$) and exactly `2` for single-node AND-doped `majority_ring_n5` ($d=1$).
3. **Corpus Parity & Parallel Throughput:** Across all 25 foundational triads, stationary `IIT_4_0_2023` and `IIT_4_0_2026` rankings agree at $\rho = +0.9961$, stationary $\mathbb{E}_\pi[\Phi]$ agrees with $\mathbb{E}_\pi[\varphi_s]$ at $\rho = +0.9940$, and a full 32-state $n=5$ `macro.complexes` stationary census executes in `6.67s`.
