# light_voter_predicate — hypotheses (fixed before computing)

**Background.** The naive weighted ratio law, Φ(all-off) = min_i A0·log2(2A0/(A0 + A1_i))/N (#1397),
failed in 5 of 18 small weighted rules (#1400): (2,1,1) q3, (2,2,1,1) q3, (2,2,1,1) q5, (3,1,1,1) q4
and (3,2,1,1) q3. In all five the weakest cut kept the hub S with the heavier voters and put each
light voter in its own part. #1400's backlog proposed a broader rule: light voters matter only by
joining a heavier voter, and one light voter is enough.

**Predicate (written down here; `census.py`, plain Python, no PyPhi).** Call the *light voters* the
parties with the fewest swings (input patterns where flipping that party alone changes the hub). A
rule is *predicted to fail* if there are at least two light voters (but not every party is light),
some minimal winning coalition contains a light voter, and no minimal winning coalition contains two
or more of them.

**Retrodiction (already-known cases, not counted).** On the 3- and 4-party rules of #1400 the
predicate flags exactly the five failures and none of the thirteen matches.

**New test: every distinct 5-party weighted threshold rule** with weights 1–3 in which every party
matters, up to relabelling: 50 rules. OR ((1,1,1,1,1) q1) and AND ((1,1,1,1,1) q5) are left out
because the ratio law was never claimed for them, leaving 48. The predicate flags 8:

| weights | quota | light voters |
|---|---:|---|
| (2,2,2,1,1) | 3 | P4, P5 |
| (2,2,2,1,1) | 5 | P4, P5 |
| (2,2,2,1,1) | 7 | P4, P5 |
| (3,2,2,1,1) | 3 | P4, P5 |
| (3,3,1,1,1) | 4 | P3, P4, P5 |
| (3,3,1,1,1) | 7 | P3, P4, P5 |
| (3,3,2,1,1) | 3 | P4, P5 |
| (3,3,2,1,1) | 6 | P4, P5 |

All runs: exact IIT 4.0 Φ of the all-off state, independent input noise
η = 0.1 and η = 0.2.

**Control.** C1: (2,1,1) q3 at η = 0.1 gives Φ = 0.016637715 (#1397, #1400).

## H1 — flagged rules fail

At both η, all 8 flagged rules have exact Φ above the naive value by more than 1e-6.

## H2 — unflagged rules match

At both η, all 40 unflagged rules match the naive value within 1e-9.

## H3 — the cut

In every flagged case, the weakest cut has one part holding S and all non-light parties, and each
light voter alone in its own part.

## Prediction

H1–H3 hold. H2 is the riskiest: 40 rules, many with mixed weights never run.
