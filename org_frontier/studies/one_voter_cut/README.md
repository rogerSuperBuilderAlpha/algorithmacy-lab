# one_voter_cut

Φ as the cheaper of the cut that isolates one voter and the cut that separates the hub from all voters, tested against the minimum over all cuts, for rules with f ≤ ½ at state 0…0 (12 symmetric tables, n = 2, 3, 4, 180 points). Predictions committed first (`hypotheses.md`, 2ad1ec949). Exact IIT 4.0 Φ, PyPhi pin `b78d0e342`; `graphillion` is an import stub in the run environment (disclosed). `sia` Φ is reported next to the true minimum at every point.

**Result:** the closed forms for the cut classes match PyPhi exactly (per-cut φ_c and φ_e at 180/180 points; the specified states at 180/180). System φ is the smaller of the cause and effect sides, and the cause side is the smaller one at 153 of the 155 points where Φ is positive. The pre-registered rule "smaller of the one-voter cut and the hub cut" gives the all-cuts minimum at 123 of the 155 points where it is positive; the 32 misses are the 32 predicted ones (3 where a two-voter cut wins, 29 at q = 0.49 and 0.499 where cutting S→voter edges wins). `sia` equals the all-cuts minimum at all 180 points. Scores: H1, H2, H3, H4, H8, H9, H10 supported; H5, H6, H7 refuted (7 of 10): at the 25 points where Φ is not positive, the edge-count rule I registered (most edges) is the wrong way round. With fewest edges for negative φ (post hoc, labelled), the all-class formula matches the all-cuts minimum at 180/180.

```
python -m org_frontier.studies.one_voter_cut.study --quick
python -m org_frontier.studies.one_voter_cut.study --compute --jobs 2
```

Files: [hypotheses.md](hypotheses.md), [FINDINGS.md](FINDINGS.md), [study.py](study.py), [BACKLOG.md](BACKLOG.md), `results/`.
Plain-language post: [`substack/experiments/2026-12-13-one-voter-cut.md`](../../../substack/experiments/2026-12-13-one-voter-cut.md).
