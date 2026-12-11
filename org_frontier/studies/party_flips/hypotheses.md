# Parties that read the learner through different amounts of noise

Fixed before this study's computation (Nov 28, 2026).

## Gap

`noisy_readers` and its follow-ups gave all three parties the same flip chance e. Backlog: what if one party's view is much
noisier than the others'? Quota pair (2,1), r = 0.1 only. Whole Φ is the largest full-group φ over reachable states of the five
units S, P1–P3, L; party i sees L flipped with its own probability e_i, independently.

## Cases (flip chances of the three parties) for both "and" and "or" readers: 16 cases

Uniform: (0.1,0.1,0.1), (0.3,0.3,0.3), (0.5,0.5,0.5). Mixed: (0.3,0.1,0.1), (0.1,0.1,0.3), (0.5,0.1,0.1), (0.3,0,0), (0.1,0.2,0.3).

Controls (a gate; the run STOPS, writes the failure, and scores nothing if they fail): the uniform (0.1,0.1,0.1) cases reproduce
the whole Φ in `noisy_readers`: "and" 0.0104311 and "or" 0.0227622, to 1e-6.

## Outcomes (threshold 1e-9 unless stated; U.1, U.3, U.5 mean the uniform case of that reading with that e)

- H1: "and" and "or": (0.3,0.1,0.1) and (0.1,0.1,0.3) have the same whole Φ (the order of parties does not matter).
- H2: "or": (0.3,0.1,0.1) is strictly between U.3 and U.1 (differs from both by more than 1e-9).
- H3: "or": (0.5,0.1,0.1) is strictly between U.5 and U.1 (differs from both by more than 1e-9).
- H4: "and": (0.3,0.1,0.1) is above U.1 and below U.3, each by more than 1e-9.
- H5: "and": (0.5,0.1,0.1) is above U.1 and below U.5, each by more than 1e-9.
- H6: "and": (0.3,0,0) is below U.3 by more than 1e-9.

Scored as written; a refuted outcome is reported as refuted. Anything computed afterwards is labelled post hoc.
