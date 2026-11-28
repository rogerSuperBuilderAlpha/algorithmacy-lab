# Three parties: some symmetry is necessary, full symmetry is not enough, and symmetry under one swap can be enough

Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`), max over reachable states, threshold 1e-9, scored by
`org_frontier.tie_aware.classify_rules_ties`; "binds" means binds under some tie choice (`phi_some > 1e-9`),
"under every" is `phi_every > 1e-9`. Hypotheses (`hypotheses.md`) were pushed before the full run. Disclosures:
none beyond the following: the class sizes in `hypotheses.md` (38, 14, 120, 84) come from enumerating the 256
tables (no Φ); `--quick` prints those sizes only; the full run was done once.

## Setup

Nodes P1, P2, P3 (parties) and S. P_i' = S for all i (all-copy form); S' = h(P1, P2, P3) for each of the 256
tables h. Classes of h: depends on fewer than three inputs (38), "full" = depends on all three and symmetric
under every swap (14), "pair" = symmetric under exactly some but not all swaps (120), "none" = symmetric under
no swap (84). Controls: 24 random forms with random copy/NOT polarities compared with their all-copy
counterpart (the renaming that makes them equivalent flips h's inputs), and 20 forms with at least one
constant read.

## Results

| class of h | tables | bind (some tie choice) | bind (every tie choice) |
|---|---:|---:|---:|
| fewer than three inputs | 38 | 0 | 0 |
| full symmetry | 14 | 12 | 12 |
| symmetric under one swap | 120 | 48 | 24 |
| symmetric under no swap | 84 | 0 | 0 |

60 commits bind under some tie choice, 24 of them (0.4000) not under every tie choice. Renaming control: 24
of 24 identical in verdict and Φ to 1e-9. Constant-read forms: 0 of 20 bind.

| hypothesis | verdict |
|---|---|
| H1: 0 of 38 fewer-than-three-input commits bind | SUPPORTED |
| H2: 0 of 84 no-swap-symmetry commits bind | SUPPORTED |
| H3: 4 to 13 of the 14 fully symmetric commits bind | SUPPORTED (12) |
| H4: pair-only binding share in [0.05, 0.60] | SUPPORTED (48/120 = 0.40) |
| H5: renaming control 24 of 24 | SUPPORTED |
| H6: at least 25% of binders tie-dependent | SUPPORTED (24/60 = 0.40) |
| H7: 0 of 20 constant-read forms bind | SUPPORTED |

## Post hoc (found after H1-H7 were scored; descriptions, not results)

From `posthoc.py` and `results/posthoc.json`:

- The two fully symmetric commits that factor are the majority of three (h = 1 iff at least two inputs are 1)
  and its complement (h = 1 iff at most one input is 1). Of the other twelve, four bind at Φ = 3.0 (AND, OR,
  NOR, NAND of the three parties), two at 1.0 (h = 1 iff exactly one or exactly two inputs are 1, and its
  complement), four at 0.4717 and two at 0.25.
- Binding Φ values over the 60: 0.25 (14), 0.4717 (28), 0.5 (12), 1.0 (2), 3.0 (4).
- Pair-only commits: 72 factor; 12 bind at 0.5 and 12 at 0.4717 under every tie choice; 12 bind at 0.25 and
  12 at 0.4717 only under the luckiest tie choice.

## What it means

At three nodes the rule was "symmetric and depends on both inputs". At three parties, symmetry in the aligned
commit still matters: with no swap symmetry nothing binds (0 of 84). It is not sufficient (majority and its
complement factor), and full symmetry is not necessary: 48 commits symmetric under exactly one swap bind.
Tie choices matter for half of the pair-only binders. This does not yet state the extra condition the
backlog asks for; it narrows where to look (the 48 binders among 120, and majority).

## Limits

All-copy reduction relies on the renaming identity, checked on 24 random forms, not on all 2,048. Reachable
states only; PyPhi's tie choice handled by the classifier option. No derivation from the system partition.

## Reproduce

```sh
python org_frontier/studies/lockstep_three_parties/run.py --quick
python org_frontier/studies/lockstep_three_parties/run.py --write
python org_frontier/studies/lockstep_three_parties/posthoc.py
```

An AI assistant working as the open harness around IIT 4.0/PyPhi wrote the script and this report; every
number is printed by the script or stored in `results/results.json` and `results/posthoc.json`. No human
review is claimed.
