# Holdout: does a second parity node rescue a strongly connected form?

Fixed before any computation in this study.

## Gap

`parity_nonbinder_anatomy` tabulated 157 strongly connected forms with a parity (XOR/XNOR) node, drawn with
seeds 280 (n = 4) and 281 (n = 5). Post hoc, after the five predictions of that study had been scored, the
count of parity nodes split them: forms with exactly one parity node, 83 bind and 25 fail; forms with two or
more, 47 bind and 2 fail (n = 4: 33 of 33; n = 5: 14 of 16). That is a pattern found after the fact in
data that has already been used, so it is a guess until it is tested on forms nobody has scored.

## Test samples (new seeds, not used by any earlier study)

Same sampler as `holdout_connectivity_parity` (each node reads two random others through a random two-input
table): n = 4, N = 900, seed 290; n = 5, N = 450, seed 291. Scored with `classify_rules_ties` (binds =
under some tie choice, threshold 1e-9). Population for every prediction: strongly connected forms with at
least one parity node. "Multi" = two or more parity nodes; "single" = exactly one.

## Predictions

- H1: at n = 4 at least 40 multi forms occur, and at most 2 of them fail to bind.
- H2: at n = 5, at least 20 multi forms occur, and the binding share among them is at least 0.85.
- H3: single-parity binding share: n = 4 in [0.70, 0.92]; n = 5 in [0.45, 0.80].
- H4: the multi binding share exceeds the single binding share at both sizes.
- H5: pooled over both sizes, at most 4 multi forms fail to bind.

Calibration disclosure: the only numbers I have read for these forms' kind are the 157-form counts above.
The `--quick` option (first 40 n = 4 forms) will be run once to test the script before the full run and
will not change any prediction. A refuted H1 or H5 means the second-parity pattern was a feature of the
first 157 forms and is reported as such.
