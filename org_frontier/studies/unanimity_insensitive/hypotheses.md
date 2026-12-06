# Does insensitivity at the unanimous states stop a commit from binding? Predictions

Fixed before any five-party Φ was computed for this study.

## Gap
`lockstep_four_parties` BACKLOG item 3 asks why exactly six of the 30 count-only four-party commits do not bind
(at-least-two, at-least-three, exactly-two and the complements of those three). Parties copy S and S' = h(parties).

## Candidate rule (found by looking at the earlier results, so it is not itself a test)
Call a commit **unanimity-insensitive** if h(all 0) equals h at every input with a single 1, and h(all 1) equals h at
every input with a single 0: from a unanimous input, one party changing its mind does not change S'.
For count-only commits (h depends on the number of ones, profile h0..hn) that is h0 = h1 and h(n-1) = hn.

What I have seen before writing this: the stored results of `lockstep_three_parties` and `lockstep_four_parties`.
Re-tabulating them by this rule gives: three parties, 4 of 256 tables are unanimity-insensitive and 0 of them bind;
four parties, 256 of 65,536 are and 0 bind. The six four-party count-only commits that do not bind are exactly the six
non-constant ones with h0 = h1 and h3 = h4, and all 24 other non-constant count-only commits bind (three parties: the
2 non-binders are the majority and its complement, again exactly the non-constant ones with h0 = h1 and h2 = h3).
Being unanimity-insensitive on one side only is not enough at 3 or 4 parties (binders exist). So the three- and
four-party agreement is in-sample. The test is five parties, which I have not scored at all (I started one timing
run of five-party at-least-three, whose result I have not seen).

## Family and sample
Five parties copy S; S' = h(P1..P5); tie-aware score with `org_frontier.tie_aware.classify_rules_ties`
(binds = Φ under the luckiest tie choice > 1e-9). A five-party census is too big (2^32 tables; six-node scoring takes
minutes), so:
- all 62 non-constant count-only profiles are split by the rule: 14 are unanimity-insensitive (h0 = h1 and h4 = h5),
  48 are not (`run.py --quick`);
- all 14 insensitive count-only profiles are scored;
- 10 of the 48 others are drawn at random (seed 2812) and scored;
- 6 random non-count-only unanimity-insensitive tables are drawn (seed 2812) and scored.
30 five-party commits in all.

## Predictions
- H1: the counts are 256 (three-party tables), 4 insensitive; 62 count-only profiles, 14 insensitive, 48 others.
- H2: none of the 14 unanimity-insensitive count-only commits binds (0 of 14).
- H3: at least 9 of the 10 sampled non-insensitive count-only commits bind.
- H4: none of the 6 random non-count-only unanimity-insensitive commits binds (0 of 6).
- H5: no Φ in the sample is above 5.0 (the number of parties).
- H6: every binding count-only commit in the sample also binds under PyPhi's default tie choice.
