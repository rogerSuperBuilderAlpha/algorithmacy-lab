# The "S = no, every party yes" state rule held on every pre-registered check, but only 6 of the 14 new rules were really new

Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`), η = 0.2; each party shows "no" instead of copying S with probability a.
Hypotheses were committed first (`07332c05`, `hypotheses.md`). 14 rules, a = 0 … 0.5 (84 sweeps), one run, no
exploration runs. Control gate passed. Results: `results/results.json`, `results/posthoc.json`.

**Scores: H1, H2, H3, H4, H5, H6 and H7 all supported.** The counts below are as pre-registered, over all 14 rules.

| hypothesis | claim | result |
|---|---|---|
| H1 | f (φ of S = "no", every party "yes") unchanged at every a | 60 of 60 points |
| H2 | whole Φ(a) ≥ f(0) | 60 of 60 |
| H3 | rules where f ties the a = 0 maximum have ratio exactly 1 at every a | 25 of 25 (5 rules) |
| H4 | "yes" rules: ratio is 1 or R (1 − a)^n at a ≤ 0.4 | 4 of 4 (one rule, 4of5) |
| H5 | "yes" rules: whole Φ(0.5) = f(0) | 1 of 1 (4of5) |
| H6 | "no" rules: ratio 1/(1 + a^n) at a = 0.1, 0.2 | 6 of 6 (3 rules) |
| H7 | ratio above 1 in at most 5% of points | 2 of 60 (3.3%): (1,1,3) q4 at a = 0.3, 0.4 |

Two rules, (1,1,3) q3 and (1,2,2) q4, have whole Φ = 0 at a = 0 and were set aside (12 live rules, 60 points).

## What I got wrong in the design (disclosed)

I called the 14 rules "not in either study", and by their weights and quotas that is true, but many of them are the
same vote in disguise. Eight rules reproduce an earlier rule's whole-Φ numbers to 1e-9 at every a: (1,1,3) q1 = OR3,
(1,1,3) q4 = (1,1,2) q3 (this one is why H7 has two exceptions), (1,2,2) q3 = MAJ3, (1,1,2,3) q4 = (1,1,1,2) q3,
(1,1,3,3) q4 = (1,1,2,2) q3, (1,2,2,2) q3 = 2-of-4, and the two Φ = 0 rules = (1,2,2,2) q4. A voter whose weight alone
settles the vote (or a weight that can never matter) changes nothing. So the checks are replications for those eight.
Counted only over the six rules whose numbers are new (post-hoc split, `posthoc.py`): H1 30 of 30, H2 30 of 30, H3 5 of 5
(one rule, (1,1,2,2) q2), H4 4 of 4, H5 1 of 1, H6 4 of 4 (1of5, 2of5), ratio above 1: 0 of 30.

## Post-hoc (found after the run; not pre-registered)

- **The "yes or tie" extension.** (1,1,2,2) q4, (1,1,2,3) q5 and (1,1,3) q4 have an a = 0 maximum that is tied between
  the state with S = "yes", all "yes", and a state with S = "yes" and every party "no". At a ≤ 0.4 their ratio is 1 or
  R (1 − a)^n at 10 of 12 points; the two exceptions are (1,1,3) q4 = (1,1,2) q3 (ratios 1.691433, 1.065159). Over the
  new-numbers rules only, 8 of 8. At a = 0.5 whole Φ equals f(0) in 4 of 4 of the "yes" and "tied" rules.
  Example: (1,1,2,2) q4 stays at 1 until a = 0.3 and is exactly 0.777600 = 6 (0.6)^4 at a = 0.4.
- **How far 1/(1 + a^n) goes.** The one-of-n rules (OR-type) fit it only to a = 0.2 (1of5: 0.914330, 0.751185, 0.593537
  at a = 0.3, 0.4, 0.5, against 0.997576, 0.989864, 0.969697). The two-of-five rule, also "no" class, fits it at all
  five a (5 of 5), through a = 0.5. So "no" class does not predict where the curve breaks; the OR-type forms are what
  break early. Not explained.
- Whole Φ equals f(0) exactly at a = 0.5 for 4of5, (1,1,2,2) q4, (1,1,2,3) q5 and (1,1,3) q4, and at every a for the
  two Φ = 0 rules (f = 0).

## Limits

One η (0.2); n ≤ 5; independent abstention counted as "no". H4 and H5 rest on one new "yes" rule. Six new rules in
all; the pre-registered counts include eight copies. The explanations under Post-hoc are untested.

## Reproduce

```sh
python org_frontier/studies/abstention_state_rule/run.py --quick   # CI, ~10 s
python org_frontier/studies/abstention_state_rule/run.py --write   # about 5 minutes on 8 cores
python org_frontier/studies/abstention_state_rule/posthoc.py --write
```

An AI assistant working as the open harness around IIT 4.0/PyPhi wrote the script and this report; every number is
printed by `run.py` / `posthoc.py` or stored in `results/`. No human review is claimed.
