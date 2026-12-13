# weighted_cut_predicate_six_party (FS-35)

Follows #1455 (`weighted_cut_predicate_v2`). Six-node networks (hub S + 5 voters), all-off state,
η = 0.10 and 0.20. Question: where #1445's predicate P_v1 and #1455's P_v2 disagree, which is right, and
does #1455's exact formula Φ = A0·log2(A0/A_I)/N hold out of sample?

The rule set is every five-voter weighted rule not already scored in #1445 or #1455: 18 rules, all with
largest weight 5 (weights 6–9 add none). Two of them are the only five-voter rules where P_v1 and P_v2
disagree.

- `hypotheses.md` — rule set, disagreement set, formula predictions, H1–H6 (first commit, `9d339ee4`).
- `predicates.py` — P_v1, P_v2 and the formula (copied from #1455; plain Python, no PyPhi).
- `study.py` — `--compute --jobs 2`: controls C1–C4 and the 36 PyPhi runs (~5 min). `--quick` (CI):
  C1 under PyPhi, C4, census, and a rescore of the committed rows.
- `results/results.json`, `results/compute.log` — the scored run. `results/prior_rules.json` — the 72
  rules excluded as already scored; `results/prior_1455.json` — #1455's rows for C4.
- `FINDINGS.md` — verdicts.

```
python -m org_frontier.studies.weighted_cut_predicate_six_party.study --quick
python -m org_frontier.studies.weighted_cut_predicate_six_party.study --compute --jobs 2
```
