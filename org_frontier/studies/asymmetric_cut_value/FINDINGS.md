# Findings: how much a one-person cut costs when the two kinds of noise are uneven

Pre-registration: GitHub commit `0503f54ff8eb00fa3ca192b0d9ae15d9cecd305a` (hypotheses, laws, predictions; before the official grid ran). `run.py` was written after that commit and was not changed after the official run. Pinned PyPhi 1.2.1.dev1470+gb78d0e342.

**Result: both controls and all four hypotheses held in every cell. No bar was missed. No prediction was refuted.**

## Official grid

Eight fresh 4-tuples, none used in the exploratory probes or in the official grids of `asymmetric_noise_law` or `spare_cut_value`. For each, m = 2, 3, 4, 5, the k = m all-on network and the k = 1 all-off twin: 64 networks. Named cuts of s = 1 and (when m >= 3) s = 2, both the full people-outgoing cut and the people->hub-only cut.

## Scores

- **C1** (even rates reduce to `spare_cut_value.effect`): 14/14, largest difference 0.0.
- **C2** (system phi equals `asymmetric_noise_law`): 64/64, largest difference 1.7e-15.
- **H1** (one-person, all-on, equals `predict_on`): 32/32, largest difference 9.4e-16.
- **H2** (two-person, all-on, equals `predict_on`): 24/24, largest difference 1.8e-15.
- **H3** (people-to-people cells do not change the score): 64/64 one-person and 48/48 two-person, every difference exactly 0.0.
- **H4** (all-off equals `predict_off`, the four rates flipped): 32/32 one-person (largest difference 3.9e-16) and 24/24 two-person (largest difference 6.7e-16).

`misses` in `results/results.json` is `{}`.

## Extrema and examples

- Smallest one-person effect: 0.096824 (m = 5, even rates 0.22 / 0.22 / 0.28 / 0.28). The two twins agree at this even-rate cell.
- Largest one-person effect: 0.660089 (m = 2, 0.10 / 0.10 / 0.31 / 0.07, all-off; the all-on twin of the flipped people rates is the same number).
- Smallest two-person effect: 0.168352 (m = 5, same even-rate cell as the smallest one-person).
- Largest two-person effect: 1.147388 (m = 3, 0.10 / 0.10 / 0.31 / 0.07, all-off; again the flipped all-on twin).

Worked examples:

- Even rates, four people, 0.10 / 0.10 / 0.15 / 0.15, both twins: system 0.968422, one-person 0.398394, two-person 0.744624.
- Both rates uneven, four people, 0.06 / 0.29 / 0.07 / 0.31, all-on: system 0.264600, one-person 0.430392, two-person 0.741662. The all-off twin is *not* the same: system 0.453653, one-person 0.142101, two-person 0.269410.
- Only the hub rates uneven, three people, 0.06 / 0.29 / 0.15 / 0.15, all-on: system 0.421875, one-person 0.353337, two-person 0.608879. All-off: system 1.001385, one-person 0.384996, two-person 0.729918.

## Disclosure

Exploratory probes at six off-grid cells, disclosed in `hypotheses.md`, matched the formula to float precision before this grid was written down. Those 4-tuples are not on the official grid. `run.py` was written after the pre-registration commit and was not changed after the official run.

## Limits

Only the two uniform states, and only the two special cases where the named cut is not free. Only the effect-side value. Groups of at most five people. The cause-side formula for this named cut, mixed states, and m >= 6 were not tested here.
