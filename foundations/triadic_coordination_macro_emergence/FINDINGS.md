# FINDINGS — Oracy / Literacy / Algorithmacy Macro Emergence, Actual Causation, & 5-Node Two-Dyad Firms

## Part A: $n = 3$ Canonical Triadic Spectrum (`results/summary.json`)
1. **Oracy (`oracy_direct_dyad`):** `0.0%` `TRUE_MACRO` across all $\epsilon \in \{0.02..0.15\}$ ($\mathbb{E}_\pi[\varphi_s^{\text{micro}}]=0$), passive `S` holds exact `33.3%` share of actual causation.
2. **Literacy (`literacy_moderated_dyad`):** Still **`0.0%` `TRUE_MACRO`** and $\mathbb{E}_\pi[\varphi_s^{\text{micro}}]=0$ across all $\epsilon$, yet unidirectional moderator `S` commands **`58.4%–59.0%`** of total actual causation — higher than every reciprocal mediator! Actual causation tracks local transition leverage, not irreducible triadic mediation.
3. **Algorithmacy (Reciprocal Mediators):**
   - `algorithmacy_mediator_and` (`ats_triad_mediator`): persistent `TRUE_MACRO` across all 4 noise levels (`3.9% / 16.4% / 18.0% / 17.2%`, `2.64x–3.36x` gain; `45.3%` S-share).
   - `algorithmacy_mediator_maj`: low-noise emergence (`3.9% / 9.5%` at `0.02, 0.05`; `56.1%` S-share).
   - `algorithmacy_mediator_xor`: **`96.1%`** (`0.02`, `4.79x`) and **`90.5%`** (`0.05`, `1.75x`) stationary `TRUE_MACRO` mass (`49.4%` S-share).

## Part B: $n = 5$ Coupled Two-Dyad Firms (`results/summary.json`)
- `independent_dyads_observer`: `0.0%` `TRUE_MACRO` across all $\epsilon$.
- `shared_moderator_hub`: `16.1%` (`0.05`), collapses to `0.0%` at `0.10`, `9.3%` (`0.15`).
- Reciprocal algorithmic mediators sustain organizational `TRUE_MACRO` emergence across all $\epsilon \in \{0.05, 0.10, 0.15\}$: `MAJ` rises monotonically (`12.0% -> 19.9% -> 25.3%`), `AND` holds `13.2% / 4.0% / 19.8%`, and `XOR` peaks at **`36.7%`** (`0.05`) and `24.3%` (`0.15`, $\mathbb{E}_\pi[\varphi_s^{\text{macro}}]=0.2291$).
