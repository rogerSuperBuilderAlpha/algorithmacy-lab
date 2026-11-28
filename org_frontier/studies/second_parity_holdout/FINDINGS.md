# A second parity node rescues the form: the post-hoc pattern held on fresh samples

Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`), max over reachable states, threshold 1e-9, scored by
`org_frontier.tie_aware.classify_rules_ties`; "binds" means binds under some tie choice. Population:
strongly connected forms with at least one parity (XOR/XNOR) node. Hypotheses (`hypotheses.md`) were pushed
before the runner was written. Disclosures: (1) the pattern being tested was found post hoc in
`parity_nonbinder_anatomy`, on seeds 280/281, and the hypotheses file says so; (2) `--quick` (first 40
n = 4 forms: 13 strongly connected, 5 with a parity node, 4 single, 1 multi) was run once before the full run to test
the script, and no prediction changed; it shows the structure counts of those 40 forms, not their scores.

## Results

| | n = 4 (900 forms, seed 290) | n = 5 (450 forms, seed 291) |
|---|---:|---:|
| strongly connected | 354 | 127 |
| with a parity node | 179 | 72 |
| single parity: binding | 116/130 = 0.8923 | 40/57 = 0.7018 |
| multi (two or more): binding | 49/49 = 1.0000 | 13/15 = 0.8667 |
| tie-dependent among parity forms | 7 | 2 |

| prediction | what the run gave | verdict |
|---|---|---|
| H1: n = 4: at least 40 multi forms, at most 2 fail | 49 multi, 0 fail | SUPPORTED |
| H2: n = 5: at least 20 multi forms, binding share at least 0.85 | 15 multi (below 20); share 0.8667 | REFUTED (count condition) |
| H3: single share in [0.70, 0.92] at n = 4 and [0.45, 0.80] at n = 5 | 0.8923; 0.7018 | SUPPORTED |
| H4: multi share above single share at both sizes | 1.0000 > 0.8923; 0.8667 > 0.7018 | SUPPORTED |
| H5: at most 4 multi forms fail, both sizes pooled | 2 of 64 | SUPPORTED |

The two failing multi forms are n = 5 indices 328 and 390 (in `results.json`, `n5.multi_fail_idx`); both have exactly
two parity nodes.

## Both studies together (reading, not a new test)

Adding the 157 forms of `parity_nonbinder_anatomy` (its `results.json`, `post_hoc.parity_count_split`): forms
with two or more parity nodes bind in 109 of 113 cases (n = 4: 82 of 82; n = 5: 27 of 31). All four failures
are at n = 5 and have exactly two parity nodes; the 5 five-node forms with three parity nodes all bind. Forms
with exactly one parity node bind in 239 of 295 cases (n = 4: 176 of 202; n = 5: 63 of 93). These sums are
taken from the two `results.json` files and are not a separately pre-registered test.

## What it means

The pattern survives its first holdout, with n = 4 clean (82 of 82 across both samples) and n = 5 not: a
second parity node makes failure rare, not impossible. This is a statement about frequencies in random
two-input forms. It does not say why a second parity node helps; no mechanism is tested here.

## Limits

Random two-input forms only; one seed per size; n = 5 has few multi forms (15), so the n = 5 share carries wide
uncertainty (13 of 15). Tie handling by the classifier option, not a fix to PyPhi.

## Reproduce

```sh
python org_frontier/studies/second_parity_holdout/run.py --quick
python org_frontier/studies/second_parity_holdout/run.py --write
```

An AI assistant working as the open harness around IIT 4.0/PyPhi wrote the script and this report; every
number is printed by the script or stored in `results/results.json`. No human review is claimed.
