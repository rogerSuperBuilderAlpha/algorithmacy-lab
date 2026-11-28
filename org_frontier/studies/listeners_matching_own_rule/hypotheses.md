# Hypotheses: do own-rule listeners change the matching-rule triangle's whole-system score?

Fixed before any own-rule listener system on the AND/AND triangle is analysed. Written 2026-11-28.

## Gap

With copy listeners (Ei' = Pi), the complete AND/AND triangle at k = 3 (whole Φ 12.0 without listeners) drops to 2.0 for one and two listeners
(`triangle_exclusive`) and, per the earlier "a listener for everyone" post, to 3.0 for three. `listeners_own_rule` found that in the
mismatched AND/OR triangle own-rule listeners change nothing (0.192645 in all six systems). `listeners_own_rule` BACKLOG item 1 asks
whether the drop in the matching-rule triangle depends on the listener being a pure copy.

What I already know and so cannot predict honestly: copy-listener whole Φ 2.0 at m = 1 and 2 (from `triangle_exclusive/results/results.json`),
3.0 at m = 3 (from the earlier post, not re-run here) and the top single-subsystem φ 12.0 in the copy systems. I have not seen any
own-rule listener on this triangle.

## Model

The k = 3 AND/AND triangle (Pi reads A and the other two platforms and, if listened to, Ei; A is the AND of the platforms) plus m = 1, 2, 3
listeners, Ei' = AND(Pi, A) or OR(Pi, A), analysed with `mutual_core.run.analyse` over all reachable states, as in `listeners_own_rule`.
Whole Φ is the largest full-system φ over the reachable states; top is the largest φ of any subsystem. PHI_EPS = 1e-9. Control: the
copy-listener m = 1 AND/AND system gives whole Φ 2.0 and top 12.0 (`triangle_exclusive`).

## Predictions

- H1: with one own-rule listener (either rule) the whole Φ is 2.0.
- H2: with two own-rule listeners (either rule) the whole Φ is 2.0.
- H3: with three own-rule listeners (either rule) the whole Φ is 3.0.
- H4: the AND-rule and OR-rule listeners give the same whole Φ at every m.
- H5: in all six systems the top φ is 12.0 and the subsystem P1 P2 P3 A is among the tied top subsystems.

H1–H5 are guesses; any that fail will be reported as refuted.
