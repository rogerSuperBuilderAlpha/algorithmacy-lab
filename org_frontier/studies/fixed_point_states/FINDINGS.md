# A triad holds together only at states it can be in: 0 of 1,468 unreachable states integrate; the "states it would stay in" rule is refuted

Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`), threshold 1e-9, sequential. Hypotheses (`hypotheses.md`, commit `2ff68c37` on
`study/dec13-fixed-point-states`) were pushed before `run.py` existed and not edited afterwards. Results: `results/run_output.txt`,
`results/results.json`. Disclosure: before the scored run, `run.py --quick` (the CI mode: the control plus four Part A forms at η = 0.1)
was run once while checking the script; it already showed fixed-point violations. The full run is the first full run.

**Control C1 passed:** AND mediator, straight readouts, η = 0.1, largest Φ over the 8 states = 1.155438 (#1407's value).

## Results

| Prediction | Result |
|---|---|
| H1 every positive Part A cell is a fixed point | **refuted**: 64 of 96 positive cells are not fixed points |
| H2 every positive Part A cell specifies itself as cause and effect | **refuted**: 72 of 96 do not |
| H3 in binding Part A forms every fixed point is positive | **refuted**: 16 fixed points have Φ ≤ 1e-9 |
| H4 each Part A form has the same positive states at η = 0.1 and 0.2 | **held**: 64 of 64 forms |
| H5 no Part A form has more than 2 positive states | **refuted**: the 16 XOR/XNOR (form, η) cases have 4 |
| H6 every positive Part B cell is a fixed point | **refuted**: 46 of 84 are not |
| H7 every positive Part B cell specifies itself | **refuted**: 52 of 84 do not |
| H8 in binding Part B forms every fixed point is positive | **refuted**: 60 fixed points have Φ ≤ 1e-9 |

Counts (`run_output.txt`): Part A, 1,024 cells: 96 positive, 702 zero, 226 negative; 48 of 128 (form, η) bind somewhere.
Part B, 2,048 cells: 84 positive, 1,792 zero, 172 negative; 60 of 256 forms bind somewhere. Inside binding forms, Φ > 0 at
96 of 384 Part A cells (25%) and 84 of 480 Part B cells (17.5%): a minority of states, as before.

Examples (η = 0.1). AND mediator, straight readouts: stays put at all-off and all-on, but Φ = 1.155438 only at all-on; all-off
has Φ = 0. OR mediator, straight readouts: the mirror, Φ = 1.155438 only at all-off. XOR mediator, straight readouts: only all-off is a
fixed point, yet Φ = 0.376945 at four states (000, 010, 101, 111), exactly the four states with W = C.

## After the fact (post hoc, `posthoc.py`, `results/posthoc_output.txt`; not pre-registered)

- **Unreachable states never integrate.** Call a state unreachable if no state leads to it under the noiseless rule. Across both
  parts and both noise levels, 0 of 1,468 unreachable cells (544 in Part A, 924 in Part B) have Φ > 0. Every one of the 180 positive
  cells is reachable, and in every one PyPhi's specified cause state is a state that really leads to it (96/96, 84/84).
- Reachable is necessary, not sufficient. In binding Part A forms, by number of states that lead to the present state:
  0 → 0 of 192 positive, 1 → 32 of 64, 2 → 64 of 64, 3 → 0 of 64. In binding Part B forms: 0 → 0/180, 1 → 48/180, 2 → 32/76,
  3 → 4/28, 4 → 0/16. So a state reached from many different pasts tends not to integrate, and a state reached from none never does.
- PyPhi's specified effect state is the noiseless next state in 1,024 of 1,024 Part A cells and 2,024 of 2,048 Part B cells.
  The present state's own place in the dynamics (where it came from) is what varies, not where it goes.
- The positive set does not move with noise (H4): noise changes how much the triad integrates (AND, all-on: 1.155438 at
  η = 0.1, 0.610634 at 0.2; XOR states: 0.376945 and 0.255274), not where.

## What this means

The pre-registered rule, "a triad is integrated only at a state it would stay in", is wrong in both directions: AND triads
fail at one of their two resting states and XOR triads integrate at states they leave. The rule that survives every cell here,
found after the fact, is weaker and about the past: a triad is integrated only at a state it can actually be driven into, and
then mostly when few pasts lead there. That is a cause-side condition, which fits the IIT 4.0 requirement that the system
specify its own cause.

## Limits

Three binary nodes, mediator reads both parties, two families (64 + 256 forms), η = 0.1 and 0.2. The reachability rule is post hoc and
needs a pre-registered test on new forms (`BACKLOG.md`). Negative Φ values here are PyPhi's reported values on this pin
(early stop, see `system_phi_any_state`); they count as not positive.
