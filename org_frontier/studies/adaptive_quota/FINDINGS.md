# A coordinator that remembers its last decision binds the whole group in six of nine rules, and a sticky majority still does not

Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`), every reachable subset in every reachable state. Hypotheses
pushed in `48e3ce32` (branch `study/adaptive-quota`) before computation, and re-pushed unchanged as `ce2c31c3` on the PR branch. Controls passed: the diagonal rules reproduce the plain-quorum
transition matrices (1e-12); whole Φ 3.0, 0, 3.0 for OR3, MAJ3, AND3 at r = 0; MAJ3 whole Φ 0.026981 at
r = 0.1.

## Setup

Mediator S over three parties; parties copy S. S switches on if at least q0 parties are on while S is
off, and stays on if at least q1 parties are on while S is on, (q0, q1) ∈ {1,2,3}². Diagonal = plain
quorum. Sticky: q0 > q1. Jumpy: q0 < q1. S misreads each party with probability r ∈ {0, 0.1}. 18 cases,
about 30 s.

## Result

| (q0, q1) | kind | whole Φ, r = 0 | whole Φ, r = 0.1 | top unit at r = 0.1 |
|---|---|---:|---:|---|
| (1,1) OR3 | plain | 3.0 | 1.854569 | whole group |
| (2,2) MAJ3 | plain | 0 | 0.026981 | {S,P_k} three-way tie, 0.107922 |
| (3,3) AND3 | plain | 3.0 | 1.854569 | whole group |
| (1,2) | jumpy | 3.0 | 1.854569 | whole group |
| (1,3) | jumpy | 3.0 | 1.854569 | whole group |
| (2,3) | jumpy | 3.0 | 1.854569 | whole group |
| (3,1) | sticky | 3.0 | 1.854569 | whole group |
| (2,1) | sticky | 0 | 0.107922 | {S,P_k} three-way tie, 0.248795 |
| (3,2) | sticky | 0 | 0.107922 | {S,P_k} three-way tie, 0.248795 |

Six of nine rules bind the whole group at Φ 3.0 without noise, and all six give 1.854569 at r = 0.1 (the
OR3/AND3 value). The three that do not are (2,2), (2,1) and (3,2). (1,2) and (2,3) also contain a quota of two and do bind,
so a quota of two alone does not explain the split. (2,1) and (3,2) have top unit {S,P_j,P_k} at 0.077058 at r = 0 (three-way tie), and at
r = 0.1 their whole Φ is 0.107922, exactly 4.0 times plain MAJ3's 0.026981.

## Scores

- **H1 REFUTED.** Four of six off-diagonal rules have whole Φ > 1e-9 at r = 0; (2,1) and (3,2) are 0.
- **H2 SUPPORTED.** Whole Φ of (q0, q1) equals that of (4 − q1, 4 − q0) for all 9 rules at both r.
- **H3 SUPPORTED.** (2,1) and (3,2) at r = 0.1: 0.107922 > 0.026981.
- **H4 REFUTED.** The full group is the top unit for four of six off-diagonal rules at r = 0.1; for (2,1) and
  (3,2) it is not.
- **H5 REFUTED.** (3,1) and (1,3) both give 3.0 at r = 0.

Descriptive (not pre-registered): the exact factor 4.0 between sticky-majority and plain-majority whole Φ
at r = 0.1 was seen after the run and is one data point, not a tested law. Why the quota of two with a
memory still fails to bind is not explained here.

## Limits

Three parties, the same rule for every party, S's own state is the only memory, r ∈ {0, 0.1}.
