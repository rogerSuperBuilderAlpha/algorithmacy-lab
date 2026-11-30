# Findings: how much the other side of a one-person cut costs

Pre-registration: GitHub commit `df7646e2a78790928e16c087651380e8437aa83d` (hypotheses, laws, predictions; before the official grid ran). `run.py` was written after that commit and was not changed after the official run. Pinned PyPhi 1.2.1.dev1470+gb78d0e342.

**Result: all three controls and all four hypotheses held in every cell. No bar was missed. No prediction was refuted.**

## Official grid

Eight fresh 4-tuples, none used in the exploratory probes or in the official grids of `asymmetric_cut_value`, `asymmetric_noise_law`, `spare_cut_value`, or `cause_effect_link_cuts`. For each, m = 2, 3, 4, 5, the k = m all-on network and the k = 1 all-off twin: 64 networks. Named cuts of s = 1 and (when m >= 3) s = 2, both the full people-outgoing cut and the people->hub-only cut, on the cause side (and the full cut on the effect side, for C3).

## Scores

- **C1** (even rates reduce to `cause_effect_link_cuts.value`, side = cause): 14/14, largest difference 1.1e-16.
- **C2** (system phi equals `asymmetric_noise_law`): 64/64, largest difference 1.4e-15.
- **C3** (measured cause equals measured effect divided by D): 64/64 one-person (largest difference 5.8e-16) and 48/48 two-person (largest difference 1.1e-15).
- **H1** (one-person, all-on, equals `predict_on`): 32/32, largest difference 2.2e-16.
- **H2** (two-person, all-on, equals `predict_on`): 24/24, largest difference 2.2e-16.
- **H3** (people-to-people cells do not change the cause): 64/64 one-person and 48/48 two-person, every difference exactly 0.0.
- **H4** (all-off equals `predict_off`): 32/32 one-person (largest difference 3.3e-16) and 24/24 two-person (largest difference 5.6e-16).

`misses` in `results/results.json` is `{}`.

## Extrema and examples

- Smallest one-person cause: 0.047499 (m = 5, even rates 0.26 / 0.26 / 0.21 / 0.21). The two twins agree at this even-rate cell.
- Largest one-person cause: 0.650687 (m = 2, 0.23 / 0.08 / 0.26 / 0.05, all-on).
- Smallest two-person cause: 0.080748 (m = 5, same even-rate cell).
- Largest two-person cause: 0.930993 (m = 3, 0.23 / 0.08 / 0.26 / 0.05, all-on).

Worked examples:

- Even rates, four people, 0.14 / 0.14 / 0.12 / 0.12, both twins: system 0.643851, one-person cause 0.227243 (effect 0.403518), two-person cause 0.414244 (effect 0.735579).
- Both rates uneven, four people, 0.08 / 0.23 / 0.05 / 0.26, all-on: system 0.366799, one-person cause 0.141956 (effect 0.508110). The all-off twin is *not* the same: system 0.610660, one-person cause 0.335117 (effect 0.197970).

## Disclosure

Exploratory probes at seven off-grid cells, disclosed in `hypotheses.md`, matched the formula to float precision before this grid was written down. Those 4-tuples are not on the official grid. `run.py` was written after the pre-registration commit and was not changed after the official run.

## Limits

Only the two uniform states, and only the two special cases where the named cut is not free. Groups of at most five people. m >= 6 and mixed states were not tested here.
