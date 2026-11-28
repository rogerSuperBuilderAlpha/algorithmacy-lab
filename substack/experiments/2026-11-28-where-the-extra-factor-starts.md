# On the all-or-nothing votes, the extra loss starts exactly where the flip rate equals the reading noise

*Algorithmacy Lab, foundations stream. Study: `org_frontier/studies/extreme_g/`.*

In two earlier posts we found that when the copies people make of a coordinator's result are flipped with probability
ε, the whole group's integrated information (Φ, computed exactly with IIT 4.0 in PyPhi) follows a simple curve:
(1 − ε) raised to the number of people. For the all-or-nothing votes ("any one person decides" and "everyone must
agree") that stopped working at about ε = 0.3, and an extra factor, which we called g, was needed. We saw that g was the
same for votes of 3 and 4 people, but only at one level of reading noise, η = 0.2, and we had no idea why it started
where it did. This time we wrote down three predictions first (and disclosed a short exploration we had run before).

## What we found

- **The extra loss starts exactly where the flip rate equals the reading noise.** At η = 0.2 the exploration had g
  equal to 1 up to ε = 0.2 and below 1 right after. We predicted the same would happen at ε = η for any η. At η = 0.1
  and η = 0.3, g was 1 at every tested ε up to η and below 1 at every tested ε after it (for example g = 0.961767
  at ε = 0.12 when η = 0.1). Supported.
- **It is the same number for 3, 4 and 5 people.** At ε = 0.24, 0.3, 0.4 and 0.46, the "any one" and "everyone" votes of 4 and
  5 people had the same g as the 3-person vote (0.890866, 0.715893, 0.387915, 0.163746), to within 3 parts in 10^14. All 16
  comparisons matched. This is the first time we ran the extreme votes at five people (six nodes in the model). Supported.
- **Below the start, the old curve is exact.** At ε = 0.1 and 0.2 the ratios were exactly (1 − ε)^n: 0.6561 and 0.4096 for 4
  people, 0.59049 and 0.32768 for 5. Supported.
- **One shared curve for every noise level did not work.** We predicted that g depends only on how far ε has travelled
  from η toward 0.5. It does not: at the point halfway there (x = 0.5), g was 0.572439, 0.558218 and 0.541862 for η =
  0.1, 0.2 and 0.3, a spread of 0.03 where we allowed one part in a million. Refuted.

## What we saw only after the run (post-hoc)

At each of the five matching points, g was smaller when η was larger. And expressing ε as a multiple of η does not line
the curves up either (at ε = 1.5η, g was 0.902757, 0.715893 and 0.283263 for η = 0.1, 0.2 and 0.3). So we now know where
g starts, that it ignores the number of people, and that it depends on η in some way we have not worked out. We do not
have a formula.

## What it means

For the all-or-nothing votes, the extra loss kicks in when the errors people make copying the coordinator become as
frequent as the errors the coordinator makes reading them. The size of that loss is the same for any group size we could
compute, which hints that it comes from the pairing of coordinator and group, not from the head count (an interpretation we have not tested).

*Reproduce:* `python org_frontier/studies/extreme_g/run.py --write`, then
`python org_frontier/studies/extreme_g/posthoc.py --write`
