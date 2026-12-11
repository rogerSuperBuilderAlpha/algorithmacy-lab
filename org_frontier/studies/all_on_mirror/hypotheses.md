# all_on_mirror — hypotheses (fixed before computing)

**Reasoning.** Flipping every 0 and 1 turns a k-of-n hub into an (n − k + 1)-of-n hub, and the input
noise is symmetric under the flip. So the all-on state of a k-of-n hub should behave exactly like the
all-off state of an (n − k + 1)-of-n hub, with "hub-on" replaced by "hub-off, parties on". #1387
showed this for AND vs OR. This study tests it for the k-of-n results of #1391, #1393–#1395, using
only numbers already published there as predictions.

| all-on case | mirror (all-off) | source | predicted |
|---|---|---|---|
| 3-of-4, η = 0.30 | 2-of-4, η = 0.30 | #1391 | Φ = 0.027344339 |
| 4-of-6, η = 0.10 | 3-of-6, η = 0.10 | #1391 | Φ = 0.001941128 |
| 3-of-4 switch | 2-of-4 switch | #1394 | η_s = 0.451808 |
| 4-of-5 switch | 2-of-5 switch | #1394 | η_s = 0.416773 |
| 4-of-6 switch | 3-of-6 switch | #1394 | η_s = 0.467229 |
| 3-of-4, η = 0.47 | 2-of-4, η = 0.47 | #1395 | Φ = −0.064486657 |
| 4-of-5, η = 0.45 | 2-of-5, η = 0.45 | #1395 | Φ = −0.094822606 |
| 2-of-4, 2-of-5 | 3-of-4, 4-of-5 | #1392, #1394 | no switch for η ≤ 0.499 |

**Control.** C1: 2-of-4 all-off at η = 0.30 gives Φ = 0.027344339 (#1391).

## H1 — values

The four Φ values match within 1e-9.

## H2 — switch points

For 3-of-4, 4-of-5 and 4-of-6, the all-on effect state is all-on at η_s − 1e-5 and "hub off, parties
on" at η_s + 1e-5.

## H3 — non-switchers

2-of-4 and 2-of-5 keep the all-on effect state at η = 0.30, 0.31, …, 0.49 and 0.499.
