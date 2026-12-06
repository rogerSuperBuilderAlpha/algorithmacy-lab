# Findings: a reader for the A-placed listener

Hypotheses fixed in [hypotheses.md](hypotheses.md) and committed (b1ba6501, branch `study/nov28-topo-batch14`) before any run. PyPhi IIT 4.0 (pin `b78d0e342`).
Control passed (m = 2 AND-rule listeners, all-ones whole φ 2.0). The full run was done once; nothing was seen before it. Whole φ is for the all-ones state only.

## Hypotheses

- H1 (whole φ > 0 in all four systems): **SUPPORTED**.
- H2 (reader P1, AND-rule E1..E3: 4.0): **SUPPORTED**.
- H3 (reader P1, OR-rule E1..E3: 3·log2(4/3) + 1 = 2.245112): **REFUTED**, the value is 1.245112.
- H4 (reader A gives the same as reader P1 and 4.0 / 2.245112): **REFUTED**. The two readers do give identical values, but the OR-rule value is not 2.245112.

| reader of E4 (E4' = A) | E1..E3 rule | whole φ, all-ones state |
|---|---|---:|
| P1 | AND | 4.000000 |
| P1 | OR | 1.245112 |
| A | AND | 4.000000 |
| A | OR | 1.245112 |

For comparison, `listeners_matching_four`: reader-less E4 on A gave 0.000000 for both rules.

## Post hoc (not pre-registered)

- With OR-rule E1..E3 the value equals 3·log2(4/3) = 1.2451124978365313 to the last printed digit, which is the m = 3 OR value (`listeners_matching_own_rule`).
  With AND-rule E1..E3 the value is the m = 3 AND value 3.0 plus 1.0. So the fourth, A-copying listener adds 1.0 in the AND-rule systems and 0 in the OR-rule systems. I do not know why.
  I noticed this after seeing the values; it rests on two numbers.

## What this does and does not show

- A reader turns the zero into a positive value (in the all-ones state), for each of two readers. That supports "nobody reads it" as the reason for the zero. It does not show that
  the reader is the *only* thing that matters: I did not try other changes.
- Only the all-ones state and only these four systems. The step rule from `listeners_matching_four` (listener of P1: +1 / +log2(4/3)) does not carry over to a listener of A.
