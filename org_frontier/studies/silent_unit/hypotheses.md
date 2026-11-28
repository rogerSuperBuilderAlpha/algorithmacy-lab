# Does a silent unit change PyPhi's verdict about the other units, and why?

Fixed before this study's computation (Nov 28, 2026).

## Gap

`shared_flip` added a noise unit N that is always 0 when e = 0. For "and" (2,1) r = 0.1 the subgroup {S, P1, P2} in the state
S, P1, P2, P3, L = 0, 0, 0, 0, 1 had φ = 1.2363795 in the five-unit `noisy_readers` system and φ = 0.2906019 in the six-unit
system (N = 0). The untested explanation: PyPhi conditions units outside a subsystem on their current state for the effect
side, but treats their past values as unconstrained on the cause side, so a unit that is always 0 and wired into the group
still adds noise. This study tests that directly.

## Systems (all "and" readers, quota pair (2,1), r = 0.1, subsystem {S, P1, P2}, all with L = 1 and the others 0)

- REF: the five-unit `noisy_readers` system at e = 0.
- ISO: REF plus a sixth unit Z that is always 0 and has no connections (the five-unit table is unchanged, Z column 0).
- WIRE: the `shared_flip` system (N wired into the parties through L XOR N), N always 0 (e = 0); N's state 0.
- WIREE: WIRE with N's probability of being 1 set to e ∈ {0.1, 0.3, 0.5}, subsystem {S, P1, P2}, N's current state 0.
- GATE: a sixth unit Z that is always 0 and enters the parties through an OR gate: P' = S AND (L OR Z); Z's probability of 1 is 0.
- WIRE1: WIRE with N's current state fixed at 1 instead of 0 (e = 0).
- ORREF / ORWIRE: the "or" version of REF and of WIRE (e = 0), subsystem {S, P1, P2, P3}, state 0, 0, 0, 0, 1 (0).

Controls (a gate; the run STOPS, writes the failure and scores nothing if they fail): REF gives 1.2363795 and WIRE gives 0.2906019,
to 1e-6 (the two values reported by `shared_flip`).

## Outcomes (threshold 1e-6 unless stated)

- H1: ISO equals REF (an unconnected silent unit changes nothing).
- H2: GATE is below REF by more than 1e-6 (a silent unit wired in through an OR gate also lowers φ).
- H3: WIREE equals WIRE to 1e-9 at all three e (the value depends on N being wired in, not on how it behaves).
- H4: WIRE1 differs from WIRE by more than 1e-6.
- H5: ORWIRE is below ORREF by more than 1e-6.
- H6: REF, ISO, GATE, WIRE are ordered REF = ISO > GATE > WIRE (strict between groups).

The result is scored as stated; a refuted outcome is reported as refuted. If the explanation holds, H1–H3 and H5 should be
supported; H4 and H6 test how far it extends.

## Amendment (written and pushed before any outcome was computed or seen)

The first run passed both controls (REF 1.2363795, WIRE 0.2906019) and then crashed on WIRE1: at e = 0 the state with N = 1 cannot
be reached, and PyPhi raises `StateUnreachableError` for it. No outcome value was printed or seen. WIRE1 is therefore redefined as
WIRE with e = 0.5 and N's current state fixed at 1 (state 0, 0, 0, 0, 1, 1), and H4 now reads: WIRE1 differs from WIREE at e = 0.5
(N = 0) by more than 1e-6. All other definitions are unchanged. The crash is not one of the pre-registered stop conditions (the
controls passed).

Second amendment (same rule: before any outcome was computed or seen). A reachability check (no φ computed) showed that the
state 0, 0, 0, 0, 1 used for ORREF is unreachable in the five-unit "or" system, so PyPhi would raise the same error. ORREF and
ORWIRE are therefore both evaluated at the state with L = 0 (0, 0, 0, 0, 0 and 0, 0, 0, 0, 0, 0), which is reachable in both.
H5 is otherwise unchanged. The "and" cases (REF, ISO, GATE, WIRE, WIREE and WIRE1) were checked and are all reachable.
