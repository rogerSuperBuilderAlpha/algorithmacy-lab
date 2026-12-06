# The shared flip against its own coin-off baseline

Fixed before this study's new computation (Nov 28, 2026). This is the second pre-registration of this study: the first (hypotheses
commit `27d2531f`) stopped on its own gate, which was mis-specified (it required φ({L}) = 1.000000 in the state 0,0,0,0,1,0, where it is
0.9768927). Nothing from Parts A or B had been computed. The only change is the gate below; predictions are unchanged. Record: `FIRST_ATTEMPT.md`.

## Gap

`shared_flip` compared its six-unit results to the five-unit `noisy_readers` baseline; its control failed and `silent_unit` /
`silent_gates` showed the two systems are not like-for-like (the XOR wiring makes the parties depend on the coin unit, even when it
is always off). The fair baseline for the six-unit system is the six-unit system with the coin off (e = 0).

## Part A: re-score of (2,1), data already seen (not a blind prediction)

Using only `shared_flip/results/results.json`: scored against each case's own e = 0 value.

- A1: "and": top φ at e = 0.1 and e = 0.3 equals its own e = 0 value (1.000000), so the old H4 ("and at e = 0.1 is below the
  baseline") is refuted against the own baseline.
- A2: "or": top φ at e = 0.1 and 0.3 is above its own e = 0 value (1.000000), by 0.854569.

These two statements are written after seeing the shared_flip results and are recorded so the re-score is reproducible; they carry no
predictive weight.

## Part B: new computation, (3,1) at r = 0.1, e ∈ {0, 0.1, 0.3}, "and" and "or" (6 cases)

Same six-unit model as `shared_flip` with quota pair (3,1) (S, P1–P3, L, N; parties read L XOR N). Whole Φ is the largest full-group
φ over reachable states; "top" is the largest subset φ over reachable states, and the top tie set is every subset within 1e-9 of it.

Controls (a gate; the run STOPS, writes the failure and scores nothing if they fail), all to 1e-6, at (2,1), six units, e = 0:
φ({L}) in state 0,0,0,0,0,0 is 1.000000 for "and" and for "or" (the e = 0 tops in `shared_flip`), and the shared-flip
φ({S,P1,P2}) in state 0,0,0,0,1,0 with N = 0 is 0.2906019 (reproduced by `silent_unit`).

## Outcomes for Part B (threshold 1e-9 unless stated)

- H1: "and" at e = 0.1 and 0.3: top φ equals its own e = 0 value.
- H2: "and" at e = 0, 0.1 and 0.3: the top tie set is {L} alone.
- H3: "or" at e = 0.1: top φ equals top φ at e = 0.3.
- H4: "or" at e = 0.1: top φ exceeds its own e = 0 value by more than 1e-6.
- H5: whole six-unit Φ is at most 1e-9 in all 6 cases.
- H6: "or" at e = 0.1 and 0.3: the top tie set is exactly {S, P1, P2, P3}.
- H7: "or" at e = 0.1: top φ equals 1.854569 to 1e-6 (the five-unit (3,1) "or" top, and the (2,1) shared-flip "or" top).

Scored as written; a refuted outcome is reported as refuted. Anything computed afterwards is labelled post hoc.
