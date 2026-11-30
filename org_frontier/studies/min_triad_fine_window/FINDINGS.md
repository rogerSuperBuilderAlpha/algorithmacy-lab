# The min triad loses its full core at 0.73 and gets it back only at complete noise

Exact IIT 4.0 Φ on the multivalued overlay `third_party/pyphi_iit4_mv` (stock pin `b78d0e342`
underneath). Hypotheses were fixed in [hypotheses.md](hypotheses.md) and pushed in commit `a271e7ab`
before any new rate was computed. Controls passed: r = 0.70, 0.75, 0.95 and 1.00 whole Φ and
full-core flags match `min_triad_core_loss` to 1e-6 (uniform 0.017245 yes, 0.047791 no, 0.230572
no, 0.292481 yes; ordinal 0.401207 yes, 0.610558 yes, 0.288582 yes, 0.271928 yes).

After that hypotheses commit, `--quick` was extended from the four control rates to also include
0.72, 0.73 and 0.99, so CI can check the two edges. Caching, scoring, and the full-grid `--write`
path were not changed. The cache still skips `/workspace` when that path is not writable, as in CI.

## Setup

Same three-valued min triad as `min_triad_core_loss`: W and C copy S; S commits the minimum of its
readings of W and C. Uniform and ordinal noise as in that study. Grid r ∈ {0.70, 0.71, …, 0.75} ∪
{0.95, 0.96, …, 1.00}. Whole Φ = largest full-system φ over reachable states. "Full core" means the
whole system is the maximal complex at every whole-Φ state.

## Results

| r | uniform whole Φ | uniform full | uniform best cores | ordinal whole Φ | ordinal full | ordinal best cores |
|---:|---:|---|---|---:|---|---|
| 0.70 | 0.017245 | yes | {W,S,C} | 0.401207 | yes | {W,S,C} |
| 0.71 | 0.022900 | yes | {W,S,C} | 0.438324 | yes | {W,S,C} |
| 0.72 | 0.028779 | yes | {W,S,C} | 0.477702 | yes | {W,S,C} |
| 0.73 | 0.034887 | no | {W,S}, {W,S,C} | 0.519454 | yes | {W,S,C} |
| 0.74 | 0.041223 | no | {W,S}, {W,S,C} | 0.563698 | yes | {W,S,C} |
| 0.75 | 0.047791 | no | {W,S}, {W,S,C} | 0.610558 | yes | {W,S,C} |
| 0.95 | 0.230572 | no | {S,C}, {W,S} | 0.288582 | yes | {W,S,C} |
| 0.96 | 0.242413 | no | {W,S}, {S,C} | 0.284008 | yes | {W,S,C} |
| 0.97 | 0.254522 | no | {W,S} | 0.279164 | yes | {W,S,C} |
| 0.98 | 0.266903 | no | {W,S} | 0.274052 | yes | {W,S,C} |
| 0.99 | 0.279555 | no | {W,S} | 0.269024 | yes | {W,S,C} |
| 1.00 | 0.292481 | yes | {W,S,C} | 0.271928 | yes | {W,S,C} |

Under uniform noise the last full-core rate on the first window is r_loss = 0.72, and the first
full-core rate on the second window is r_back = 1.00. At r = 0.73 the six whole-Φ states are the
same six as at r = 0.72: 010 and 020 already have the pair {W,S} (core φ 0.047790) and the other
four still have the whole trio (0.034887). At r = 0.99 both whole-Φ states (010, 020) have the pair
{W,S} (core φ 0.282379). At r = 1.00 those same two states have the whole trio again (0.292481).
Under ordinal noise the full core holds at every point on this grid.

## Scores

- **H1 SUPPORTED.** Uniform full core holds through 0.72 and fails at 0.73, 0.74 and 0.75, so
  0.70 ≤ r_loss = 0.72 < 0.75.
- **H2 SUPPORTED.** Uniform full core fails at 0.95 through 0.99 and holds at 1.00, so
  0.95 < r_back = 1.00 ≤ 1.00.
- **H3 SUPPORTED.** Ordinal full core holds at every point on this grid.
- **H4 SUPPORTED.** Whole Φ is positive at every cell (smallest 0.017245).

No prediction was missed.

## Reading

The coarser 0.05 grid had placed the uniform loss in (0.70, 0.75] and the return in (0.95, 1.00].
The loss sits two steps of 0.01 past 0.70. The return is not spread across that second interval: the
test is still failed at 0.99 and holds again only at complete noise. Neighbour-only slips still
never lose the test on this tighter grid. I have not derived why the return is confined to r = 1.

## Limits

One triad rule, two noise shapes, independent slips, three nodes, a 0.01 grid on the two edges
only. The two thresholds are placed only to the resolution of that grid. 1e-9 threshold. The
maximal-complex API returns one complex per state; ties are not enumerated.

## Reproduce

```sh
python org_frontier/studies/min_triad_fine_window/run.py --quick   # about 4 s (CI check)
python org_frontier/studies/min_triad_fine_window/run.py --write   # about 4 s
```

Python 3.12, PyPhi 1.2.1.dev1470+gb78d0e342 plus the vendored overlay. The full run took 4 s on the
lab box. On that box `run.py` caches cells under `/workspace`; if that path is not writable, as in CI,
it computes the same cells without the cache. An AI assistant working as the open harness around
IIT 4.0/PyPhi wrote the script and this report; every number above is printed by `run.py` or stored
in `results/`. No human review is claimed.
