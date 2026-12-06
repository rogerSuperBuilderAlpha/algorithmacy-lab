# Platforms that read each other

Fixed before this study's computation.

## Gap

`multihoming_platforms` (merged today, PR #971) found that two platforms sharing one party bind as a whole
(Φ = 2.0) only when the shared party's rule matches the platforms' rule, and that XOR at the shared party
behaves differently for AND and OR platforms (whole Φ 0 for AND/XOR, 1.0 for OR/XOR). `platform_tree` showed
that its tree variant is the same graph. Its BACKLOG asked for a graph that is not that one: platforms that
read each other.

## Model

Five nodes: P1, P2, A1, A2, A3 (A2 shared, as in `multihoming_platforms`). Platform rule op ∈ {AND, OR}; each
platform now also reads the other: P1' = op(A1, A2, P2), P2' = op(A2, A3, P1). A1' = P1, A3' = P2, and the
shared party combines the two platforms with rule s ∈ {AND, OR, XOR}: A2' = s(P1, P2). 2 × 3 = 6 forms.
Exact IIT 4.0 φ of every reachable subset in every reachable state; whole Φ = largest full-group φ over
states; top = largest subset φ; top ties pooled over the states that attain the top value (1e-9).

Baseline (not recomputed here as a hypothesis; the same code is run as a control): the same six forms without
the platform-to-platform reads, which must reproduce the merged `multihoming_platforms` whole Φ values
(AND/AND 2.0, OR/OR 2.0, AND/OR 0, OR/AND 0, AND/XOR 0, OR/XOR 1.0).

Controls: conjunctive triad whole Φ 2.0; the no-mutual-read baseline reproduces those six whole Φ values.

## Outcomes (threshold 1e-6)

- H1: (AND, AND) with mutual reads: whole Φ strictly greater than the baseline 2.0, and the full group is in
  the pooled top ties.
- H2: (OR, OR) with mutual reads: whole Φ equals (AND, AND)'s (AND/OR duality).
- H3: the mismatched pairs (AND platforms with OR shared party, and OR platforms with AND shared party): whole
  Φ = 0 (the matching rule is still needed).
- H4: the XOR asymmetry persists: whole Φ of (OR, XOR) > 1e-6 and whole Φ of (AND, XOR) = 0.

H1–H4 are guesses, not derivations; any that fail will be reported as refuted.
