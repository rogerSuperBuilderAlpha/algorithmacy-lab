# weighted_cut_predicate_v2 — hypotheses (fixed before any out-of-sample PyPhi run)

FS-34. Follows #1445 (`light_voter_predicate`), whose predicate P_v1 caught 8 of the 12 five-party
weighted rules that break the naive ratio law and missed 4: (2,2,1,1,1) q3, (3,1,1,1,1) q4,
(3,2,1,1,1) q4, (3,2,2,1,1) q6.

## Diagnosis of #1445 (from its committed results.json only; no new PyPhi)

**Why the naive law fails.** PyPhi (pin b78d0e342) picks the weakest cut by *normalized* Φ — the cut's
loss divided by the number of connections it severs — but reports the *unnormalized* loss. A cut that
puts k voters each in their own part severs k voter→hub links, so it is ranked by loss/k. The naive
law only looks at one-voter cuts (k = 1). It fails exactly when some group of k ≥ 2 voters has a
smaller loss per voter than the best single voter; Φ is then that group's whole loss, k times its
ranking score, which is why failing rules sit above the naive value.

**Closed form (checked against all 96 #1445 rows, 0 mismatches above 1e-8).** For a set I of voters,
let A_I be the hub's chance of staying off when the voters in I are replaced by fair coins and the
others stay off (A_∅ = A0), and N the number of losing input patterns. Loss(I) = A0·log2(A0/A_I)/N.
Pick I* minimizing Loss(I)/|I| (ties: the larger Loss). Then Φ(all-off) = Loss(I*). With |I| = 1
this is the naive law of #1397.

**P_v2 (structural: from (w, q) alone, no PyPhi, no η).** Expand Loss(I)/|I| at low noise. For an
input pattern x, let d_x be the fewest extra voters that must switch on to reach q, and c_x the number
of ways to do it with d_x voters. For a losing set I (w(I) < q), the leading term of Loss(I)/|I| is
η^D · C / |I|, where D is the smallest order at which C = (Σ_{x ⊆ I, d_x = D} c_x)/2^|I| − [d_∅ = D]·c_∅
is positive. Rank sets by (larger D first, then smaller C/|I|). **P_v2 flags (w, q) as a failure when
some set of two or more voters ranks strictly ahead of every single voter**, and predicts the weakest
cut {S + everyone else} / {i} for each i in that set. In words: the law fails when switching on a
group of light voters together brings the hub no closer to flipping (to leading order) than switching
on one of them, so cutting them all costs less per voter than cutting any one.

**Retrodiction on #1445 (not counted as evidence).** P_v2 flags exactly the 12 failures and none of
the 36 matches (48/48), and its predicted cut matches the committed weakest cut in all 12 (up to
relabelling equal-weight voters). Edge case: 3 of the 36 matches — (3,2,1,1,1) q3, (3,2,1,1,1) q6,
(3,3,2,2,1) q4 — are exact *ties* at leading order between a single voter and a pair. In all three the
single voter won. Rule fixed here: **a leading-order tie is predicted to pass.**

## Out-of-sample set: every new five-party rule with max weight 4

All weighted threshold rules on 5 parties with weights 1–4 and largest weight 4 in which every party
matters, deduplicated by truth table up to relabelling, minus any truth table already among #1445's
48, minus OR and AND. That leaves 24 genuinely new rules (every other w_max = 4 rule is a rule already
run in #1445). **Duality q ↔ W+1−q is not used**: it maps the all-off state to the all-on state, so it
does not preserve Φ(all-off) (#1445 itself has (2,2,1,1,1) q3 failing and its dual q5 matching).
Only the all-off state is scored, as in #1445, so no state search or symmetry reduction is needed.
η ∈ {0.10, 0.20}: 48 runs.

| weights | q | P_v1 flags | P_v2 flags | P_v2 predicted cut |
|---|---:|---|---|---|
| (4,3,3,2,2) | 7 | no | no | single voter |
| (4,3,3,2,2) | 8 | no | no | single voter |
| (4,3,3,2,1) | 6 | no | no | single voter |
| (4,3,3,2,1) | 8 | no | no (tie) | single voter |
| (4,3,3,1,1) | 6 | no | no | single voter |
| (4,3,3,1,1) | 7 | yes | yes | {S,P1,P2,P3} / {P4} / {P5} |
| (4,3,2,2,1) | 4 | no | no | single voter |
| (4,3,2,2,1) | 5 | no | no | single voter |
| (4,3,2,2,1) | 6 | no | no | single voter |
| (4,3,2,2,1) | 7 | no | no | single voter |
| (4,3,2,2,1) | 8 | no | no | single voter |
| (4,3,2,2,1) | 9 | no | no | single voter |
| (4,3,2,1,1) | 5 | no | no (tie) | single voter |
| (4,3,2,1,1) | 7 | no | no (tie) | single voter |
| (4,3,1,1,1) | 4 | yes | yes | {S,P1,P2} / {P3} / {P4} / {P5} |
| (4,3,1,1,1) | 7 | no | no | single voter |
| (4,2,2,1,1) | 4 | no | no | single voter |
| (4,2,2,1,1) | 5 | yes | yes | {S,P1,P2,P3} / {P4} / {P5} |
| (4,2,2,1,1) | 6 | no | no | single voter |
| (4,2,2,1,1) | 7 | yes | yes | {S,P1,P2,P3} / {P4} / {P5} |
| (4,2,1,1,1) | 4 | no | no | single voter |
| (4,2,1,1,1) | 6 | no | no | single voter |
| (4,1,1,1,1) | 4 | no | no (tie) | single voter |
| (4,1,1,1,1) | 5 | yes | yes | {S,P1} / {P2} / {P3} / {P4} / {P5} |

P_v1 and P_v2 flag the same 5 rules here, so this set cannot separate them on flags; the hypotheses
still test each. (The separation between them is in #1445: P_v1 recall 8/12, P_v2 12/12.)

## Controls (PyPhi, run first)

- C1: (2,1,1) q3, η = 0.1 → Φ = 0.016637715 (#1397, #1400, #1445).
- C2: (2,2,1,1,1) q3, η = 0.1 → Φ = 0.018781457, weakest cut {SP1P2P3,P4,P5} (a #1445 miss).
- C3: (2,1,1,1,1) q3, η = 0.2 → Φ = 0.006674082 (a #1445 match).
- C4 (cut recomputation, no PyPhi): the closed form reproduces all 96 committed #1445 Φ values within
  1e-8, and Loss(I*)/|I*| equals the committed Φ divided by the number of single-voter parts.

## Hypotheses (each scored at both η; failure = exact Φ > naive Φ by more than 1e-6)

- **H1 — P_v2 recall:** every out-of-sample failure is flagged by P_v2 (recall = 1).
- **H2 — P_v2 precision:** every rule P_v2 flags fails (precision = 1), and every unflagged rule
  (including the 4 leading-order ties) matches the naive value within 1e-9.
- **H3 — cut:** in every flagged rule the weakest cut is the P_v2 predicted cut (up to relabelling
  equal-weight voters).
- **H4 — P_v1:** P_v1 also scores precision = recall = 1 here (it flags the same 5 rules).
- **H5 — closed form:** exact Φ equals the closed form within 1e-8 in all 48 runs.
- **H6 — no new failure mode:** every failure at w_max = 4 has a weakest cut of the form
  {S + rest} / singletons (no failure of another shape, e.g. one that cuts the hub's own links
  differently or groups two light voters in one part).

## Prediction

All of H1–H6 hold. Riskiest: H2 on the 4 leading-order ties ((4,3,3,2,1) q8, (4,3,2,1,1) q5,
(4,3,2,1,1) q7, (4,1,1,1,1) q4), where the low-noise ranking says nothing and η = 0.2 is not small.

Setup: `/workspace/obgs-venv` PyPhi 1.2.1.dev1470+gb78d0e342 (stub graphillion), `--jobs 2`.
