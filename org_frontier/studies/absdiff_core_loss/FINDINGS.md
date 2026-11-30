# The |W − C| triad loses its full core just after 0.2, and ordinal noise holds one step further

Exact IIT 4.0 Φ on the multivalued overlay `third_party/pyphi_iit4_mv` (stock pin `b78d0e342`
underneath). Hypotheses were fixed in [hypotheses.md](hypotheses.md) and pushed in commit `ded5ba72`
before any new rate was computed. Controls passed: r = 0.20 and r = 0.40 whole Φ and full-core flags
match `ternary_ordinal_noise` to 1e-6 (uniform 0.503242 yes and 0.169599 no; ordinal 0.680000 yes
and 0.275868 no).

## Setup

Three-valued triad W, S, C: W and C copy S; S commits |W − C| of its readings. Uniform noise:
a misreading goes to either other value with chance r/2 each. Ordinal noise: 0 → 1 and 2 → 1 with
chance r; 1 → 0 or 2 with chance r/2 each; never 0 ↔ 2. Grid r ∈ {0.20, 0.22, …, 0.40}. Whole Φ =
largest full-system φ over reachable states. "Full core" means the whole system is the maximal
complex at every whole-Φ state.

## Results

| shape | r | whole Φ | full core | complexes at whole-Φ states | best core φ |
|---|---:|---:|---|---|---:|
| uniform | 0.20 | 0.503242 | yes | {W,S,C} | 0.503242 |
| ordinal | 0.20 | 0.680000 | yes | {W,S,C} | 0.680000 |
| uniform | 0.22 | 0.459613 | no | {S,C}, {W,S,C}, {W,S} | 0.473742 |
| ordinal | 0.22 | 0.620013 | yes | {W,S,C} | 0.620013 |
| uniform | 0.24 | 0.418424 | no | {S,C}, {W,S,C}, {W,S} | 0.445745 |
| ordinal | 0.24 | 0.564872 | no | {W,S} | 0.593084 |
| uniform | 0.26 | 0.379618 | no | {W,S,C}, {W,S} | 0.418000 |
| ordinal | 0.26 | 0.514389 | no | {S,C}, {W,S} | 0.569646 |
| uniform | 0.28 | 0.343137 | no | {S,C}, {W,S,C}, {W,S} | 0.390540 |
| ordinal | 0.28 | 0.468374 | no | {S,C}, {W,S} | 0.520986 |
| uniform | 0.30 | 0.308922 | no | {S,C}, {W,S,C}, {W,S} | 0.363397 |
| ordinal | 0.30 | 0.426639 | no | {S,C}, {W,S} | 0.476117 |
| uniform | 0.32 | 0.276910 | no | {W,S,C}, {W,S} | 0.320322 |
| ordinal | 0.32 | 0.388999 | no | {W,S} | 0.434917 |
| uniform | 0.34 | 0.247039 | no | {W,S,C}, {W,S} | 0.279162 |
| ordinal | 0.34 | 0.355272 | no | {W,S} | 0.397257 |
| uniform | 0.36 | 0.219242 | no | {S,C}, {W,S,C}, {W,S} | 0.241535 |
| ordinal | 0.36 | 0.325284 | no | {S,C}, {W,S} | 0.363005 |
| uniform | 0.38 | 0.193452 | no | {S,C}, {W,S,C}, {W,S} | 0.207281 |
| ordinal | 0.38 | 0.298869 | no | {S,C}, {W,S} | 0.332024 |
| uniform | 0.40 | 0.169599 | no | {S,C}, {W,S,C}, {W,S} | 0.176237 |
| ordinal | 0.40 | 0.275868 | no | {W,S} | 0.304181 |

Under uniform noise the last full-core rate on this grid is r_u = 0.20. Under ordinal noise it is
r_o = 0.22. At uniform r = 0.22 the three whole-Φ states are 020, 121 and 222: 020 and 222 have a
pair as the maximal complex (core φ 0.473742) and 121 still has the whole trio (0.459613). At
ordinal r = 0.24 both whole-Φ states (020, 222) have the pair {W,S} (core φ 0.593084).

## Scores

- **H1 SUPPORTED.** Uniform full core holds at 0.20 and fails at every later grid point.
- **H2 SUPPORTED.** Ordinal full core holds at 0.20 and 0.22 and fails at every later grid point.
- **H3 SUPPORTED.** r_o = 0.22 ≥ r_u = 0.20.
- **H4 SUPPORTED.** Whole Φ is positive at every cell (smallest 0.169599).
- **H5 SUPPORTED.** Whole Φ falls at every step, for both shapes.
- **H6 SUPPORTED.** Ordinal whole Φ is above uniform at every shared rate.

No prediction was missed.

## Reading

The earlier study left a gap between 0.2, where both shapes still bind the whole trio, and 0.4,
where neither does. The break is at the near end of that gap. A 0.02 step past 0.2 is already
enough under uniform misreadings. Neighbour-only slips hold the full core for one more grid step
and, as before, leave a higher whole Φ at every rate. After the break, uniform noise often still
reports the whole trio as the maximal complex at one of the top states, but not at all of them, so
the full-core flag is off. We have not derived why the threshold sits so close to 0.2.

## Limits

One triad rule, two noise shapes, independent slips, three nodes, a 0.02 grid. The two thresholds
are placed only to the resolution of that grid. 1e-9 threshold. The maximal-complex API returns one
complex per state; ties are not enumerated.

## Reproduce

```sh
python org_frontier/studies/absdiff_core_loss/run.py --quick   # about 5 s (CI check)
python org_frontier/studies/absdiff_core_loss/run.py --write   # about 9 s
```

Python 3.12, PyPhi 1.2.1.dev1470+gb78d0e342 plus the vendored overlay. The full run took 9 s on the
lab box. On that box `run.py` caches cells under `/workspace`; if that path is not writable, as in CI,
it computes the same cells without the cache. An AI assistant working as the open harness around IIT 4.0/PyPhi wrote the script and this
report; every number above is printed by `run.py` or stored in `results/`. No human review is claimed.
