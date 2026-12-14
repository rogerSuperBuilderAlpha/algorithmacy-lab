# all_away — only AND has every voter and every interaction pointing away from σ, for any number of voters

**Pre-registration.** Committed before any study code on this branch and before the PyPhi run of the grid below (one disclosed timing run aside). Branch `study/dec13-all-away`, base `contrib`. Follows #1538 (`three_voter_sets`, BACKLOG item 1).

## What I did before registering (disclosure)

- Model and notation are those of #1517–#1538: hub S (node 0) reads n voters through table t with input noise η, voters copy S with flip probability q, S's output is flipped with probability p, state 0…0, σ = 1 iff P1 > θ, s = +1 if σ = 1 and −1 if σ = 0. Δ_S = Σ_y t(y) Π_{i∉S} w(y_i) Π_{i∈S} (2y_i − 1) with w(1) = η, w(0) = 1 − η. A point is **all-away** if s Δ_j < 0 for every voter j and s Δ_S ≤ 0 for every set S of two or more voters (#1538).
- I wrote the proof below by hand. I then checked it with formulas only (`study.py --formulas`): every table with 1 to 4 voters at η = k/40, k = 1…20, in exact integer arithmetic; with 5 voters, 201,072 tables (200,000 random, seed 20261260; AND and every table one or two entries away from it; the 7 tables below; and the complements of all of these). It agreed everywhere (H4 states the exact output).
- **Timing run.** To size the run I evaluated one grid point with PyPhi before registering: the five-voter AND at p = 0.05, q = 0.3, η = 0.25. I saw its `sia` value (4.24e-05) and its run time; nothing else.
- **Five-voter tables** (structured, not a scan; all f < ½, no dummy input; chosen for structure, not freshness: AND and "at least 4 of 5" may also appear in other studies such as the fifth-voter line, but these points are new): AND; "at least 4 of 5"; "all agree" (AND or all-zero); AND plus one extra 1 at weight 1 (y = 10000), weight 2 (11000) or weight 3 (11100) in voter order 0…4; and x0 x3 x4 (x1 or x2). Names are R5_<table bits, y = 0 first; bit i of y is voter i>.
- PyPhi pinned at `b78d0e342`, `/workspace/obgs-venv/bin/python`; `graphillion` there is a one-file import stub (system φ does not use it).

## Theorem

Fix n ≥ 1 and η in (0, ½]. If a table t on n voters has Δ_j > 0 for every voter and Δ_S ≥ 0 for every set of two or more voters (all-away with σ = 0), then t is AND (t(y) = 1 only when every voter reads 1). If Δ_j < 0 for every voter and Δ_S ≤ 0 for every larger set (all-away with σ = 1), then t is the complement of AND. Conversely, AND has Δ_S = η^(n − |S|) > 0 for every S, and since P1 = p + (1 − 2p) η^n < F = p + (1 − 2p) 2^(−n) < θ, σ = 0 at every p, q and η: **AND is all-away at every point of the model, and no other table is all-away at any point.**

**Proof.**
1. Δ_S is the mixed partial derivative over S of the multilinear extension of t, taken at (η, …, η): for a voter outside S, weighting y_i by w is evaluating at η; for a voter in S, Σ (2y_i − 1) t is the difference t(y_i = 1) − t(y_i = 0).
2. Fix a voter k and set x_k = 1: t_k(x') = t(x', 1) is a table on the other n − 1 voters. t is affine in x_k, so for S not containing k, the derivative of t_k is Δ_S + (1 − η) Δ_{S∪{k}}. All of these are ≥ 0, and for a single voter j it is ≥ Δ_j > 0. So t_k is all-away (σ = 0) on n − 1 voters.
3. Induction on n. For n = 1, Δ_1 = t(1) − t(0) > 0 forces t(1) = 1, t(0) = 0: AND of one voter. For n > 1, by step 2 and the claim for n − 1, for every k: t(y) = 1 with y_k = 1 only when all other voters also read 1. Every y other than 0…0 has some y_k = 1, so t(y) = 1 iff y = 1…1, except possibly at 0…0. If t(0…0) = 1, then Δ_j = η^(n−1) − (1 − η)^(n−1) ≤ 0 for η ≤ ½, a contradiction. So t is AND.
4. The σ = 1 case follows by applying 1–3 to 1 − t, since Δ_S(1 − t) = −Δ_S(t) for every non-empty S. ∎

η ≤ ½ is used only in step 3. For η > ½ the statement fails already with two voters: "both agree" (1001) is all-away too (H4 checks this).

What this means: #1533's screen ("no interaction toward σ, so the single-voter rule is exact") has a positive side only for AND. For every other table, at every point, some single voter or some group pushes toward σ, although that push need not be strong enough to make Φ negative.

## Grid

7 five-voter tables × (p, q) cells (0.05, 0.3), (0.2, 0.12), (0.33, 0.36) × η in {0.05, 0.15, 0.25, 0.35, 0.45}: 105 points.

Predicted from the table: AND all-away and Φ > 0 at all 15 points; no other point all-away. Φ negative at 51 points (the three "AND plus one" tables at all 45, "all agree" at 6) and positive at 54 (AND, "at least 4 of 5" and x0 x3 x4 (x1 or x2) at all 15 each, "all agree" at 9). No set-only point. F < P1 < θ at 15 points. No non-AND point has every interaction pointing away.

## Hypotheses

Tolerances as in #1533/#1538: a class value is negative if below −1e-9; Φ (all cuts) is m_tie, the smallest φ/E among cuts (ties within relative 1e-9 broken by the larger φ), negative if m_tie < −1e-9, positive if m_tie > 1e-9. Every hypothesis is scored over all points where it applies; one failure refutes it.

- **H1.** The prediction table below equals what `--table` prints, at all 105 points (Φ_sa to 2e-6 relative, every other column exactly).
- **H2.** At every point: G_K from T equals the expansion in the Δ_S for every K, and t(y) = Σ_S Δ_S Π_{i∈S} (y_i − η) (S including ∅, Δ_∅ = τ0) at all 32 vertices y (exact decimals).
- **H3.** At every point, for every class (K, ∅) (31 per point): φ_e(K, ∅) < −1e-9 iff G_K > 1e-9.
- **H4.** (Formulas.) `--formulas` gives: for n = 1, 2, 3, 4, at every η = k/40 (k = 1…20), the all-away tables are exactly AND (σ = 0) and its complement (σ = 1); for n = 2 at every η = k/40, k = 21…39, they are AND and 1001 (σ = 0) and their complements 1110 and 0110 (σ = 1); for n = 5, among the 201,072 tables listed above, only AND (σ = 0) and its complement (σ = 1) at any η = k/40, k = 1…20.
- **H5.** At all 15 AND points: all-away by the formulas, PyPhi's effect state has σ = 0, Φ > 0, and every class value φ_e(K, ∅) is above 1e-9.
- **H6.** At all 90 other points: not all-away by the formulas (and where no interaction points toward σ, Φ is negative iff some single class is; predicted to apply nowhere).
- **H7.** At every point, the class (all voters, ∅) has negative φ_e iff F < P1 < θ (15 predicted).
- **H8.** At every point the effect state is σ followed by zeros and every cause part φ_c ≥ −1e-12.

Not tested: six or more voters, reliability ε vectors, dummy tables, κ, the fifth-voter threshold, the `sia` early stop (reported next to the true minimum, not studied).

## Prediction table

Columns as in #1538: σ; whether F < P1 < θ; singles toward σ; some interaction toward σ; voter sets that move the reading toward σ; smallest such set; set-only; sign of Φ from voter sets; triples by the A, B, c test; Φ_sa (formula); its sign.

| rule | p | q | eta | kind | sigma | F < P1 < theta | singles toward sigma | some interaction toward sigma | voter sets that move the reading toward sigma | smallest set | set-only | sign (voter sets) | triples (A, B, c test) | Phi_sa | sign |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R5_00000000000000000000000000000001 | 0.05 | 0.3 | 0.05 | grid | 0 | no | ----- | no | - | - | no | pos | - | 1.220264e-07 | + |
| R5_00000000000000000000000000000001 | 0.05 | 0.3 | 0.15 | grid | 0 | no | ----- | no | - | - | no | pos | - | 7.688301e-06 | + |
| R5_00000000000000000000000000000001 | 0.05 | 0.3 | 0.25 | grid | 0 | no | ----- | no | - | - | no | pos | - | 4.238987e-05 | + |
| R5_00000000000000000000000000000001 | 0.05 | 0.3 | 0.35 | grid | 0 | no | ----- | no | - | - | no | pos | - | 9.776650e-05 | + |
| R5_00000000000000000000000000000001 | 0.05 | 0.3 | 0.45 | grid | 0 | no | ----- | no | - | - | no | pos | - | 8.904521e-05 | + |
| R5_00000000000000000000000000000001 | 0.2 | 0.12 | 0.05 | grid | 0 | no | ----- | no | - | - | no | pos | - | 9.737743e-08 | + |
| R5_00000000000000000000000000000001 | 0.2 | 0.12 | 0.15 | grid | 0 | no | ----- | no | - | - | no | pos | - | 6.135179e-06 | + |
| R5_00000000000000000000000000000001 | 0.2 | 0.12 | 0.25 | grid | 0 | no | ----- | no | - | - | no | pos | - | 3.382397e-05 | + |
| R5_00000000000000000000000000000001 | 0.2 | 0.12 | 0.35 | grid | 0 | no | ----- | no | - | - | no | pos | - | 7.800044e-05 | + |
| R5_00000000000000000000000000000001 | 0.2 | 0.12 | 0.45 | grid | 0 | no | ----- | no | - | - | no | pos | - | 7.104347e-05 | + |
| R5_00000000000000000000000000000001 | 0.33 | 0.36 | 0.05 | grid | 0 | no | ----- | no | - | - | no | pos | - | 6.189720e-08 | + |
| R5_00000000000000000000000000000001 | 0.33 | 0.36 | 0.15 | grid | 0 | no | ----- | no | - | - | no | pos | - | 3.899696e-06 | + |
| R5_00000000000000000000000000000001 | 0.33 | 0.36 | 0.25 | grid | 0 | no | ----- | no | - | - | no | pos | - | 2.149740e-05 | + |
| R5_00000000000000000000000000000001 | 0.33 | 0.36 | 0.35 | grid | 0 | no | ----- | no | - | - | no | pos | - | 4.956675e-05 | + |
| R5_00000000000000000000000000000001 | 0.33 | 0.36 | 0.45 | grid | 0 | no | ----- | no | - | - | no | pos | - | 4.514674e-05 | + |
| R5_00000000000000010000000100010111 | 0.05 | 0.3 | 0.05 | grid | 0 | no | ----- | yes | - | - | no | pos | - | 1.094443e-05 | + |
| R5_00000000000000010000000100010111 | 0.05 | 0.3 | 0.15 | grid | 0 | no | ----- | yes | - | - | no | pos | - | 2.060122e-04 | + |
| R5_00000000000000010000000100010111 | 0.05 | 0.3 | 0.25 | grid | 0 | no | ----- | yes | - | - | no | pos | - | 6.033686e-04 | + |
| R5_00000000000000010000000100010111 | 0.05 | 0.3 | 0.35 | grid | 0 | no | ----- | yes | - | - | no | pos | - | 8.633015e-04 | + |
| R5_00000000000000010000000100010111 | 0.05 | 0.3 | 0.45 | grid | 0 | no | ----- | yes | - | - | no | pos | - | 5.159868e-04 | + |
| R5_00000000000000010000000100010111 | 0.2 | 0.12 | 0.05 | grid | 0 | no | ----- | yes | - | - | no | pos | - | 8.410534e-06 | + |
| R5_00000000000000010000000100010111 | 0.2 | 0.12 | 0.15 | grid | 0 | no | ----- | yes | - | - | no | pos | - | 1.582557e-04 | + |
| R5_00000000000000010000000100010111 | 0.2 | 0.12 | 0.25 | grid | 0 | no | ----- | yes | - | - | no | pos | - | 4.631293e-04 | + |
| R5_00000000000000010000000100010111 | 0.2 | 0.12 | 0.35 | grid | 0 | no | ----- | yes | - | - | no | pos | - | 6.622244e-04 | + |
| R5_00000000000000010000000100010111 | 0.2 | 0.12 | 0.45 | grid | 0 | no | ----- | yes | - | - | no | pos | - | 3.960316e-04 | + |
| R5_00000000000000010000000100010111 | 0.33 | 0.36 | 0.05 | grid | 0 | no | ----- | yes | - | - | no | pos | - | 5.116684e-06 | + |
| R5_00000000000000010000000100010111 | 0.33 | 0.36 | 0.15 | grid | 0 | no | ----- | yes | - | - | no | pos | - | 9.623279e-05 | + |
| R5_00000000000000010000000100010111 | 0.33 | 0.36 | 0.25 | grid | 0 | no | ----- | yes | - | - | no | pos | - | 2.813488e-04 | + |
| R5_00000000000000010000000100010111 | 0.33 | 0.36 | 0.35 | grid | 0 | no | ----- | yes | - | - | no | pos | - | 4.020028e-04 | + |
| R5_00000000000000010000000100010111 | 0.33 | 0.36 | 0.45 | grid | 0 | no | ----- | yes | - | - | no | pos | - | 2.405887e-04 | + |
| R5_10000000000000000000000000000001 | 0.05 | 0.3 | 0.05 | grid | 1 | no | ----- | yes | - | - | no | pos | - | 0.000000e+00 | + |
| R5_10000000000000000000000000000001 | 0.05 | 0.3 | 0.15 | grid | 1 | no | ----- | yes | - | - | no | pos | - | 0.000000e+00 | + |
| R5_10000000000000000000000000000001 | 0.05 | 0.3 | 0.25 | grid | 1 | no | ----- | yes | - | - | no | pos | - | 0.000000e+00 | + |
| R5_10000000000000000000000000000001 | 0.05 | 0.3 | 0.35 | grid | 0 | yes | +++++ | yes | 0 1 2 3 4 01 02 03 04 12 13 14 23 24 34 012 013 014 023 024 034 123 124 134 234 0123 0124 0134 0234 1234 01234 | 1 | no | neg | 012 013 014 023 024 034 123 124 134 234 | -1.244025e-02 | - |
| R5_10000000000000000000000000000001 | 0.05 | 0.3 | 0.45 | grid | 0 | yes | +++++ | yes | 0 1 2 3 4 01 02 03 04 12 13 14 23 24 34 012 013 014 023 024 034 123 124 134 234 0123 0124 0134 0234 1234 01234 | 1 | no | neg | 012 013 014 023 024 034 123 124 134 234 | -1.366390e-03 | - |
| R5_10000000000000000000000000000001 | 0.2 | 0.12 | 0.05 | grid | 1 | no | ----- | yes | - | - | no | pos | - | 0.000000e+00 | + |
| R5_10000000000000000000000000000001 | 0.2 | 0.12 | 0.15 | grid | 1 | no | ----- | yes | - | - | no | pos | - | 0.000000e+00 | + |
| R5_10000000000000000000000000000001 | 0.2 | 0.12 | 0.25 | grid | 1 | no | ----- | yes | - | - | no | pos | - | 0.000000e+00 | + |
| R5_10000000000000000000000000000001 | 0.2 | 0.12 | 0.35 | grid | 0 | yes | +++++ | yes | 0 1 2 3 4 01 02 03 04 12 13 14 23 24 34 012 013 014 023 024 034 123 124 134 234 0123 0124 0134 0234 1234 01234 | 1 | no | neg | 012 013 014 023 024 034 123 124 134 234 | -2.622127e-02 | - |
| R5_10000000000000000000000000000001 | 0.2 | 0.12 | 0.45 | grid | 0 | yes | +++++ | yes | 0 1 2 3 4 01 02 03 04 12 13 14 23 24 34 012 013 014 023 024 034 123 124 134 234 0123 0124 0134 0234 1234 01234 | 1 | no | neg | 012 013 014 023 024 034 123 124 134 234 | -2.862258e-03 | - |
| R5_10000000000000000000000000000001 | 0.33 | 0.36 | 0.05 | grid | 1 | no | ----- | yes | - | - | no | pos | - | 0.000000e+00 | + |
| R5_10000000000000000000000000000001 | 0.33 | 0.36 | 0.15 | grid | 1 | no | ----- | yes | - | - | no | pos | - | 0.000000e+00 | + |
| R5_10000000000000000000000000000001 | 0.33 | 0.36 | 0.25 | grid | 1 | no | ----- | yes | - | - | no | pos | - | 0.000000e+00 | + |
| R5_10000000000000000000000000000001 | 0.33 | 0.36 | 0.35 | grid | 0 | yes | +++++ | yes | 0 1 2 3 4 01 02 03 04 12 13 14 23 24 34 012 013 014 023 024 034 123 124 134 234 0123 0124 0134 0234 1234 01234 | 1 | no | neg | 012 013 014 023 024 034 123 124 134 234 | -3.047753e-03 | - |
| R5_10000000000000000000000000000001 | 0.33 | 0.36 | 0.45 | grid | 0 | yes | +++++ | yes | 0 1 2 3 4 01 02 03 04 12 13 14 23 24 34 012 013 014 023 024 034 123 124 134 234 0123 0124 0134 0234 1234 01234 | 1 | no | neg | 012 013 014 023 024 034 123 124 134 234 | -3.302807e-04 | - |
| R5_01000000000000000000000000000001 | 0.05 | 0.3 | 0.05 | grid | 0 | no | -++++ | yes | 1 2 3 4 12 13 14 23 24 34 123 124 134 234 1234 | 1 | no | neg | 123 124 134 234 | -7.398520e-03 | - |
| R5_01000000000000000000000000000001 | 0.05 | 0.3 | 0.15 | grid | 0 | yes | -++++ | yes | 1 2 3 4 12 13 14 23 24 34 123 124 134 234 0123 0124 0134 0234 1234 01234 | 1 | no | neg | 123 124 134 234 | -1.263060e-02 | - |
| R5_01000000000000000000000000000001 | 0.05 | 0.3 | 0.25 | grid | 0 | yes | -++++ | yes | 1 2 3 4 12 13 14 23 24 34 012 013 014 023 024 034 123 124 134 234 0123 0124 0134 0234 1234 01234 | 1 | no | neg | 012 013 014 023 024 034 123 124 134 234 | -1.039748e-02 | - |
| R5_01000000000000000000000000000001 | 0.05 | 0.3 | 0.35 | grid | 0 | yes | -++++ | yes | 1 2 3 4 12 13 14 23 24 34 123 124 134 234 0123 0124 0134 0234 1234 01234 | 1 | no | neg | 123 124 134 234 | -5.170427e-03 | - |
| R5_01000000000000000000000000000001 | 0.05 | 0.3 | 0.45 | grid | 0 | no | -++++ | yes | 1 2 3 4 12 13 14 23 24 34 123 124 134 234 1234 | 1 | no | neg | 123 124 134 234 | -7.364923e-04 | - |
| R5_01000000000000000000000000000001 | 0.2 | 0.12 | 0.05 | grid | 0 | no | -++++ | yes | 1 2 3 4 12 13 14 23 24 34 123 124 134 234 1234 | 1 | no | neg | 123 124 134 234 | -1.554258e-02 | - |
| R5_01000000000000000000000000000001 | 0.2 | 0.12 | 0.15 | grid | 0 | yes | -++++ | yes | 1 2 3 4 12 13 14 23 24 34 123 124 134 234 0123 0124 0134 0234 1234 01234 | 1 | no | neg | 123 124 134 234 | -2.661108e-02 | - |
| R5_01000000000000000000000000000001 | 0.2 | 0.12 | 0.25 | grid | 0 | yes | -++++ | yes | 1 2 3 4 12 13 14 23 24 34 012 013 014 023 024 034 123 124 134 234 0123 0124 0134 0234 1234 01234 | 1 | no | neg | 012 013 014 023 024 034 123 124 134 234 | -2.188180e-02 | - |
| R5_01000000000000000000000000000001 | 0.2 | 0.12 | 0.35 | grid | 0 | yes | -++++ | yes | 1 2 3 4 12 13 14 23 24 34 123 124 134 234 0123 0124 0134 0234 1234 01234 | 1 | no | neg | 123 124 134 234 | -1.085163e-02 | - |
| R5_01000000000000000000000000000001 | 0.2 | 0.12 | 0.45 | grid | 0 | no | -++++ | yes | 1 2 3 4 12 13 14 23 24 34 123 124 134 234 1234 | 1 | no | neg | 123 124 134 234 | -1.542270e-03 | - |
| R5_01000000000000000000000000000001 | 0.33 | 0.36 | 0.05 | grid | 0 | no | -++++ | yes | 1 2 3 4 12 13 14 23 24 34 123 124 134 234 1234 | 1 | no | neg | 123 124 134 234 | -1.799761e-03 | - |
| R5_01000000000000000000000000000001 | 0.33 | 0.36 | 0.15 | grid | 0 | yes | -++++ | yes | 1 2 3 4 12 13 14 23 24 34 123 124 134 234 0123 0124 0134 0234 1234 01234 | 1 | no | neg | 123 124 134 234 | -3.092010e-03 | - |
| R5_01000000000000000000000000000001 | 0.33 | 0.36 | 0.25 | grid | 0 | yes | -++++ | yes | 1 2 3 4 12 13 14 23 24 34 012 013 014 023 024 034 123 124 134 234 0123 0124 0134 0234 1234 01234 | 1 | no | neg | 012 013 014 023 024 034 123 124 134 234 | -2.539068e-03 | - |
| R5_01000000000000000000000000000001 | 0.33 | 0.36 | 0.35 | grid | 0 | yes | -++++ | yes | 1 2 3 4 12 13 14 23 24 34 123 124 134 234 0123 0124 0134 0234 1234 01234 | 1 | no | neg | 123 124 134 234 | -1.255073e-03 | - |
| R5_01000000000000000000000000000001 | 0.33 | 0.36 | 0.45 | grid | 0 | no | -++++ | yes | 1 2 3 4 12 13 14 23 24 34 123 124 134 234 1234 | 1 | no | neg | 123 124 134 234 | -1.778961e-04 | - |
| R5_00010000000000000000000000000001 | 0.05 | 0.3 | 0.05 | grid | 0 | no | --+++ | yes | 2 3 4 23 24 34 234 | 1 | no | neg | 234 | -2.208481e-04 | - |
| R5_00010000000000000000000000000001 | 0.05 | 0.3 | 0.15 | grid | 0 | no | --+++ | yes | 2 3 4 23 24 34 234 | 1 | no | neg | 234 | -1.199801e-03 | - |
| R5_00010000000000000000000000000001 | 0.05 | 0.3 | 0.25 | grid | 0 | no | --+++ | yes | 2 3 4 23 24 34 234 | 1 | no | neg | 234 | -1.698449e-03 | - |
| R5_00010000000000000000000000000001 | 0.05 | 0.3 | 0.35 | grid | 0 | no | --+++ | yes | 2 3 4 23 24 34 234 | 1 | no | neg | 234 | -1.199723e-03 | - |
| R5_00010000000000000000000000000001 | 0.05 | 0.3 | 0.45 | grid | 0 | no | --+++ | yes | 2 3 4 23 24 34 234 | 1 | no | neg | 234 | -2.208428e-04 | - |
| R5_00010000000000000000000000000001 | 0.2 | 0.12 | 0.05 | grid | 0 | no | --+++ | yes | 2 3 4 23 24 34 234 | 1 | no | neg | 234 | -4.623481e-04 | - |
| R5_00010000000000000000000000000001 | 0.2 | 0.12 | 0.15 | grid | 0 | no | --+++ | yes | 2 3 4 23 24 34 234 | 1 | no | neg | 234 | -2.512940e-03 | - |
| R5_00010000000000000000000000000001 | 0.2 | 0.12 | 0.25 | grid | 0 | no | --+++ | yes | 2 3 4 23 24 34 234 | 1 | no | neg | 234 | -3.558225e-03 | - |
| R5_00010000000000000000000000000001 | 0.2 | 0.12 | 0.35 | grid | 0 | no | --+++ | yes | 2 3 4 23 24 34 234 | 1 | no | neg | 234 | -2.512839e-03 | - |
| R5_00010000000000000000000000000001 | 0.2 | 0.12 | 0.45 | grid | 0 | no | --+++ | yes | 2 3 4 23 24 34 234 | 1 | no | neg | 234 | -4.623412e-04 | - |
| R5_00010000000000000000000000000001 | 0.33 | 0.36 | 0.05 | grid | 0 | no | --+++ | yes | 2 3 4 23 24 34 234 | 1 | no | neg | 234 | -5.331344e-05 | - |
| R5_00010000000000000000000000000001 | 0.33 | 0.36 | 0.15 | grid | 0 | no | --+++ | yes | 2 3 4 23 24 34 234 | 1 | no | neg | 234 | -2.899285e-04 | - |
| R5_00010000000000000000000000000001 | 0.33 | 0.36 | 0.25 | grid | 0 | no | --+++ | yes | 2 3 4 23 24 34 234 | 1 | no | neg | 234 | -4.106500e-04 | - |
| R5_00010000000000000000000000000001 | 0.33 | 0.36 | 0.35 | grid | 0 | no | --+++ | yes | 2 3 4 23 24 34 234 | 1 | no | neg | 234 | -2.899232e-04 | - |
| R5_00010000000000000000000000000001 | 0.33 | 0.36 | 0.45 | grid | 0 | no | --+++ | yes | 2 3 4 23 24 34 234 | 1 | no | neg | 234 | -5.331308e-05 | - |
| R5_00000001000000000000000000000001 | 0.05 | 0.3 | 0.05 | grid | 0 | no | ---++ | yes | 3 4 34 | 1 | no | neg | - | -1.104745e-05 | - |
| R5_00000001000000000000000000000001 | 0.05 | 0.3 | 0.15 | grid | 0 | no | ---++ | yes | 3 4 34 | 1 | no | neg | - | -1.803751e-04 | - |
| R5_00000001000000000000000000000001 | 0.05 | 0.3 | 0.25 | grid | 0 | no | ---++ | yes | 3 4 34 | 1 | no | neg | - | -4.258259e-04 | - |
| R5_00000001000000000000000000000001 | 0.05 | 0.3 | 0.35 | grid | 0 | no | ---++ | yes | 3 4 34 | 1 | no | neg | - | -4.206475e-04 | - |
| R5_00000001000000000000000000000001 | 0.05 | 0.3 | 0.45 | grid | 0 | no | ---++ | yes | 3 4 34 | 1 | no | neg | - | -9.940696e-05 | - |
| R5_00000001000000000000000000000001 | 0.2 | 0.12 | 0.05 | grid | 0 | no | ---++ | yes | 3 4 34 | 1 | no | neg | - | -2.312576e-05 | - |
| R5_00000001000000000000000000000001 | 0.2 | 0.12 | 0.15 | grid | 0 | no | ---++ | yes | 3 4 34 | 1 | no | neg | - | -3.776106e-04 | - |
| R5_00000001000000000000000000000001 | 0.2 | 0.12 | 0.25 | grid | 0 | no | ---++ | yes | 3 4 34 | 1 | no | neg | - | -8.915567e-04 | - |
| R5_00000001000000000000000000000001 | 0.2 | 0.12 | 0.35 | grid | 0 | no | ---++ | yes | 3 4 34 | 1 | no | neg | - | -8.807166e-04 | - |
| R5_00000001000000000000000000000001 | 0.2 | 0.12 | 0.45 | grid | 0 | no | ---++ | yes | 3 4 34 | 1 | no | neg | - | -2.080989e-04 | - |
| R5_00000001000000000000000000000001 | 0.33 | 0.36 | 0.05 | grid | 0 | no | ---++ | yes | 3 4 34 | 1 | no | neg | - | -2.666323e-06 | - |
| R5_00000001000000000000000000000001 | 0.33 | 0.36 | 0.15 | grid | 0 | no | ---++ | yes | 3 4 34 | 1 | no | neg | - | -4.354136e-05 | - |
| R5_00000001000000000000000000000001 | 0.33 | 0.36 | 0.25 | grid | 0 | no | ---++ | yes | 3 4 34 | 1 | no | neg | - | -1.028175e-04 | - |
| R5_00000001000000000000000000000001 | 0.33 | 0.36 | 0.35 | grid | 0 | no | ---++ | yes | 3 4 34 | 1 | no | neg | - | -1.015675e-04 | - |
| R5_00000001000000000000000000000001 | 0.33 | 0.36 | 0.45 | grid | 0 | no | ---++ | yes | 3 4 34 | 1 | no | neg | - | -2.399438e-05 | - |
| R5_00000000000000000000000000010101 | 0.05 | 0.3 | 0.05 | grid | 0 | no | ----- | yes | - | - | no | pos | - | 3.768863e-06 | + |
| R5_00000000000000000000000000010101 | 0.05 | 0.3 | 0.15 | grid | 0 | no | ----- | yes | - | - | no | pos | - | 7.374070e-05 | + |
| R5_00000000000000000000000000010101 | 0.05 | 0.3 | 0.25 | grid | 0 | no | ----- | yes | - | - | no | pos | - | 2.261446e-04 | + |
| R5_00000000000000000000000000010101 | 0.05 | 0.3 | 0.35 | grid | 0 | no | ----- | yes | - | - | no | pos | - | 3.429723e-04 | + |
| R5_00000000000000000000000000010101 | 0.05 | 0.3 | 0.45 | grid | 0 | no | ----- | yes | - | - | no | pos | - | 2.215896e-04 | + |
| R5_00000000000000000000000000010101 | 0.2 | 0.12 | 0.05 | grid | 0 | no | ----- | yes | - | - | no | pos | - | 2.966417e-06 | + |
| R5_00000000000000000000000000010101 | 0.2 | 0.12 | 0.15 | grid | 0 | no | ----- | yes | - | - | no | pos | - | 5.803152e-05 | + |
| R5_00000000000000000000000000010101 | 0.2 | 0.12 | 0.25 | grid | 0 | no | ----- | yes | - | - | no | pos | - | 1.779094e-04 | + |
| R5_00000000000000000000000000010101 | 0.2 | 0.12 | 0.35 | grid | 0 | no | ----- | yes | - | - | no | pos | - | 2.697440e-04 | + |
| R5_00000000000000000000000000010101 | 0.2 | 0.12 | 0.45 | grid | 0 | no | ----- | yes | - | - | no | pos | - | 1.743190e-04 | + |
| R5_00000000000000000000000000010101 | 0.33 | 0.36 | 0.05 | grid | 0 | no | ----- | yes | - | - | no | pos | - | 1.854831e-06 | + |
| R5_00000000000000000000000000010101 | 0.33 | 0.36 | 0.15 | grid | 0 | no | ----- | yes | - | - | no | pos | - | 3.627909e-05 | + |
| R5_00000000000000000000000000010101 | 0.33 | 0.36 | 0.25 | grid | 0 | no | ----- | yes | - | - | no | pos | - | 1.111771e-04 | + |
| R5_00000000000000000000000000010101 | 0.33 | 0.36 | 0.35 | grid | 0 | no | ----- | yes | - | - | no | pos | - | 1.685097e-04 | + |
| R5_00000000000000000000000000010101 | 0.33 | 0.36 | 0.45 | grid | 0 | no | ----- | yes | - | - | no | pos | - | 1.089299e-04 | + |
