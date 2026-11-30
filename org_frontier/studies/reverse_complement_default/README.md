# Why a count profile and its reverse-complement can have different default scores

Follow-up to `five_count_profiles`. That study found that a five-party count profile and its reverse-complement always share a best-tie score, but differ in the default score in 16 of 62 cases. The reading, untested there, is that reverse-complement is the same network with every 0 and 1 swapped, which reverses the order of state numbers, so PyPhi's lowest-index tie-break can pick differently. This study pre-registers that reading and tests it with the one-run numbering model's flip.

```
python org_frontier/studies/reverse_complement_default/run.py --write --jobs 2
python org_frontier/studies/reverse_complement_default/score.py
```

Hypotheses were fixed in [hypotheses.md](hypotheses.md) before any run of `run.py`. Results and findings will be written after the run.
