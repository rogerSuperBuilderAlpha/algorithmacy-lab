# Which wirings of an always-off unit lower φ?

Fixed before this study's computation (Nov 28, 2026). Follow-up to `silent_unit`, backlog item 4.

## Gap

`silent_unit` found that an always-off unit changes nothing when it is unconnected, nothing when it enters the parties through
`L OR Z`, but lowers φ({S, P1, P2}) from 1.2363795 to 0.2906019 in the shared-flip system, where the parties read `L XOR N`. A
possible reason, not tested there: with L = 1, an OR gate cannot depend on Z, but the XOR always does. This study tests that idea
with gates that do depend on Z when L = 1.

## System

Six units S, P1, P2, P3, L, Z as in `noisy_readers` ("and" readers, quota pair (2,1), r = 0.1), except that the party update is
P' = S AND f(L, Z), where Z is always 0 (its column of the table is 0). Subgroup {S, P1, P2}, state S, P1, P2, P3, L, Z = 0, 0, 0, 0, 1, 0
(reachable in every system below; checked with no φ computed). With Z = 0 every f below equals L, so the dynamics of the visible
units are identical; only the wiring differs.

Gates f: OR (`L OR Z`), ANDNOT (`L AND NOT Z`), XOR (`L XOR Z`), IGNORE (`L`, Z not wired in).

Controls (a gate; the run STOPS, writes the failure, and scores nothing if they fail): REF = five-unit φ = 1.2363795 and
WIRE = shared-flip system with N = 0, φ = 0.2906019, to 1e-6 (both reproduced by `silent_unit`).

## Outcomes

- H1: OR and IGNORE both equal REF (1.2363795) to 1e-6.
- H2: XOR equals WIRE (0.2906019) to 1e-9 (same wiring, different generating code).
- H3: ANDNOT is below REF by more than 1e-6 (a gate that depends on Z at L = 1 lowers φ even though it never fires).
- H4: ANDNOT and XOR differ by more than 1e-6 (the size of the drop depends on the gate, not only on there being one).
- H5: the order XOR < ANDNOT < REF holds.

Scored as written; a refuted outcome is reported as refuted. Anything else computed afterwards is labelled post hoc.
