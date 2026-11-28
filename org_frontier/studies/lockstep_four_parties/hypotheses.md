# Lockstep symmetry with four parties: a full census

Fixed before any computation of Φ for this study's forms.

## Gap

`lockstep_three_parties` (three parties reading S, S' = h(P1, P2, P3), 256 commits) found: commits that depend
on fewer than three inputs never bind (0 of 38); commits with no swap symmetry never bind (0 of 84); fully
symmetric commits bind in 12 of 14 (majority of three and its complement factor); commits symmetric under
exactly one swap bind in 48 of 120. Its BACKLOG item 2 asks to test the pattern at four parties, where the 65,536
commits were thought too many to enumerate.

## Family and why all of it can be run

Five nodes: S and parties P1..P4. Every party copies S (P_i' = S); S' = h(P1, P2, P3, P4) for each of the 65,536
four-input tables h. (Parties that copy or negate S reduce to this by renaming, as checked at three parties; a
party reading a constant did not bind there. Neither reduction is re-tested here beyond the control below.)
Renaming the parties permutes h's inputs and cannot change a verdict, so it is enough to score one table per
orbit under the 24 permutations: 3,984 orbits (counted without any Φ; `run.py --quick`).

Classes (counted by enumerating the tables; no Φ computed). A swap is a transposition of two inputs:
- depends on fewer than four inputs: 942 tables (80 orbits);
- "full": depends on all four inputs and is unchanged by every swap, so it depends only on how many inputs are 1:
  30 tables (30 orbits);
- "some": depends on all four inputs and is unchanged by some swap but not all: 20,548 tables (1,984 orbits);
- "none": unchanged by no swap: 44,016 tables (1,890 orbits).
(942 + 30 + 20,548 + 44,016 = 65,536; 80 + 30 + 1,984 + 1,890 = 3,984.)

## Test

Score one table per orbit with `org_frontier.tie_aware.classify_rules_ties` (binds = under some tie choice,
`phi_some > 1e-9`; also record under every tie choice) and give every table in the orbit that verdict. Control: 40
random tables (seed 410) are each scored directly and again after a random permutation of the inputs.

Disclosure of what I saw before writing these predictions: I timed the scorer on the four-party AND (Φ = 4.0 under
every tie choice, two tied states) and on two random tables (both Φ = 0). I looked at nothing else.

## Predictions

- H1: no table that depends on fewer than four inputs binds (0 of 942).
- H2: no "none" table binds (0 of 44,016).
- H3: the four commits AND, OR, NOR, NAND of the four parties all bind with Φ = 4.0 (to 1e-6) under every tie
  choice. (The AND value was seen in the timing run; it is not a fresh prediction.)
- H4: the count-only commits "at least two of four" and "at least three of four", and their complements, do not
  bind (0 of 4).
- H5: of the 30 "full" tables, between 8 and 20 bind (three parties: 12 of 14).
- H6: the share of all 65,536 tables that bind (under some tie choice) is below the three-party share of 0.234
  (60/256) and above 0.005.
- H7: at least 25% of binding tables bind under some but not every tie choice (three parties: 24 of 60).
- H8: no binding Φ exceeds 4.0 (to 1e-9), the number of parties.
- H9: among the "some" tables the binding share is between 0.02 and 0.50 (three parties: 0.40).
- H10: control: verdict and Φ (to 1e-9) agree between a table and its permuted copy in 40 of 40.

A refuted H2 would mean asymmetric commits bind with four parties, unlike at three, and is reported as such.
Anything I notice after the scores exist is labelled post hoc.
