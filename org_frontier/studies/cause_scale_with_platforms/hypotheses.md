# Hypotheses: the backward-looking 3 is the number of rest inputs to the platform

Fixed before any 2-platform or 4-platform system is built or scored. Written 2026-11-30.

## Gap

`why_free_cut_cause_is_three` supported that the incoming-only cut of a Family A listener with its platform has cause φ = 3 in the listeners-off state, and derived that 3 as the number of rest inputs to that platform (A and the other two platforms). Every system in that study had k = 3 platforms, so the derivation was not tested at another size. This study tests it at k = 2 and k = 4.

## Peek (disclosed)

No 2-platform or 4-platform listener system has been built or scored for this question. The k = 3 incoming-only cause φ = 3 result is already published in `why_free_cut_cause_is_three`.

## Derivation (written before any new run)

Same rules as the k = 3 model, generalized. Node order (P1, …, Pk, A, E1, …, Ek). State: every platform on, A on, every listener off. Each platform's next value is the AND of A, the other k − 1 platforms, and its own listener. A is the AND of all k platforms. Listener Ei is f(Pi, A).

Current P_i = 1 requires that every input to that platform was on in the previous state. Of those inputs, A and the other k − 1 platforms sit in the rest, so there are k rest inputs. The incoming-only cut of {Pi, Ei} | rest blocks those k links, and the current listener being off still adds no further constraint on the rest (the same argument as in `why_free_cut_cause_is_three`). So the incoming-only cut should have cause φ = k: 2 when k = 2, and 4 when k = 4.

The next-state argument for why the cut is free does not use the value of k: in this state the pair still does not use any incoming link to produce its next values. So the incoming-only cut should still have raw φ = 0 and effect φ = 0, and at k = 2, where a full partition scan is small, the cheapest cut of the whole system should still be this one and the whole score should be 0.

## Systems

(1) Three 2-platform systems (n = 5): Family A at E1 (NOR, notPi, or A_and_notPi); the other listener is XOR. For each, the three directed versions of {P1, E1} | rest are evaluated, and all partitions are scanned with `new_big_phi.evaluate_partition`; reported value = PyPhi's choice.

(2) Three 4-platform systems (n = 9): Family A at E1 (NOR, notPi, or A_and_notPi); the other three listeners are XOR. For each, only the three directed versions of {P1, E1} | rest are evaluated, not a full partition scan.

Controls: m = 2 AND-rule listeners, all-ones whole φ 2.0; the k = 3 S3 system (XOR, XOR, NOR) incoming-only cause φ = 3, raw φ = 0, and effect φ = 0 (to 1e-9). Stop as written if either fails.

## Predictions

- H1: in each of the three systems in (1), the incoming-only directed cut of {P1, E1} | rest has cause φ = 2, raw φ = 0, and effect φ = 0 (to 1e-9).
- H2: in each of those three, the whole score is 0 (to 1e-9), and the chosen cut has exactly two parts, one of which is E1+P1 and nothing else.
- H3: in each of the three systems in (2), the incoming-only directed cut of {P1, E1} | rest has cause φ = 4, raw φ = 0, and effect φ = 0 (to 1e-9).
