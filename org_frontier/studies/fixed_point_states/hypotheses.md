# fixed_point_states — hypotheses (fixed before any script exists)

**Question.** Triads in this lab hang together (Φ > 0) at only some of their states. Which states, and why?
`system_phi_any_state` found, for threshold hubs only, that the 16 positive cells out of 512 were exactly the
present states that are their own specified states (all on or all off). This study asks whether a simple
rule holds for every mediator triad: **a triad is integrated only at a state it would stay in** (a fixed point
of its noiseless rule), and at every such state once it binds at all.

**Disclosure.** Before writing this I knew (1) the `system_phi_any_state` result above; (2) from
`triad_gate_census` (#1425, open) which of the 64 Part A forms bind when Φ is the largest value over states
(the 16 forms with matching loop parity, at η = 0.1 with 1.1554 for AND with straight readouts), and (3) from
`platform_competency_triad` (#1407) that AND with straight readouts at η = 0.1 has largest Φ 1.155438.
I have not looked at Φ state by state in any of these forms, have not run η = 0.2 on them, and have not run
any Part B form.

**Model (fixed).** Three binary nodes, W = 0, S = 1 (mediator), C = 2. Every node's output gets flip noise
η: on with probability `(1 − 2η)·rule + η`. Exact IIT 4.0 system Φ from PyPhi `new_big_phi.sia` (pin
`b78d0e342`), sequential, at **every one of the 8 present states**. "Positive" means Φ > 1e-9. The
connectivity matrix lists only the inputs a rule actually depends on. The specified cause and effect states
are PyPhi's (`new_big_phi.system_intrinsic_information`). A **fixed point** is a state s with f(s) = s under
the noiseless rule.

- **Part A (64 forms).** `S' = f(W, C)` for all 16 two-input functions f; `W' = S` or `NOT S`, same choice
  space for C. η = 0.1 and η = 0.2. 64 × 8 × 2 = 1,024 cells.
- **Part B (256 forms, held out).** `S' = f(W, C)` for all 16 f; each party reads the mediator and its own
  past through one shared two-input rule h: `W' = h(S, W)`, `C' = h(S, C)`, all 16 h. η = 0.1.
  256 × 8 = 2,048 cells.

**Control.** C1: Part A, f = AND, straight readouts, η = 0.1: the largest Φ over the 8 states is 1.155438
(±1e-6), the #1407 value for the same network.

## Hypotheses

- **H1 (necessity, Part A).** Every positive cell, at both η, is at a fixed point of its form.
- **H2 (self-specification, Part A).** Every positive cell has PyPhi's specified cause state and specified
  effect state both equal to the present state.
- **H3 (sufficiency, Part A).** In every (form, η) with at least one positive state, every fixed point of that
  form is positive.
- **H4 (noise stability, Part A).** Each form has the same set of positive states at η = 0.1 and η = 0.2.
- **H5 (minority, Part A).** No form has more than 2 positive states out of 8.
- **H6 (necessity, Part B).** Every positive Part B cell is at a fixed point of its form.
- **H7 (self-specification, Part B).** Every positive Part B cell has specified cause = specified effect =
  present state.
- **H8 (sufficiency, Part B).** In every Part B form with at least one positive state, every fixed point is
  positive.

Every number in the write-up will come from `run.py` output in this folder. Refutations will be stated plainly.
