# Why does 11110 point at opposite states in the two setups?

Fixed before this study's computation (Nov 30, 2026). Follow-up to item 1 of `why_on_mass_is_one/BACKLOG.md`.

## Gap

`why_on_mass_is_one` found that the only off-state that can turn the learner on is 11110, and that 11110 produces 00001 and 10001 in each "and" network but 01111 and 11111 in each "or" network, with the same chances in both setups (0.027999999999999803 and 0.9720000000000002 for (2,1); 0.2709999999999999 and 0.7290000000000001 for (3,1) and (3,2)). The open question is why those chances land on opposite states.

The published `noisy_readers` rule says each party is an AND-reader or an OR-reader of L, and sees L flipped with probability e. In formula: the party sees L = 1 with probability `seen = (1 - e)` if L is on and `seen = e` if L is off; then P(party next = 1) is `S * seen` for an AND-reader and `S + (1 - S) * seen` for an OR-reader. At 11110, S is on and L is off. In "and" e = 0.0 that gives `seen = 0`, so each party should turn off. In "or" e = 0.5, S is on, so each party should stay on regardless of `seen`. The learner turns on from 11110, so the next state should be 00001 or 10001 in "and" and 01111 or 11111 in "or", split only by what S does. S does not use the AND/OR rule, only the first vote-count (because L is off), so P(S next = 1 | 11110) should be the same in both setups for a given pair.

## What I did before writing this (disclosure, not blind)

I read the published FINDINGS of `why_on_mass_is_one`, including the six-row table of P(current | 11110), and the published `learner_tpm` rule in `noisy_readers/run.py`. I have not read the 11110 TPM row of these six networks, other than the already-published P(L next = 1) = 1 and the published P(current | 11110) values.

## Model

Exactly the six published networks from `why_on_mass_is_one`: pairs (2,1), (3,1), (3,2) in "and" e = 0.0 and in "or" e = 0.5, r = 0.1. The input state 11110 is scored in each network (using the next-state list started from 11110, as in `why_on_mass_is_one`, because 11110 is unreachable in the "and" networks).

For each network, the three party next-state probabilities and P(S next = 1) are read from the 11110 TPM row, and the full 32-slot next-state (effect) repertoire started from 11110 is recorded. "Zero" means ≤ 1e-12. "Equals 1" means absolute difference from 1 ≤ 1e-12. "Identical" for scalars means absolute difference ≤ 1e-12. Mass on a set of states is the sum of those entries.

Controls (a gate; the run stops as written, writes the failure, and scores nothing if they fail): the repo's C1 gate; at (2,1) "and" e = 0.0 state 00001, `sia` recovers the stored whole-group φ −0.16212407515427057 to 1e-9 and the MIP cut string is the published two-way cut `0000100001000010000111110`; `evaluate_partition` on the incoming-only cut recovers system φ = 0 to 1e-12 at that same on-state; and at 00000 in that same network, incoming-only φ recovers the published 0.011352526476231807 to 1e-12.

## Outcomes

- H1: in each "and" e = 0.0 network, at 11110, each of the three parties has P(next = 1) equal to 0. Motivated by the AND-reader rule at S = 1, L = 0, e = 0: `seen = 0`, so `S * seen = 0`.
- H2: in each "or" e = 0.5 network, at 11110, each of the three parties has P(next = 1) equal to 1. Motivated by the OR-reader rule at S = 1: `S + (1 - S) * seen = 1`.
- H3: in each "and" network, the next-state list started from 11110 puts mass 1 on {00001, 10001} and mass 0 on every other state. In each "or" network, it puts mass 1 on {01111, 11111} and mass 0 on every other state. Motivated by H1 and H2 together with P(L next = 1 | 11110) = 1.
- H4: for each pair, P(S next = 1 | 11110) is identical in the "and" cell and the "or" cell. Motivated by S using only the first vote-count when L is off, which does not depend on the AND/OR rule. That shared probability should equal the published chance of 10001 in "and" and of 11111 in "or" (0.9720000000000002 for (2,1); 0.7290000000000001 for (3,1) and (3,2)).

Scored as written. A refuted outcome is reported as refuted. Anything else computed afterwards is labelled post hoc.
