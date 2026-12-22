# Findings: Channel Bandwidth Asymmetry & Mixed-Radix Algorithmic Compression Bottlenecks (IIT 4.0 2026)

- **PyPhi commit:** `929093f0d152741ae2c10ad6af809eaf34753a51` (`wmayner/pyphi` `main`); **Formalism:** `IIT_4_0_2026`; $\epsilon = 0.05$.
- **Noise:** each node outputs its deterministic target with probability $1-\epsilon$ and each of its other $q_i-1$ states with $\epsilon/(q_i-1)$.
- **Mixed-radix support:** native. `pyphi.Substrate(marginals=[...], alphabet=[qW, qS, qC])` accepts heterogeneous alphabets; `pyphi.analyze(..., compute="full")` and `pyphi.actual.account` run on (2,3,2) and (3,2,3). `pyphi.macro.complexes` is binary-only (`ValueError: the substrate must be binary`), so macro metrics are reported only for (2,2,2). No uniform-(3,3,3) embedding workaround was needed.
- **Actual shares:** $\alpha$ of each causal link split equally among the nodes in its mechanism.

## Results

| Regime | Architecture | States | E_pi[phi_s] | E_pi[Phi] | E_pi[D] | E_pi[R] | W/S/C % | macro phi / TM mass |
|---|---|---:|---:|---:|---:|---:|---|---|
| `(2,2,2)` | `AND` | 8 | 0.01482 | 4.1230 | 3.15 | 4.81 | 27.4/45.3/27.4 | 0.04981 / 16.4% |
| `(2,2,2)` | `MAJ` | 8 | 0.05550 | 13.6016 | 5.21 | 43.93 | 25.4/49.2/25.4 | 0.08637 / 9.5% |
| `(2,2,2)` | `XOR` | 8 | 0.20091 | 2.3227 | 1.91 | 1.78 | 25.3/49.4/25.3 | 0.35172 / 90.5% |
| `(2,2,2)` | `W_AND_NOT_C` | 8 | 0.00000 | 1.2330 | 2.00 | 1.87 | 28.3/48.7/23.0 | 0.22842 / 95.2% |
| `(2,3,2)` | `sum_threshold_asym` | 12 | 0.20568 | 5.1542 | 3.05 | 5.21 | 28.2/43.5/28.2 | n/a (binary-only) |
| `(2,3,2)` | `sum_threshold_sym` | 12 | 0.18709 | 5.5882 | 3.71 | 7.33 | 28.1/43.9/28.1 | n/a (binary-only) |
| `(2,3,2)` | `sum_threshold_strict` | 12 | 0.18709 | 5.5882 | 3.71 | 7.33 | 28.1/43.9/28.1 | n/a (binary-only) |
| `(2,3,2)` | `asymmetric_score` | 12 | 0.10086 | 2.9931 | 2.94 | 2.90 | 25.6/43.4/30.9 | n/a (binary-only) |
| `(2,3,2)` | `parity_rich` | 12 | 0.19127 | 4.7582 | 3.71 | 6.90 | 28.1/43.8/28.1 | n/a (binary-only) |
| `(3,2,3)` | `threshold_bottleneck` | 18 | 0.03683 | 3.8439 | 3.01 | 4.87 | 27.6/44.8/27.6 | n/a (binary-only) |
| `(3,2,3)` | `parity_bottleneck` | 18 | 0.14257 | 2.7073 | 3.76 | 7.02 | 26.2/47.7/26.2 | n/a (binary-only) |
| `(3,2,3)` | `veto_bottleneck` | 18 | 0.00000 | 1.3879 | 2.00 | 1.77 | 28.8/49.3/21.9 | n/a (binary-only) |
| `(3,3,3)` | `mod3_sum` | 27 | 0.20063 | 2.4740 | 1.90 | 1.30 | 25.2/49.6/25.2 | n/a (binary-only) |
| `(3,3,3)` | `avg_floor` | 27 | 0.15977 | 5.7285 | 3.78 | 7.35 | 26.8/46.3/26.8 | n/a (binary-only) |
| `(3,3,3)` | `max_consensus` | 27 | 0.03186 | 6.1010 | 3.19 | 5.25 | 27.4/45.2/27.4 | n/a (binary-only) |
| `(3,3,3)` | `veto_diff` | 27 | 0.17274 | 3.3253 | 1.90 | 1.78 | 25.2/49.6/25.2 | n/a (binary-only) |

## Interpretation

1. **A rich 3-state mediator raises micro integration of consensus-type mediation.** Binary AND has $\mathbb{E}_\pi[\varphi_s]=0.0148$; the (2,3,2) sum-threshold variants reach 0.2057 (asymmetric readout) and 0.1871 (symmetric / strict), comparable to binary XOR (0.2009).
2. **Symmetric and strict threshold readouts are duals.** `sum_threshold_sym` and `sum_threshold_strict` are related by the joint relabeling $(W,S,C)\mapsto(1-W,2-S,1-C)$, so their stationary expectations coincide exactly (5.5882).
3. **Compressing ternary humans through a binary algorithm costs integration for parity but not for veto.** (3,2,3) parity bottleneck $\mathbb{E}_\pi[\varphi_s]=0.1426$ vs full ternary mod3_sum 0.2006; veto bottleneck 0.0000 equals binary W_AND_NOT_C (0.0000), while ternary veto_diff reaches 0.1727.
4. **Relational richness is regime-dependent.** Full ternary max_consensus has the largest $\mathbb{E}_\pi[\Phi]$ among non-binary-baseline cells (6.101); binary MAJ remains the overall maximum (13.602).
5. **Mediator actual-causation share is stable across bandwidth regimes** (S share 43.4–49.6%).

## PyPhi 2.0 Audit

- No crashes, NaNs, or exceptions in `analyze` or `actual.account` on mixed-radix substrates; 0 issues logged.
- `macro.complexes` rejects non-binary substrates: `{"232": "ValueError: the substrate must be binary; got alphabet sizes (2, 3, 2)", "323": "ValueError: the substrate must be binary; got alphabet sizes (3, 2, 3)", "333": "ValueError: the substrate must be binary; got alphabet sizes (3, 3, 3)"}`. This is the known binary-only macro limitation already logged in Wave 98 (`repros/repro_wave98_macro_nonbinary_validation_order.py`), now confirmed for heterogeneous alphabets; no new bug.
