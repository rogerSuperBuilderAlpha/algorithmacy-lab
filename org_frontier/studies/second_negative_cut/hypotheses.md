# What is the other negative cut when the learner is on?

Fixed before this study's computation (Nov 30, 2026). Follow-up to `learner_on_negative_phi`, backlog item 1.

## Gap

`learner_on_negative_phi` found that in each of six cases with a negative whole-group score, exactly 2 of the 1,061 partitions are negative. The chosen cut (the MIP) is the same in all six: a two-part split `{S, P1, P2, P3} / {L}` that severs every link between L and the others, including L → S (cut matrix `0000100001000010000111110`). The other negative partition was not identified.

At the same state, the MIP for the pairs that scored zero was the same unit split but with only the links into L severed, not L's outgoing links (cut matrix `0000100001000010000100000`, L → S left intact). That cut is disclosed; it is not assumed to be the second negative cut for the negative pairs.

## What I did before writing this (disclosure, not blind)

I read the published MIP, the partition counts (2 negative, 1,058 positive, 1 zero in each negative case), and the zero-pair MIPs, all from `learner_on_negative_phi`. I have not listed the partitions or looked at any cut matrix other than those published MIPs.

## Model

Exactly the `noisy_readers` model and the six published-negative cases from `learner_on_negative_phi`: pairs (2,1), (3,1), (3,2) at state 00001 in "and" e = 0.0 and in "or" e = 0.5, r = 0.1. For each case, every one of the 1,061 partitions is scored again, and every partition with φ < −1e-12 is recorded (its cut matrix, whether it cuts L → S, and its φ).

The published MIP cut string is `0000100001000010000111110`. The incoming-only isolation of L (the zero-pair MIP) is `0000100001000010000100000`. The outgoing-only isolation of L (only L's links out, including L → S) is `0000000000000000000011110`.

Controls (a gate; the run stops as written, writes the failure, and scores nothing if they fail): the repo's C1 gate, and at (2,1) "and" e = 0.0 state 00001, `sia` recovers the stored whole-group φ −0.16212407515427057 to 1e-9 and the MIP cut string is the published one.

## Outcomes

- H1 (partly known): in every case, exactly two partitions have φ < −1e-12.
- H2: in every case, the second negative partition (the one that is not the published MIP) is also a split of `{S, P1, P2, P3}` against `{L}`.
- H3: the second negative partition is the same cut in all six cases.
- H4 (risky): the second negative partition is the incoming-only isolation of L (`0000100001000010000100000`), so it does not cut L → S. (Motivated by that cut being the MIP for the zero-scoring pairs at this state.)
- H5: if H4 fails, the second negative partition is the outgoing-only isolation of L (`0000000000000000000011110`). Scored only if H4 is refuted; if H4 holds, H5 is recorded as not applicable and is not counted as a refutation.

Scored as written. A refuted outcome is reported as refuted. Anything else computed afterwards is labelled post hoc.
