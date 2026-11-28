# The tie-set rule gets 22 of 24 flat/not-flat flags right on 12 new five-party rules; its two misses are single-tie rules that are flat under exactly one noise

Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`), η = 0.2, five parties, a = 0.3 under abstention and under forced-yes. Hypotheses and the a = 0 tie sets committed first (`332272ba2b881962230ed4e36c927f03736c23c8`).
Rules: 12 drawn at random (`random.seed(20261128)`) from the 67 five-party threshold functions not already used up to relabelling. Control gate passed. Results: `results/phase1.json`, `results/results.json`.
Disclosures: the classification was fitted to the 11 old four-party rules (so it is only now tested); the a = 0 tie sets, and so the predictions, were computed before any a > 0 run; a first four-party holdout was abandoned because 13 of 16 candidates were relabelled copies of earlier rules and the other 3 have whole Φ = 0; four of the 12 rules (R1, R2, R5, R9) have whole Φ = 0, which is trivially flat.
One a only (0.3): a rule that is "flat" here was checked at a single strength.

**Scores: H3, H4, H6 supported; H1, H2, H5 refuted.**

- **H1 REFUTED (11 of 12).** Under abstention every flag matched except R11 ((1,2,2,2,3) q7, tie set 111111 only): predicted not flat, measured exactly flat (0.0050216 at both a = 0 and 0.3).
- **H2 REFUTED (11 of 12).** Under forced-yes every flag matched except R3 ((1,1,1,3,4) q4, tie set 000000 only): predicted not flat, measured exactly flat (0.010377435 at both a = 0 and 0.3).
- **H3 SUPPORTED (22 of 24 flags).** Exactly at the threshold.
- **H4 SUPPORTED.** The rules flat under both noises are exactly the ten predicted: R1, R2, R4, R5, R6, R7, R8, R9, R10, R12.
- **H5 REFUTED (2 of 4).** For R3 and R11 the whole Φ at a = 0.3 falls below its a = 0 value in only 2 of 4 cases: R3 under abstention (0.010377435 → 0.010352279, −0.24%) and R11 under forced-yes (0.0050216 → 0.005009427, −0.24%). The other two are flat.
- **H6 SUPPORTED (8 of 8).** R1, R2, R5, R9 (whole Φ = 0) stay exactly 0 under both noises.

## Post-hoc (after seeing results.json; not scored)

- The two misses are rules whose tie set at a = 0 is a single state (000000 for R3, 111111 for R11). In the old data the single-state rules B, D (111111-type) and B′, D′ (000000-type) were not flat under either noise, and D moved by 76% (1.111 → 0.267 at a = 0.3 under abstention). The new single-state rules are flat under one noise and move by about 0.24% under the other. So the tie set alone does not decide flatness for single-state rules. I have no explanation of what does.
- For all ten rules with a tie set of two or four states, the old classification was right, including six that tie on {000000, 011111} or {100000, 111111} (R4, R7, R8 and R6, R10, R12) and four that tie on all four states.
- Counting the old 11 rules (a fit) and the 12 new ones, the classification is exactly right for 21 of 23 rules (10 of 12 on the new ones, which is the only prospective part).

## Limits

η = 0.2 and a = 0.3 only; five parties; a rule found flat at a = 0.3 might move at another a; no mechanism is given for flatness.

## Reproduce

```sh
python org_frontier/studies/flat_rule_holdout/run.py --quick
python org_frontier/studies/flat_rule_holdout/run.py --phase1
python org_frontier/studies/flat_rule_holdout/run.py --write
```

An AI assistant working as the open harness around IIT 4.0/PyPhi wrote the script and this report; every number is printed by `run.py` or stored in `results/`. No human review is claimed.
