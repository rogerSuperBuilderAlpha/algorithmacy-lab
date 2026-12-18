# tie_tolerance — findings

Does the tolerance used to call normalized φ values tied (PyPhi 1e-13, other studies 1e-12 or 1e-9) change the tie set, the chosen Φ or a near-tie count? Follow-up to #1553.
Exact IIT 4.0 whole-system Φ, PyPhi `1.2.1.dev1470+gb78d0e342` (pin `b78d0e342`), `/workspace/obgs-venv`, **`graphillion` is a one-file stub** (system Φ does not use it), `--jobs 2`.
Hypotheses committed first (`59710a9a`); `study.py` and results committed in `f7e8748f`. Every cut of the `SET_UNI/BI` list was evaluated in every system. `sia` is reported next to the PyPhi-key minimum; the early stop is not analysed. The study counts cuts in a tolerance window; it does not decide which cut wins among tied cuts.
Disclosure: after the hypotheses commit, `--quick` evaluated one system (1of2 at η*−5e-6, 22 cuts); I first asserted 150 cuts for it (the count for a 3-voter system) and corrected the assertion to 22. That system is re-scanned and scored in the full run.

## Answer

**The tolerance does not matter on these systems: no cut lies between 1e-13 and 1e-9 of the minimum in any of the 154 systems.** The tie sets at 1e-13, 1e-12 and 1e-9 are identical, Φ is the same under all three, and `sia` equals the PyPhi-key minimum in 154 of 154. Hypothesis H3 (first gap above 1e-6) failed in 12 five-voter systems, where the nearest distinct cut is 9e-8 to 9e-7 away.

Systems: the non-dummy tables of #1510, state 0…0: all 66 systems with 2 to 4 voters and the 88 five-voter systems at η = 0.8η* and η*−5e-6. 154 of 154 planned systems scanned (0 not reached): 6 (2 voters), 12 (3 voters), 48 (4 voters), 88 (5 voters).

| quantity | result |
|---|---|
| window count (cuts with 1e-13 < ν − m ≤ 1e-9) | 0 in 154 of 154 |
| tie set size at 1e-13 = at 1e-12 = at 1e-9 | 154 of 154 |
| largest spread inside PyPhi's tie set | 1.11e-16 |
| Φ at tolerance 1e-12 and 1e-9 = Φ_key | 154 of 154 |
| sia = Φ_key | 154 of 154 |
| systems with more than one cut in PyPhi's tie set | 60 of 154: 30 of 55 at 0.8η*, 30 of 55 at η*−5e-6, 0 of 11 at η*+5e-6 |
| smallest first gap | 8.71e-08 (n5_w11334q6 at η*−5e-6) |

Smallest first gap (distance of the nearest cut outside the tie set) by voters and point:

| voters | 0.8η* | η*−5e-6 | η*+5e-6 |
|---:|---:|---:|---:|
| 2 | 6.47e-02 | 4.21e-02 | 2.94e-02 |
| 3 | 1.16e-03 | 9.26e-05 | 8.63e-03 |
| 4 | 9.09e-05 | 3.05e-06 | 2.55e-03 |
| 5 | 7.67e-06 | 8.71e-08 | not scanned |

What this means for earlier results: the near-tie counts of studies that used 1e-12 or 1e-9 on these systems are the same as PyPhi's 1e-13 counts. The nearest distinct cut at η*−5e-6 shrinks as voters are added (4.2e-2, 9.3e-5, 3.1e-6, 8.7e-8); a tolerance of 1e-6 or larger would start to merge cuts in five-voter systems at that point. I did not look into why.

## Scores

- **H1 SUPPORTED.** Window empty and tie sets identical at the three tolerances: 154 of 154.
- **H2 SUPPORTED.** Spread inside PyPhi's tie set below 1e-14: 154 of 154 (largest 1.11e-16).
- **H3 REFUTED.** First gap above 1e-6: 142 of 154. The 12 misses are all five-voter systems at η*−5e-6 (n5_w11114q4, n5_w11122q3, n5_w11123q4, n5_w11124q4, n5_w11224q5, n5_w11233q5, n5_w11234q5, n5_w11334q6, n5_w11335q6, n5_w22233q6, n5_w22334q7, n5_w22345q8), with first gaps 8.7e-08 to 9.3e-07. They sit above 1e-9, so H1 is unaffected. This is the second failure point noted in the hypotheses; I had expected the gap to stay above 1e-6 and it does not for five voters.
- **H4 SUPPORTED.** Φ at 1e-12 and 1e-9 equals the PyPhi-key Φ: 154 of 154.
- **H5 SUPPORTED.** sia = PyPhi-key minimum: 154 of 154.
- **Overall: REFUTED as pre-registered (4 of 5 supported).** The one failed hypothesis is the looser gap threshold; the tolerance question itself is answered.

## Limits

- Input-noise systems of #1510 at state 0…0 only. Five-voter systems at η*+5e-6 and the further-above points were not scanned (not planned, to keep the run short); none of the 44 above-onset systems that were scanned (4 or fewer voters, four points above the onset) has a tie set larger than one.
- Other studies' near-tie counts on other tables (hub studies, #1495, #1502, #1506) were not re-run; the result covers #1510's systems.
- The data of #1510 are not edited.

Reproduce: `python -m org_frontier.studies.tie_tolerance.study --quick` (plan counts and one exact system; seconds); `--compute --jobs 2` for the scan (cached; about half an hour); without a flag to score. Outputs: `results/run_output.txt`, `results/results.json`. The per-system cache is not committed.

