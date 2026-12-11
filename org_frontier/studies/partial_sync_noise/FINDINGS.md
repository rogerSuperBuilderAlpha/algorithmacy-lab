# Noise cannot rescue a group that takes turns, and it breaks the noise-free two-party bonds

Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`), every reachable subset in every reachable state. Hypotheses
pushed in `fe95d330` before computation. Controls passed: r = 0 reproduces the `partial_sync_quorum`
transition matrices for the same schedules (1e-12); the one-block schedule equals probe 464's
`input_tpm` at every r (1e-12); MAJ3 whole Φ at r = 0.1 is 0.026981.

## Setup

Mediator S over three parties (OR3, MAJ3, AND3; parties copy S). S misreads each party independently
with probability r ∈ {0.05, 0.1, 0.2} when it reads. Nodes update in ordered blocks. Only the 26 of 75
ordered partitions in which S is in the **last** block are computed, because only then is the transition
matrix conditionally independent (every party is deterministic given the previous state). 26 schedules
× 3 forms × 4 values of r (r = 0 included) = 312 cases, about 21 s.

## Result

**Whole Φ is exactly 0 in all 25 non-synchronous schedules × 3 forms × 3 rates (225 cases).** Noise that
gives the synchronous MAJ3 hub whole Φ (0.015761, 0.026981, 0.036624 at r = 0.05, 0.1, 0.2) gives
nothing once the hub takes turns.

Synchronous (one block) reference: OR3 and AND3 whole Φ 3.0 → 2.381786, 1.854569, 1.041518;
MAJ3 0 → 0.015761, 0.026981, 0.036624.

Strongest unit (top φ) by what shares S's last block, identical for OR3 and AND3 unless noted:

| S's last block holds | r = 0 | r = 0.05 | r = 0.1 | r = 0.2 |
|---|---|---|---|---|
| S alone (OR3, AND3) | {S} 1.0 | {S} 0.857195 | {S} 0.727558 | {S} 0.500548 |
| S alone (MAJ3) | {S} 1.0 | {S} 0.982328 | {S} 0.932175 | {S} 0.754047 |
| S + 1 party (OR3, AND3) | {S,Pk} 2.0 | {S} 0.853953 | {S} 0.716095 | {S} 0.467219 |
| S + 1 party (MAJ3) | {S} 1.0 | {S} 0.864827 | {S} 0.743523 | {S} 0.527015 |
| S + 2 parties (OR3, AND3) | {S,Pk} and {S,Pj,Pk} tie at 2.0 | {S,Pj,Pk} 1.587858 | 1.236379 | 0.694346 |
| S + 2 parties (MAJ3) | {S,Pj,Pk} 2.0 | {S,Pj},{S,Pk} tie 0.779847 | 0.602538 | 0.347528 |

With any noise at all, the noise-free {S, one party} bond (Φ 2.0) is gone for OR3 and AND3: the top unit
falls to {S} alone at 0.853953 at r = 0.05.

## Scores

- **H1 SUPPORTED.** 225/225 whole Φ ≤ 1e-9.
- **H2 SUPPORTED.** Synchronous: all three forms > 1e-9 at all three r.
- **H3 SUPPORTED.** Every schedule with top unit {S} at r = 0 has top Φ strictly falling with r and below 1.
- **H4 REFUTED.** For MAJ3, schedules with S and two parties in the last block change top unit from
  {S,Pj,Pk} (r = 0) to a tie of {S,Pj} and {S,Pk} under noise. Schedules with S alone or with one party keep {S}.
- **H5 SUPPORTED.** Every OR3 schedule with top {S,Pk} at r = 0 has top Φ below 2.0 at r = 0.1 (0.716095).

Descriptive (not pre-registered): the cliff from 2.0 to ≈0.85 at r = 0.05 is a jump, not a slide. Why the
{S,Pk} unit disappears at r > 0 was not tested.

## Limits

S-last schedules only; S-first schedules need a non-conditionally-independent matrix and are not computed.
Noise only on S's reads. Deterministic party copies. Three parties.
