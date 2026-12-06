# Lockstep symmetry with four parties: a full census

`lockstep_three_parties` found the pattern at three parties and left four open because 65,536 commit tables seemed
too many. Renaming the parties cannot change a verdict, so only 3,984 tables (one per renaming class) need
PyPhi. This study scores them all, with every party copying S and S' = h(P1, P2, P3, P4), using the tie-aware
classifier (`org_frontier/tie_aware`; binds under some tie choice).

```
python org_frontier/studies/lockstep_four_parties/run.py --quick   # class sizes only, ~4 s
python org_frontier/studies/lockstep_four_parties/run.py --write   # full run, under an hour on 7 cores
python org_frontier/studies/lockstep_four_parties/posthoc.py --write
```

**Result: eight of ten pre-registered predictions supported, two refuted.** 7,936 of 65,536 commits bind under some
tie choice (0.1211); only 640 bind under every tie choice. None of the 942 commits that depend on fewer than four
inputs binds. The prediction that a commit with no swap symmetry never binds (H2) is **refuted**: 3,600 of 44,016
such commits bind under some tie choice, 72 under every one. The prediction that 8 to 20 of the 30 count-only
commits bind (H5) is **refuted**: 24 do.

Files: [hypotheses.md](hypotheses.md), [FINDINGS.md](FINDINGS.md), [results/results.json](results/results.json),
[results/posthoc.json](results/posthoc.json), [BACKLOG.md](BACKLOG.md).

CI check: `lockstep-four-parties` in `ci/reproduce.json` re-derives the class sizes of the 65,536 tables.
