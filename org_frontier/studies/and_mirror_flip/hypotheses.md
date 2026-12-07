# and_mirror_flip — hypotheses (fixed before computing)

**Question.** The OR-hub sign flip (#1381–#1386) was found for the all-off state. An AND hub (quota n)
is the OR hub with 0 and 1 swapped. With independent input noise, swapping labels maps one TPM onto
the other. If PyPhi's Φ is symmetric under that relabelling, the AND hub's all-on state should
behave exactly like the OR hub's all-off state, including the flip at the same η*.

**Setup.** Symmetric AND hubs, `table_of((1,)*n, n)`, independent input noise (Probe 464 `input_tpm`),
PyPhi pin `b78d0e342`.

**Control.** C1: OR3 all-off at η = 0.34 gives 0.345459 (#1381).

## H1 — mirror values

For n = 2, 3, 4 and η ∈ {0.30, 0.34, 0.36, 0.40}, `sia` Φ of the AND hub's all-on state equals the OR
hub's all-off Φ at the same (n, η) within 1e-6. The OR values are recomputed in the same run and
checked against #1381.

## H2 — mirrored effect-state switch

For n = 3 and 4, at η* ∓ 1e-5 (η* from #1386: 0.357989281, 0.320830270), the AND hub's specified
effect state from all-on is all-on below η* and "hub off, parties on" above it.

## H3 — whole Φ mirrors

For n = 3 and every η in {0.30, 0.32, 0.34, 0.36, 0.38, 0.40, 0.45}, the AND hub's whole Φ (max over
reachable states) equals the OR hub's whole Φ (#1381 max column) within 1e-6.

## Prediction

H1–H3 hold.
