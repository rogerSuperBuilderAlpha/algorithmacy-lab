# five_party_weight_tie — hypotheses (fixed before computing)

**Question.** In #1423 (four_party_tie_census), 14 of 30 strict four-party cases had a weakest cut
that splits off several light parties together, and #1422 (three_party_weight_sweep) found that the
(2,1,1) hubs switch from single-party weakest cuts to the joint cut {S,P1} / {P2} / {P3} somewhere
between η = 0.2 and 0.3. Two questions follow. (1) With one heavy voter and four light ones,
(2,1,1,1,1), which cut is weakest at each quota? (2) Where exactly, as noise rises, does the (2,1,1)
weakest cut switch from single-party to joint, and is that switch the same event as the change of
max-φ state?

**Setup (identical to #1422 and #1423).** Hub node S commits the weighted threshold rule over the
parties and every party copies S (Probe 464 network, `table_of`, `labels_for`, `cm_numeric`);
independent input noise η on each reading (Probe 464 `input_tpm`). Exact IIT 4.0 Φ with PyPhi pin
`b78d0e342`, `SYSTEM_PARTITION_TYPE = SET_UNI/BI`. Each case is read in its max-φ_s reachable state
(ties go to the first state in index order); state strings list S first, then P1, P2, …. Every system
partition is scored with `evaluate_partition`; the near-tie set is every partition within 1e-12 of the
smallest normalized φ; ratio = largest raw φ in the near-tie set ÷ smallest. The census code is
copied unchanged from #1422/#1423 (`census.py`, including the documented `None`-partition fix to C1).

**Cut types.** *single* = a 2-part cut whose one part is a lone party; *joint* = any other weakest cut
(for example {S,P1} / {P2} / {P3}, which splits off several light parties at once).

## Part 1 — five parties, (2,1,1,1,1), quotas q = 1 … 6, η ∈ {0.1, 0.2}: 12 cases

Swing counts (plain Python, before this file): q1 and q6 (OR, AND) 1,1,1,1,1; q2 and q5 5,3,3,3,3;
q3 and q4 10,4,4,4,4. Every party can swing every rule (all strict). Quotas q and 7 − q are mirror
rules. Six-node networks, 7896 partitions per case.

Because the four light parties have equal weight and equal noise, states that differ only by
relabelling P2–P5 have equal φ_s. The max-φ_s search therefore scores one state per such class (the
one with the smallest index), which returns the same state the full search would.

## Part 2 — three parties, (2,1,1), q = 2 and 3, fine noise grid: 18 grid cases + bisection

η ∈ {0.02, 0.05, 0.10, 0.15, 0.20, 0.25, 0.30, 0.35, 0.40}. At each grid η we record the max-φ state
and its weakest cut, and also the weakest cut in each of the two states #1422 found (0000 and 1000)
held fixed. Between neighbouring grid points where the max-φ state or the weakest-cut type changes,
we bisect η to a bracket of width ≤ 1e-4.

## Controls

- C1: in every case the reported partition, matched by its full printed form, recomputes to the
  reported φ (Φ = 0 case: Φ = 0 and some partition costs 0, as in #1422).
- C2: five-party OR (q1) at η = 0.2 reproduces `symmetric_hub_near_ties`: state 000000,
  Φ = 1.110953, 31 near-ties, ratio 5 (±5e-7).
- C3: (2,1,1) q2 and q3 at η = 0.05, 0.1, 0.2, 0.3, 0.4 reproduce #1422: Φ 0.010397, 0.017672,
  0.023836, 0.021711, 0.013087 (±5e-7), with max-φ state 0000 (q2) / 1000 (q3) at η ≤ 0.2 and
  1000 (q2) / 0000 (q3) at η ≥ 0.3.

## H1 — OR and AND inflate by five

q1 and q6 at both η: ratio 5 (±1e-6) and 31 near-ties.

## H2 — no other quota inflates

q2–q5 at both η: ratio 1 (±1e-6).

## H3 — the light voters tie one by one

q2–q5 at both η: the near-tie set is exactly the four cuts that split off one light party
({P2}, {P3}, {P4} or {P5} alone) and nothing else; no joint cut, and P1 alone is never weakest.

## H4 — mirror quotas score the same

At each η, Φ(q) = Φ(7 − q) (±1e-9) for q = 1, 2, 3.

## H5 — noise moves weighted and unanimous rules in opposite directions

Φ at η = 0.2 is larger than at η = 0.1 for q2–q5 and smaller for q1 and q6.

## H6 — one switch, between 0.2 and 0.3

For (2,1,1) q2 and q3, the weakest cut in the max-φ state is *single* (the two light-party cuts,
2 near-ties) at every grid η ≤ 0.20 and *joint* ({S,P1} / {P2} / {P3}) at every grid η ≥ 0.30,
and it changes type exactly once along the grid.

## H7 — the cut switch is the state swap

The bisected η where the weakest-cut type changes and the bisected η where the max-φ state changes
lie in the same 1e-4 bracket, for both q2 and q3.

## H8 — a fixed state keeps its cut type

With the state held fixed (0000, and separately 1000), the weakest-cut type is the same at all nine
grid η, for both q2 and q3.

## H9 — the mirror pair switches together

(2,1,1) q2 and q3 have equal Φ (±1e-9) at every grid η, and their bisected switch brackets are the
same.

## Prediction

H1, H2, H4, H5 and H9 hold. H3 is the riskiest: #1423 found joint cuts in (3,1,1,1) and #1445 found
multi-part cuts isolating light voters, but (2,1,1,1) gave single-party ties. H7 and H8 say the
#1422 switch is only a change of state, not a change of cut inside one state; if a fixed state
changes cut type on its own, both fail.

**Disclosure.** Before this file only the plain-Python swing counts above were computed. No PyPhi
case of this study was run. PyPhi runs in the pinned environment `1.2.1.dev1470+gb78d0e342`, built
with a stub `graphillion` module.
