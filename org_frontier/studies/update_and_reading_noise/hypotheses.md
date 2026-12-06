# Noise in the learner's update and in the parties' reading, together

Fixed before this study's computation (Nov 28, 2026).

## Gap

`noisy_learner` flipped the learner L's new value with probability g (readers exact); `noisy_readers` flipped each party's view of L
with probability e (learner exact). Backlog of both: the two together. Quota pair (2,1), r = 0.1; five units S, P1–P3, L; "and" and "or"
readers; g ∈ {0, 0.1, 0.2}, e ∈ {0, 0.1, 0.3, 0.5}: 24 cases. Whole Φ is the largest full-group φ over reachable states.

## Controls (a gate; the run STOPS, writes the failure, and scores nothing if they fail)

To 1e-6: "or" (g = 0.1, e = 0) 0.0200383 (`noisy_learner`); "or" (g = 0, e = 0.1) 0.0227622 and "and" (g = 0, e = 0.1) 0.0104311 (`noisy_readers`).

## Outcomes (threshold 1e-9 unless stated)

- H1: "and": whole Φ is above 1e-9 at (g = 0.1, e = 0.1) and (g = 0.2, e = 0.1) (g alone gives 0 for "and").
- H2: "and": for g = 0.1 and g = 0.2, whole Φ at e = 0.3 is above its value at e = 0.1.
- H3: "or": at e = 0.1, whole Φ falls strictly across g = 0, 0.1, 0.2.
- H4: "or": (g = 0.1, e = 0.1) is below both (g = 0.1, e = 0) and (g = 0, e = 0.1).
- H5: "or": a product law holds: φ(g,e)·φ(0,0) = φ(g,0)·φ(0,e) within 1% relative, for g ∈ {0.1, 0.2} and e ∈ {0.1, 0.3} (4 cells).
- H6: "or": (g = 0.1, e = 0.5) is below (g = 0.1, e = 0.3) by more than 1e-6.

Scored as written; a refuted outcome is reported as refuted. Anything computed afterwards is labelled post hoc.
