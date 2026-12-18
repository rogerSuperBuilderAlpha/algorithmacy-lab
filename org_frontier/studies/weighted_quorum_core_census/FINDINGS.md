# Complete n = 3, 4 weighted-quorum core census across the full input-noise spectrum

Exact IIT 4.0 Φ and all-subset core membership (`new_big_phi.sia`), PyPhi `1.2.1.dev1470+gb78d0e342`
(pin `b78d0e342`), `SYSTEM_PARTITION_TYPE = SET_UNI/BI`, 2 workers.
**Disclosure:** runs used `/workspace/obgs-venv` (Python 3.13), where `graphillion` is a one-file
stub; system-level Φ (`new_big_phi.sia`) does not call it.
Pre-registration: [`hypotheses.md`](hypotheses.md) was committed first (commit `d4dae5789`) before
any study code or PyPhi calculation; hypotheses were not amended.
Outputs: `results/run_output.txt`, `results/quick_output.txt`, `results/results.json`.

**Controls: C1 and C2 PASS.**
**Scores: H1, H2, H3 SUPPORTED; H4, H5, H6 REFUTED (3 of 6 supported).**

## Main finding

Across **all 12 complement-distinct non-dummy monotone weighted-quorum classes for n = 3 and n = 4**
(4 counting + 8 asymmetric) and **9 input-noise rates** `η ∈ {0, 0.05, 0.1, 0.2, 0.3, 0.35, 0.4, 0.45, 0.5}`
(108 cases, 375.1 s on 2 workers):

1. **The membership half of the extremes-only quorum law is 100% unbroken.** None of the 8
   asymmetric weighted-quorum classes ever puts the full group `{S, P1, ..., Pn}` in its top-φ tie
   set at any noise rate (0 of 72 asymmetric cases; **H1 SUPPORTED**).
2. **Interior-zero whole-system Φ breaks everywhere under nonzero noise.** All 10 interior classes
   have `whole Φ = 0` at `η = 0`, and all 8 asymmetric classes have strictly positive `whole Φ > 0`
   at every strictly interior rate `η ∈ [0.05, 0.45]` (56 of 56 cases; **H2 SUPPORTED**).
3. **Unique-leader capture holds across the entire noise spectrum.** In all 6 asymmetric classes with
   a unique heaviest voter (`211q2`, `2111q2`, `2111q3`, `3111q3`, `3211q3`, `3221q4`), the unique
   top-φ subsystem is the dyad `{S, P1}` alone at every `η ∈ [0.05, 0.45]` (42 of 42 cases; **H3 SUPPORTED**).

## Key table (asymmetric classes at selected η)

| class | weights, q | η = 0 top φ (ties) | η = 0.05 whole / top / ratio | η = 0.20 whole / top / ratio | η = 0.40 whole / top / ratio | η = 0.45 whole / top / ratio | ties across η ∈ [0.05, 0.45] |
|---|---|---|---:|---:|---:|---:|---|
| `211q2` | (2,1,1), 2 | 2.000 (`SP1`) | 0.010397 / 0.877500 / 84.40 | 0.023836 / 0.520759 / 21.85 | 0.013087 / 0.132569 / 10.13 | 0.006937 / 0.051638 / 7.44 | `SP1` always |
| `2111q2` | (2,1,1,1), 2 | 2.000 (`SP1`) | 0.014973 / 0.873322 / 58.33 | 0.029299 / 0.486042 / 16.59 | 0.010792 / 0.051852 / **4.80** | 0.005019 / 0.031086 / 6.19 | `SP1` always |
| `2111q3` | (2,1,1,1), 3 | 0.000 (`-`) | 0.003897 / 0.095636 / 24.54 | 0.008897 / 0.226478 / 25.46 | 0.004410 / 0.110111 / 24.97 | 0.002256 / 0.055368 / 24.54 | `SP1` always |
| `2211q2` | (2,2,1,1), 2 | 2.000 (`SP1,SP2,SP1P2`) | 0.009877 / 1.667250 / 168.80 | 0.022686 / 0.833215 / 36.73 | 0.007095 / 0.037470 / 5.28 | 0.003320 / 0.022851 / 6.88 | `SP1P2` (0.05–0.35); `SP1,SP2,SP1P2` (0.40–0.45) |
| `2211q3` | (2,2,1,1), 3 | 0.000 (`-`) | 0.015393 / 0.092357 / 6.00 | 0.032470 / 0.194822 / 6.00 | 0.013370 / 0.080218 / 6.00 | 0.006435 / 0.034506 / 5.36 | `SP1,SP2,SP1P2,SP3P4` (0.05–0.10); `SP1,SP2` (0.20–0.45) |
| `3111q3` | (3,1,1,1), 3 | 2.000 (`SP1`) | 0.005981 / 0.879589 / 147.07 | 0.012972 / 0.538118 / 41.48 | 0.005995 / 0.147720 / 24.64 | 0.003030 / 0.068735 / 22.69 | `SP1` always |
| `3211q3` | (3,2,1,1), 3 | 2.000 (`SP1`) | 0.009093 / 0.875411 / 96.28 | 0.018807 / 0.503401 / 26.77 | 0.007852 / 0.117419 / 14.95 | 0.003815 / 0.041275 / 10.82 | `SP1` always |
| `3221q4` | (3,2,2,1), 4 | 0.000 (`-`) | 0.004229 / 0.093996 / 22.23 | 0.008094 / 0.210613 / 26.02 | 0.003005 / 0.095146 / 31.67 | 0.001412 / 0.046985 / **33.27** | `SP1` always |

Full 108-row output: [`results/run_output.txt`](results/run_output.txt) and [`results/results.json`](results/results.json).

## Hypothesis verdicts and what the refutations show

- **H1 SUPPORTED.** 0 of 72 asymmetric cases have `full_in_top == True`.
- **H2 SUPPORTED.** All 10 interior classes have `whole_phi = 0` at `η = 0`, and all 56 asymmetric
  interior-noise cases have `whole_phi > 0`.
- **H3 SUPPORTED.** All 42 unique-leader interior-noise cases have `top_ties == ["SP1"]`.
- **H4 REFUTED.** Both two-heavy-voter rules had richer tie structure than predicted:
  - `2211q2` at `η = 0` ties `SP1`, `SP2`, and `SP1P2` at `φ = 2.0` (not `SP1P2` alone). Noise in
    `[0.05, 0.35]` breaks the tie in favor of the 3-node sub-core `SP1P2`, and high noise
    (`η = 0.40, 0.45`) collapses it back to the 3-way tie `SP1, SP2, SP1P2`.
  - `2211q3` at low noise (`η = 0.05, 0.10`) ties `SP1`, `SP2`, `SP1P2`, **and the light-voter pair
    `SP3P4`** at `ratio = 6.0000`, before narrowing to `SP1, SP2` at `η ≥ 0.20` (and dropping ratio
    to `5.3620` at `η = 0.45`).
- **H5 REFUTED** on both parts:
  - `2111q2` at `η = 0.40` dips to `ratio = 4.8046`, strictly below the counting-quorum bound
    `n + 1 = 5` (then rebounds to `6.1942` at `η = 0.45`).
  - `3221q4` (non-self-dual: 9/16 ones) has a **strictly rising** ratio across the entire sweep,
    from `22.2286` at `η = 0.05` to `33.2721` at `η = 0.45`. The structural divide is not
    self-duality but **deterministic core vs. zero deterministic core**: every asymmetric class with
    `top_phi(0) = 2.0` has a falling ratio, whereas zero-deterministic-core classes (`2111q3`,
    `3221q4`) do not.
- **H6 REFUTED (by count: 3 vs. ≥ 4; self-dual check passed).** Exactly 3 asymmetric classes show
  negative per-state whole-system Φ in `η ∈ [0.3, 0.45]`: `2111q2` (`-0.091047` at `η = 0.45`),
  `2211q2` (`-0.153450` at `η = 0.40`, `-0.074913` at `η = 0.45`), and `3211q3` (`-0.089025` at
  `η = 0.45`) — always in states `00000` and `10000`. Neither self-dual class (`111q2`, `2111q3`)
  shows negative Φ at any rate (0/18). (`211q2` switches at `η ≈ 0.4599`, just above our `0.45` grid
  point.)

## PyPhi instrument note

Inspecting the 9 negative-Φ cases in PyPhi `b78d0e342` confirmed that `new_big_phi.sia`
(`pyphi/new_big_phi/__init__.py:389`) short-circuits on `utils.is_falsy`, where
`SystemIrreducibilityAnalysis.__bool__` (`:115`) returns `utils.is_positive(self.phi)`. When
negative-Φ partitions exist, `sia()` stops at the first negative partition in generator order rather
than finding the true minimum, breaking node-relabeling invariance (e.g., on `111q1` at `η = 0.40`,
state `0000`, putting `S` at index 0 gives `-0.124209` while putting `S` at index 3 gives
`-0.050780`). This does not affect `whole_phi` (the maximum over reachable states) or `top_phi`
(all positive), which are unaffected by the negative-Φ states.

## Reproduce

```sh
python -m org_frontier.studies.weighted_quorum_core_census.study --quick --jobs 2   # CI check (~5 s)
python -m org_frontier.studies.weighted_quorum_core_census.study --write --jobs 2   # full 108-case census (~6 min)
```

An AI assistant operating the open IIT 4.0/PyPhi harness wrote the script and report; every number
traces directly to `results/results.json` and `results/run_output.txt`. No human review is claimed.
