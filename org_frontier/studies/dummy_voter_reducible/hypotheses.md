# dummy_voter_reducible (FS-52) — hypotheses

Why does a voter the rule ignores (a *dummy* voter) make an input-noise hub reducible, with Φ = 0 at every η? (Backlog item 1 of #1489.) Committed before any study code.

**Disclosure of what was done before this commit.** (a) Reading the installed PyPhi source (`new_big_phi/__init__.py`, `connectivity.is_strong`): `sia` returns a `NullSystemIrreducibilityAnalysis`
(Φ = 0) with reason `NO_STRONG_CONNECTIVITY` when the system's connectivity matrix is not strongly connected. (b) A no-PyPhi enumeration of the table sets below and root-finding for the reduced tables
(scripts `pre_enum.py`, `pre_reduced.py`, kept in the study folder). No PyPhi evaluation of any table below has been run for this study; the 10 dummy tables of #1489 were evaluated there (Φ = 0 at the probes).

## Setting and notation

Input-noise hub, n voters plus the hub S (node 0). Every voter copies S; S applies table t to the voters' states as read through noise η (each read flips with probability η).
A voter D is a **dummy** if t(x) = t(x ⊕ e_D) for every x. Connectivity matrix cm[i][j] = 1 iff node j's TPM column depends on node i's current state (the repo's `cm_numeric`).

## The derivation to be tested

1. **Edges.** For η ≠ 1/2 the noise matrix [[1−η, η],[η, 1−η]] is invertible, so S's TPM column depends on voter i's state if and only if t depends on x_i. Hence **cm[i][S] = 1 ⇔ voter i is not a dummy.**
   Every voter's column is a copy of S, so cm[S][i] = 1 for all voters and cm[i][i] = cm[i][j] = 0 (j ≠ S). A dummy voter D therefore has **no outgoing edge at all** (row D of cm is zero), and one incoming edge from S.
2. **No strong connectivity.** With a zero row, no path leads out of D, so the system is not strongly connected. PyPhi's `sia` returns a null analysis (Φ = 0) *before* looking at any cut.
   Conversely, with no dummy every voter has edges to and from S (a bidirectional star), which is strongly connected, so the short circuit does not fire.
3. **Which cut gives zero, and why (independent of the short circuit).** Take the directed cut that severs every connection **from D to the rest of the system** and keeps everything else. D has no outgoing edges, so that cut severs no connection:
   the partitioned TPM equals the intact TPM, the intact and partitioned cause and effect repertoires coincide, the distance between them is 0 on both sides, and the minimum over cuts is 0. This holds for every state and every η.
   (The opposite cut, rest → D, severs S → D and is generally not zero; this is why the zero comes from the direction D → rest, not from isolating D in general.)
4. **η = 1/2.** The noise matrix has rank 1, S's column is constant, so every voter is effectively a dummy (cm[i][S] = 0 for all i), the system is not strongly connected, and Φ = 0 for every table (consistent with the C4 check in #1460 and #1472).
5. **Boundary of the onset equation.** The "+1" equation of #1476 (and its predicted η\*) applies only to tables with no dummy voter and η < 1/2. For a table with a dummy it predicts an η\* that does not exist (Φ is 0, not negative); deleting the dummy voters gives a table with the same p1(η) and f and an onset at that η\*.

## Table sets

- **A. Dummy tables, 10 from #1489** (#43–52 there): n4_w1224q4, n4_w1133q3, n4_w1222q2, n5_w12244q6, n5_w12222q4, n5_w11144q4, n5_w12224q4, n5_w12244q4, n5_w11333q3, n5_w12222q2.
- **B. Fresh dummy tables, 18** (weights 1…6 for 3 and 4 voters, 1…5 for 5 voters, deduplicated by table up to voter relabelling, not in A; n5 tables capped at 10 by `random.Random(52)`, which is all that exist): n3_w113q3/d2 n3_w122q2/d1 n3_w122q4/d1 n4_w1114q4/d3 n4_w1133q6/d2 n4_w1222q4/d1 n4_w1222q6/d1 n4_w1224q6/d1 n5_w11115q5/d4 n5_w11144q8/d3 n5_w11333q6/d2 n5_w11333q9/d2 n5_w12222q6/d1 n5_w12222q8/d1 n5_w12224q6/d1 n5_w12224q8/d1 n5_w12244q10/d1 n5_w12244q8/d1
- **C. Fresh no-dummy tables, 22** (all 3-voter tables with weights 1…6 and all 17 four-voter tables with weights 1…6 that have no dummy; all 0 < f < 1; includes self-dual tables, tables with f ≤ 1/2 and tables used in earlier studies, since the claim concerns reducibility, not novelty of the table): n3_w111q1 n3_w111q2 n3_w111q3 n3_w112q2 n3_w112q3 n4_w1111q1 n4_w1111q2 n4_w1111q3 n4_w1111q4 n4_w1112q2 n4_w1112q3 n4_w1112q4 n4_w1113q3 n4_w1113q4 n4_w1122q2 n4_w1122q3 n4_w1122q4 n4_w1122q5 n4_w1123q3 n4_w1123q5 n4_w1223q4 n4_w1223q5
- **D. Reduced tables, 8** (the 28 tables of A and B with their dummy voters deleted; kept if ≥ 2 voters remain and 1/2 < f < 1; deduplicated up to relabelling). Predicted onsets (equation of #1476, 9 decimals, probe pair η\*∓5e-6):

| name | voters | f | predicted η\* | probe low | probe high | from |
|---|---:|---|---:|---:|---:|---|
| r3_f5o8_1 | 3 | 5/8 | 0.459929629 | 0.459924629 | 0.459934629 | n4_w1224q4 |
| r2_f3o4_2 | 2 | 3/4 | 0.409062235 | 0.409057235 | 0.409067235 | n4_w1133q3, n5_w11144q4, n3_w122q2 |
| r3_f7o8_3 | 3 | 7/8 | 0.357989281 | 0.357984281 | 0.357994281 | n4_w1222q2, n5_w11333q3 |
| r4_f5o8_4 | 4 | 5/8 | 0.466800115 | 0.466795115 | 0.466805115 | n5_w12244q6 |
| r4_f11o16_5 | 4 | 11/16 | 0.451808471 | 0.451803471 | 0.451813471 | n5_w12222q4 |
| r4_f3o4_6 | 4 | 3/4 | 0.426717458 | 0.426712458 | 0.426722458 | n5_w12224q4 |
| r4_f13o16_7 | 4 | 13/16 | 0.395245001 | 0.395240001 | 0.395250001 | n5_w12244q4 |
| r4_f15o16_8 | 4 | 15/16 | 0.320830270 | 0.320825270 | 0.320835270 | n5_w12222q2 |

## Hypotheses

Whole-system exact PyPhi Φ (`new_big_phi.sia`), tolerance 1e-9. States: the four reachable-type states (S, all voters equal): 000…0, 100…0, 011…1, 111…1.

- **H1 (edges).** For every table in A, B, C and η ∈ {0.10, 0.30, 0.45}: cm has a zero row exactly for the dummy voters, cm[S][i] = 1 for every voter, cm[i][S] = 1 exactly for non-dummy voters. At η = 0.5: cm[i][S] = 0 for every voter of every table in A, B, C. *Predicted: SUPPORTED.*
- **H2 (strong connectivity).** `connectivity.is_strong(cm)` is False for every table of A and B at η ∈ {0.10, 0.30, 0.45, 0.49}, True for every table of C at those η, False at η = 0.5 for all A, B, C. *Predicted: SUPPORTED.*
- **H3 (Φ = 0 for dummy tables).** For every table in A and B (28), all 4 states, η ∈ {0.10, 0.30, 0.45, 0.49}: |Φ| < 1e-9 and PyPhi returns a null analysis with reason NO_STRONG_CONNECTIVITY. *Predicted: SUPPORTED (448 evaluations).*
- **H4 (Φ ≠ 0 without dummies).** For every table in C, state 0…0, η ∈ {0.30, 0.45}: |Φ| > 1e-9. (The 42 no-dummy tables of #1489 already show |Φ| ≥ 4.9e-5 at their probes; they are cited, not re-run.) *Predicted: SUPPORTED. Weakest point: a no-dummy table could be exactly zero for another reason.*
- **H5 (the zero is real, not an artefact of the short circuit).** With `connectivity.is_strong` forced to True, the full minimisation over all system cuts still returns Φ < 1e-9 for every table of A and B with at most 4 voters (5 nodes), state 0…0, η = 0.45 and 0.30.
  *Predicted: SUPPORTED. The 5-voter dummy tables are not run (too expensive on a loaded box).*
- **H6 (the zero cut).** For the same systems (≤ 4 voters), in the subsystem with the cut D → rest (all dummy voters on the source side), the whole-system cause and effect repertoires at state 0…0 equal the intact ones to 1e-12, and the cut rest → D changes the effect repertoire (difference > 1e-6). *Predicted: SUPPORTED.*
- **H7 (η = 1/2).** Φ = 0 at η = 0.5, state 0…0, for every table of C (reducible, NO_STRONG_CONNECTIVITY). *Predicted: SUPPORTED.*
- **H8 (boundary of the onset equation).** For each of the 8 reduced tables in D, the exact PyPhi probe pair gives Φ(η\*−5e-6) ≥ −1e-9 and Φ(η\*+5e-6) < −1e-9 at state 0…0 (an onset exists where the equation says). *Predicted: SUPPORTED for all 8.*

**Overall:** the study is SUPPORTED if H1–H8 all hold. Any single failure is reported as it stands. 

## Where the derivation might fail (noted in advance)

1. A no-dummy table that is nonetheless reducible for a different reason (a cut with zero distance); H4 would show it.
2. A dummy table where the minimum over cuts is not 0 once the short circuit is removed (H5); the derivation in step 3 says it cannot be, but the numerical check is the only evidence.
3. PyPhi's `cm` is built numerically (`cm_numeric`, threshold 1e-12); at η very near 1/2 the edge could be numerically lost before η = 1/2 (η = 0.49 is the closest tested).
4. States other than the four tested are not run.

PyPhi `1.2.1.dev1470+gb78d0e342` (pin b78d0e342), `/workspace/obgs-venv/bin/python`, stub graphillion (disclosed in FINDINGS.md), `--jobs 2`, every PyPhi value cached to disk.
