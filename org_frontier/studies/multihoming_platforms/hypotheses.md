# Multi-homing: two platforms that share one party

Fixed before this study's computation.

## Gap

The Nov 23 topology series (`two_sided_platform`, `who_hears_back`, `loops_through_people`) used one
platform. `who_hears_back` found that a platform binds exactly the parties it both reads and answers.
`rival_platforms` (#32) put one worker on two platforms with a single winner rule. Nothing has varied how a
party that *multi-homes* (is read by both platforms and answered by both) combines the two answers, with
each platform also having its own exclusive party.

## Model

Five nodes: P1, P2, A1, A2, A3. A2 is the shared (multi-homing) party; A1 belongs to P1 only, A3 to P2
only. Platform rule op ∈ {AND, OR}: P1' = op(A1, A2), P2' = op(A2, A3). A1' = P1, A3' = P2. The shared
party combines what it hears with rule s ∈ {AND, OR, XOR, P1-only (A2' = P1), keep (A2' = A2)}:
A2' = s(P1, P2). 2 × 5 = 10 forms. Exact IIT 4.0 φ of every reachable subset in every reachable state; whole
Φ = largest full-group φ over states; top = largest subset φ; top ties pooled over the states that attain
the top value (within 1e-9).

Controls: the conjunctive triad has whole Φ 2.0; a single AND platform with two answered parties
(`who_hears_back` r = t = 2) has top φ 2.0.

## Outcomes (threshold 1e-6)

- H1: (AND, AND): whole Φ = 2.0 and the full five-node group is in the pooled top ties.
- H2: (OR, OR): whole Φ = 2.0 and the full group is in the pooled top ties (AND/OR duality as in
  `who_hears_back` H4).
- H3: (op, P1-only) for both ops: whole Φ = 0, top φ = 2.0, and pooled top ties are exactly P1A1A2 and P2A3.
- H4: (op, keep) for both ops: whole Φ = 0, top φ = 2.0, pooled top ties are exactly P1A1 and P2A3, and A2 is
  in no top tie.
- H5: (op, XOR) for both ops: whole Φ ≥ 1.0.
- H6: (op, AND) and (op, OR) with the mixed pairing, i.e. (AND, OR) and (OR, AND), give whole Φ = 0 (the
  platform rule and the shared party rule do not match).

Predictions H3–H6 are guesses from the `who_hears_back` rule, not derivations. Any that fail will be
reported as refuted.
