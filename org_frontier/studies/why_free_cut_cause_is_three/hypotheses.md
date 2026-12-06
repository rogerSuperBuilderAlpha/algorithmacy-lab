# Hypotheses: why the backward-looking part of the free cut is 3

Fixed before any new cause-side number is read or measured, except the already-disclosed S3 peek. Written 2026-11-30.

## Gap

`why_peel_cut_free` supported that the free peel-off cut is the incoming-only directed cut of {Pi, Ei} | rest, and that it is free because the forward-looking (effect) part is 0. It did not predict the backward-looking (cause) part. This study writes that derivation down and tests it.

## Peek (disclosed)

The S3 peek in `why_peel_cut_free` (XOR, XOR, NOR; cut {P3, E3} | rest) reported that the incoming-only cut has raw φ = 0 and effect φ = 0. The findings of that study also reported that the cause-side number for that same S3 incoming cut was 3. That number was not predicted in advance.

## Already-collected numbers (disclosed, not yet read)

`why_peel_cut_free` saved a `cause_phi` field for every directed cut it evaluated, including the eight remaining one-A-plus-two-XOR systems and the nine new Family B-partner systems. Those saved cause-side numbers were not reported, and I have not looked at them. This study will re-evaluate the same directed cuts rather than read those saved values.

## Derivation (written before any new run)

Same model and listeners-off state as `why_peel_cut_free` and `listener_zero_any_a`. Node order (P1, P2, P3, A, E1, E2, E3). State (1, 1, 1, 1, 0, 0, 0): every platform is on, A is on, every listener is off. Each platform's next value is the AND of A, the other two platforms, and its own listener. A is the AND of the three platforms. Listener Ei is f(Pi, A).

The cause-side score asks how much the current state constrains the previous state, and how much of that constraint is lost when the cut is applied.

Current P_i = 1. Because that platform's next value is an AND of four inputs, the previous state must have had all four inputs on: A, the other two platforms, and its own listener. Three of those four inputs sit in the rest (A and the other two platforms). The incoming-only cut blocks what the rest writes to the pair, so the current value of P_i no longer tells us that those three rest inputs were on. That is three bits of constraint lost.

The current listener being off does not add a further constraint on the rest. Once previous A is already known to be on (from P_i = 1), each Family A rule makes E_i = 0 either automatically or by constraining only previous P_i, which is inside the pair.

So the incoming-only directed cut of a Family A pair should have cause φ = 3. This does not depend on which Family A rule is used, or on which Family B rules the other two listeners follow.

## Systems

(1) The eight remaining one-A-plus-two-XOR systems from `why_peel_cut_free` (every Family A rule and placement except S3). For each, only the three directed versions of the {Pi, Ei} | rest cut are evaluated, not a full partition scan. S3 is re-evaluated as a reproduction, not as a new test.

(2) The same nine systems as in `why_peel_cut_free` (2): the Family A listener is at E1 (NOR, notPi, or A_and_notPi); the other two listeners share one Family B rule, one of NAND, notA, or Pi_and_notA. For each, only the three directed versions of the {P1, E1} | rest cut are evaluated, not a full partition scan.

Controls: m = 2 AND-rule listeners, all-ones whole φ 2.0; S3 incoming-only cause φ = 3, raw φ = 0, and effect φ = 0 (to 1e-9). Stop as written if either fails.

## Predictions

- H1: in each of the eight systems in (1), the incoming-only directed cut of {Pi, Ei} | rest has cause φ = 3 (to 1e-9).
- H2: in each of the nine systems in (2), the incoming-only directed cut of {P1, E1} | rest has cause φ = 3 (to 1e-9).
