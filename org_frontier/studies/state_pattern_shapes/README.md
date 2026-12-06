# state_pattern_shapes: each tied state's verdict depends on at most four pair orders, and a swap permutes them

`swap_mechanism` found that in the 26 numbering-sensitive four-party lockstep classes with no party symmetry, a hidden swap g leaves the set of binding renamings unchanged, and `numbering_anatomy`-based post-hoc checks
showed this holds state by state. Reading tested here, on 548 classes not used to form it: a tied state's verdict over the 24 renamings is a function of a small set of pairwise orders ("party a numbered before party b"),
and g leaves it unchanged because g maps that set onto itself.

```
python org_frontier/studies/state_pattern_shapes/run.py --write --jobs 4 --budget 900   # 548 tie tables, chunked, cached in /workspace/gaps-notes/sps_cache (about 23 min in two chunks)
python org_frontier/studies/state_pattern_shapes/score.py --write
python org_frontier/studies/state_pattern_shapes/posthoc.py --write
```

**Result: all eight pre-registered predictions held.** Over 864 states with tied causes and a binding choice in 548 classes: every state has exactly one minimal determining pair set (864 of 864), never larger than 4;
848 of 864 (98.15%) have one of the nine shapes seen on exploration; 78 classes are numbering-sensitive; across all 190 (class, swap) pairs every state's verdict is unchanged by the swap (190 of 190) and the swap maps each
state's pair set onto itself (190 of 190); no effect-side ties. Post hoc: the 16 states outside the nine shapes are complements of seen shapes, and the pair sets are always one of five graph types (nothing, one pair, two pairs sharing a party, one party against the other three, a four-cycle).

Files: [hypotheses.md](hypotheses.md) (commit `edf91856`), [FINDINGS.md](FINDINGS.md), [results/results.json](results/results.json), [results/score.json](results/score.json), [posthoc.py](posthoc.py), [BACKLOG.md](BACKLOG.md).
