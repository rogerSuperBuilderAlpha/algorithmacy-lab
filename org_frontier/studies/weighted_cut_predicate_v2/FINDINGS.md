# weighted_cut_predicate_v2 — findings (FS-34)

Exact IIT 4.0 Φ of the all-off state, PyPhi 1.2.1.dev1470+gb78d0e342 (`/workspace/obgs-venv`, with a stub
`graphillion` package; graphillion is not used by these calls). Hypotheses, P_v2 and the rule set were
committed first (`f523a8d4`, `hypotheses.md`); `study.py` came next (`45addb6a`) and was run once:
`results/compute.log`, `results/results.json` (48 runs, `--jobs 2`, about 6 minutes).

**All six hypotheses SUPPORTED, at both η = 0.10 and η = 0.20.**

## Why #1445's predicate missed four rules

PyPhi picks the weakest cut by its loss divided by the number of links it severs, but reports the raw
loss. A cut that puts k voters each on their own severs k links, so it competes at loss/k. The naive
law only considers one-voter cuts. It breaks exactly when a group of two or more voters costs less per
voter to cut than the cheapest single voter; Φ is then the whole group's loss, which is why failing
rules sit 1.5× to 2.9× above the naive value. #1445's predicate tried to describe *which* groups do this
with swing counts and minimal winning coalitions; that description misses groups such as two of the
three weight-1 voters in (2,2,1,1,1) q3.

**Closed form.** For a set I of voters, Loss(I) = A0·log2(A0/A_I)/N, where A_I is the hub's chance of
staying off when the voters in I are replaced by fair coins (others off) and N is the number of losing
input patterns. Φ(all-off) = Loss(I*), with I* the set minimizing Loss(I)/|I| (ties: larger Loss). It
reproduces all 96 committed #1445 scores to 1e-8 (control C4) and all 48 new scores here (largest
error 6.1e-17).

**P_v2** is the low-noise version of that ranking, computed from (w, q) alone: for each group, how many
extra voters must switch on before the hub flips, and in how many ways. It flags a rule when some group
of two or more voters ranks strictly ahead of every single voter. On #1445's 48 rules it flags exactly
the 12 failures (retrodiction, not counted). Edge case fixed in advance: a leading-order tie between a
single voter and a group is predicted to pass (3 such rules in #1445, all pass).

## Controls: all PASS

| control | result |
|---|---|
| C1 (2,1,1) q3, η = 0.1 | Φ = 0.016637715 |
| C2 (2,2,1,1,1) q3, η = 0.1 (a #1445 miss) | Φ = 0.018781457, cut {SP1P2P3,P4,P5} |
| C3 (2,1,1,1,1) q3, η = 0.2 | Φ = 0.006674082 |
| C4 closed form vs 96 committed #1445 rows | 0 mismatches above 1e-8 |

## Out-of-sample: the 24 new five-party rules with a weight-4 voter

These are all of them: every other rule with weights 1–4 is the same voting game as one of #1445's 48.
5 fail at each noise level, the same 5 at both.

| | P_v2 precision | P_v2 recall | P_v1 precision | P_v1 recall |
|---|---:|---:|---:|---:|
| η = 0.10 | 5/5 | 5/5 | 5/5 | 5/5 |
| η = 0.20 | 5/5 | 5/5 | 5/5 | 5/5 |

The two predicates flag the same 5 rules on this set, so it does not separate them. Pooling #1445
(retrodiction for P_v2) and this set, P_v2 is 17/17 failures with no false flags over 72 rules; P_v1 is
13/17 (it misses #1445's four).

| weights | q | η = 0.10 Φ | naive | ratio | η = 0.20 Φ | naive | ratio | weakest cut (both η) |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| (4,3,3,1,1) | 7 | 0.000428821 | 0.000275417 | 1.557 | 0.001066385 | 0.000654505 | 1.629 | {SP1P2P3,P4,P5} |
| (4,3,1,1,1) | 4 | 0.008996111 | 0.004753938 | 1.892 | 0.010377435 | 0.005032244 | 2.062 | {SP1P2,P3,P4,P5} |
| (4,2,2,1,1) | 5 | 0.005334412 | 0.003396213 | 1.571 | 0.006672441 | 0.004047051 | 1.649 | {SP1P2P3,P4,P5} |
| (4,2,2,1,1) | 7 | 0.000664386 | 0.000426328 | 1.558 | 0.001658254 | 0.001015332 | 1.633 | {SP1P2P3,P4,P5} |
| (4,1,1,1,1) | 5 | 0.005199045 | 0.002512781 | 2.069 | 0.006136087 | 0.002653523 | 2.312 | {SP1,P2,P3,P4,P5} |

The other 19 rules match the naive value (largest gap below 1e-16), including the 4 leading-order ties
((4,3,3,2,1) q8, (4,3,2,1,1) q5 and q7, (4,1,1,1,1) q4).

## Verdicts

- **H1 — P_v2 recall: SUPPORTED.** 5/5 failures flagged at each η.
- **H2 — P_v2 precision: SUPPORTED.** 5/5 flagged rules fail; all 19 unflagged rules (4 ties included)
  match within 1e-9.
- **H3 — cut: SUPPORTED.** In all 10 flagged runs the weakest cut is exactly the predicted one.
- **H4 — P_v1: SUPPORTED.** Precision 5/5, recall 5/5 (same flags as P_v2).
- **H5 — closed form: SUPPORTED.** All 48 runs within 1e-8 (largest error 6.1e-17).
- **H6 — no new failure mode: SUPPORTED.** Every failure keeps S with the heavier voters and puts each
  cut voter alone. The only thing new at w_max = 4 is size: (4,1,1,1,1) q5 cuts all four weight-1
  voters (a 5-part cut), larger than any failing cut at w_max ≤ 3, and its ratio (2.07 / 2.31) is in the
  range already seen.

## Limits

Five parties, all-off state, two noise levels, independent input noise. The closed form was found while
diagnosing #1445's committed results, then tested out of sample here. The w_max = 4 set is small (24
rules, 5 failures) and does not separate P_v1 from P_v2; that needs six parties. The failure depends on
PyPhi ranking cuts by loss per severed link while reporting raw loss; a different normalization would
change it. `study.py --quick` (CI) runs C1 under PyPhi, C4, and rescores the committed rows (predicates,
closed form, verdicts) without rerunning the 48 PyPhi scores.
