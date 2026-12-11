# Why a count profile and its reverse-complement can have different default scores

Follow-up to `five_count_profiles`. That study found that a five-party count profile and its reverse-complement always share a best-tie score, but differ in the default score in 16 of 62 cases. Earlier studies (`flip_default_pick` and `flip_default_rest`) already showed that taking the highest-numbered tied state from a profile's own table recovers the reverse-complement's default, for all 62 profiles. That idea was later built into the one-run numbering model's flip (`default_phi_under(..., flip=True)` in `flip_helper`) and checked on other networks, but not on these 62 count profiles. This study pre-registers that the helper's usual and flipped defaults, read from a fresh full tie table, match the stored defaults of the profile and of its reverse-complement.

```
python org_frontier/studies/reverse_complement_default/run.py --write --jobs 2
python org_frontier/studies/reverse_complement_default/score.py
```

**Result: all three predictions held.** H1–H3 each 62 of 62. No profile had an effect-side tie. The usual default equals the flipped default in the same 46 of 62 cases where the stored defaults agree, and they differ in the same 16 cases (8 pairs). The run took 4548.97 s with 2 workers.

Files: [hypotheses.md](hypotheses.md) (commit `cb2106d7` on `study/reverse-complement-default`), [FINDINGS.md](FINDINGS.md), [results/results.json](results/results.json), [results/score.json](results/score.json), [BACKLOG.md](BACKLOG.md).
