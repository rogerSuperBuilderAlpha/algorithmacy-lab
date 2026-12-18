# negative_phi_cause_vs_effect — pre-registered hypotheses (FS-32)

Committed as the first commit on `study/dec13-negative-phi-cause-effect`, before any study code was
written or run. Follows up `negative_phi_triads` (FS-31, #1449).

PyPhi: `/workspace/obgs-venv`, `1.2.1.dev1470+gb78d0e342` (pin `b78d0e342`). In this venv `graphillion` is a one-file
stub exposing only `setset`; system Φ (`new_big_phi.sia`) does not use Graphillion's relation enumeration, and
controls C1–C4 check that published values are reproduced exactly. At most 2 worker processes (`--jobs 2`).

## Question

In #1449 every negative whole-system Φ on 3-node triads had two properties: it was **cause-side**
(`phi == cause.phi < 0`, `effect.phi > 0`) and it sat in a **noiselessly unreachable** state (no state maps to it
under the noise-free rule). Earlier lab work (`negative_phi_source`, `negative_phi_anatomy`) found **effect-side**
negatives, but on sub-systems of threshold hubs and on hubs with input-observation noise. Does the two-part law hold
for whole systems beyond 3-node triads?

## Systems

Exact whole-system Φ, `new_big_phi.sia` on all nodes, at η ∈ {0.05, 0.10, 0.20, 0.30}. For every state we record
`sia.phi`, `sia.cause.phi`, `sia.effect.phi`, the specified-state probabilities (uncut, cut) and selectivity on both sides,
the noiseless predecessor count, and the smallest number of bit flips between the state and any noiseless image.

- **Part 1a — threshold hubs, output noise (the #1449 noise model).** Hub S reads parties P1..Pn and fires when
  the weighted sum reaches the quota; each party copies S; every node's output flips with probability η.
  All 2^(n+1) states. Tables: unweighted k-of-n for n = 2, 3, 4 (k = 1..n); weighted (2,1,1) q = 1..4,
  (2,1,1,1) q = 1..5, (3,2,1,1) q = 1..7. Identical truth tables are computed once (e.g. (2,1,1) q = 1 is 1-of-3).
  **Compute-saving design (fixed now):** flipping every bit maps a hub with table f onto the hub with the dual table
  f*(x) = 1 − f(¬x) at the flipped state, and the noise is symmetric, so Φ, cause.phi and effect.phi must match
  exactly. All n = 2 and n = 3 tables are computed directly; for n = 4 (5 nodes, 32 states) one member of each dual
  pair is computed, plus both members of the 1-of-4 / 4-of-4 pair as the duality check C5. Dual partners are
  then filled in by the bit flip and reported as such.
- **Part 1b — threshold hubs, input noise (the lab's standard quorum model, `input_tpm`).** Same tables, every one
  computed directly; S observes each party with error η, parties copy S exactly. Only noisy-reachable states can be
  analysed (parties all equal), 4 per hub.
- **Part 2 — 4-node forms, output noise, all 16 states.** Symmetric all-AND, all-OR, all-MAJ, all-XOR (each node
  reads the other three); the eight #1448 four-node platform forms (second worker W2 or second client C2,
  S+I or S+I+K, AND or XOR arbiter); a directed 4-ring of copies, a 4-ring with one NOT, and a directed chain
  (head keeps its own value, each later node copies the one before).

## Controls (must pass before hypotheses are scored)

- **C1 (#1449 / #1444).** The 8 XOR/XNOR mediator networks at e = 0.10 give 32 of 64 negative states, each
  −0.331635, all cause-side, all noiselessly unreachable.
- **C2 (#1449 / #1448).** The `S+I` AND platform triad at η = 0.1, state (A,P,C) = (1,1,0): Φ = −0.552724, cause-side,
  with 0 noiseless predecessors (P' = C' = A, so P ≠ C cannot be produced). Max over states 1.155438.
- **C3 (#1448).** Four-node W2 S+I AND at η = 0.1 has max-over-states Φ 1.218911; W2 S+I+K AND has 1.423688.
- **C4 (effect-side detector, `negative_phi_source`).** The input-noise OR3 hub at η = 0.3, sub-system {S, P1}, state 0000
  gives Φ = −0.131783 with effect.phi = −0.131783 and cause.phi = 0.339799, so the harness can see an effect-side negative.
- **C5 (duality).** For 1-of-4 and 4-of-4 output-noise hubs, every state's (phi, cause.phi, effect.phi) equals the dual
  hub's value at the bit-flipped state within 1e-9, at all four η. Same check on every n = 2 and n = 3 dual pair.

## Hypotheses (tolerance 1e-9; "negative" means Φ < −1e-9)

- **H1 (cause side).** In Parts 1a and 2, every negative whole-system Φ is cause-side: `phi == cause.phi < 0` and
  `effect.phi ≥ 0`. No effect-side and no both-side negative.
- **H2 (formula).** Every negative in Parts 1a and 2 equals selectivity × log2(p_uncut / p_cut) on the cause side, with
  p_cut > p_uncut.
- **H3 (unreachability).** In Parts 1a and 2, every negative sits in a state with 0 noiseless predecessors.
- **H4 (not sufficient).** Unreachability alone does not force a negative: at least one noiselessly unreachable state in
  Parts 1a or 2 has Φ > 1e-9.
- **H5 (input-noise hubs).** Part 1b has no negative whole-system Φ at any η ≤ 0.30 (`negative_phi_survey` saw the full group go
  negative only between 0.3 and 0.4).
- **H6 (noise).** For every form, the number of negative states is the same at all four η.
- **H7 (clamping).** Replacing negative Φ by 0 changes no form's max-over-states Φ, no max-Φ state, and no max-Φ ranking
  (within each part and η); it changes mean-over-states Φ for at least one form.

## Exploratory (no verdict)

For negative, zero and positive states: noiseless predecessor count, minimum flips to the nearest noiseless image,
and, for hubs, whether all parties agree with each other and with S.
