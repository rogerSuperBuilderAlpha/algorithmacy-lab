# dummy_voter_reducible (FS-52) — findings

Exact IIT 4.0 whole-system Φ (`new_big_phi.sia`), PyPhi `1.2.1.dev1470+gb78d0e342` (pin `b78d0e342`), `/workspace/obgs-venv`, **`graphillion` is a one-file stub** (system Φ does not use it),
at most 2 workers, every PyPhi value cached. Hypotheses and the derivation committed first (`2b97acc6`); `study.py` pushed before the run (`417cd438`).

## Answer

**A dummy voter has no outgoing edge, so the system is not strongly connected, and PyPhi returns Φ = 0 before it looks at any cut.** 7 of 8 pre-registered hypotheses held. The one that failed is the "independent of the short circuit"
half of the derivation: I said the minimum over all cuts is exactly 0, because the cut from the dummy to the rest severs nothing. That cut does give exactly 0. But other cuts can score *below* 0, so the minimum is
**min(0, Φ of the table with the dummies deleted)**, not 0. The short circuit is what makes the answer 0 in those cases.

**Scores: H1 SUPPORTED, H2 SUPPORTED, H3 SUPPORTED, H4 SUPPORTED, H5 REFUTED, H6 SUPPORTED, H7 SUPPORTED, H8 SUPPORTED.**

- **H1 (edges): 250 of 250** (table, η) pairs (tables in A, B, C at η = 0.10, 0.30, 0.45, 0.49, 0.5). A voter feeds S exactly when the rule uses it; every voter reads S; a dummy voter's row of cm is all zero; at η = 0.5 no voter feeds S.
- **H2 (strong connectivity):** `is_strong` is False for every dummy table at η < 0.5 and for every table at η = 0.5, and True for every no-dummy table at η < 0.5.
- **H3 (Φ = 0 for dummy tables): 448 of 448** evaluations (10 tables from #1489 + 18 fresh, 4 states, η = 0.10, 0.30, 0.45, 0.49): max |Φ| = 0, all returned `NullSystemIrreducibilityAnalysis` with reason `NO_STRONG_CONNECTIVITY`.
- **H4 (Φ ≠ 0 without a dummy): 44 of 44** evaluations (22 fresh no-dummy tables, state 0…0, η = 0.30 and 0.45): min |Φ| = 0.000439. (The 42 no-dummy tables of #1489 have |Φ| ≥ 4.9e-5 at their probes; cited, not re-run.)
- **H5 (the zero is not an artefact of the short circuit): REFUTED as intended.** I forced `connectivity.is_strong` to True and ran the full minimisation for the 11 dummy tables with at most 4 voters at η = 0.30 and 0.45 (22 evaluations).
  Φ is exactly 0 in 19 and **negative in 3** (−0.073026422, −0.073026422, −0.058257 at η = 0.45). The written hypothesis ("Φ < 1e-9") is literally met in all 22, but the code checked |Φ| < 1e-9 as the derivation required, and the derivation was wrong.
- **H6 (the zero cut): 22 of 22.** In the subsystem with the cut D → rest, the whole-system cause and effect repertoires at 0…0 equal the intact ones (largest difference 0.0); the cut rest → D changes the effect repertoire by at least 0.255.
- **H7 (η = 0.5): 22 of 22** no-dummy tables have Φ = 0 (null, NO_STRONG_CONNECTIVITY) at η = 0.5.
- **H8 (boundary of the #1476 equation): 8 of 8.** Delete the dummy voters from the 28 dummy tables and the 8 distinct reduced tables (≥ 2 voters, 1/2 < f < 1) have their onset where the equation says: Φ ≥ 0 at η\*−5e-6 and < 0 at η\*+5e-6 (exact PyPhi):

| reduced table | voters | f | predicted η\* | Φ(η\*−5e-6) | Φ(η\*+5e-6) | result |
|---|---:|---|---:|---:|---:|---|
| r3_f5o8_1 | 3 | 5/8 | 0.459929629 | +0.004844 | -0.070253 | inside |
| r2_f3o4_2 | 2 | 3/4 | 0.409062235 | +0.168384 | -0.133205 | inside |
| r3_f7o8_3 | 3 | 7/8 | 0.357989281 | +0.286339 | -0.184424 | inside |
| r4_f5o8_4 | 4 | 5/8 | 0.466800115 | +0.004191 | -0.070251 | inside |
| r4_f11o16_5 | 4 | 11/16 | 0.451808471 | +0.005813 | -0.102740 | inside |
| r4_f3o4_6 | 4 | 3/4 | 0.426717458 | +0.007641 | -0.133204 | inside |
| r4_f13o16_7 | 4 | 13/16 | 0.395245001 | +0.007467 | -0.160977 | inside |
| r4_f15o16_8 | 4 | 15/16 | 0.320830270 | +0.376067 | -0.198403 | inside |

## The derivation, as tested

1. For η ≠ 1/2 the read noise matrix [[1−η, η],[η, 1−η]] is invertible, so S's TPM column depends on voter i exactly when the table depends on x_i. Every voter copies S. A dummy D therefore has cm[D][·] = 0 (no outgoing edge) and cm[S][D] = 1. (H1)
2. No path leaves D, so the system is not strongly connected; `sia` returns a null analysis (Φ = 0) with reason NO_STRONG_CONNECTIVITY. Without dummies the hub and voters form a bidirectional star, which is strongly connected. (H2, H3, H4)
3. The cut from D to the rest severs no connection, so the intact and cut repertoires coincide and its φ is exactly 0 (H6). **Correction from H5:** it is the *minimum* over cuts that defines Φ, and other cuts can be negative in this regime (the input-noise negatives of #1460).
   Post-hoc check (`exploratory_reduced.py`, run after H5 was scored, not pre-registered): in all 22 systems the no-short-circuit minimum equals min(0, Φ of the reduced table at the same η and state): the 3 negatives equal the reduced table's Φ to 1e-9, and in the 19 zeros the reduced Φ is ≥ 0.
4. At η = 0.5 the noise matrix has rank 1, every voter is effectively a dummy, and Φ = 0 for every table (H7).

## Boundary of the onset equation

The "+1" equation of #1476 holds for tables with no dummy voter at η < 1/2 (H4, H8, and #1489's 42 of 42). For a table with a dummy voter PyPhi reports Φ = 0 at every η, so there is no negative onset to find;
the equation's η\* is the onset of the *reduced* table (H8). In the full system the negative value (the reduced table's) is hidden by PyPhi's rule that a system that is not strongly connected has Φ = 0, as H5 shows.

## Limits

- Four states of the form (S, all voters equal) and η ∈ {0.10, 0.30, 0.45, 0.49, 0.5}; 3-, 4- and 5-voter tables with weights up to 6 (5 voters: up to 5). Six voters not run.
- H5 and H6 run only for dummy tables with ≤ 4 voters; the 5-voter dummy tables of #1489 are covered by H1–H3 only.
- The post-hoc finding (minimum = min(0, reduced Φ)) is checked on 22 systems and was not pre-registered.

## Process, disclosed

- Before the commit: read PyPhi's source (short-circuit conditions) and ran the no-PyPhi enumeration scripts `pre_enum.py` and `pre_reduced.py` (kept here; they read `/workspace/fs45/candidates.json`, the table list of #1489).
- The first full run crashed after H1/H2 on a harness bug (a result field called `kind` clashed with another; `results/run_output_attempt1_crashed.txt`), before any PyPhi result was scored. I renamed the field and reran; no rule or prediction changed.

Reproduce: `python -m org_frontier.studies.dummy_voter_reducible.study --quick` (set sizes, H1/H2 and two PyPhi checks, seconds); `--compute --jobs 2` for all of it (a few minutes, cached).
