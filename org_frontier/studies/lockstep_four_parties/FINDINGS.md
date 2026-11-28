# Four parties: fewer-input commits never bind, symmetry is not required to bind under the luckiest tie, and 24 of 30 count-only commits bind

Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`), max over reachable states, threshold 1e-9, scored by
`org_frontier.tie_aware.classify_rules_ties`; "binds" means binds under some tie choice (`phi_some > 1e-9`), "under
every" is `phi_every > 1e-9`. Hypotheses (`hypotheses.md`, first pushed as commit `895f2492` on
`study/lockstep-four-parties`) were fixed before the full run. Disclosures: before writing them I timed the scorer on
the four-party AND (Φ = 4.0) and two random tables (Φ = 0); class sizes come from enumerating the tables (no Φ); the
full run was done once.

## Setup

Nodes P1..P4 (parties) and S. P_i' = S for all i; S' = h(P1..P4) for each of the 65,536 four-input tables h.
Renaming the parties permutes h's inputs; one table per renaming class (3,984 classes) was scored and its verdict
given to every table in the class. Classes of h: "fewer" depends on fewer than four inputs (942 tables), "full" is
unchanged by every swap of two inputs, so it depends only on the count of ones (30), "some" is unchanged by some swap
but not all (20,548), "none" is unchanged by no swap (44,016).

## Results

| class of h | tables | bind (some tie choice) | bind (every tie choice) |
|---|---:|---:|---:|
| fewer than four inputs | 942 | 0 | 0 |
| count only ("full") | 30 | 24 | 20 |
| symmetric under some swap, not all | 20,548 | 4,312 | 548 |
| symmetric under no swap | 44,016 | 3,600 | 72 |
| **all** | **65,536** | **7,936 (0.1211)** | **640 (0.0098)** |

Binding Φ is at most 4.0 (the number of parties). Renaming control: 40 of 40 identical in verdict and Φ to 1e-9.

| hypothesis | verdict |
|---|---|
| H1: 0 of 942 fewer-input commits bind | SUPPORTED |
| H2: 0 of 44,016 no-swap commits bind | **REFUTED** (3,600 bind under some tie choice, 72 under every) |
| H3: AND, OR, NOR, NAND of four bind at Φ = 4.0 under every tie choice | SUPPORTED (AND value seen beforehand) |
| H4: at-least-two, at-least-three and their complements do not bind | SUPPORTED (0 of 4) |
| H5: 8 to 20 of the 30 count-only commits bind | **REFUTED** (24) |
| H6: overall binding share in (0.005, 0.234) | SUPPORTED (0.1211) |
| H7: at least 25% of binders tie-dependent | SUPPORTED (7,296 of 7,936 = 0.9194) |
| H8: no binding Φ above 4.0 | SUPPORTED (max 4.0) |
| H9: binding share among "some" in [0.02, 0.50] | SUPPORTED (4,312/20,548 = 0.2098) |
| H10: renaming control 40 of 40 | SUPPORTED |

## Post hoc (found after H1-H10 were scored; descriptions, not results)

From `posthoc.py` and `results/posthoc.json`:

- Counting how many of the 24 renamings of the parties leave h unchanged (1 means no symmetry of any kind):
  no symmetry, 43,008 tables, 3,072 bind under some tie choice and 0 under every tie choice; order 2, 20,160 tables,
  3,888 and 312; order 4, 1,344, 528 and 144; order 6, 896, 352 and 128; order 8, 96, 72 and 36; order 24 (count
  only), 32 (including the two constants), 24 and 20.
- So every commit that binds under every tie choice has some renaming symmetry (640 of 640); the no-swap commits that
  bind under every tie choice (72) are all fixed by a double swap (two pairs exchanged).
- Count-only commits (30): AND, OR, NOR, NAND of four bind at 4.0; six count profiles factor: at-least-two,
  at-least-three, exactly-two and the complements of those three. The binding count-only Φ values are 0.125,
  0.1704, 0.2358, 0.3356, 0.415, 1.5 and 4.0.
- Under PyPhi's default tie choice (`phi_default`) 4,882 tables bind, 2,052 of them in the no-swap class.

## What it means

At three parties, a commit with no swap symmetry never bound. At four it does, but only because of PyPhi's tie
choice: no commit without any renaming symmetry binds under every tie choice. That makes the three-party rule
"some symmetry is necessary" survive in a strict form (every tie choice) and fail in a loose form (the luckiest tie
choice). Depending on fewer than four inputs still never binds, and the four-party commits that factor or bind at 4.0
follow the same extremes as at three parties. This does not yet state which symmetric commits bind.

## Limits

All-copy reduction is taken from the three-party renaming check, not re-tested here beyond the control. Reachable
states only; tie choices handled by the classifier option. No derivation from the system partition.

## Reproduce

```sh
python org_frontier/studies/lockstep_four_parties/run.py --quick
python org_frontier/studies/lockstep_four_parties/run.py --write
python org_frontier/studies/lockstep_four_parties/posthoc.py --write
```

An AI assistant working as the open harness around IIT 4.0/PyPhi wrote the script and this report; every number is
PyPhi's, read from `results/results.json` and `results/posthoc.json`.
