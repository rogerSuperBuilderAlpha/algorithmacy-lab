# A relay that only turns 0 into 1 costs "any yes" exactly its rate; a relay that only turns 1 into 0 costs less, and neither costs the majority anything

Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`), every reachable subset in every reachable state. Hypotheses
pushed in `b209800b` before computation. Controls passed: (a, b) = (0, 0) reproduces `delay_quorum` d = 1
and (0.1, 0.1) reproduces `noisy_relay` at q = 0.1 (1e-6).

## Setup

`noisy_relay` model (five nodes, S misreads each party with probability r) with B1 turning S's 1 into a 0
with probability a and S's 0 into a 1 with probability b. One-way cases (a, b) = (0.2, 0) and (0, 0.2) × OR3,
MAJ3, AND3 × r ∈ {0, 0.1} = 12 cases, plus 12 control cells. ~10 min.

## Whole Φ

| form | r | symmetric q = 0.1 | (a, b) = (0.2, 0) | (a, b) = (0, 0.2) |
|---|---:|---:|---:|---:|
| OR3 | 0 | 0.763197 | 0.736966 | 0.800000 |
| OR3 | 0.1 | 0.556371 | 0.537248 | 0.583200 |
| AND3 | 0 | 0.763197 | 0.800000 | 0.736966 |
| AND3 | 0.1 | 0.556371 | 0.583200 | 0.537248 |
| MAJ3 | 0 | 0 | 0 | 0 |
| MAJ3 | 0.1 | 0.024283 | 0.026981 | 0.026981 |

The strongest unit is {S, P_k, B1} (three-way tie over k) in every case with Φ > 0; the full group is never in
the top tie set.

## Scores

- **H1 SUPPORTED.** OR3 at (a, b) equals AND3 at (b, a) in all four cells (e.g. 0.736966 and 0.800000), to 1e-9.
- **H2 SUPPORTED.** OR3 at r = 0: 0.736966 against 0.800000, a gap of 0.063034.
- **H3 REFUTED.** I predicted both one-way values between 0.542458 and 0.763197. 0.736966 is; 0.800000 is above
  0.763197, so the OR3 with only 0 → 1 flips loses less than a symmetric 10% relay.
- **H4 REFUTED.** I predicted the MAJ3 ratio at r = 0.1 near 0.90. It is 1.0 in both directions: whole Φ
  0.026981, equal to the q = 0 value 0.026980608910 to machine precision. A one-way relay costs the noisy majority nothing.
- **H5 SUPPORTED.** MAJ3 at r = 0 is 0 in both directions.
- **H6 SUPPORTED.** The full group is never in the top tie set.

## Post-hoc relations (seen after the run, not predicted)

- OR3 at r = 0, (a, b) = (0, 0.2): whole Φ = 1 − b = 0.8 exactly (to 1e-15); AND3 at (0.2, 0) is the mirror.
- OR3 at r = 0, (0.2, 0): top φ − whole Φ = 1.0 exactly (top 1.736966); whole Φ 0.736966 has no simple
  form in a that I found.
- At r = 0.1, whole Φ = 0.729 × the r = 0 value in both one-way directions (0.7290 to 1e-15), the same
  coordinator-noise factor as everywhere else.
One value of the flip rate (0.2), two directions; not tested rules.

## Limits

One relay, one flip rate per direction, two r, three parties. Both-directions unequal rates (a ≠ b, both
> 0) and other a not run.
