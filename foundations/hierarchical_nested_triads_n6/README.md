# Hierarchical Composition of Triads ($n = 6$ Coupled & Nested Triads)

**Study:** Wave 99A (PR #22)  
**Formalism:** IIT 4.0 (2026) via PyPhi 2.0 (`2.0.0rc5.dev206+g929093f0`, `IIT_4_0_2026`)

## Research Question

When two $n = 3$ algorithmic triads are composed into an $n = 6$ organization ($2^6 = 64$ states), does the organization remain **modular** (splitting into disjoint sub-complexes) or **fuse into a single unified $n = 6$ complex** — and does fusion occur at the **micro** level or via **macro** coarse-graining?

## Architectures Tested (5 Architectures × $epsilon in {0.05, 0.10}$, Exact Automorphism-Verified Orbits)

1. `two_isolated_triads_xor` (21 orbits): Disconnected `(W1,S1,C1)` and `(W2,S2,C2)` `XOR` triads (separability baseline).
2. `bridged_triads_human_link` (36 orbits): Coupled ONLY via human-to-human `MAJ` link `C1 <-> W2` (`C1'=MAJ(S1,C1,W2)`, `W2'=MAJ(C1,W2,S2)`; mediators stay local `S1'=W1^C1`, `S2'=W2^C2`).
3. `bridged_triads_algo_link_xor` (21 orbits): Coupled ONLY via algorithm-to-algorithm `XOR` link (`S1'=W1^C1^S2`, `S2'=W2^C2^S1`; humans stay local).
4. `bridged_triads_algo_link_maj` (21 orbits): Coupled ONLY via algorithm-to-algorithm `MAJ` link (`S1'=MAJ(W1^C1,S1,S2)`, `S2'=MAJ(W2^C2,S2,S1)`; humans stay local).
5. `nested_meta_triad_xor` (40 orbits): 3-tier executive hierarchy `(W1,W2)->S1`, `(W2,W3)->S2`, `(S1,S2)->E`, with executive feedback `E->W2`, `S1->W1`, `S2->W3`.

All 10 runs compute exact stationary $pi$, micro $mathbb{E}_pi[arphi_s^{	ext{micro}}]$, full micro CES $mathbb{E}_pi[Phi]$ (distinctions & analytical relations), and exact `macro.complexes` decomposition.

## Files

- `FINDINGS.md` — Full empirical table, complex-fusion breakdown, and theoretical takeaway.
- `study.py` — Summary & verification entry point for `results/summary.json`.
- `test_study.py` — Fast `pytest` verification suite.
- `results/summary.json` — Full 10-run exact stationary dataset.

## Running Verification

```bash
python -m pytest -v foundations/hierarchical_nested_triads_n6/test_study.py
python -m foundations.hierarchical_nested_triads_n6.study
```
