# negative_phi_triads — pre-registered hypotheses (FS-31)

Committed before any diagnostic or scoring script for this study was written or run.
PyPhi pin: `b78d0e342` (venv `/workspace/ties2-venv`, real Graphillion 1.9, not stubbed). Single process (`--jobs 1`).

## Question

Two Dec 13 studies returned negative system Φ on 3-node triads:
`pair_profile_followups` (#1444, noisy XOR/XNOR mediator cells) and `platform_competency_four_node`
(#1448, Keeping Track memory `P' = A OR P` / `A XOR P` under the AND task gate, as low as −0.486295).
What produces the minus sign, how common is it on small triads, and does it change any lab conclusion?

Prior lab work (`negative_phi_source`, `negative_phi_anatomy`, `negative_phi_formula`, `negative_phi_survey`)
found negative Φ on threshold hubs comes from the effect side: PyPhi's signed generalized intrinsic
difference, selectivity × log2(p_uncut / p_cut), with no floor. Whether the same holds for these new
parity and memory-rule triads is not yet tested; that is what Part 1 checks.

## Controls (must pass before hypotheses are scored)

- **C1** (#1444): the 8 XOR/XNOR networks (`fM ∈ {6, 9}`, `fA, fB ∈ {copy, negate}`) × 8 states give
  32 of 64 negative triad Φ at each of e = 0.05, 0.10, 0.20, with negative value −0.569033, −0.331635, −0.128771.
- **C2** (#1448): the platform triad at η = 0.1 under AND has min state Φ −0.486295 across `K_OR` and `K_XOR`
  and max-over-states Φ 0; `S+I` AND max is 1.155438.

## Hypotheses

- **H1 (mechanism, known cases).** In every negative state of C1 and C2, `phi == effect.phi < 0` and `cause.phi ≥ 0`;
  the effect value equals selectivity × log2(p_uncut / p_cut) for the specified effect state, with p_cut > p_uncut
  (the cut makes the specified next state *more* likely). Within 1e-9.
- **H2 (families).** In the Part 2 census (η ∈ {0.01, 0.05, 0.10, 0.20}), negative Φ appears in at least one
  non-monotone form (XOR/XNOR gate or `K_XOR` memory) and in no symmetric monotone form (AND, OR, MAJ).
- **H3 (reachability).** Negative Φ is not confined to states that are unreachable under the noiseless rule:
  at least one negative state has a noiseless predecessor.
- **H4 (side).** Across the whole census no negative Φ has `cause.phi < 0` driving it: every negative is effect-side
  (`phi == effect.phi < 0`).
- **H5 (noise).** The count of negative states does not fall as noise rises: count(0.20) ≥ count(0.10) ≥ count(0.05) ≥ count(0.01).
- **H6 (clamping).** Clamping negative state Φ to 0 changes no form's max-over-states Φ (where max > 0), no
  max-Φ ranking, and no core (`max_subset`); it does change mean-over-states Φ for at least one form.
