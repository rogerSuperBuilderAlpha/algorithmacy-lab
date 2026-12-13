# three_party_weight_sweep — findings

Exact IIT 4.0 Φ, PyPhi pin `b78d0e342`, `SYSTEM_PARTITION_TYPE = SET_UNI/BI`. Hypotheses committed
first (`e4db77bf`, 7 Dec 2026). Results: `results/run_output.txt`, `results/results.json`.

**Scores: H2, H4, H5 supported; H1 and H3 refuted (3 of 5).** C1 and C2 passed.

**Disclosure.** The first attempt (7 Dec) failed control C1, so no hypothesis was scored. The cause was
in our own code. When PyPhi finds a system reducible before scoring cuts, it reports the partition as
`None`. Our C1 check looked for that printed form among the scored partitions and did not find it. We
changed C1 for that case only. It now requires Φ = 0 and some partition with raw φ = 0. The fix is
marked in `census.py`. We saw the case lines of the first attempt before scoring. The hypotheses did not
change. The scored run (13 Dec, on a rebuilt box) gives the same case lines as the first attempt.

## Results

Each rule was run once with its first (weights, quota) pair. The other pairs build the same network.

| rule | η | state | whole Φ | near-ties | ratio | weakest cut |
|---|---:|---|---:|---:|---:|---|
| OR | 0.05 / 0.1 / 0.2 / 0.3 | 0000 | 2.381786 / 1.854569 / 1.041518 / 0.499504 | 7 | 3 | tie set; all-singletons reported |
| OR | 0.4 | 0111 | 0.023283 | 3 | 1 | one party |
| AND | 0.05 / 0.1 / 0.2 / 0.3 | 1111 | same as OR | 7 | 3 | tie set |
| AND | 0.4 | 1000 | 0.023283 | 3 | 1 | one party |
| majority | 0.05 / 0.1 / 0.2 / 0.3 / 0.4 | 0000 | 0.015761 / 0.026981 / 0.036624 / 0.032046 / 0.017987 | 3 | 1 | one party |
| P1, or P2 and P3 | 0.05 / 0.1 / 0.2 | 0000 | 0.010397 / 0.017672 / 0.023836 | 2 | 1 | one light party |
| P1, or P2 and P3 | 0.3 / 0.4 | 1000 | 0.021711 / 0.013087 | 1 | 1 | {S,P1} / {P2} / {P3} |
| P1 and (P2 or P3) | 0.05 / 0.1 / 0.2 | 1000 | as above | 2 | 1 | one light party |
| P1 and (P2 or P3) | 0.3 / 0.4 | 0000 | 0.021711 / 0.013087 | 1 | 1 | {S,P1} / {P2} / {P3} |
| P1 or P2; P1 and P2; P1 alone | all five | 0000 | 0 | – | – | a cut costing 0 |

- **C1 PASS.** Each reported partition recomputes to the reported φ. For the three Φ = 0 rules,
  some partition costs exactly 0.
- **C2 PASS.** OR/AND 1.854569 and 1.041518 (#1371), majority 0.026981 and 0.036624 (#1373), and
  (2,1,1) quotas 2 and 3 0.017672 and 0.023836 (#1374) all come back.
- **H1 REFUTED.** OR and AND inflate by 3 with 7 near-ties at η = 0.05, 0.1, 0.2 and 0.3. At
  η = 0.4 the max-φ state moves (OR to 0111, AND to 1000). There the ratio is 1, with 3 near-ties.
- **H2 SUPPORTED.** Majority and both (2,1,1) rules have ratio 1 at all five η.
- **H3 REFUTED.** Majority keeps its 3 single-party near-ties at every η. The (2,1,1) rules keep their
  two light-party near-ties at η ≤ 0.2. At η = 0.3 and 0.4 their max-φ states swap (quota 2 to 1000,
  quota 3 to 0000), and the weakest cut becomes one 3-part cut, {S,P1} / {P2} / {P3}. This is the same
  cut shape as #1397 found for (2,1,1) quota 3 in the all-off state.
- **H4 SUPPORTED.** Every rule with an irrelevant party has whole Φ exactly 0 at all five η. This
  agrees with `weighted_equivalence` and `dummy_party_noise` on four parties.
- **H5 SUPPORTED.** Mirror rules have equal Φ at every η: OR = AND, the two (2,1,1) rules, and the two
  irrelevant-party rules (both 0).

## What this means

The three-party tie picture from #1371, #1373 and #1374 holds at low and middle noise, but not at high
noise. With 30% or more misreading, the uneven (2,1,1) hubs move to a different state, and their weakest
link becomes a split of both light parties, not either one alone. At 40%, OR and AND stop inflating,
because their max-φ state is no longer the unanimous one. Across all 60 weight-and-quota pairs, the
rule alone decides the result. A party that cannot change the outcome always gives Φ = 0.

## Limits

Three parties, weights 1–3, five noise levels, the max-φ state only. The refutations sit between
η = 0.2 and 0.4. We have not located the exact switch points.
