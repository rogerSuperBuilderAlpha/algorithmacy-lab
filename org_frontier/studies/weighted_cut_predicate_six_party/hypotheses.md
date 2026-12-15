# weighted_cut_predicate_six_party — hypotheses (fixed before any scripts or scored runs)

FS-35. Follows #1455 (`weighted_cut_predicate_v2`), which found (1) an exact formula for Φ of the
all-off state of a weighted voting hub, Φ = Loss(I*) with Loss(I) = A0·log2(A0/A_I)/N and I* the voter
set with the smallest Loss(I)/|I|, and (2) a structural predicate P_v2 (low-noise version of that
ranking, from (w, q) alone). On #1455's 24 new rules, P_v1 (#1445) and P_v2 flagged the same rules, so
they were never tested where they disagree.

**Network.** Six nodes: hub S plus 5 voters, all-off state, independent input noise η ∈ {0.10, 0.20},
exactly as #1445 and #1455.

## The rule set: every remaining five-voter weighted rule

Enumerated from (w, q) only, no PyPhi: all five-voter weighted threshold rules with largest weight 5
to 9 in which every voter matters, deduplicated by truth table up to relabelling, minus OR, AND and the
72 rules already scored in #1445 (48) and #1455 (24). Weights 6–9 add no new rules, so these 18 rules
(all with largest weight 5) complete the five-voter census: 48 + 24 + 18 = 90 rules. The set is small
enough to run whole (36 runs), so no subset is taken.

**Disagreement set D (the decisive cases): 2 rules**, shown in bold. The other 16 are agreeing
controls. There are no other five-voter disagreements anywhere.

| weights | q | P_v1 flags | P_v2 flags | P_v2 predicted cut |
|---|---:|---|---|---|
| (5,4,3,2,2) | 8 | no | no | single voter |
| (5,4,3,2,2) | 9 | no | no | single voter |
| (5,4,3,2,1) | 7 | no | no | single voter |
| (5,4,3,2,1) | 9 | no | no | single voter |
| (5,4,2,2,1) | 6 | no | no | single voter |
| (5,4,2,2,1) | 9 | no | no | single voter |
| (5,3,3,2,1) | 7 | no | no | single voter |
| (5,3,3,2,1) | 8 | no | no | single voter |
| (5,3,3,1,1) | 6 | yes | yes | {S,P1,P2,P3} / {P4} / {P5} |
| (5,3,3,1,1) | 8 | no | no | single voter |
| (5,3,2,2,1) | 5 | no | no | single voter |
| (5,3,2,2,1) | 9 | no | no | single voter |
| (5,3,2,1,1) | 5 | no | no | single voter |
| (5,3,2,1,1) | 8 | yes | yes | {S,P1,P2,P3} / {P4} / {P5} |
| **(5,2,2,2,1)** | **6** | **no** | **yes** | {S,P1,P4} / {P2} / {P3} / {P5} |
| (5,2,2,2,1) | 7 | no | no | single voter |
| **(5,2,2,1,1)** | **5** | **yes** | **no (tie)** | single voter |
| (5,2,2,1,1) | 7 | no | no | single voter |

**Runtime check (disclosed).** As asked, one six-node run was timed before this file: (5,2,2,2,1) q6
at η = 0.1 took 15.8 s and gave Φ = 0.004832652, cut {P2,SP1P3P4,P5}. Its result was seen before
pre-registration; it is rerun and counted below like every other row. A seven-node run (6 voters,
(2,2,1,1,1,1) q3) took 133.5 s, so a 60-run six-voter study (~66 min at --jobs 2) is out of scope here.

**Formula predictions (computed from (w, q, η), no PyPhi) for D.** The exact formula disagrees with
P_v2 on both decisive rules in some way:

| rule | η | formula Φ | naive Φ | ratio | formula cut |
|---|---:|---:|---:|---:|---|
| (5,2,2,2,1) q6 | 0.10 | 0.004832652 | 0.002847860 | 1.697 | {S,P1,P3,P4} / {P2} / {P5} |
| (5,2,2,2,1) q6 | 0.20 | 0.005928495 | 0.003007721 | 1.971 | {S,P1,P3,P4} / {P2} / {P5} |
| (5,2,2,1,1) q5 | 0.10 | 0.000560897 | 0.000360214 | 1.557 | {S,P1,P2,P3} / {P4} / {P5} |
| (5,2,2,1,1) q5 | 0.20 | 0.001396065 | 0.000856478 | 1.630 | {S,P1,P2,P3} / {P4} / {P5} |

So the formula says both D rules fail: P_v2 should be right on (5,2,2,2,1) q6 but cut one voter too
many (it groups a weight-1 voter with two weight-2 voters; the formula isolates one weight-2 and the
weight-1), and P_v2's tie rule should be *wrong* on (5,2,2,1,1) q5, where P_v1 should be right.

## Controls

- C1: (2,1,1) q3, η = 0.1 → Φ = 0.016637715 (#1397, #1400, #1445, #1455).
- C2: (2,2,1,1,1) q3, η = 0.1 → Φ = 0.018781457, cut {SP1P2P3,P4,P5} (#1445, #1455).
- C3: (4,1,1,1,1) q5, η = 0.2 → Φ = 0.006136087, cut {SP1,P2,P3,P4,P5} (#1455).
- C4 (no PyPhi): the formula reproduces #1455's 48 committed Φ values within 1e-8.

## Hypotheses (failure = exact Φ above naive Φ by more than 1e-6; scored at each η)

- **H1 — formula:** exact Φ equals the formula within 1e-8 in all 36 runs.
- **H2 — formula cut:** the weakest cut equals the formula's cut {S + rest} / singletons of I*, up to
  relabelling equal-weight voters, in all 36 runs (single-voter cut when |I*| = 1).
- **H3 — D, P_v1 vs P_v2:** on D, P_v1 is right on (5,2,2,1,1) q5 and wrong on (5,2,2,2,1) q6; P_v2
  is the reverse. So on D both score precision 1/1 and recall 1/2 at each η. (Riskiest: it rests on
  the formula, untested on these rules.)
- **H4 — P_v2 tie rule fails once:** (5,2,2,1,1) q5 — a leading-order tie — fails, refuting #1455's
  "ties pass" rule (which held 7/7 so far).
- **H5 — P_v2 cut on flagged rules:** P_v2's predicted cut is right on (5,3,3,1,1) q6 and
  (5,3,2,1,1) q8, and wrong on (5,2,2,2,1) q6 (formula cut instead).
- **H6 — controls:** all 16 agreeing rules come out as both predicates say (2 fail, 14 match within
  1e-9).

## Prediction

H1–H6 hold. If H1 holds, the formula — not either structural predicate — is the complete answer for
five voters: it decides every one of the 90 five-voter rules, including the two where the low-noise
predicate P_v2 breaks down.

Setup: `/workspace/obgs-venv` PyPhi 1.2.1.dev1470+gb78d0e342 (stub graphillion), `--jobs 2`.
