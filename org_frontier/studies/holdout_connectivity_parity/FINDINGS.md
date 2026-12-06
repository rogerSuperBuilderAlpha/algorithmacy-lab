# Holdout: strong connectivity stays necessary at four and five nodes; "parity always binds" does not carry over

Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`), max over reachable states, threshold 1e-9, scored by
`org_frontier.tie_aware.classify_rules_ties`; "binds" means binds under some tie choice (`phi_some > 1e-9`).
Hypotheses (`hypotheses.md`) were pushed before the full run. Disclosures: (1) before writing predictions I
read the `tie_aware_panels` counts for the *old* panels (seeds 40 and 50), which are not this test set, and
the calibration paragraph of `hypotheses.md` says so; (2) the runner's `--quick` option (first 40 n = 4 test
forms: 13 strongly connected, 9 binding, 0 non-strongly-connected binding) was run once to test the script
before the full run, and no prediction was changed afterwards.

## Setup

Sampler: each node reads two random others through a random two-input table (the sampler of
`holistic_residual_n4_unconstrained` / `_n5_unconstrained`). Test sets: n = 4, N = 600, seed 280; n = 5,
N = 300, seed 281. Strongly connected = every node reaches every other in the reads graph. Parity = some node
reads exactly two others through XOR or XNOR.

## Results

| | n = 4 (600 forms) | n = 5 (300 forms) |
|---|---:|---:|
| strongly connected reads graphs | 230 | 87 |
| forms that bind (some tie choice) | 167 | 53 |
| non-strongly-connected forms that bind | 0 of 370 | 0 of 213 |
| strongly connected: binding share | 167/230 = 0.7261 | 53/87 = 0.6092 |
| with a parity node | 93/105 = 0.8857 | 37/52 = 0.7115 |
| without a parity node | 74/125 = 0.5920 | 16/35 = 0.4571 |
| strongly connected, parity, not binding | 12 | 15 |
| strongly connected, tie-dependent (some but not every) | 5 (0.0217) | 1 (0.0115) |

| hypothesis | verdict |
|---|---|
| H1: 0 binding forms without a strongly connected reads graph, n = 4 and n = 5 | SUPPORTED (0 of 583) |
| H2: some strongly connected parity form does not bind at n = 4 | SUPPORTED (12 of them) |
| H3: parity share vs no-parity share in the predicted ranges, with > without at both sizes | SUPPORTED |
| H4: strongly connected binding share in [0.65, 0.85] (n = 4) and [0.55, 0.80] (n = 5) | SUPPORTED (0.7261, 0.6092) |
| H5: strongly connected tie-dependent share < 5% at each size | SUPPORTED (2.2%, 1.1%) |

## What it means

The part of the three-node story that is a structural necessity, a strongly connected reads graph, held on
900 forms the lab had not scored, with no exception. The part that was a description of one enumerated
family, "a parity node in a strongly connected form always binds", did not generalise: it fails for 27 forms
in these samples. Parity is a strong positive sign, not a guarantee. The old-panel counts I read for
calibration (180/194 at n = 4) agree with the new ones in direction (0.886 here vs 0.928 there).

## Limits

Random two-input forms only (not the full family at four nodes); one seed per size; tie handling by the
classifier option rather than by a fix to PyPhi. Why the 27 parity non-binders fail is not examined here.
Form indices of the parity non-binders are stored in `results/results.json` under `parity_non_binders`.

## Reproduce

```sh
python org_frontier/studies/holdout_connectivity_parity/run.py --quick
python org_frontier/studies/holdout_connectivity_parity/run.py --write
```

An AI assistant working as the open harness around IIT 4.0/PyPhi wrote the script and this report; every
number is printed by the script or stored in `results/results.json`. No human review is claimed.
