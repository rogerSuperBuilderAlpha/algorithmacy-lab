# weighted_cut_predicate_v2 (FS-34)

Follows #1445 (`light_voter_predicate`). Question: what property of a weighted voting rule (w, q) says
in advance whether the naive weighted ratio law for Φ (#1397) breaks, and does that property hold up
on five-party rules with a weight-4 voter that were never run?

- `hypotheses.md` — diagnosis of #1445's four misses, the new predicate P_v2, the closed form, the
  24-rule out-of-sample set and H1–H6 (committed first, `f523a8d4`).
- `predicates.py` — P_v1 (#1445), P_v2, and the closed form. Plain Python, no PyPhi.
- `study.py` — `--compute --jobs 2` runs controls C1–C4 and the 48 PyPhi scores (~6 min);
  `--quick` (CI) runs C1 under PyPhi, C4, and rechecks the committed results without other PyPhi.
- `results/results.json` — every scored row; `results/compute.log` — the scored run's output;
  `results/lvp_1445.json` — #1445's committed 96 rows (input to C4).
- `FINDINGS.md` — verdicts.

```
python -m org_frontier.studies.weighted_cut_predicate_v2.study --quick
python -m org_frontier.studies.weighted_cut_predicate_v2.study --compute --jobs 2
```
