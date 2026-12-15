# three_party_weight_sweep — hypotheses (fixed before computing)

**Question.** #1371, #1373 and #1374 read the near-tie pattern of three-party hubs at η = 0.1 and
0.2 only, and only for rules where every party matters. Does the pattern hold across every weight
vector, every quota and a wider range of noise?

**Cases (fixed).** Every weight vector in {1, 2, 3}³ (falling order) at every quota, constant rules
dropped. These 60 (weights, quota) pairs make 8 rules up to relabelling the parties (plain-Python
enumeration before this file):

| rule | first (weights, quota) | pairs |
|---|---|---:|
| OR (anyone) | (1,1,1) q1 | 15 |
| majority (2 of 3) | (1,1,1) q2 | 11 |
| AND (everyone) | (1,1,1) q3 | 15 |
| P1, or P2 and P3 | (2,1,1) q2 | 4 |
| P1 and (P2 or P3) | (2,1,1) q3 | 4 |
| P1 or P2 (P3 irrelevant) | (2,2,1) q2 | 5 |
| P1 and P2 (P3 irrelevant) | (2,2,1) q4 | 5 |
| P1 alone (P2, P3 irrelevant) | (3,1,1) q3 | 1 |

Because pairs with the same rule build the same network, each rule is run once, with the first
pair, at η ∈ {0.05, 0.1, 0.2, 0.3, 0.4}, independent input noise (Probe 464 `input_tpm`), in its
max-φ_s reachable state. 40 cases.

**Readings.** As in `weighted_hub_tie_split` (#1374): near-tie set = every partition within 1e-12
of the smallest normalized φ; ratio = largest raw φ in it ÷ smallest.

**Controls.**

- C1: each reported partition, matched by its full printed form, recomputes to the reported φ.
- C2: at η = 0.1 and 0.2 the earlier values come back (±5e-7): OR and AND 1.854569 / 1.041518
  (#1371), majority 0.026981 / 0.036624 (#1373), (2,1,1) q2 and q3 0.017672 / 0.023836 (#1374).

## H1 — OR and AND inflate by three at every noise level

At all five η, OR and AND have ratio 3 (±1e-6) and 7 near-ties.

## H2 — the other rules where every party matters do not inflate

Majority, "P1, or P2 and P3" and "P1 and (P2 or P3)" have ratio 1 (±1e-6) at all five η.

## H3 — the near-tie sets keep their size

At all five η, majority has 3 near-ties and the two (2,1,1) rules have 2, the cuts that split off
one light party.

## H4 — an irrelevant party makes Φ zero

The three rules with an irrelevant party have whole Φ = 0 (|Φ| ≤ 1e-9) at all five η.

## H5 — mirror rules score the same

At each η: OR = AND, "P1, or P2 and P3" = "P1 and (P2 or P3)", "P1 or P2" = "P1 and P2" (±1e-9).

## Prediction

All five hold at η ≤ 0.2. η = 0.3 and 0.4 are new; #1396 found the all-off state switches sign
near η ≈ 0.46 for (2,1,1) q2, so something may change at 0.4.
