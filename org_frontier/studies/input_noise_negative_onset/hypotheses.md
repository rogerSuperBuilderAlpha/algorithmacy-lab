# input_noise_negative_onset (FS-36) — hypotheses

Committed before any script for this study exists and before any computation for it.

## Question

Backlog item 1 of `negative_phi_cause_vs_effect` (#1456): *Input-noise hubs above η = 0.30: is the first
whole-system negative (between 0.3 and 0.4 per `negative_phi_survey`) effect-side?*

#1456 found that every negative whole-system Φ under independent **output** noise is cause-side and sits at a state
the noise-free rule can never produce. Under **input** noise (the lab's standard quorum model, `input_tpm` of probe 464:
the hub S reads each party through an independent error of rate η, every party copies S exactly) #1456 found no negative
at η ≤ 0.30. This study asks what the first negatives above 0.30 look like.

## Design (fixed here)

- Systems: the same 18 unique hub tables as #1456 Part 1b (k-of-n for n = 2, 3, 4; weighted (2,1,1), (2,1,1,1), (3,2,1,1)
  at every quota; tables that coincide are run once). Input-noise TPM from `probe_input_noise.input_tpm`.
- Rates: η = 0.30, 0.31, …, 0.50 (21 values).
- Measure: exact IIT 4.0 whole-system Φ, `new_big_phi.sia` on all nodes, at every state PyPhi accepts (others raise
  StateUnreachableError and are skipped). For each state: Φ, cause φ, effect φ, the MIP side's specified state,
  p_uncut, p_cut, selectivity, number of noiseless predecessors (under the noise-free table) and party agreement.
- Onset: for every (table, state) whose Φ goes from ≥ 0 at one grid rate to < 0 at the next, bisect the rate to an
  interval of width ≤ 1e-5 and record Φ, cause φ and effect φ at both ends.
- PyPhi `1.2.1.dev1470+gb78d0e342`, at most 2 worker processes. Tolerance 1e-9.

## Controls (must pass before scoring)

- **C1** `high_noise_tie_onset` raw whole-group φ: OR3 (1-of-3) all-zero 0.311846 at η = 0.35 and −0.181471 at 0.36;
  ANY4 (1-of-4) all-zero −0.184887 at 0.33 (within 1e-6).
- **C2** `negative_phi_source`: OR3 η = 0.30 sub-system {S,P1} at 0000: φ −0.131783 = effect φ, cause φ 0.339799.
- **C3** Bit-flip duality: dual tables give identical Φ, cause φ and effect φ at bit-flipped states (max diff < 1e-9).
- **C4** η = 0.50: S ignores the parties, so Φ = 0 (|Φ| ≤ 1e-9) at every state of every table.

## Hypotheses and predicted verdicts

- **H1 (backlog question).** For every table that has a whole-system negative below η = 0.50, the first negative
  (the state(s) at the upper end of the earliest onset interval) is effect-side: effect φ < 0 and cause φ ≥ 0.
  *Predicted: SUPPORTED* (low confidence; by analogy with the effect-side sub-system negative of `negative_phi_source`).
- **H2.** Every negative in the grid equals its side's selectivity × log2(p_uncut / p_cut), with p_cut > p_uncut
  (within 1e-9). *Predicted: SUPPORTED.*
- **H3.** Every negative state has at least one noiseless predecessor, so the #1456 reachability law (negatives only
  at noiselessly unreachable states) does not carry over to input noise. *Predicted: SUPPORTED.*
- **H4.** Only the unanimous hubs (1-of-n and n-of-n) have any whole-system negative for η < 0.50; every split-quorum and
  mixed weighted table stays ≥ 0. *Predicted: SUPPORTED.*
- **H5.** Every onset is a jump, not a smooth crossing: at each onset interval, Φ at the lower end is ≥ 0.05 and Φ at
  the upper end is ≤ −0.05. *Predicted: SUPPORTED.*
- **H6.** Once a (table, state) is negative at a grid rate it stays negative at every higher grid rate below 0.50.
  *Predicted: SUPPORTED.*
- **H7.** Every table keeps at least one state with Φ > 0 at every η < 0.50, so max-over-states Φ never drops to 0 or
  below because of negatives. *Predicted: SUPPORTED.*

## Values seen beforehand

The C1 and C2 values (published in `high_noise_tie_onset` and `negative_phi_source`), the `negative_phi_survey` table
(sub-system negatives for OR3/AND3, ANY4/ALL4 at 0.3–0.45 and 2of4/3of4 at 0.45) and #1456's Part 1b results at η ≤ 0.30.
No whole-system side (cause vs effect) of any input-noise negative has been computed before this commit.
