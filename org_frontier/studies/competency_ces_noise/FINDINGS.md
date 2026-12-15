# competency_ces_noise — findings

**Headline.** The split that PR #1427 found at noise 0.1 holds across the whole sweep from 0.01 to 0.4. Under the
AND arbiter, Keeping Track never changes Φ (it is identical to six decimals at every level) but always adds
structure: the third-order distinction {A, P, C} is present, with 39 relations against 8, at all six levels.
Under the XOR arbiter, Keeping Track always raises Φ and always lowers Σφ_r. What noise changes is the size of
the gaps, not their direction. Seven of eight pre-registered predictions held; one failed by 0.0018, at the
highest noise level.

Pre-registered in `hypotheses.md` (commit b850bd28, pushed before `run.py` existed). All numbers from
`python -m org_frontier.studies.competency_ces_noise.run --write` (`results/results.json`). Exact IIT 4.0, PyPhi
`new_big_phi` (pin b78d0e342). Model identical to `platform_competency_triad` and PR #1427 (`competency_ces`),
with the noise level η swept over 0.01, 0.05, 0.1, 0.2, 0.3, 0.4; 16 forms × 6 levels = 96 form-levels, each
read at its Φ-maximizing state (ties: first state, so (0,0,0) for every Φ = 0 form).
Controls: C1 (η = 0.1 reproduces all 16 forms of PR #1427 exactly): PASS. C2 (the four gate-irrelevant sets give
identical structures under AND and XOR at every level): PASS.

## Results: the four integrated forms (three-node CES at the best state)

**S+I, AND** (best state 111 at every level)

| η | state | Φ | distinctions | Σφ_d | relations | Σφ_r | {A,P,C} |
|---|---|---|---|---|---|---|---|
| 0.01 | 111 | 1.898808 | 4 | 4.808167 | 8 | 6.751029 | no |
| 0.05 | 111 | 1.533412 | 4 | 4.106178 | 8 | 5.831171 | no |
| 0.1 | 111 | 1.155438 | 4 | 3.352154 | 8 | 4.826085 | no |
| 0.2 | 111 | 0.610634 | 4 | 2.150201 | 8 | 3.179347 | no |
| 0.3 | 111 | 0.276923 | 4 | 1.240294 | 8 | 1.884151 | no |
| 0.4 | 111 | 0.089648 | 4 | 0.539371 | 8 | 0.843378 | no |

**S+I+K, AND** (best state 111 at every level)

| η | state | Φ | distinctions | Σφ_d | relations | Σφ_r | {A,P,C} |
|---|---|---|---|---|---|---|---|
| 0.01 | 111 | 1.898808 | 6 | 5.825776 | 39 | 17.216396 | **yes** |
| 0.05 | 111 | 1.533412 | 6 | 5.152075 | 39 | 15.165096 | **yes** |
| 0.1 | 111 | 1.155438 | 6 | 4.350888 | 39 | 12.769433 | **yes** |
| 0.2 | 111 | 0.610634 | 6 | 2.871335 | 39 | 8.482389 | **yes** |
| 0.3 | 111 | 0.276923 | 6 | 1.624526 | 39 | 4.360898 | **yes** |
| 0.4 | 111 | 0.089648 | 6 | 0.646282 | 39 | 1.638687 | **yes** |

**S+I, XOR** (best state 000 at every level)

| η | state | Φ | distinctions | Σφ_d | relations | Σφ_r | {A,P,C} |
|---|---|---|---|---|---|---|---|
| 0.01 | 000 | 0.487773 | 2 | 1.463468 | 2 | 1.463468 | no |
| 0.05 | 000 | 0.438635 | 2 | 1.319549 | 2 | 1.319549 | no |
| 0.1 | 000 | 0.376945 | 2 | 1.144796 | 2 | 1.144796 | no |
| 0.2 | 000 | 0.255274 | 2 | 0.813686 | 2 | 0.813686 | no |
| 0.3 | 000 | 0.143536 | 2 | 0.509698 | 2 | 0.509698 | no |
| 0.4 | 000 | 0.054630 | 2 | 0.236731 | 2 | 0.236731 | no |

**S+I+K, XOR** (best state 011 at every level)

| η | state | Φ | distinctions | Σφ_d | relations | Σφ_r | {A,P,C} |
|---|---|---|---|---|---|---|---|
| 0.01 | 011 | 0.956230 | 2 | 1.463271 | 1 | 0.121956 | no |
| 0.05 | 011 | 0.793929 | 2 | 1.314943 | 1 | 0.109962 | no |
| 0.1 | 011 | 0.618190 | 2 | 1.128205 | 1 | 0.095400 | no |
| 0.2 | 011 | 0.347173 | 2 | 0.764372 | 1 | 0.067807 | no |
| 0.3 | 011 | 0.166501 | 2 | 0.440194 | 1 | 0.042475 | no |
| 0.4 | 011 | 0.056815 | 2 | 0.181837 | 1 | 0.026303 | no |

## What Keeping Track does, level by level

Adding K to S+I (rows: S+I+K minus S+I).

| η | AND: ΔΦ | AND: ΔΣφ_d | AND: Σφ_d ratio | AND: ΔΣφ_r | XOR: ΔΦ | XOR: ΔΣφ_d | XOR: ΔΣφ_r |
|---|---|---|---|---|---|---|---|
| 0.01 | +0.000000 | +1.017609 | 1.211642 | +10.465367 | +0.468457 | -0.000197 | -1.341512 |
| 0.05 | +0.000000 | +1.045897 | 1.254713 | +9.333925 | +0.355294 | -0.004606 | -1.209587 |
| 0.1 | +0.000000 | +0.998734 | 1.297938 | +7.943348 | +0.241245 | -0.016591 | -1.049396 |
| 0.2 | +0.000000 | +0.721134 | 1.335380 | +5.303042 | +0.091899 | -0.049314 | -0.745879 |
| 0.3 | +0.000000 | +0.384232 | 1.309791 | +2.476747 | +0.022965 | -0.069504 | -0.467223 |
| 0.4 | +0.000000 | +0.106911 | 1.198214 | +0.795309 | +0.002185 | -0.054894 | -0.210428 |

(Σφ_d ratio = Σφ_d with K ÷ Σφ_d without K, under AND. Relations: AND 8 → 39 (+31) and XOR 2 → 1 (−1) at every level.)

## Distinctions in the forms with no system

The 12 forms with Φ = 0 at η = 0.1 have Φ = 0 at every level (no form other than S+I and S+I+K ever gets Φ > 0).
Their Σφ_d at each level (identical under AND and XOR where the gate does not matter):

| form | gate | η=0.01 | η=0.05 | η=0.1 | η=0.2 | η=0.3 | η=0.4 |
|---|---|---|---|---|---|---|---|
| bare | both | 1.951291 | 1.759399 | 1.526394 | 1.084915 | 0.679598 | 0.315641 |
| K | both | 2.926936 | 2.639098 | 2.289592 | 1.627373 | 1.019396 | 0.473462 |
| I | both | 1.951291 | 1.759399 | 1.526394 | 1.084915 | 0.679598 | 0.315641 |
| I+K | both | 2.223832 | 2.014881 | 1.759475 | 1.269260 | 0.809326 | 0.384113 |
| S | AND | 0.678627 | 0.625931 | 0.559394 | 0.423993 | 0.285404 | 0.143790 |
| S | XOR | 0.487823 | 0.439850 | 0.381599 | 0.271229 | 0.169899 | 0.078910 |
| S+K | AND | 1.654273 | 1.505631 | 1.322591 | 0.966451 | 0.625202 | 0.301611 |
| S+K | XOR | 1.463468 | 1.319549 | 1.144796 | 0.813686 | 0.509698 | 0.236731 |

## Verdicts

| H | prediction | verdict |
|---|---|---|
| H1 | {A, P, C} is a distinction in S+I+K AND at all six levels and in none of the other 15 forms at any level | **SUPPORTED** (6/6 levels; 0 of 90 other form-levels) |
| H2 | relations: 39 (S+I+K AND), 8 (S+I AND), 1 (S+I+K XOR) at all six levels | **SUPPORTED** (exactly those counts at every level) |
| H3 | Φ(S+I+K, AND) = Φ(S+I, AND) and Σφ_d larger with K, at all six levels | **SUPPORTED** (ΔΦ = 0 to 6 decimals; ΔΣφ_d from +1.017609 down to +0.106911, always positive) |
| H4 | under XOR, K raises Φ and lowers Σφ_r at all six levels | **SUPPORTED** (ΔΦ from +0.468457 down to +0.002185; ΔΣφ_r from −1.341512 to −0.210428) |
| H5 | the 12 Φ = 0 forms keep Σφ_d > 0 and it strictly falls with η | **SUPPORTED** (12/12; range 2.926936 at η = 0.01 to 0.078910 at η = 0.4) |
| H6 | at every level some pair has higher Φ and lower Σφ_d | **SUPPORTED** (20 such pairs at every level) |
| H7 | Φ never rises with η for the four integrated forms | **SUPPORTED** (all four fall at every step) |
| H8 | Σφ_d(S+I+K, AND) ÷ Σφ_d(S+I, AND) ≥ 1.2 at all six levels | **REFUTED** (1.211642, 1.254713, 1.297938, 1.335380, 1.309791, **1.198214** at η = 0.4; misses by 0.001786) |

## What it says

1. **The split is a property of the forms, not of η = 0.1.** The AND-gate Φ tie and the 39-relation structure
   with the {A, P, C} distinction appear at every level from 0.01 to 0.4. Likewise under XOR, K raises Φ and
   thins the relations at every level.
2. **Noise shrinks everything, and Φ most.** For S+I+K under AND, from η = 0.01 to 0.4 Φ falls by a factor of
   21.2 (1.898808 → 0.089648), Σφ_d by 9.0 (5.825776 → 0.646282) and Σφ_r by 10.5 (17.216396 → 1.638687).
   (Not pre-registered.) The structure is still there when Φ is almost gone; at η = 0.4 the S+I+K AND form has
   Φ = 0.089648 but still 6 distinctions and 39 relations.
3. **K's structural gain under AND peaks in relative terms at η = 0.2.** The ratio rises from 1.21 to 1.34
   and then falls to 1.20 at η = 0.4, so the predicted floor of 1.2 broke only at the top level. In absolute
   terms the gain falls steadily from +1.045897 (η = 0.05) to +0.106911 (η = 0.4).
4. **Under XOR the Φ gain from K vanishes with noise; the loss of relations does not.** K's Φ gain falls from
   +0.468457 to +0.002185 (Φ ratio 1.96 → 1.04) while Σφ_r still drops by 0.210428 at η = 0.4. The K effect
   on Σφ_d under XOR is essentially nil at η = 0.01 (−0.000197) and largest at η = 0.3 (−0.069504).
   (Not pre-registered.)
5. **Best states and form identities never move.** S+I and S+I+K are read at 111 (AND) and 000 / 011 (XOR) at
   every level; no other form ever has Φ > 0.

## Limits

- Three binary nodes, six noise levels, the same η on every node, two arbiter rules, one state per form.
- Φ = 0 forms are read at (0,0,0) by the tie rule; their distinctions are not congruence-filtered because the
  system has no defined state.
- H1 and H2 overlap what the pre-run smoke test already showed at η = 0.4 (disclosed in `hypotheses.md`).
- The H8 threshold (1.2) was set from the single η = 0.1 value (1.298); the failure is at the edge of the grid.
- Relations come from PyPhi `compute_relations` on the pinned branch (it prints a deprecation warning).
- PR #1427 is not yet on `contrib`; C1 compares against its numbers, which are copied into `run.py`.
