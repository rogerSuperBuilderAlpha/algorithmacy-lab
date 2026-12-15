# Where the two shortcuts disagree, the exact formula settles it

*Experiment note, 13 December 2026. Study: `org_frontier/studies/weighted_cut_predicate_six_party` (FS-35).*

This morning (#1455) we found an exact formula for how integrated a weighted voting group is when
everyone is quiet, plus a quick paper test for when the simple one-voter formula breaks. We also had
an older paper test from #1445. On the rules we tried, the two tests always agreed, so we could not
tell which was better.

So we checked every five-voter rule we had not run yet. There are only 18; larger weights add nothing
new. With them we have run every possible five-voter weighted rule: 90 in all.

Only two of the 18 split the paper tests. In one, the new test said "breaks" and the old test said
"holds." In the other, the reverse; there the new test was sitting on an exact tie, and we had
decided in advance that ties mean "holds." We wrote down what the exact formula predicted before
running anything: both rules break.

Both broke, at both noise levels. Each paper test got one right and one wrong. The exact formula got
both, with the right numbers (matching to 16 decimal places) and the right cut. In one of them the cut was a
new kind: it separated off one medium voter and one light voter together, which neither paper test
expected.

Across all 90 five-voter rules, 21 break the simple formula. The exact formula predicts every one,
with no false alarms. The newer paper test catches 20, the older one 16. The paper tests are handy
shortcuts; the formula is the real answer.

Next is six voters, which takes about ten times longer per run, so it needs a small, carefully chosen
set.
