# onset_all_cuts — findings

Exact IIT 4.0 whole-system Φ (`new_big_phi.sia`), PyPhi `1.2.1.dev1470+gb78d0e342` (pin `b78d0e342`), `/workspace/obgs-venv`, **`graphillion` is a one-file stub** (system Φ does not use it),
at most 2 workers (`--jobs 2`), every PyPhi value cached. State 0…0 only. Hypotheses committed first (`dae9954b`); `study.py`, `tables.json` and `pre_enum.py` committed before the full run (`64415866`).

## Answer

**Yes: on the non-dummy tables of #1476 and #1489, the onset equation and its cut voters → S describe the true minimum over all cuts, not only PyPhi's early-stopped value.**
With every cut evaluated and the cut chosen by PyPhi's own comparison, the reported Φ equals the all-cuts minimum in **198 of 198** evaluations (post hoc, `exploratory_pyphi_key.py`).
Above the onset the reported Φ equals p1·log2(p1/f) and the winning cut is voters → S in **132 of 132**; the sign of Φ changes between η\*−5e-6 and η\*+5e-6 for all 55 tables in both the reported and the true value.

**Pre-registered scores, as the code scored them: H1 REFUTED (59 of 66), H2 REFUTED (0 of 55), H3 SUPPORTED, H4 REFUTED (replay 191 of 198), H5 SUPPORTED, H6 REFUTED. 2 of 6.**
The three refutations that involve "true minimum" (H1, H4(a), H6) come from **my definition of the all-cuts minimum in `study.py`, which compared plain floats**; the H2 refutation comes from one wrong count in the hypothesis. Both are explained below. The verdict is reported as scored.

## What was run

55 distinct non-dummy tables (14 of #1476, 42 of #1489, one duplicate dropped): 1 two-voter, 2 three-voter, 8 four-voter, 44 five-voter. Grid: 0.8η\*, η\*−5e-6, η\*+5e-6 and η\* + q(½ − η\*) for q = 0.25, 0.5, 0.75 (2–4 voters: all 6 points; 5 voters: η\*−5e-6, η\*+5e-6, q = 0.5). **198 evaluations, all run** (66 below, 55 just above, 77 further above).
For each: the reported Φ of `sia`; every cut of the `SET_UNI/BI` scheme evaluated (22, 150, 1061, 7896 cuts for 3–6 nodes); the all-cuts minimum; the early-stop replay; the number of cuts with φ ≤ 0; the position of the first such cut.

## Scores as computed by study.py

| hypothesis | result |
|---|---|
| H1 below the onset, 66 evaluations: Φ_rep > 0, no cut with φ ≤ 0, all-cuts minimum = Φ_rep | **REFUTED** as scored: 59 of 66. All 66 have Φ_rep > 0 and no cut with φ ≤ 0; the 7 differences are the 1-of-n tables (details below) |
| H2 at η\*+5e-6, 55 evaluations | **REFUTED** as scored: 0 of 55. The Φ_rep < 0, agreement, formula and voters → S conditions hold in **55 of 55**; the condition "at most 3 cuts with φ ≤ 0" fails in all 55 (4 to 202 such cuts; none has φ = 0) |
| H3 further above, 77 evaluations | **SUPPORTED**: (a) 77 of 77, (b) agreement 77 of 77, (c) Φ_rep = p1·log2(p1/f) 77 of 77 (largest difference 6.1e-16) |
| H4 mechanism | **REFUTED** as scored: (a) early-stop replay reproduces Φ_rep in 191 of 198; (b) first cut with φ ≤ 0 at position 0 or 1 in 132 of 132 negative evaluations (it is at position 1, voters → S, in all 132) |
| H5 onset location | **SUPPORTED**: sign of the all-cuts minimum = sign of Φ_rep in 198 of 198; sign change across η\* ± 5e-6 in both, 55 of 55 tables. Smallest Φ below the onset 4.9e-5 |
| H6 where they diverge | **REFUTED** as scored: 7 divergent evaluations, all below the onset, none with the stated form |

## Why H1, H4(a) and H6 failed: plain-float comparison against PyPhi's tie rule (post hoc)

`study.py` picked the all-cuts minimum by the plain tuple (normalized φ, −φ). PyPhi compares these keys with `PyPhiFloat`, i.e. up to PRECISION = 13 (relative and absolute 1e-13): normalized values within that are **ties, and ties are broken by the larger φ**, the first tied cut being returned.
Below the onset, in the 1-of-n tables, several cuts have normalized φ equal to within 1e-13 but different φ. The plain-float scan picked the tied cut with the smaller φ; PyPhi picks the one with the larger φ.

| table | point | Φ_rep | plain-float scan | all cuts, PyPhi's key | cuts tied on normalized φ | smallest φ among them |
|---|---|---:|---:|---:|---:|---:|
| 1of2 | 0.8η\* | 0.387548780 | 0.193774390 | 0.387548780 | 3 | 0.193774390 |
| 1of2 | η\*−5e-6 | 0.168383912 | 0.084191956 | 0.168383912 | 3 | 0.084191956 |
| 1of3 | 0.8η\* | 0.559489825 | 0.372993217 | 0.559489825 | 7 | 0.186496608 |
| 1of3 | η\*−5e-6 | 0.286339283 | 0.095446428 | 0.286339283 | 7 | 0.095446428 |
| 1of4 | 0.8η\* | 0.698652868 | 0.174663217 | 0.698652868 | 15 | 0.174663217 |
| 1of4 | η\*−5e-6 | 0.376067267 | 0.188033633 | 0.376067267 | 15 | 0.094016817 |
| 1of5 | η\*−5e-6 | 0.448135982 | 0.358508786 | 0.448135982 | 31 | 0.089627196 |

Post hoc re-scan with PyPhi's key (`exploratory_pyphi_key.py`, all 198 evaluations re-evaluated): **Φ_rep = all-cuts minimum in 198 of 198** (below 66 of 66, just above 55 of 55, further above 77 of 77), and the early-stop replay with PyPhi's key reproduces Φ_rep in 198 of 198.
38 of the 66 below-onset evaluations have more than one cut tied on the minimum normalized φ; none of the 132 above-onset evaluations does.
So under PyPhi's own rule there is **no divergence** anywhere in this set, and H6's condition never arises. If "true minimum" meant the smallest φ among cuts tied on normalized φ, the reported value would be larger than that smallest φ in these 7 evaluations; that is a different quantity from what IIT's rule selects, and it is not what `sia` is defined to return.

## Why H2 failed: a wrong count

I predicted "at most 3 cuts with φ ≤ 0" just above the onset. In fact there are 4 (2 voters) to 202 (5 voters) such cuts. Many cuts are negative once the onset is passed; the winner is still voters → S because it has the smallest normalized φ. The other parts of H2 held in 55 of 55: Φ_rep < 0, Φ_rep = all-cuts minimum = p1·log2(p1/f), and the winning cut is voters → S for both.

## The onset equation and the weakest cut

- **Above the onset (132 evaluations):** the winning cut of the all-cuts minimum (PyPhi's key) is voters → S in 132 of 132, and Φ = p1·log2(p1/f) to 6.1e-16. The first cut with φ ≤ 0 is at position 1 (voters → S) in all 132, so the early stop ends the search right after it; no later cut beats it.
- **Below the onset (66 evaluations):** Φ > 0 in all, no cut has φ ≤ 0, and the winning cut is never voters → S. It is a cut in which voters are the sources (S is never a source); in 45 of 66 it is a single voter cut off from all other nodes.
- **Onset location:** the sign of Φ changes between η\*−5e-6 and η\*+5e-6 for all 55 tables, for the reported and the true minimum alike (H5). Φ_rep is negative exactly when some cut has φ ≤ 0, and so is the all-cuts minimum, so the early stop cannot move the onset. The η\* used here equals the η\* published in #1476 (its amended brackets, 12 forms) and in #1489.
- **Published values:** for the 39 five-voter non-dummy tables of #1489, Φ at η\*−5e-6 and η\*+5e-6 here equals the published probe values in 78 of 78 comparisons (to 1e-9).

## Studies that would be affected if the values diverged (none edited)

If the reported Φ above the onset had differed from the all-cuts minimum, these would be affected: #1476 (`onset_closed_form`), #1489 (`onset_equation_out_of_sample`), #1493 (`dummy_voter_reducible`), #1500 (`dummy_min_cut`), and the onset studies that use the same state 0…0 and input-noise hub (#1460, #1472, and the slope-law study #1503). They are not affected by this result: on these tables the reported value is the true minimum.
The divergence found in #1500 was on dummy tables and random non-monotone tables, where a zero-φ cut comes before the negative one; here no cut has φ = 0 above the onset (n_zero = 0 in all 132). Studies on other states (#1495, #1502, #1506) are outside this study's scope and were not checked.

## Limits

- State 0…0 only; η from 0.8η\* to η\* + 0.75(½ − η\*); 2–5 voters; non-dummy tables.
- The five-voter tables were run at 3 of the 6 grid points.
- The post-hoc re-scan covers all 198 evaluations but was not pre-registered.
- The comparison rule (1e-13 ties, larger φ wins) is a property of the pinned PyPhi commit.

## Process, disclosed

- Before the hypotheses commit: from #1500, the early-stop rule; `pre_enum.py` (no Φ computed) built the tables and grid and found voters → S at position 1; a timing probe of two systems not in the grid printed only elapsed seconds.
- While testing `--quick`, one scored system (1of2 at η\*+5e-6) was evaluated once; disclosed in hypotheses.md before the full run.
- The full run was interrupted once (the worker session ended) while it was still running in the background; it finished on its own and wrote all 198 cached evaluations. No result was recomputed or changed.
- `study.py` compares plain floats; this is a defect of the scoring script, found after scoring, and is not repaired in the scored results (the post hoc re-scan uses PyPhi's key).

Reproduce: `python -m org_frontier.studies.onset_all_cuts.study --quick` (tables, plan, stored values against the equation, one exact system; seconds); `--compute --jobs 2` for all of it (cached; hours on a loaded box); `python -m org_frontier.studies.onset_all_cuts.exploratory_pyphi_key` for the post-hoc re-scan.
Outputs: `results/run_output.txt`, `results/results.json`, `results/exploratory_pyphi_key.json`, `results/exploratory_pyphi_key_output.txt`.
