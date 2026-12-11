# quorum_pair_errors — hypotheses (fixed before computing)

**Question (O01 follow-on).** When the mediator's reading errors are shared by *every* party,
the self-dual majority hub returns to Φ = 0 (`quorum_correlated_errors`, PR #1361; also
`quorum_correlated_noise` on main). What if only two of the three readings share their errors
and the third stays independent?

**Forms (fixed).** Three-party hubs from Probe 464 / Probe 457 (`table_of`, `labels_for`,
`cm_numeric`): OR (1,1,1) quota 1, majority (1,1,1) quota 2, AND (1,1,1) quota 3. Node 0 is S;
parties P1..P3 copy the actual S.

**Error model (fixed).** P3's reading flips independently with probability η. P1 and P2 share a
common-shock mixture: with probability ρ one coin flips both readings (probability η) or neither;
with probability 1 − ρ each flips independently with probability η. Every reading's own flip
rate is η.

**Grid (fixed).** η ∈ {0.1, 0.2}; ρ ∈ {0, 0.25, 0.5, 0.75, 1}; 3 forms × 10 cells = 30 cases.

**Readings.** As in Probe 464: whole-system Φ = max over reachable states (`classify`);
maximizing cores = the cores from `new_big_phi.maximal_complex` whose φ equals the largest core
φ over reachable states.

**Controls (abort if any fails).** C1: Probe 457's `gate_c1`. C2: at ρ = 0 the TPM equals Probe
464's `input_tpm` entrywise (1e-12) and majority whole Φ at η = 0.1 is 0.026981.

## H1 — a pair-shared error keeps majority positive

Majority whole Φ > PHI_EPS in every cell, including ρ = 1.

## H2 — sharing still lowers it

At each η, majority whole Φ at ρ = 1 is strictly below its value at ρ = 0.

## H3 — OR and AND keep the full group

Every maximizing core of OR and of AND is {S, P1, P2, P3} in every cell.

## H4 — OR and AND read the same

|Φ_OR − Φ_AND| ≤ 1e-6 in every cell.

## H5 — majority never binds the full group

No maximizing core of majority is {S, P1, P2, P3} in any cell.

## H6 — at full pair-sharing the independent reader is in the core

At ρ = 1, both η, every maximizing core of majority contains P3.

## Prediction

H1–H5 hold. No strong prior on H6.
