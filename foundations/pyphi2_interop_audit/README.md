# PyPhi 2.0 Interoperability, Symmetry, & Performance Benchmark Audit for `algorithmacy-lab`

This foundations study documents the empirical interoperability, causal-symmetry, and performance benchmarks of running the `algorithmacy-lab` organizational corpus on PyPhi 2.0 (`main @ 929093f0`, `Substrate/System/analyze`, `IIT_4_0_2026`):
1. **Large-Scale $\Phi$-Structure Serialization:** Exact JSON & msgpack round-trip of a `1.27M`-relation $\Phi$-structure (`d=1 majority_ring_n5`) in **`0.62s`**.
2. **Causal Automorphism Group Verification:** Exact `pyphi.network.automorphisms` detection of the $D_5 \to \mathbb{Z}_2$ (`10 -> 2`) symmetry collapse under single-node AND doping.
3. **25-Form Multi-Era Parity & Macro Throughput:** Verified stationary parity across `IIT_3_0`, `IIT_4_0_2023`, and `IIT_4_0_2026` ($\rho = +0.9961$ all 25; $\mathbb{E}_\pi[\Phi]$ vs $\mathbb{E}_\pi[\varphi_s]$ $\rho = +0.9940$), and `6.67s` wall-time per complete 32-state $n=5$ `pyphi.macro.complexes` stationary census.

## Layout
- `FINDINGS.md`, `study.py`, `test_study.py`, `results/pyphi2_interop_and_performance_benchmark.json`.
