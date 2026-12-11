# naive_law_census — hypotheses (fixed before computing)

**Background.** The naive weighted ratio law, Φ(all-off) = min_i A0·log2(2A0/(A0 + A1_i))/N (#1397),
held for 8 of 10 weighted cases and failed for "heavy AND any light" rules (#1397, #1398), where a
cut isolating every light voter is weaker than any single-voter cut.

**Census.** `census.py` (plain Python, no PyPhi) lists every distinct weighted threshold rule on 3 or
4 parties with weights 1–3 in which every party matters, up to relabelling: 22 rules. It marks a rule
"core-AND-any" if it is "all of a core set AND at least one of the remaining parties", with at least
two remaining parties. Three rules are so marked: (2,1,1) q3, (3,1,1,1) q4 (both seen before) and
(2,2,1,1) q5 (new: both heavies and any light).

OR rules ((1,1,1) q1, (1,1,1,1) q1) and AND rules ((1,1,1) q3, (1,1,1,1) q4) are left out of the
test, because the ratio law was never claimed for them (#1388, #1387 have their own forms). That
leaves 18 rules, run at η = 0.1.

**Control.** C1: (2,1,1) q3 at η = 0.1 gives Φ = 0.016637715 (#1397).

## H1 — the new core-AND-any rule fails the naive law

(2,2,1,1) q5: exact Φ exceeds the naive value by more than 1e-6, and the weakest cut puts S with both
heavy voters and each light voter in its own part.

## H2 — every other rule follows the naive law

All 15 rules not marked core-AND-any match the naive value within 1e-9.

## H3 — the known failures repeat

(2,1,1) q3 and (3,1,1,1) q4 exceed the naive value by more than 1e-6 (as in #1397, #1398).

## Prediction

H1–H3 hold. H2 is the risky one: 15 rules, several with mixed weights never tested.
