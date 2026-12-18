# five_party_weight_tie — findings

Exact IIT 4.0 Φ, PyPhi pin `b78d0e342` (`1.2.1.dev1470+gb78d0e342`, built with a stub `graphillion`
module), `SYSTEM_PARTITION_TYPE = SET_UNI/BI`. Hypotheses committed first (`5189d382`, 13 Dec 2026);
`run.py` and the `census_at` helper were added after (`f5c47eef`). Run with `--jobs 2 --write`.
Results: `results/run_output.txt`, `results/results.json`.

**Scores: all nine hypotheses supported (H1–H9).** C1, C2 and C3 passed.

**Disclosure.** The first full run was stopped after Part 2 had finished and two Part 1 cases were in
progress, only to add a per-case cache and ordered printing (no output from it was used for scoring and
nothing in the hypotheses changed). The scored run is the restarted one; its Part 2 lines are the same
as the first run's. Part 1 scores one state per class of states that differ only by relabelling the
four light parties (declared in `hypotheses.md`).

## Part 1 — (2,1,1,1,1), six-node networks, 7896 partitions per case

| q | rule | swing counts | η | state | whole Φ | near-ties | ratio | weakest cut |
|---:|---|---|---:|---|---:|---:|---:|---|
| 1 | OR | 1,1,1,1,1 | 0.1 / 0.2 | 000000 | 2.503668467 / 1.110953009 | 31 | 5 | tie set (all 31) |
| 6 | AND | 1,1,1,1,1 | 0.1 / 0.2 | 111111 | 2.503668467 / 1.110953009 | 31 | 5 | tie set (all 31) |
| 2 | — | 5,3,3,3,3 | 0.1 / 0.2 | 000000 | 0.026631750 / 0.028657620 | 4 | 1 | any one light party |
| 5 | mirror of q2 | 5,3,3,3,3 | 0.1 / 0.2 | 111111 | 0.026631750 / 0.028657620 | 4 | 1 | any one light party |
| 3 | — | 10,4,4,4,4 | 0.1 / 0.2 | 000000 | 0.004771386 / 0.006674082 | 4 | 1 | any one light party |
| 4 | mirror of q3 | 10,4,4,4,4 | 0.1 / 0.2 | 100000 | 0.004771386 / 0.006674082 | 4 | 1 | any one light party |

- **C1 PASS.** Every reported partition recomputes to the reported φ (Part 1 and Part 2).
- **C2 PASS.** Five-party OR at η = 0.2: state 000000, Φ = 1.110953, 31 near-ties, ratio 5
  (`symmetric_hub_near_ties`).
- **H1 SUPPORTED.** q1 and q6 have ratio 5 and 31 near-ties at both η. Raw minimum 0.500733693 (η = 0.1),
  0.222190602 (η = 0.2).
- **H2 SUPPORTED.** q2–q5 have ratio 1 at both η.
- **H3 SUPPORTED.** In all 8 weighted cases the near-tie set is exactly the four cuts that split off one
  light party. The heavy party alone is never weakest, and no joint cut appears.
- **H4 SUPPORTED.** Φ(q) = Φ(7 − q) at both η for q = 1, 2, 3 (equal to all printed digits).
- **H5 SUPPORTED.** From η = 0.1 to 0.2, Φ rises for q2–q5 (0.026632 → 0.028658; 0.004771 → 0.006674)
  and falls for OR and AND (2.503668 → 1.110953).

## Part 2 — (2,1,1), q2 and q3, nine-point grid plus bisection

Max-φ state, its Φ and weakest cut, and the Φ and cut type in each fixed state (q2 shown; q3 is the
same with 0000 and 1000 swapped, and the same Φ to all printed digits):

| η | max state | whole Φ | weakest cut | Φ in 0000 (cut) | Φ in 1000 (cut) |
|---:|---|---:|---|---|---|
| 0.02 | 0000 | 0.004546157 | single (P2 or P3) | 0.004546157 (single) | 0.004128988 (joint) |
| 0.05 | 0000 | 0.010396906 | single | 0.010396906 (single) | 0.009571354 (joint) |
| 0.10 | 0000 | 0.017671800 | single | 0.017671800 (single) | 0.016637715 (joint) |
| 0.15 | 0000 | 0.022057886 | single | 0.022057886 (single) | 0.021245862 (joint) |
| 0.20 | 0000 | 0.023836008 | single | 0.023836008 (single) | 0.023508461 (joint) |
| 0.25 | 1000 | 0.023592709 | joint {S,P1} / {P2} / {P3} | 0.023328673 (single) | 0.023592709 (joint) |
| 0.30 | 1000 | 0.021711263 | joint | 0.020894386 (single) | 0.021711263 (joint) |
| 0.35 | 1000 | 0.018114905 | joint | 0.016922077 (single) | 0.018114905 (joint) |
| 0.40 | 1000 | 0.013086618 | joint | 0.011825407 (single) | 0.013086618 (joint) |

Bisected switch brackets (width ≤ 1e-4), identical for q2 and q3 and for both events:
**state swap (0.227930, 0.228027], cut-type switch (0.227930, 0.228027].**

- **C3 PASS.** #1422's values at η = 0.05, 0.1, 0.2, 0.3, 0.4 and its states come back.
- **H6 SUPPORTED.** Single-party cuts (2 near-ties) at every η ≤ 0.20, the joint 3-part cut (1 near-tie)
  at every η ≥ 0.25, one switch along the grid, for q2 and q3.
- **H7 SUPPORTED.** The cut switch and the state swap fall in the same bracket, (0.227930, 0.228027].
- **H8 SUPPORTED.** Held fixed, state 0000 (q2) always has single-party weakest cuts and state 1000 always
  has the joint cut, at all nine η; for q3 the roles of the two states are swapped.
- **H9 SUPPORTED.** q2 and q3 have equal Φ at every grid η and the same brackets.

## What this means

The (2,1,1) "switch" found in #1422 is not a change of weakest link inside one state. Each state has its
own fixed weakest cut at every noise level: in one state either light party breaks off alone, in the other
both light parties break off together. What changes near η ≈ 0.228 is which state scores highest. With
four light voters, (2,1,1,1,1) behaves like (2,1,1,1) in #1423: at η = 0.1 and 0.2 every weighted quota
has the four single light-party cuts as its weakest link, with no inflation and no joint cut.

## Limits

One five-party weight vector, two noise levels, the max-φ state only. Part 2 covers one three-party
weight vector. We have not checked whether (2,1,1,1,1) also swaps state at higher noise.
