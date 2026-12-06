# Findings: how much a cut from the hub to its people costs when the two kinds of noise are uneven

Pre-registration: GitHub commit `7822760cb3f700e4700dce9c740ecb121255959b` (hypotheses, laws, predictions; before the official grid ran). `run.py` was written after that commit and was not changed after the official run. Pinned PyPhi 1.2.1.dev1470+gb78d0e342.

**Result: both controls and all four hypotheses held in every cell. No bar was missed. No prediction was refuted.**

## Official grid

Eight fresh 4-tuples, none used in the exploratory probes or in the official grids of `asymmetric_cut_value`, `asymmetric_cut_cause`, `asymmetric_noise_law`, `spare_cut_value`, or `cause_effect_link_cuts`. For each, m = 2, 3, 4, 5, the k = m all-on network and the k = 1 all-off twin: 64 networks. Named cuts of the first e hub-to-people links, for e = 1 and (when m >= 3) e = 2, on both the effect side and the cause side.

## Scores

- **C1** (even rates reduce to `cause_effect_link_cuts.value`): 14/14 effect (largest difference 1.1e-16) and 14/14 cause (largest difference 5.6e-17).
- **C2** (system phi equals `asymmetric_noise_law`): 64/64, largest difference 1.1e-15.
- **H1** (one-link effect, all-on): 32/32, largest difference 1.6e-15.
- **H2** (one-link cause, all-on): 32/32, largest difference 2.8e-16.
- **H3** (two-link, all-on): 24/24 effect (largest difference 3.2e-15) and 24/24 cause (largest difference 5.6e-16).
- **H4** (all-off is the rate flip): 32/32 one-link effect, 32/32 one-link cause, 24/24 two-link effect, 24/24 two-link cause; largest differences 3.1e-16, 4.4e-16, 5.6e-16, and 5.6e-16.

`misses` in `results/results.json` is `{}`.

## Extrema and examples

- Smallest one-link effect: 0.145110 (m = 5, 0.09 / 0.21 / 0.06 / 0.27, all-off).
- Largest one-link effect: 0.511172 (m = 2, 0.21 / 0.09 / 0.27 / 0.06, all-off; the flipped all-on twin of 0.09 / 0.21 / 0.06 / 0.27).
- Smallest one-link cause: 0.047419 (m = 5, even rates 0.30 / 0.30 / 0.20 / 0.20, all-off).
- Largest one-link cause: 0.655922 (m = 2, 0.21 / 0.09 / 0.27 / 0.06, all-on).

Worked examples:

- Even rates, four people, 0.16 / 0.16 / 0.14 / 0.14, both twins: system 0.531748, one-link effect 0.359506, one-link cause 0.202704, two-link effect 0.719013, two-link cause 0.405409. The two-link values are exactly twice the one-link values.
- Both rates uneven, four people, 0.09 / 0.21 / 0.06 / 0.27, all-on: system 0.410173, one-link effect 0.451671, one-link cause 0.141527. The all-off twin is *not* the same: system 0.574845, one-link effect 0.198780, one-link cause 0.327076.

## Disclosure

Exploratory probes at seven off-grid cells, disclosed in `hypotheses.md`, matched both formulas to float precision before this grid was written down. Those 4-tuples are not on the official grid. `run.py` was written after the pre-registration commit and was not changed after the official run.

## Limits

Only the two uniform states, and only the two special cases (all-on k = m and all-off k = 1). Groups of at most five people. Mixed states and m >= 6 were not tested here.
