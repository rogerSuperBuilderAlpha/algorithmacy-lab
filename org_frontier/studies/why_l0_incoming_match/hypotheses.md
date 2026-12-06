# Why do (3,1) and (3,2) have the same incoming-only score when the learner is off?

Fixed before this study's computation (Nov 30, 2026). Follow-up to `incoming_zero_other_states` and item 2 of `why_incoming_zero_cause/BACKLOG.md`.

## Gap

`incoming_zero_other_states` found that the incoming-only isolation of L scores a small positive number at every reachable state with L = 0, and that in both the "and" and the "or" cells the (3,1) and (3,2) values match. The published write-up reported matching ranges. The same published results file already lists the scores state by state; those per-state scores are also identical for (3,1) and (3,2) at every reachable L = 0 state (2 states in each "and" network, 16 in each "or" network). The open question is why.

In the `noisy_readers` TPM, S uses the first quota when L = 0 and the second quota when L = 1. L's next state does not use either quota: it stays on if it is already on, and otherwise turns on only if S is on and all three parties are on. The parties do not use the quotas. So the second quota is used only in TPM rows whose input has L = 1. That suggests that, starting from an L = 0 state, the next-state calculation does not see the second quota at all, which would make (3,1) and (3,2) the same on the forward-looking side. The backward-looking side can still see L = 1 input rows, where the second quota does matter, so those might differ.

## What I did before writing this (disclosure, not blind)

I read the published results of `incoming_zero_other_states` and `why_incoming_zero_cause`, including the per-state incoming φ values in `incoming_zero_other_states/results/results.json` (the (3,1) and (3,2) L = 0 scores are identical state by state, not only as ranges) and the featured (2,1) "and" e = 0.0 L = 0 scalars (incoming φ = 0.011352526476231807 at 00000 and 0.012877396281804211 at 10000; the next-state list changes after the incoming-only cut). I read `learner_tpm` in `noisy_readers/run.py` to see when each quota is used. I have not compared TPM rows or full repertoires of (3,1) against (3,2), and I have not inspected any new network or state.

## Model

Exactly the six published networks from `incoming_zero_other_states`: pairs (2,1), (3,1), (3,2) in "and" e = 0.0 and in "or" e = 0.5, r = 0.1. Every reachable L = 0 state of each network is scored. (2,1) is the contrast: its first quota differs from 3, so it should not match (3,1) or (3,2).

For each reachable L = 0 state:

- The TPM rows of all 16 input states with L = 0 are recorded (all five next-state probabilities).
- The full next-state (effect) repertoire of the whole group is recorded, intact and after `apply_cut` of the incoming-only partition `0000100001000010000100000`.
- The full 32-slot cause repertoire is recorded, intact and after that cut.
- Incoming-only system φ is recorded with `evaluate_partition`.

"Identical" for vectors means maximum absolute difference ≤ 1e-12. "Identical" for scalars means absolute difference ≤ 1e-12.

Controls (a gate; the run stops as written, writes the failure, and scores nothing if they fail): the repo's C1 gate; at (2,1) "and" e = 0.0 state 00001, `sia` recovers the stored whole-group φ −0.16212407515427057 to 1e-9 and the MIP cut string is the published two-way cut `0000100001000010000111110`; `evaluate_partition` on the incoming-only cut recovers system φ = 0 to 1e-12 at that same on-state; and at 00000 in that same network, incoming-only φ recovers the published 0.011352526476231807 to 1e-12.

## Outcomes

- H1: in each cell, the 16 TPM rows with L = 0 are identical for (3,1) and (3,2). Motivated by the second quota being unused whenever L = 0.
- H2: at every reachable L = 0 state, the full next-state repertoire, intact and after the incoming-only cut, is identical for (3,1) and (3,2). Motivated by H1: the next-state calculation starting from L = 0 only uses L = 0 TPM rows.
- H3: at every reachable L = 0 state, incoming-only φ is identical for (3,1) and (3,2). This restates the published per-state identity as a scored outcome of this run.
- H4 (risky): at every reachable L = 0 state, the full 32-slot cause repertoire, intact and after the incoming-only cut, is identical for (3,1) and (3,2). This may fail, because the backward-looking calculation can use TPM rows with L = 1, where the second quota is used.
- H5 (contrast): at every reachable L = 0 state, incoming-only φ for (2,1) differs from both (3,1) and (3,2).

Scored as written. A refuted outcome is reported as refuted. Anything else computed afterwards is labelled post hoc.
