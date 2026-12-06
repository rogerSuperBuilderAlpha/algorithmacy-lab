# Why is the number of binding renamings always even?

`numbering_anatomy` found that for 128 of 128 no-symmetry four-party classes the number of the 24 renamings under which
the class binds by default is even. This study looks at the set B of binding renamings inside the symmetric group S4
and asks whether it is a union of cosets of an order-2 subgroup, using the stored PyPhi results of `numbering_anatomy`
and its validated renaming model (analysis only, no new PyPhi run).

```
python org_frontier/studies/even_renamings/run.py --quick   # setup only
python org_frontier/studies/even_renamings/run.py --write   # scores H1-H6, writes results/results.json
python org_frontier/studies/even_renamings/posthoc.py       # post hoc: which elements
```

**Result: five of six pre-registered predictions supported, one refuted.** All 26 numbering-sensitive classes have a
nontrivial right stabiliser (B is a union of cosets of a subgroup of order 2 or more under composition on the right),
22 of 26 also on the left. All stabilisers are made of swaps of two parties or of two pairs of parties. The prediction that
at least 9 of the 18 classes with 4, 8 or 12 binding renamings would have a stabiliser of order 4 or more (H5) is
**refuted**: 6 of 18. No single swap works for every class (post hoc): 8 different swaps occur.

Files: [hypotheses.md](hypotheses.md) (first pushed as commit `e4c48baa`), [FINDINGS.md](FINDINGS.md),
[results/results.json](results/results.json), [results/posthoc.json](results/posthoc.json), [BACKLOG.md](BACKLOG.md).
