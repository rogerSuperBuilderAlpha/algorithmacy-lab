# five_party_high_noise_swap (FS-38) — findings

Exact IIT 4.0 Φ, PyPhi pin `b78d0e342` (`1.2.1.dev1470+gb78d0e342`), `--jobs 2`, one full run of 37 full partition censuses
(7896 system partitions each), about 11 min on a shared box. **Disclosure:** the pinned venv `/workspace/obgs-venv` has a one-file
stub `graphillion`; system Φ and partition scoring do not use Graphillion, and C1–C3 pass. Hypotheses committed first (`c4809214`;
the only computation before it was a timing check that reproduced #1452's published q2, η = 0.1 value). `study.py` and
`census.py` (copied unchanged from #1452, which is not yet on `contrib`) pushed before the full run (`c3fee8c5`) and not changed
afterwards. Output: `results/run_output.txt`; data: `results/results.json`.

Question (backlog item 1 of #1452 `five_party_weight_tie`): does (2,1,1,1,1) swap its max-Φ state at high noise like (2,1,1)
did at η ≈ 0.228, and does the other state carry a joint cut of all four light parties? Model: input-noise hub, heavy party P1
(weight 2), light parties P2–P5, every party copies the hub S, so the reachable states are 000000, 100000, 011111, 111111 (S first).

**Scores: H1, H2, H3, H4, H5 all REFUTED.** C1, C2, C3 PASS (C2: q5 and q4 mirror q2 and q3 at η = 0.30 exactly; C3: q2,
η = 0.1, 000000, Φ = 0.026631750 with the 4 single light-party cuts).

## Answer: no swap of the (2,1,1) kind, and no joint four-light cut anywhere

| q | η | Φ 000000 | Φ 100000 | Φ 011111 | Φ 111111 | max state |
|---|---:|---:|---:|---:|---:|---|
| 2 | 0.25 | 0.024628223 | 0.000471730 | 0.012736713 | 0.000471730 | 000000 |
| 2 | 0.30 | 0.019141038 | 0.000609484 | 0.016456058 | 0.000609484 | 000000 |
| 2 | 0.35 | 0.013281697 | 0.000674537 | 0.013281697 | 0.000674537 | 000000 (exact tie with 011111) |
| 2 | 0.40 | **−0.170938178** | **−0.170938178** | 0.007841001 | 0.000619401 | 011111 |
| 3 | 0.25 | 0.006561189 | 0.002147265 | 0.006561189 | 0.002147265 | 000000 (exact tie with 011111) |
| 3 | 0.30 | 0.005850428 | 0.002219282 | 0.005850428 | 0.002219282 | 000000 (exact tie) |
| 3 | 0.35 | 0.004674724 | 0.002014823 | 0.004674724 | 0.002014823 | 000000 (exact tie) |
| 3 | 0.40 | 0.003192860 | 0.001544637 | 0.003192860 | 0.001544637 | 000000 (exact tie) |

- **In 30 of the 32 (q, η, state) cells the weakest link is the same: any one light party breaking off alone** (the 4 single
  light-party cuts tie). No cell has a cut in which S and the heavy party stay together while the light parties leave
  (0 of 32), so the (2,1,1) joint cut has no five-party counterpart here.
- **The S-only states are always weak.** 100000 and 111111 (only the hub differs from the parties) score 0.00047–0.00222, far below
  the all-agree states, at every η. In (2,1,1) the S-differs state 1000 overtook 0000 at η ≈ 0.228; here it never comes close.
- **Exact ties.** Φ(100000) = Φ(111111) to the last bit in every cell below η = 0.40 for q2 and in all four for q3. Φ(000000) = Φ(011111)
  to the last bit in all four q3 cells and in q2 at η = 0.35. For q3 the max state is therefore a tie, decided by index order.
- **The only change of max state is caused by a negative value.** At q2, η = 0.40, states 000000 and 100000 drop to Φ = −0.170938178,
  with the weakest cut {S} | {P1,…,P5} (1 near-tie). The max state moves to 011111 (0.007841001), which keeps single light-party cuts.
  This is the input-noise negative mapped in #1460 (`input_noise_negative_onset`), where the four-party (2,1,1,1) q2 rule first went
  negative at η ∈ (0.426709, 0.426719]; with a fifth light party it is already negative at 0.40.

## Hypotheses

- **H1 REFUTED.** q3's max state is 000000 at η = 0.30 and 0.40 (tied with 011111); q2's is 000000 at 0.30 and 011111 at 0.40
  only because 000000 went negative.
- **H2 REFUTED.** The one swapped cell (q2, 0.40, max 011111) has the 4 single light-party cuts, not a joint four-light cut. No cell has one.
- **H3 REFUTED.** Fixed-state cut type is constant for 6 of 8 (q, state) series; q2's 000000 and 100000 switch from single to the {S} cut at 0.40.
- **H4 REFUTED.** 000000 keeps the 4 single cuts at all four η for q3 and at 0.25–0.35 for q2, but not at q2, η = 0.40.
- **H5 REFUTED.** Two cells are negative: q2, η = 0.40, states 000000 and 100000 (−0.170938178 each).

## What this means

(2,1,1)'s state swap does not generalise to (2,1,1,1,1). With four light voters, "one light voter breaks off" is the weakest link in
every state up to η = 0.35 and in every non-negative cell at 0.40. The only thing that changes the winning state at high noise here is
the input-noise negative Φ of #1460, not a new kind of cut.

## Limits

One weight vector, q2 and q3 directly (q4, q5 by mirror only at η = 0.30), four noise levels, no bisection of the q2 negative onset
between 0.35 and 0.40.
