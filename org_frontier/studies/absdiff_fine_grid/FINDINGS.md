# The first full-core break sits between 0.200 and 0.202, and ordinal noise holds until 0.224

Exact IIT 4.0 Φ on the multivalued overlay `third_party/pyphi_iit4_mv` (stock pin `b78d0e342`
underneath). Hypotheses were fixed in [hypotheses.md](hypotheses.md) and pushed in commit `f3ef922e`
before any new rate was computed. Controls passed: r = 0.20, 0.22 and 0.24 whole Φ and full-core
flags match `absdiff_core_loss` to 1e-6 (uniform 0.503242 yes, 0.459613 no, 0.418424 no; ordinal
0.680000 yes, 0.620013 yes, 0.564872 no).

After that hypotheses commit, `--quick` was extended from the three control rates to also include
0.202, 0.224 and 0.226, so CI can check the two transitions. Caching, scoring, and the full-grid
`--write` path were not changed. The cache still skips `/workspace` when that path is not writable,
as in CI.

## Setup

Same three-valued triad as `absdiff_core_loss`: W and C copy S; S commits |W − C| of its readings.
Uniform noise: a misreading goes to either other value with chance r/2 each. Ordinal noise: 0 → 1
and 2 → 1 with chance r; 1 → 0 or 2 with chance r/2 each; never 0 ↔ 2. Grid r ∈ {0.200, 0.202, …,
0.240}. Whole Φ = largest full-system φ over reachable states. "Full core" means the whole system
is the maximal complex at every whole-Φ state.

## Results

| r | uniform whole Φ | uniform full | uniform best cores | ordinal whole Φ | ordinal full | ordinal best cores |
|---:|---:|---|---|---:|---|---|
| 0.200 | 0.503242 | yes | {W,S,C} | 0.680000 | yes | {W,S,C} |
| 0.202 | 0.498768 | no | {W,S}, {W,S,C} | 0.673778 | yes | {W,S,C} |
| 0.204 | 0.494318 | no | {W,S}, {W,S,C} | 0.667606 | yes | {W,S,C} |
| 0.206 | 0.489894 | no | {W,S}, {W,S,C}, {S,C} | 0.661484 | yes | {W,S,C} |
| 0.208 | 0.485494 | no | {W,S}, {W,S,C} | 0.655412 | yes | {W,S,C} |
| 0.210 | 0.481119 | no | {W,S}, {W,S,C}, {S,C} | 0.649389 | yes | {W,S,C} |
| 0.212 | 0.476769 | no | {W,S}, {W,S,C}, {S,C} | 0.643416 | yes | {W,S,C} |
| 0.214 | 0.472443 | no | {W,S}, {W,S,C} | 0.637492 | yes | {W,S,C} |
| 0.216 | 0.468142 | no | {W,S}, {W,S,C}, {S,C} | 0.631617 | yes | {W,S,C} |
| 0.218 | 0.463865 | no | {W,S}, {W,S,C} | 0.625791 | yes | {W,S,C} |
| 0.220 | 0.459613 | no | {W,S}, {W,S,C}, {S,C} | 0.620013 | yes | {W,S,C} |
| 0.222 | 0.455385 | no | {W,S}, {W,S,C} | 0.614284 | yes | {W,S,C} |
| 0.224 | 0.451182 | no | {W,S}, {W,S,C} | 0.608603 | yes | {W,S,C} |
| 0.226 | 0.447003 | no | {W,S}, {W,S,C} | 0.602971 | no | {W,S} |
| 0.228 | 0.442848 | no | {W,S}, {W,S,C} | 0.597386 | no | {W,S} |
| 0.230 | 0.438717 | no | {W,S}, {W,S,C} | 0.591849 | no | {W,S} |
| 0.232 | 0.434610 | no | {W,S}, {W,S,C} | 0.586359 | no | {S,C}, {W,S} |
| 0.234 | 0.430528 | no | {S,C}, {W,S,C}, {W,S} | 0.580917 | no | {W,S}, {S,C} |
| 0.236 | 0.426469 | no | {W,S}, {W,S,C} | 0.575522 | no | {W,S} |
| 0.238 | 0.422435 | no | {W,S}, {W,S,C} | 0.570174 | no | {W,S} |
| 0.240 | 0.418424 | no | {S,C}, {W,S,C}, {W,S} | 0.564872 | no | {W,S} |

Under uniform noise the last full-core rate on this grid is r_u = 0.200. Under ordinal noise it is
r_o = 0.224. At uniform r = 0.202 the three whole-Φ states are still 020, 121 and 222: 020 and 222
already have the pair {W,S} as the maximal complex (core φ 0.499133) and 121 still has the whole
trio (0.498768). At ordinal r = 0.226 both whole-Φ states (020, 222) have the pair {W,S} (core φ
0.605745).

## Scores

- **H1 SUPPORTED.** Uniform full core holds at 0.200 and fails at every later grid point, so
  0.20 ≤ r_u = 0.200 < 0.22.
- **H2 SUPPORTED.** Ordinal full core holds through 0.224 and fails at every later grid point, so
  0.22 ≤ r_o = 0.224 < 0.24.
- **H3 SUPPORTED.** r_o = 0.224 > r_u = 0.200.
- **H4 SUPPORTED.** Whole Φ is positive at every cell (smallest 0.418424).
- **H5 SUPPORTED.** Whole Φ falls at every 0.002 step, for both shapes.
- **H6 SUPPORTED.** Ordinal whole Φ is above uniform at every shared rate.

No prediction was missed.

## Reading

The coarser 0.02 grid had placed the uniform break somewhere in (0.20, 0.22] and the ordinal break
somewhere in (0.22, 0.24]. The uniform break is at the near end of that first interval: a single
step of 0.002 past 0.200 is already enough. The ordinal break sits later, at 0.224, twelve steps of
0.002 past the uniform one, and two steps of 0.002 before 0.24. After each break the same pattern
seen earlier continues: under uniform noise one of the top states can still have the whole trio as
the maximal complex, but not all of them, so the full-core flag is off. We have not derived why the
uniform threshold sits so close to 0.200, or why the ordinal one sits at 0.224.

## Limits

One triad rule, two noise shapes, independent slips, three nodes, a 0.002 grid. The two thresholds
are placed only to the resolution of that grid. 1e-9 threshold. The maximal-complex API returns one
complex per state; ties are not enumerated.

## Reproduce

```sh
python org_frontier/studies/absdiff_fine_grid/run.py --quick   # about 6 s (CI check)
python org_frontier/studies/absdiff_fine_grid/run.py --write   # about 19 s
```

Python 3.12, PyPhi 1.2.1.dev1470+gb78d0e342 plus the vendored overlay. The full run took 19 s on the
lab box. On that box `run.py` caches cells under `/workspace`; if that path is not writable, as in CI,
it computes the same cells without the cache. An AI assistant working as the open harness around
IIT 4.0/PyPhi wrote the script and this report; every number above is printed by `run.py` or stored
in `results/`. No human review is claimed.
