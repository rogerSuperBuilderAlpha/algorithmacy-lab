# four_voter_rule

A structural rule for the 62 classes of four-voter tables that can give Φ = 0 (#1552). Two table properties explain the zeros: a *balanced voter* (the effect-side tie, gain exactly 0) and a *profile-flat* table (the cause-side tie). On all 65,536 labelled tables the rule matches the scan exactly: 288 + 288 tables with an effect-side zero at every η, 1,688 with a flat set at every η, 346 + 288 structural zero tables. Of the 62 classes, **33 are structural** (20 both ties, 7 effect only, 6 cause only), **9 are η-limited** and **20 are accidental** (isolated ties at η = 0.25 and 0.40 only). 216 PyPhi points: Φ = 0 at all 128 predicted zeros (off-grid η, relabelled tables, η-limited, accidental), no zero at the 88 others (60 random outside tables). Predictions committed first (`hypotheses.md`). PyPhi pin `b78d0e342`; `graphillion` is an import stub in the run environment (disclosed). `sia` Φ is reported next to the true minimum at every point.

**Result:** H1–H7: 6 of 7 supported; **H3 refuted** at 2 of 216 points (PyPhi picked another of two exactly tied lowest-T states; Φ unaffected). `sia` equals the true minimum at 197 of 216 points (all 19 differences are negative-Φ points).

```
python -m org_frontier.studies.four_voter_rule.study --quick
python -m org_frontier.studies.four_voter_rule.study --compute --jobs 2
python -m org_frontier.studies.four_voter_rule.study --formulas
```

Files: [hypotheses.md](hypotheses.md) (the rule, the scan results and the prediction table), [FINDINGS.md](FINDINGS.md), [study.py](study.py), [BACKLOG.md](BACKLOG.md), `results/`.
Plain-language post: [`substack/experiments/2026-12-14-which-four-voter-rules-score-zero-and-why.md`](../../../substack/experiments/2026-12-14-which-four-voter-rules-score-zero-and-why.md).
