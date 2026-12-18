# Backlog — `oversight_hitl_triad_capture`

1. **Disjunctive approval & matched-polarity `OR` oversight**: Test whether disjunctive approval (`S' = g(W, C) ∨ O` with `O' = S`) restores super-additive 4-node absorption on `OR` the way conjunctive approval (`g(W, C) ∧ O`) did on `AND` and `VETO` (`Φ = 3.0`).
2. **Fine-grained discontinuous jump near `p → 1⁻`**: Sweep `p ∈ {0.85, 0.90, 0.95, 0.99, 0.999, 1.0}` on `sampled_veto_approve` (`AND`/`VETO`) to characterize the jump from `Φ = 0.54` (`p = 0.75`, `CAPTURED_SUBCORE`) to `Φ = 3.00` (`p = 1.0`, `ABSORBED_4CORE`).
3. **Delayed / asynchronous audit loops (`n = 5`)**: Add a 1-step audit-queue buffer node `B` between `S` and `O` to test whether oversight latency breaks `{S, O}` capture or prevents 4-node absorption.
4. **Upstream PyPhi PR for `StateUnreachableError.__reduce__`**: Open a minimal PR on `wmayner/pyphi` fixing the `StateUnreachableError` pickle double-formatting bug at `pyphi/exceptions.py:16-22`.
