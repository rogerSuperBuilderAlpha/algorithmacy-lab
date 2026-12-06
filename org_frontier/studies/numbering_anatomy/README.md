# Does one numbering predict all 24? (numbering anatomy)

`default_tie_rule` found that the default verdict (does the system bind under PyPhi's own tie pick?) changes with the
party numbering in 12 of 48 no-symmetry classes. This study scores the canonical numbering of all 128 no-symmetry
binder classes once, records every tied cause state and the Φ of each tie choice, and predicts the verdict under all
24 renamings without another PyPhi run (a renaming moves cause-state bits, and the default is the lowest-index tied state).
The prediction is checked against the 1,152 directly computed tables stored by `default_tie_rule`.

```
python org_frontier/studies/numbering_anatomy/run.py --quick   # class counts only
python org_frontier/studies/numbering_anatomy/run.py --write   # full run (checkpointed), ~7 min on 5 cores
python org_frontier/studies/numbering_anatomy/posthoc.py
```

**Result: five of six pre-registered predictions supported, one refuted.** The model reproduces 1,152 of 1,152 stored
verdicts and Φ values (all 48 per-class counts). All 128 no-symmetry classes have only "partial" tied states, never one
where every tie choice binds. Over the 128: 64 bind by default under every numbering, 38 under none, 26 under some
(numbering-sensitive). The prediction that 18-36 classes never bind by default (H5, second part) is **refuted**: 38.

Files: [hypotheses.md](hypotheses.md) (first pushed as commit `6ef2437e`), [FINDINGS.md](FINDINGS.md),
[results/results.json](results/results.json), [results/posthoc.json](results/posthoc.json), [BACKLOG.md](BACKLOG.md).
