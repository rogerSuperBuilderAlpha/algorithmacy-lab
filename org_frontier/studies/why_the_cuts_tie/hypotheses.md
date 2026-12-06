# Why do the two-way cut and the outgoing-only cut have the same score?

Fixed before this study's computation (Nov 30, 2026). Follow-up to `second_negative_cut`, backlog item 1.

## Gap

`second_negative_cut` found that, in each of six cases with a negative whole-group score, exactly two of 1,061 partitions are negative, and they have exactly the same φ (relative error 0). Both isolate the learner L from the other four units. The published MIP severs every link in both directions (`0000100001000010000111110`). The other cut severs only L's outgoing links, including L → S (`0000000000000000000011110`). So cutting the links into L, on top of cutting L's outgoing links, does not change the score at this state.

The open question is why. This study asks whether that is because the cause and effect repertoires themselves do not change when the incoming links are also cut.

The incoming-only isolation of L (`0000100001000010000100000`) is not one of the two negative cuts. It is included here as a contrast: are the incoming links idle in general, or only once the outgoing links are already cut?

## What I did before writing this (disclosure, not blind)

I read the published cut strings, the exact φ tie, and the finding that the incoming-only isolation is not a negative cut, all from `second_negative_cut` and `learner_on_negative_phi`. I have not compared cause or effect repertoires, selectivity, or the incoming-only cut's φ across these six cases.

## Model

Exactly the `noisy_readers` model and the six published-negative cases from `second_negative_cut`: pairs (2,1), (3,1), (3,2) at state 00001 in "and" e = 0.0 and in "or" e = 0.5, r = 0.1.

For each case, three named partitions are scored with `evaluate_partition` (not a fresh scan of all 1,061):

- two-way: `0000100001000010000111110`
- outgoing-only: `0000000000000000000011110`
- incoming-only: `0000100001000010000100000`

For each partition, the cause side and the effect side are recorded: selectivity, the full forward repertoire, the full partitioned repertoire, the scalar φ of that side, and the partition's system φ.

Controls (a gate; the run stops as written, writes the failure, and scores nothing if they fail): the repo's C1 gate; at (2,1) "and" e = 0.0 state 00001, `sia` recovers the stored whole-group φ −0.16212407515427057 to 1e-9 and the MIP cut string is the published two-way cut; and in that same case, `evaluate_partition` on the two-way cut and on the outgoing-only cut both recover that same stored φ to 1e-9.

Vectors are compared with maximum absolute difference. "Identical" means that difference is ≤ 1e-12.

## Outcomes

- H1: in every case, the two-way cut and the outgoing-only cut have identical cause-side forward repertoires, identical cause-side partitioned repertoires, and identical cause-side selectivity.
- H2: in every case, the same three identities hold on the effect side.
- H3 (contrast): in every case, the incoming-only cut is not identical to the two-way cut on both sides: at least one of the cause or effect partitioned repertoires differs. (If this holds together with H1 and H2, the incoming links are not idle in general; they are idle only once the outgoing links are already cut.)
- H4: in every case, the incoming-only cut's system φ differs from the two-way cut's system φ (absolute difference > 1e-12).

Scored as written. A refuted outcome is reported as refuted. Anything else computed afterwards is labelled post hoc.
