# three_voter_sets — findings

Exact IIT 4.0 whole-system Φ (`new_big_phi.sia`, state 0…0) and, for every point, every partition of `system_partitions(…, "SET_UNI/BI")` through `evaluate_partition`, PyPhi `1.2.1.dev1470+gb78d0e342` (pin `b78d0e342`), 2 workers, cached on disk (cache not committed).
**Disclosure:** the runs used `/workspace/obgs-venv`, where `graphillion` is a one-file stub; system Φ does not use it. Hypotheses committed first (`352d53d7f`), before any study code on this branch or any PyPhi evaluation of the 1,171 points; not amended.
Outputs: `results/quick_output.txt`, `results/run_output.txt` (all 1,171 rows), `results/results.json`.

**Scores: H1–H11 all SUPPORTED (11 of 11). No hypothesis was refuted.**

## The answer

**Three-voter tables can have set-only points, but only two classes do.** From the set-gain formula, in exact rational arithmetic, over all 256 three-voter tables and both signs s: set-only windows exist for exactly 8 tables (H4). With f < ½ they are two classes:

- **X = 01101000** (the table is 1 when exactly one voter reads 1), σ = 0, η in ((3 − √5)/4, 1/3] = (0.190983, 0.333333]. Singles are away for η ≤ 1/3 (each s Δ_j = −(1 − η)(1 − 3η)). All three voters together move the reading once η(1 − η)² > 1/8; a pair joins above η = 0.271286. The smallest flipping set is the triple for η up to 0.271286.
- **Y = 10010001** (ones at 000, 110, 111 in voter order 0, 1, 2) and its two relabellings, σ = 1, η in ((7 − √33)/4, (3 − √5)/2] = (0.313859, 0.381966]. The pair {0, 1} flips above (7 − √33)/4; singles stay away up to (3 − √5)/2.
- The other four tables are the complements (10010111 on X's window with s = +1; 01101110, 01111010, 01111100 on Y's window with s = −1). No other table and no other η has one.

**PyPhi agrees.** All 29 predicted three-voter set-only points (X 15, Y 14) were set-only: Φ negative, no single class negative, a class of two or more voters negative (H5, 29/29), with Φ between −0.0441 and −9.6e-06 (X down to −0.0441, Y between −0.0039 and −9.6e-06). None of the other 792 three-voter points was, and there Φ was negative iff some single class was (H6, 792/792). At every one of 1,171 points, for all 10,997 classes (n = 3: 5,747; n = 4: 5,250), φ_e(K, ∅) was negative exactly when G_K > 1e-9 (H3).

**Example.** X, p = 0.05, q = 0.05, η = 0.22 (σ = 0; P1 = 0.4114, F = 0.3875, θ = 0.4333). Every single voter pushes away (s Δ_j = −0.2652). The pairs do not flip (their sum is −0.0435). The three voters together do: with u = ½ − η = 0.28, A = 0.7956, B = 4.02, c = −3.0, u²c + uB − A = +0.0948, so G = (1 − 2p) u × 0.0948 = 0.0239. Φ = −0.02897 and `sia` found the same value. For Y, p = 0.01, q = 0.49, η = 0.34 (σ = 1): s Δ = −0.0956, −0.0956, −0.4356 for the three voters, and the pair {0, 1} (s Δ_01 = 1.66) gives 0.16 × (−0.1912) + 0.0256 × 1.66 = +0.0119, times (1 − 2p): G = 0.0117; Φ = −0.0022.

**Why the all-voter cut matters (H7, 1,171/1,171).** Cutting every voter gives T(0) = F, so G_all = s (F − P1). It moves the reading toward σ exactly when F < P1 < θ, i.e. σ = 0 although P1 is above the average F. This held at all 164 such points and at no other. That is the whole mechanism for X.

**A shorter test for triples (H2, H8).** With A = −s (Δ_j + Δ_k + Δ_l), B = s (Δ_jk + Δ_jl + Δ_kl), c = s Δ_jkl and u = ½ − η: G_jkl = (1 − 2p) u (u² c + u B − A), so the triple moves the reading iff **u² c + u B > A**. This matched G exactly at every triple of every point (H2, 1,171/1,171). When no single and no pair flips, a flipping triple always had B > 0: 35 of 35 PyPhi points (H8) and 8,552 of 8,552 (point, triple) cases over all 65,536 four-voter tables, both signs, η = 0.01 … 0.49 (H4). In 8,512 of those 8,552 the triple term c is negative, so the triple is carried by the pair interactions, not by its own term. On that scan 28,680 points need a pair, 7,188 a triple and 770 all four voters.

**Positive side of the screen (H9).** If no interaction points toward σ, the single-voter rule is exact. It held at all 94 such points: 80 all-away points (every single strictly away) with Φ > 0 and every class value above 1e-9 (AND with 3 and 4 voters; smallest Φ 1.26e-06), and 14 points on three-voter tables 10000001 and 11000001 where a single pushes toward σ and Φ < 0. All-away points exist for only AND (σ = 0) and its complement (σ = 1): exactly those two among 256 three-voter tables for every η (exact), and among 65,536 four-voter tables on the η grid of 0.01 (H4).

**Boundary points (H10, 44/44).** Sign followed G_K. At the 24 lower-end points (X all-voter gain, Y pair gain; targets ±5e-5, ±2e-4) the 12 with a positive gain were set-only and the 12 with a negative gain were not. The 20 upper-end points are not window-edge tests (see Limits).

**`sia` next to the true minimum (reported, not studied).** The sign of `sia` Φ matched at all 1,171 points. `sia` equals the minimum (smallest Φ/E, ties to the larger Φ) at 911 of 1,171: all 476 positive and 385 of 645 negative. At the other 260 (all negative) it is above the minimum (less negative) at 240 (|sia|/|min| from 0.024 to 0.91) and below it (more negative) at 20 (1.11 to 1.48 times). At the 81 set-only points it equals the minimum at 70; at the other 11 it is above.

## Hypotheses

| | statement | result |
|---|---|---|
| H1 | study code reproduces the prediction table | 1,171/1,171 — SUPPORTED |
| H2 | G_K equals the expansion in the Δ_S and, for triples, the A, B, c form | 1,171/1,171 — SUPPORTED |
| H3 | φ_e(K, ∅) < 0 iff G_K > 1e-9, every class | 1,171/1,171 points (10,997 classes) — SUPPORTED |
| H4 | exact three-voter scan and four-voter formula scan numbers | all match — SUPPORTED |
| H5 | predicted three-voter set-only points are set-only | 29/29 — SUPPORTED |
| H6 | no other three-voter point is set-only; single rule exact there | 792/792 — SUPPORTED |
| H7 | all-voter class negative iff F < P1 < θ | 1,171/1,171 (164 gap points) — SUPPORTED |
| H8 | triple-only points: B > 0 and the A, B, c test picks the triple | 35/35 — SUPPORTED |
| H9 | screen: (a) no interaction ⇒ single rule exact; (b) all-away ⇒ Φ > 0, all classes positive | (a) 94/94, (b) 80/80 — SUPPORTED |
| H10 | boundary points | 44/44 — SUPPORTED |
| H11 | effect state (σ, 0…0), cause φ ≥ −1e-12 | 1,171/1,171 — SUPPORTED |

## Limits and disclosures

- **Set-only points on three voters exist, but σ limits where.** A coarse formula scan I ran before registering (p, q on a 0.01 grid, η on 0.0025) found X with σ = 0 only for η from 0.1911 to 0.2561, and Y with σ = 1 for η from 0.3140 to 0.3815 (8,328 of 70,000 combinations; Y needs small p and large q, e.g. q ≥ 0.35 at its lower end). So the upper part of X's window, up to η = 1/3, was not reachable at any (p, q) I tried. This is exploratory and not a hypothesis.
- **The 20 upper-end boundary points are not window-edge tests.** I required σ to be unchanged between the window end and the boundary η, but in the cells I used σ at the upper ends was on the other side of the window's σ (σ = 1 for X, σ = 0 for the two Y cells), so they only test that the sign follows G_K. Only the 24 lower-end points test an edge of a window.
- The three-voter classes are all 26 that exist (f < ½, no dummy), so they overlap tables of earlier studies; the points are new. The four-voter AND is not fresh (the only class with all-away points); the six four-voter tables are.
- "Only AND and its complement are all-away" is exact for three voters and a grid (η = 0.01 to 0.49) for four voters; five or more voters were not tested.
- The 770 four-voter-only points in the formula scan were not checked for σ (some (p, q) giving the needed σ); 5 four-voter-only points were run in PyPhi.
- Fixed state 0…0, f < ½, p < ½, one hub, equally reliable voters. No unequal reliabilities, dummy tables, six voters, κ or the fifth-voter threshold, and no study of the `sia` early stop.
- study.py was written after the pre-registration from a copy of #1533's code; H1 checks that it agrees with the table. Before the first push I corrected a few sentences of hypotheses.md; after the push it was not changed.

Reproduce: `python -m org_frontier.studies.three_voter_sets.study --quick`; `--compute --jobs 2` for all 1,171 points (cached); `--formulas` for the exact and exhaustive formula scans (about 10 s).
