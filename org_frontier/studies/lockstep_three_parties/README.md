# Lockstep symmetry with three parties

`lockstep_symmetry` found that at three nodes a form binds iff both parties track the mediator and the commit,
read in the parties' aligned orientation, is symmetric and depends on both inputs. This study asks the same of
three parties reading S (`lockstep_symmetry` BACKLOG item 2). All 256 commit tables h of three inputs are scored
with every party copying S (any copy/NOT polarity is a renaming of this family, checked on 24 random forms),
using the tie-aware classifier (`org_frontier/tie_aware`; binds under some tie choice).

```
python org_frontier/studies/lockstep_three_parties/run.py --quick   # class sizes only, ~1 s
python org_frontier/studies/lockstep_three_parties/run.py --write   # full run, a few minutes
python org_frontier/studies/lockstep_three_parties/posthoc.py       # post-hoc tabulation from results.json
```

**Result: all seven pre-registered predictions supported.** 60 of 256 commits bind. None of the 38 commits that
depend on fewer than three inputs binds, none of the 84 that depend on all three but are symmetric under no
swap, 12 of the 14 fully symmetric ones (so symmetry is not sufficient: the two that factor are the majority-
of-three function and its complement), and 48 of the 120 symmetric under exactly one swap (24 of them under
every tie choice). Renaming control: 24 of 24; constant-read forms: 0 of 20 bind.

Files: [hypotheses.md](hypotheses.md), [FINDINGS.md](FINDINGS.md), [results/results.json](results/results.json),
[results/posthoc.json](results/posthoc.json), [BACKLOG.md](BACKLOG.md).

CI check: `lockstep-three-parties` in `ci/reproduce.json` re-derives the class sizes of the commit tables.
