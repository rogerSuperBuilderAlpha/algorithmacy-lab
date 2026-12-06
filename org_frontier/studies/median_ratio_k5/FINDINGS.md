# The core-to-whole ratio at five answers is thirteen

Exact IIT 4.0 Φ on the multivalued overlay `third_party/pyphi_iit4_mv` (stock pin `b78d0e342`
underneath). Hypotheses were fixed in [hypotheses.md](hypotheses.md) and pushed in commit `2547f9fc`
before any k = 5 value was computed. Controls passed: k = 2, 3 and 4 median at r = 0.1 match the
earlier studies to 1e-6 in whole Φ (0.026981, 0.022209, 0.017985) and in the best-core-to-whole
ratio (4, 7, 10).

After that hypotheses commit, `run.py` was changed only so that the cache under `/workspace` is
skipped when that path is not writable, as in CI. The model, the rates, the scoring, and `--quick`
were not changed.

## Setup

Same mediator + three parties median hub as `alphabet_ladder_hub` and `ternary_majority_noise`:
S misreads each party with probability r, uniformly to one of the k − 1 other values, and commits
the median of its readings; the parties copy S. k = 5 at r ∈ {0, 0.05, 0.1, 0.2}. k = 2, 3 and 4
at r = 0.1 are the controls. Whole Φ = largest full-system φ over reachable states. At every
whole-Φ state the maximal complex is computed. The best-core-to-whole ratio is the largest of those
core φ values divided by whole Φ. This is the all-states procedure that found the ratio 10 at
k = 4, now pre-registered.

## Results

| k | r | whole Φ | n peaks | best core | best core φ | ratio |
|---:|---:|---:|---:|---|---:|---:|
| 2 | 0.1 | 0.026981 | 4 | {S,P1,P2} | 0.107922 | 4.000000 |
| 3 | 0.1 | 0.022209 | 6 | {S,P1,P2} | 0.155463 | 7.000000 |
| 4 | 0.1 | 0.017985 | 8 | {S,P1,P2} | 0.179851 | 10.000000 |
| 5 | 0 | 0.000000 | 0 | — | — | — |
| 5 | 0.05 | 0.008205 | 10 | {S,P1,P2} | 0.106667 | 13.000000 |
| 5 | 0.1 | 0.014976 | 10 | {S,P1,P2} | 0.194690 | 13.000000 |
| 5 | 0.2 | 0.023980 | 10 | {S,P1,P2} | 0.311739 | 13.000000 |

The k = 5 ratios stored in `results/results.json` are 12.999999999999996, 13.000000000000004 and
13.000000000000009. They print as 13.000000 and sit within the pre-registered 1e-5 absolute
tolerance of 13.

At every noisy k = 5 rate the ten whole-Φ states are the same ten: the mediator at 0 or 4 and all
three parties equal to one shared value in {0, 1, 2, 3, 4}. The best core is attained at the two
extreme-disagreement states 4000 and 0444. The full group is never the maximal complex at a
whole-Φ state. At r = 0 there are no whole-Φ states (whole Φ is 0).

## Scores

- **H1 SUPPORTED.** k = 5 at r = 0 has whole Φ 0.000000.
- **H2 SUPPORTED.** Whole Φ is positive at every noisy rate, and the maximal complex is never the
  full group at any whole-Φ state.
- **H3 SUPPORTED.** The best-core-to-whole ratio is the same at r = 0.05, 0.1 and 0.2.
- **H4 SUPPORTED.** That ratio is 13.
- **H5 SUPPORTED.** At every noisy rate, a state that attains the best core has the mediator at an
  extreme of the alphabet (0 or 4) and every party at the opposite extreme (4000 and 0444).

All five predictions held.

## Reading

The earlier k = 2, 3 and 4 median results, taken together, sit on 3k − 2 (4, 7, 10). The k = 4
confirmation had been post-hoc. This study pre-registered the all-states procedure and the
prediction that k = 5 would give 13, and it did, at all three noisy rates. I have not derived why
the ratio is 3k − 2.

## Limits

One rule (median), one noise shape (uniform to any other value), three parties plus a mediator, and
four rates at k = 5. 1e-9 threshold; ratio tolerance 1e-6 relative, or 1e-5 absolute for the integer
13. The maximal-complex API returns one complex per state; ties are not enumerated.

## Reproduce

```sh
python org_frontier/studies/median_ratio_k5/run.py --quick     # CI subset: the k=2,3,4 controls
python org_frontier/studies/median_ratio_k5/run.py --write     # pre-registered run
```

Python 3.12, PyPhi 1.2.1.dev1470+gb78d0e342 plus the vendored overlay. The full run took 4693 s on
the lab box. On that box `run.py` caches cells under `/workspace`; if that path is not writable, as
in CI, it computes the same cells without the cache. An AI assistant working as the open harness
around IIT 4.0/PyPhi wrote the script and this report; every number above is printed by `run.py` or
stored in `results/`. No human review is claimed.
