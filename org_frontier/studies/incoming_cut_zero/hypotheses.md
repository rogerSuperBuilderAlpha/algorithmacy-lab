# Why does cutting only the links into the learner score exactly 0?

Fixed before this study's computation (Nov 30, 2026). Follow-up to `why_the_cuts_tie`, backlog item 1.

## Gap

`why_the_cuts_tie` found that, in each of six cases with a negative whole-group score, the incoming-only isolation of L (`0000100001000010000100000`) has system φ = 0. After that cut, the partitioned probability at the specified state equals the forward probability on both the cause side and the effect side, so the log ratio is 0. The two-way and outgoing-only cuts, by contrast, have a larger partitioned probability than the forward probability, and that is what makes their score negative.

The open question is why cutting only the links into L leaves those two probabilities equal, while cutting L's outgoing links raises the partitioned probability.

## What I did before writing this (disclosure, not blind)

I read the published scalar identities (incoming-only φ = 0; partitioned_at_state = forward_at_state; selectivity and forward match the two-way cut; only the partitioned repertoire differs; two-way and outgoing-only have identical repertoires) from `why_the_cuts_tie`. I have not compared full repertoire vectors beyond the specified-state entries already published, and I have not inspected the TPM for whether L's next state depends on the other units when L is on.

## Model

Exactly the `noisy_readers` model and the six published-negative cases from `why_the_cuts_tie`: pairs (2,1), (3,1), (3,2) at state 00001 in "and" e = 0.0 and in "or" e = 0.5, r = 0.1.

For each case:

- The incoming-only and outgoing-only partitions are scored with `evaluate_partition`, and the full forward and partitioned repertoire vectors are recorded on both sides.
- The TPM is inspected for L's next-state rule: for every 5-bit input state, P(L_{t+1} = 1 | state) is recorded. "Does not depend on the other units when L = 1" means: for every pair of states that both have L = 1 and that differ only in S, P1, P2, P3, those probabilities are identical (maximum absolute difference ≤ 1e-12). "Does depend when L = 0" means the corresponding 16 probabilities (all states with L = 0) are not all identical (range > 1e-12).

Controls (a gate; the run stops as written, writes the failure, and scores nothing if they fail): the repo's C1 gate; at (2,1) "and" e = 0.0 state 00001, `sia` recovers the stored whole-group φ −0.16212407515427057 to 1e-9 and the MIP cut string is the published two-way cut `0000100001000010000111110`; and in that same case, `evaluate_partition` on the incoming-only cut recovers system φ = 0 to 1e-12, with partitioned_at_state equal to forward_at_state on both sides (absolute difference ≤ 1e-12).

Vectors are compared with maximum absolute difference. "Identical" means that difference is ≤ 1e-12.

## Outcomes

- H1: in every case, on both the cause side and the effect side, the incoming-only cut's full partitioned repertoire vector equals its full forward repertoire vector (not only the entry at the specified state).
- H2: in every case, on both sides, the outgoing-only cut's full partitioned repertoire vector differs from its full forward repertoire vector.
- H3 (risky, mechanism): in every case, when L = 1, P(L_{t+1} = 1 | state) does not depend on the states of S, P1, P2, and P3. Motivated by L being a latch that is already on in the published state.
- H4 (contrast): in every case, when L = 0, P(L_{t+1} = 1 | state) does depend on the states of S, P1, P2, and P3.

If H1 and H3 both hold, the effect-side reading is that cutting the links into L cannot change the next-state distribution at this state, because those links only feed L, and L's next state does not use them when L is already on. The cause side is then the remaining question if H1 holds there too; anything further is post hoc.

Scored as written. A refuted outcome is reported as refuted. Anything else computed afterwards is labelled post hoc.
