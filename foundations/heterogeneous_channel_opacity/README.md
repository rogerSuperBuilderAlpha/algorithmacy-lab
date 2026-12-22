# Heterogeneous Channel Opacity (ε_H vs ε_A) in Triadic Coordination & Doped Rings

**Study:** Wave 94A (PR #17)  
**Formalism:** IIT 4.0 (2026) via PyPhi 2.0 (`2.0.0rc5.dev206+g929093f0`, `IIT_4_0_2026`)

## Research Question

Does macro causal emergence behave symmetrically when we separate **human-agent channel noise** ($epsilon_H$) from **algorithmic-mediator opacity/noise** ($epsilon_A$), or does an **opaque/noisy algorithm paired with reliable humans** ($epsilon_A gg epsilon_H$) behave fundamentally differently from a **deterministic algorithm paired with noisy humans** ($epsilon_H gg epsilon_A$)?

## Systems Tested (66 Exact Stationary Cells)

1. **System 1 ($n=3$, $5 	imes 5$ grid):** Canonical `algorithmacy_mediator_and` ($W' = S$, $S' = W land C$, $C' = S$), with humans $W, C$ at $epsilon_H in {0.01, 0.05, 0.10, 0.20, 0.35}$ and algorithmic mediator $S$ at $epsilon_A in {0.01, 0.05, 0.10, 0.20, 0.35}$. Computes exact stationary $mathbb{E}_pi[arphi_s^{	ext{micro}}]$, $mathbb{E}_pi[arphi_s^{	ext{macro}}]$, `TRUE_MACRO` count & stationary mass ($pi_{	ext{TM}}$), and full micro CES $mathbb{E}_pi[Phi]$.
2. **System 2 ($n=3$, $5 	imes 5$ grid):** Canonical `algorithmacy_mediator_xor` ($W' = S$, $S' = W oplus C$, $C' = S$), same $5 	imes 5$ grid and exact metrics including full micro CES $mathbb{E}_pi[Phi]$.
3. **System 3 ($n=5$, $4 	imes 4$ grid, 20 exact symmetry orbits/cell):** `majority_ring_n5` with a single `XOR` dopant at node 1 (`MAJ` nodes $0,2,3,4$ at $epsilon_H$; `XOR` dopant node 1 at $epsilon_A$) on ${0.01, 0.05, 0.10, 0.20}^2$.

## Files

- `FINDINGS.md` — Exact empirical findings, asymmetry tables, peak coordinates, and theoretical mechanism.
- `study.py` — Summary & verification entry point for `results/summary.json`.
- `test_study.py` — Fast `pytest` verification suite.
- `results/summary.json` — Full 66-cell exact stationary dataset and asymmetry summaries.

## Running Verification

```bash
pytest foundations/heterogeneous_channel_opacity/test_study.py
python -m foundations.heterogeneous_channel_opacity.study
```
