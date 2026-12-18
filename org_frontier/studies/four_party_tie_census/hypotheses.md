# four_party_tie_census — hypotheses (fixed before computing)

**Question.** With three parties, the near-tie inflation of #1371 (PyPhi reports n times the
cheapest cut) appears for OR and AND and disappears for every other rule tried (#1373, #1374).
Does that hold for every weighted rule with four parties?

**Cases (fixed).** Every weighted threshold rule on four parties, weights 1–6, all quotas, constant
rules dropped, one rule per class up to relabelling the parties: 25 classes (the list is the same
with weights 1–5). 17 are *strict* (every party can change the outcome); 8 have at least one party
that never can (*irrelevant* party). Each class is run with independent input noise (Probe 464
`input_tpm`) at η ∈ {0.1, 0.2}, in its max-φ_s reachable state. 50 cases. Each class is named by
the first weight vector and quota that produce it, weights in falling order.

**Readings.** As in `weighted_hub_tie_split` (#1374): every partition is scored with
`evaluate_partition`; the near-tie set is every partition within 1e-12 of the smallest normalized
φ; *ratio* = largest raw φ in the near-tie set ÷ smallest. A party's *swing count* is the number of
input patterns in which flipping that party alone changes the rule's output (computed in plain
Python before this file).

**Controls.**

- C1: in every case the reported partition, matched by its full printed form, recomputes to the
  reported φ.
- C2: the all-off Φ of (2,1,1,1) quota 2 and quota 3 at η = 0.1 reproduces #1397
  (0.024282548 and 0.006615406, ±1e-9).

**Disclosure.** While timing this study we ran the four-party AND at η = 0.1 once (state 11111,
Φ = 2.2254831, 1061 partitions). Nothing else was computed with PyPhi before this file.

## H1 — OR and AND inflate by four

For four-party OR and AND at both η, the ratio is 4 (±1e-6) and the near-tie set has 15 partitions.

## H2 — no other strict rule inflates

For the other 15 strict classes at both η, the ratio is 1 (±1e-6).

## H3 — the weakest parties tie

For the same 15 strict classes at both η, the near-tie set is exactly the cuts that split off one
party, one for each party with the smallest swing count, and nothing else.

## H4 — a party that cannot matter makes Φ zero

For all 8 classes with an irrelevant party at both η, whole Φ is 0 (|Φ| ≤ 1e-9).

## H5 — mirror rules score the same

For a weight vector w with total T, quotas q and T + 1 − q give mirror rules (swap yes and no). For
every class whose mirror is a different class, the two have the same whole Φ at each η (±1e-9).

## Prediction

H1, H2, H4, H5 hold. H3 is the riskiest: it extends a pattern seen in only two three-party rules.
