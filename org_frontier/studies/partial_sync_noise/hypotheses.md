# Partial synchrony with mediator noise: can misreading rescue a group that takes turns?

Fixed before this study's computation (Nov 28, 2026).

## Gap

`partial_sync_quorum` (75 ordered update schedules, no noise) found OR3 and AND3 bind the whole group
only under 13 schedules (S in the first block with at least one party), and MAJ3 under none. Noise is
what lets the synchronous MAJ3 hub bind its whole group (whole Φ 0.026981 at r = 0.1, `noise_placement`).
Its backlog item 3 asks whether the same noise helps once members take turns. `update_order_quorum`
left noise out because a noisy sequential composition is not conditionally independent.

## Model

Mediator S over three parties (OR3, MAJ3, AND3; parties copy S). The mediator misreads each party
independently with probability r at the moment it reads. Nodes update in ordered blocks (the 75 ordered
partitions of {S,P1,P2,P3}). Only schedules in which S is in the **last** block are computed: then every
party is deterministic given the previous state and S alone is random, so the transition matrix is
conditionally independent and PyPhi can take it exactly. Schedules with S before some party make the
parties copy a random S and are out of scope (no projection is used). r ∈ {0.05, 0.1, 0.2}.

Controls: r = 0 reproduces the `partial_sync_quorum` results for the same schedules; the one-block
schedule equals `input_tpm` at r (1e-12) and MAJ3 whole Φ at r = 0.1 is 0.026981 (1e-6).

## Outcomes (threshold 1e-9)

- H1: whole Φ ≤ 1e-9 in every S-last schedule except the one-block (synchronous) schedule, for all
  three forms and all three r. Reason: any party that updates before S's block is overwritten from S
  before anyone reads it, so its previous state influences nothing.
- H2: the synchronous schedule gives MAJ3 whole Φ > 1e-9 at all three r, and OR3 and AND3 stay > 1e-9.
- H3: in every schedule where the top unit is {S} alone at r = 0, its Φ at r = 0.2 is strictly below
  its Φ at r = 0.05, which is strictly below 1.0.
- H4: noise leaves the identity of the top unit unchanged: the set of top tie sets at each r equals
  the r = 0 set, for MAJ3 in all its non-synchronous S-last schedules.
- H5: for OR3 schedules whose top unit at r = 0 is {S, P_k} (Φ 2.0), top Φ at r = 0.1 is below 2.0.

The result is scored as stated; a refuted outcome is reported as refuted.
