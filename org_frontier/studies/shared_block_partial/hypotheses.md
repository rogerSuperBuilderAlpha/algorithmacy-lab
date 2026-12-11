# shared_block_partial — hypotheses (fixed before computing)

**Question.** In `quorum_shared_block` (#1366), a 3-of-5 majority hub's whole-system Φ was
0.004260 with independent errors, but 0 when two readings fully shared their errors (k = 2) and
−0.067251 when three did (k = 3). Does Φ slide down as sharing grows, or fall off a cliff only at
full sharing? And does the negative value appear before full sharing?

**Form (fixed).** 3-of-5 unit-weight hub (`table_of((1,1,1,1,1), 3)`, `labels_for(5)`), parties
copy the actual S.

**Error model (fixed).** The readings of P1..Pk share errors through a mixture. With probability ρ,
one coin flips all k (probability η) or none. With probability 1 − ρ, each of the k flips
independently with probability η. The other readings flip independently with probability η. This
is #1364's pair model extended to a block of k.

**Grid (fixed).** k ∈ {2, 3}; η ∈ {0.1, 0.2}; ρ ∈ {0, 0.25, 0.5, 0.75, 1}. 20 cases. The ρ = 0
cases are the same for both k and are computed twice as a check.

**Reading.** Whole-system Φ = max over reachable states (`classify`).

**Controls (abort if any fails).**
- C1: Probe 457 `gate_c1`.
- C2: at η = 0.2, ρ = 0 gives 0.004260 (`five_six_node_quorum_ties`, main), and ρ = 1 gives
  0.000000 (k = 2) and −0.067251 (k = 3), as in #1366 (±5e-7).

## H1 — two shared readings: positive until full sharing

k = 2: whole Φ > PHI_EPS for every ρ < 1, at both η.

## H2 — two shared readings: it slides

k = 2: whole Φ strictly decreases across ρ = 0, 0.25, 0.5, 0.75, 1, at both η.

## H3 — three shared readings: not positive at full sharing

k = 3, ρ = 1: whole Φ ≤ PHI_EPS at both η.

## H4 — three shared readings: positive until full sharing

k = 3: whole Φ > PHI_EPS for every ρ < 1, at both η.

## H5 — the negative value needs full sharing

No case with ρ < 1 has whole Φ < −PHI_EPS.

## Prediction

H1, H2, H3 and H5 hold. H4 is less sure.
