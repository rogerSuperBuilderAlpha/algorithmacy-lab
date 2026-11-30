# Hypotheses: two different Family B partners still leave the ignore-listener cut free

Fixed before any system whose two Family B listeners use different rules is built or scored. Written 2026-11-30.

## Gap

`why_peel_cut_free` and `why_free_cut_cause_is_three` tested Family B partners only when the other two listeners shared one rule (both XOR, or both NAND, both not-A, or both Pi-and-not-A). They did not test two different Family B rules in the same system. This study does.

## Peek (disclosed)

No system whose two Family B listeners use different rules has been built or scored for this question. The same-rule results (whole φ = 0, cheapest cut is the incoming-only peel of the Family A pair, cause φ = 3) are already published.

## Derivation (written before any new run)

Same model and listeners-off state as `why_peel_cut_free`. The free-cut argument and the cause-side argument talk only about the Family A pair and the AND-rule platforms. They do not use the fact that the other two listeners share a rule, only that each of those listeners is Family B (so the free-cut claim is about the Family A pair, not about them). So a system with two different Family B rules should still have whole φ = 0, with the cheapest cut the incoming-only peel of the Family A listener and its platform, and that cut should still have cause φ = 3.

## Systems

Nine systems, all with the Family A listener at E1 (NOR, notPi, or A_and_notPi). The other two listeners are a pair of different Family B rules, one of (XOR, NAND), (XOR, notA), or (NAND, notA), with the first of the pair at E2 and the second at E3. Each is a full scan of all 61,888 partitions with `new_big_phi.evaluate_partition`; reported value = PyPhi's choice. The three directed versions of {P1, E1} | rest are also evaluated.

Controls: m = 2 AND-rule listeners, all-ones whole φ 2.0; S3 (XOR, XOR, NOR) incoming-only cause φ = 3, raw φ = 0, and effect φ = 0 (to 1e-9). Stop as written if either fails.

## Predictions

- H1: all nine systems have whole φ = 0 (to 1e-9).
- H2: in each of those nine, the chosen cut has exactly two parts, one of which is E1+P1 and nothing else, and the incoming-only directed version of that cut has raw φ = 0, effect φ = 0, and cause φ = 3 (to 1e-9).
