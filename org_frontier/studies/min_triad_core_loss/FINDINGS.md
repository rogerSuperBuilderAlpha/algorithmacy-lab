# The min triad can lose its full core and then get it back, and four of five predictions failed

Exact IIT 4.0 Φ on the multivalued overlay `third_party/pyphi_iit4_mv` (stock pin `b78d0e342`
underneath). Hypotheses were fixed in [hypotheses.md](hypotheses.md) and pushed in commit `a574a779`
before any new rate was computed. Controls passed: r = 0.40 whole Φ and full-core flags match
`ternary_ordinal_noise` to 1e-6 (uniform 0.610558 yes; ordinal 0.842346 yes).

After that hypotheses commit, `--quick` was extended from the two control cells to also include
uniform r = 0.75, 0.95 and 1.00 (and ordinal r = 1.00, which is already in that list of rates), so
CI can check the loss and the return. Caching, scoring, and the full-grid `--write` path were not
changed. The cache still skips `/workspace` when that path is not writable, as in CI.

## Setup

Same three-valued min triad as `ternary_ordinal_noise`: W and C copy S; S commits the minimum of
its readings of W and C. Uniform noise: a misreading goes to either other value with chance r/2
each. Ordinal noise: 0 → 1 and 2 → 1 with chance r; 1 → 0 or 2 with chance r/2 each; never 0 ↔ 2.
Grid r ∈ {0.40, 0.45, …, 1.00}. At r = 1 the true value is never seen. Whole Φ = largest
full-system φ over reachable states. "Full core" means the whole system is the maximal complex at
every whole-Φ state.

## Results

| r | uniform whole Φ | uniform full | uniform best cores | ordinal whole Φ | ordinal full | ordinal best cores |
|---:|---:|---|---|---:|---|---|
| 0.40 | 0.610558 | yes | {W,S,C} | 0.842346 | yes | {W,S,C} |
| 0.45 | 0.437092 | yes | {W,S,C} | 0.206888 | yes | {W,S,C} |
| 0.50 | 0.292481 | yes | {W,S,C} | 0.197276 | yes | {W,S,C} |
| 0.55 | 0.175349 | yes | {W,S,C} | 0.236036 | yes | {W,S,C} |
| 0.60 | 0.084171 | yes | {W,S,C} | 0.507825 | yes | {W,S,C} |
| 0.65 | 0.017245 | yes | {W,S,C} | 0.342761 | yes | {W,S,C} |
| 0.70 | 0.017245 | yes | {W,S,C} | 0.401207 | yes | {W,S,C} |
| 0.75 | 0.047791 | no | {W,S}, {W,S,C} | 0.610558 | yes | {W,S,C} |
| 0.80 | 0.084171 | no | {W,S}, {S,C}, {W,S,C} | 0.323554 | yes | {W,S,C} |
| 0.85 | 0.126617 | no | {W,S}, {W,S,C} | 0.319050 | yes | {W,S,C} |
| 0.90 | 0.175349 | no | {S,C}, {W,S}, {W,S,C} | 0.307333 | yes | {W,S,C} |
| 0.95 | 0.230572 | no | {S,C}, {W,S} | 0.288582 | yes | {W,S,C} |
| 1.00 | 0.292481 | yes | {W,S,C} | 0.271928 | yes | {W,S,C} |

Under uniform noise the full core holds through r = 0.70, fails from r = 0.75 through r = 0.95, and
holds again at r = 1.00. At r = 0.75 the six whole-Φ states include 010 and 020, which have the
pair {W,S} (core φ 0.063722), and four states that still have the whole trio (0.047791). At r =
0.95 both whole-Φ states (010, 020) have a pair (core φ 0.242707). At r = 1.00 those same two
states have the whole trio again (0.292481). Under ordinal noise the full core holds at every grid
point, including r = 1.00.

Whole Φ is not monotone under either shape. Under uniform noise it falls to a low of 0.017245 at
r = 0.65 and r = 0.70 (the two scores match to the digits stored here) and then rises through the
interval where the full core is off, reaching 0.292481 at r = 1.00, which matches the uniform score
at r = 0.50 to the digits stored here. Under ordinal noise it falls sharply from 0.842346 at r =
0.40 to 0.197276 at r = 0.50, then rises, including a peak of 0.610558 at r = 0.75, which matches
the uniform score at r = 0.40 to the digits stored here. Ordinal whole Φ is below uniform at r =
0.45, 0.50 and 1.00.

Those exact matches were noticed after the run; they were not predicted.

## Scores

- **H1 REFUTED.** Under uniform noise the full core is lost at r = 0.75 and holds again at r =
  1.00, so the flag is not a single yes-then-no prefix. (Under ordinal noise it never leaves, which
  would have been allowed.)
- **H2 REFUTED.** Under ordinal noise the full core still holds at r = 1.00. Under uniform noise it
  also holds at r = 1.00, after a gap.
- **H3 SUPPORTED.** Whole Φ is positive at every cell (smallest 0.017245).
- **H4 REFUTED.** Whole Φ is not strictly decreasing under either shape.
- **H5 REFUTED.** Ordinal whole Φ is below uniform at r = 0.45, 0.50 and 1.00.

Four of five predictions were missed.

## Reading

The earlier studies left open whether the min triad, which still bound as a whole at r = 0.4, would
ever lose that test. On this grid, under uniform noise, it does — but only in a window, and a
complete misreading brings the test back. Neighbour-only slips never lose it, even at r = 1. The
score itself is not a downhill walk. I have not derived why the uniform full core returns at r = 1,
why the ordinal score dips and rises, or why the two exact matches above occur.

## Limits

One triad rule, two noise shapes, independent slips, three nodes, a 0.05 grid. The uniform window
is placed only to the resolution of that grid (lost somewhere in (0.70, 0.75], back somewhere in
(0.95, 1.00]). 1e-9 threshold. The maximal-complex API returns one complex per state; ties are not
enumerated.

## Reproduce

```sh
python org_frontier/studies/min_triad_core_loss/run.py --quick   # about 4 s (CI check)
python org_frontier/studies/min_triad_core_loss/run.py --write   # about 7 s
```

Python 3.12, PyPhi 1.2.1.dev1470+gb78d0e342 plus the vendored overlay. The full run took 7 s on the
lab box. On that box `run.py` caches cells under `/workspace`; if that path is not writable, as in CI,
it computes the same cells without the cache. An AI assistant working as the open harness around
IIT 4.0/PyPhi wrote the script and this report; every number above is printed by `run.py` or stored
in `results/`. No human review is claimed.
