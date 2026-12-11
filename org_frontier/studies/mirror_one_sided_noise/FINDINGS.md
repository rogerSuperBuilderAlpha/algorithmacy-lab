# Under abstention a vote and its mirror differ, but the rule under abstention equals its mirror under forced-yes in 36 of 36 comparisons

Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`), η = 0.2, four parties. Abstention: each party shows "no" instead of copying S with
probability a; forced-yes: it shows "yes". Hypotheses committed first (`d3bee03c`, `hypotheses.md`); disclosure there that
I had read earlier abstention results (including the stored 1of4 values used in H6). 11 rules (A–E with mirrors, and the self-mirror G),
a = 0, 0.1, 0.2, 0.3 under both noise types, control gate passed, no exploratory runs. Results: `results/results.json`.

**Scores: H1, H3, H4, H5, H6 supported; H2 refuted.**

- **H1 SUPPORTED (36 of 36).** For every pair, whole Φ of the rule under abstention equals whole Φ of its mirror under forced-yes
  (and the reverse) at a = 0.1, 0.2, 0.3, to 1e-6 relative.
- **H2 REFUTED (9 of 15; needed 10).** Whole Φ under abstention differs between a rule and its mirror in B, C and D at every a, and is
  identical in A and E at every a (0.012971794 for A and A′; 0.032470300 for E and E′). The big case is D (all four) against D′
  (any one of four): 0.728896269, 0.455046353, 0.266739818 against 1.110841925, 1.109178324, 1.010065030 at a = 0.1, 0.2, 0.3.
  C against C′: 0.019068806, 0.019068806, 0.013735261 against 0.022686057 at all three a. B against B′ differs by 0.00001 to 0.0009.
- **H3 SUPPORTED (3 of 3).** The self-mirror G has the same whole Φ under abstention and forced-yes (0.008897 at every a).
- **H4 SUPPORTED (33 of 33).** Under forced-yes, the φ of the state "S yes, every party no" equals its a = 0 value to 1e-9 for all 11 rules at
  all three a. It is the mirror image of the floor state.
- **H5 SUPPORTED (11 of 11 rules).** Under abstention the same state's φ changes with a in every rule (for example D: 0.003467 at a = 0 to 0.002274,
  0.001420, 0.000832; A: 0.001991 to 0.001990, 0.001987, 0.001975).
- **H6 SUPPORTED (3 of 3).** AND4 under forced-yes has ratios 0.999900, 0.998403, 0.909188 at a = 0.1, 0.2, 0.3, equal to the stored 1of4 values under abstention.

## Descriptive (from the table in results.json; no formula claimed)

Whole Φ does not move at all with a, under either noise type, for A, A′, E, E′ and G. For C and C′ it moves under one noise type only. For B, B′, D and D′ it
moves under both, and in opposite directions for a rule and its mirror.

## Limits

n = 4 only, one η, three a values, 11 rules, one kind of one-sided noise (fixed-probability push toward "no" or "yes", on the party columns). The "mirror
map" is exact by construction (a relabeling argument written in `hypotheses.md`), so H1 is confirmation of correct code and of
Φ's invariance under that relabeling, not a discovery. H2's threshold of 10 was a guess.

## Reproduce

```sh
python org_frontier/studies/mirror_one_sided_noise/run.py --quick
python org_frontier/studies/mirror_one_sided_noise/run.py --write
```

An AI assistant working as the open harness around IIT 4.0/PyPhi wrote the script and this report; every number is
printed by `run.py` or stored in `results/`. No human review is claimed.
