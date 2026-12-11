# or_and_tie_law — hypotheses (fixed before computing)

**Question.** `symmetric_hub_near_ties` (#1371) found this in symmetric OR and AND hubs:

- with 3 parties, 7 partitions tie on normalized φ, and the reported φ is 3 times the cheapest;
- with 5 parties, 31 tie, and the reported φ is 5 times the cheapest.

The tied partitions split off m single parties, and their raw φ is m times the cheapest. Does that
pattern hold as a law at a party count we have not looked at (4), and at a noise level we have not
looked at for 5?

**Cases (fixed).** Independent input noise (Probe 464 `input_tpm`), unit weights, max-φ_s
reachable state:

- 4 parties: OR (quota 1) and AND (quota 4), η ∈ {0.1, 0.2};
- 5 parties: OR, η = 0.1.

5 new cases. No Φ value for any of them has been looked at.

**Readings.** As in #1371. Every partition is scored with `evaluate_partition`. The near-tie set is
every partition within 1e-12 of the minimum normalized φ.

**Controls.**

- C1: the reported partition, matched by its full form, recomputes to the reported φ.
- C2: 3-party OR at η = 0.1 reproduces #1371 (1.854569, 7 near-ties, ratio 3).

## H1 — tie count

In every new case, the near-tie set has exactly 2^n − 1 partitions (15 for n = 4, 31 for n = 5).

## H2 — inflation factor

In every new case, the reported φ is n times the smallest raw φ in the near-tie set (±1e-6
relative).

## H3 — ladder

In every new case, the near-tie raw φ values take exactly the values m × the smallest, for
m = 1 … n (±1e-6 relative), with C(n, m) partitions at each m.

## H4 — OR equals AND

At each η, the 4-party OR and AND give the same whole Φ (±1e-9).

## Prediction

H1–H4 hold.
