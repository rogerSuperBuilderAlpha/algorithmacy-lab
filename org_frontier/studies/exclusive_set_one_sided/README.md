# Exclusive-set clause on one-sided five-party rules

Follow-up to `exclusive_set_five_party`. That study found the leftover-set clause of the three-clause pair-set rule had no overlapping cases to test, because five-party count profiles treat the parties as interchangeable. This study pre-registers the same clause, the three-clause rule, and the "one list names everyone" predictor on the 128 one-sided five-party rules of `five_party_ties`, where the parties are not interchangeable.

```
python org_frontier/studies/exclusive_set_one_sided/run.py --write --jobs 3
python org_frontier/studies/exclusive_set_one_sided/score.py
```

Hypotheses were fixed in [hypotheses.md](hypotheses.md) before any run of `run.py`. Results and findings will be written after the run.
