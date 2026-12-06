# What mechanism makes the binding renamings come in swap pairs?

`even_renamings` showed each of the 26 numbering-sensitive classes has a swap g with B∘g = B (B = renamings under which the
class binds by default). This study tests two sufficient mechanisms on the stored PyPhi results of `numbering_anatomy`
(analysis only): M2, the family of (tied set, binding subset) pairs is mapped to itself by g; and M1, g fixes every tied
cause state.

```
python org_frontier/studies/swap_mechanism/run.py --quick   # setup only
python org_frontier/studies/swap_mechanism/run.py --write   # scores H1-H6
python org_frontier/studies/swap_mechanism/posthoc.py       # post hoc, after the refutation
```

**Result: zero of six pre-registered predictions supported, six refuted.** Neither mechanism holds for any of the 38
(class, g) pairs, for any of 26 classes, nor for any of 102 non-sensitive classes. Post hoc: the verdict of each single
state is nevertheless unchanged by the swap for 38 of 38 pairs, so the symmetry acts state by state, but g never maps a
state's tied set to itself (0 of 58 binding states, counted once per pair). g fixes every binding choice in 34 of 58 binding states and maps
the binding subset to itself in 40 of 58. The mechanism is not found.

Files: [hypotheses.md](hypotheses.md) (first pushed as commit `576f824c`), [FINDINGS.md](FINDINGS.md),
[results/results.json](results/results.json), [results/posthoc.json](results/posthoc.json), [BACKLOG.md](BACKLOG.md).
