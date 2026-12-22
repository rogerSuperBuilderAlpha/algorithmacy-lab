# Stochastic Resonance & Fine-Grained 14-Point Noise Phase Diagram Across 8 Canonical Triads

**Study:** Wave 110 (PR #33)  
**Formalism:** IIT 4.0 (2026) via PyPhi 2.0 (`929093f0`, `IIT_4_0_2026`)

## Question

How do micro integration, full-CES structure, and macro causal emergence respond as noise rises from near-deterministic (`eps = 0.001`) to near-random (`eps = 0.45`)? Is there stochastic resonance, a noise level where a quantity peaks above its low-noise value?

## Design

- Noise levels (14): `0.001, 0.005, 0.01, 0.02, 0.05, 0.08, 0.10, 0.15, 0.20, 0.25, 0.30, 0.35, 0.40, 0.45`.
- Triads (8), nodes `W` = 0, `S` = 1, `C` = 2:
  - `oracy_ring`: `W'=C`, `S'=S`, `C'=W`
  - `literacy_moderator`: `W'=C&S`, `S'=S`, `C'=W&S`
  - Mediator triads `W'=S`, `C'=S`, `S'=f(W,C)` with `f` = `AND`, `OR`, `MAJ(W,S,C)`, `XOR`, `W_AND_NOT_C`, `NAND`
- Noise: `TPM = (1-eps) * TPM_det + eps * (1 - TPM_det)`.
- Per cell: exact stationary `π`, `E_π[φ_s]`, full-CES `E_π[Φ]`, `E_π[|D|]`, `E_π[relations]`, `E_π[φ_s^macro]` from `pyphi.macro.complexes`, and `TRUE_MACRO` mass, both strict (`φ_macro > φ_micro + 1e-6` with a coarse-grained unit) and tie-inclusive (`φ_macro ≥ φ_micro − 1e-6`).
- 112 cells, 56 s.

## Files

- `FINDINGS.md`: resonance table, full cell table, AND/OR comparison, takeaways.
- `study.py`, `test_study.py`: summary and pytest checks.
- `results/summary.json`: all cells, per-state records, resonance summary, audit.
