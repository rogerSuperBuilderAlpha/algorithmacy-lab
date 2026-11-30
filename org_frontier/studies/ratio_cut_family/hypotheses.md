# ratio_cut_family: whether 4ε(1 − ε) holds for the whole cut family

Written and committed before any new Phi was computed at the new (η, ε), rules, or states below. Status: pre-registered.

## Background

On one-light-off of (3,1,1,1) quota 4, the slightly negative cut at which `sia` often stops has cause-side ratio 4ε(1 − ε). This study asks whether that formula is general for a family of cuts, not just for the one cut the walk happens to stop at.

## Derivation (already-measured points only; no new Φ)

At already-measured one-light-off points — C15a / S15a / A15a of (3,1,1,1) quota 4 at η = 0.15, ε = 0.470, and R15 of (2,1,1,1) quota 3, state 11110, at the same (η, ε) — a derivation-only walk of all 1,061 cuts found exactly six cuts whose cause-side ratio equals 4ε(1 − ε). For state 11110 (off light = node 4) those six are:

- three six-one two-part cuts to a pair {off light, one other voter (not S)}: positions 24 (cols {3,4}), 171 (cols {1,4}), and 280 (cols {2,4});
- three eight-one three-part refinements of those, with the same columns: positions 412, 203, and 511.

The sister states 11101 and 11011 have the same pattern, with the off light in place of node 4. All six cuts share the same raw φ at a given already-measured point.

A derivation-only re-evaluation at the already-measured F1 point F10a (F1, (2,2,1,1) quota 4, state 11110, η = 0.10, ε = 0.470) found the same six positions still have cause-side ratio 4ε(1 − ε), even though the walk on F1 stops earlier at position 23, a cut that is not in the family (its cause-side ratio is about 1.11789, not 4ε(1 − ε)). Those already-measured evaluations are not scored here.

For state 10111 (heavy off = node 1, all lights on), no prior Φ was measured. The analogous family, located from the partition list only (no sia), is the six cuts to a pair {off heavy, one other voter}: six-one positions 26, 171, and 282, and eight-one positions 87, 203, and 343. That location step is not a Φ result.

## Cases (new η, ε, rules, or states; these are the scored tests)

Setup: `dummy_party_noise.noisy_tpm`, PyPhi pin b78d0e342, `evaluate_partition` on the named family cuts, with `sia` reported only as context. A ratio "matches" when |measured − 4ε(1 − ε)| ≤ 10^{-9}. I will not search other ε before scoring.

- C20a: (3,1,1,1) quota 4, state 11110, η = 0.20, ε = 0.460.
- C20b: (3,1,1,1) quota 4, state 11110, η = 0.20, ε = 0.490.
- F20a: F1, (2,2,1,1) quota 4, state 11110, η = 0.20, ε = 0.460.
- W20a: (4,1,1,1) quota 5, state 11110, η = 0.20, ε = 0.460.
- H20a: (3,1,1,1) quota 4, state 10111, η = 0.20, ε = 0.460.

None of these five (rule, state, η, ε) points was previously measured.

Control (stop as written if it fails): MAJ4 η = 0.25, whole Φ at ε = 0.4165 is 0.019033 and at ε = 0.4168 is 0.075863 (1e-6).

## Hypotheses (confidence)

- H1 (80%): in C20a and C20b, all six family cuts at the 11110 positions (24, 171, 280, 203, 412, 511) have cause-side ratio 4ε(1 − ε).
- H2 (75%): in F20a, the same six positions have cause-side ratio 4ε(1 − ε).
- H3 (70%): in W20a, the same six positions have cause-side ratio 4ε(1 − ε).
- H4 (55%): in H20a, the analogous six cuts at positions 26, 171, 282, 87, 203, and 343 have cause-side ratio 4ε(1 − ε). Lower confidence because the off node is the heavy voter, not a light, and this state has no prior Φ.
- H5 (75%): in C20a, C20b, F20a, and W20a, the six family cuts all share the same raw φ (to within 10^{-12}) at that case.

## Scoring rule

SUPPORTED only if the named test holds in every case it names. Post-hoc findings, including where `sia` stops, are labelled and not scored.

## Limits written first

Five new points, three rules, two states. The formula is claimed only for the named family at these points, not for every cut, every state, or every quota. H4 is a separate, lower-confidence claim about the heavy-off state.
