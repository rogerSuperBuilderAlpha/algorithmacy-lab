# Findings: the shared flip against its own baseline

PyPhi pin `b78d0e342`; second hypotheses commit `a1698540`. Controls passed (φ({L}) at e = 0: "and" 1.000000, "or" 1.000000; shared-flip
φ({S,P1,P2}) 0.2906019).

## Part A (re-score of (2,1), data already seen)

- A1 supported: "and" top at e = 0.1 and 0.3 (1.000000) equals its own e = 0 value (1.000000). The old H4 ("and at e = 0.1 is below the
  five-unit 1.236379") is not a finding about the shared flip: the shared flip does not change the "and" top.
- A2 supported: "or" top rises from 1.000000 (e = 0) to 1.854569 at e = 0.1 and 0.3 (+0.854569).

## Part B (new): (3,1), r = 0.1

| readers | e = 0 | e = 0.1 | e = 0.3 |
|---|---|---|---|
| and: top φ (units) | 1.000000 (L) | 1.854569 (SP1P2P3) | 1.854569 (SP1P2P3) |
| or: top φ (units) | 1.000000 (L) | 1.854569 (SP1P2P3) | 1.854569 (SP1P2P3) |
| whole six-unit Φ | 0 | 0 | 0 |

- **H1 refuted:** "and" top at e = 0.1 and 0.3 is 1.854569, not its e = 0 value 1.000000.
- **H2 refuted:** the "and" top tie set at e = 0.1 and 0.3 is {S,P1,P2,P3}, not {L}.
- H3 supported: "or" top equals at e = 0.1 and 0.3.
- H4 supported: "or" at e = 0.1 exceeds its e = 0 value by 0.854569.
- H5 supported: whole six-unit Φ is 0 in all 6 cases.
- H6 supported: "or" top tie set is exactly {S,P1,P2,P3} at e = 0.1 and 0.3.
- H7 supported: "or" at e = 0.1 is 1.854569 (to 1e-6).

**Post hoc (not pre-registered).** The "and" and "or" values are equal to 1e-14 at e = 0.1 and 0.3, but reached in different states ("and" in
state 111101, "or" in 000011, in unit order S,P1,P2,P3,L,N). The extra 0.854569 is the same for (2,1) "or" and (3,1) "and" and "or". We did
not test why.

Limits: one r, two quota pairs, two coin levels.
