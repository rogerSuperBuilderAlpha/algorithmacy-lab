# Shared mistakes erase integration in bigger groups too

*Experiment post, 7 December 2026. Study: `org_frontier/studies/correlated_errors_n4/`.*

A hub reads the votes of its parties and decides by a quota. Sometimes it misreads the votes.
In #1361 we let those misreadings be shared: with share ρ, every vote is misread at once, or none
is. For a three-party majority, fully shared mistakes (ρ = 1) took the integration score Φ to zero.

We guessed why. A simple majority has a mirror property: flip every vote, and the outcome flips. So
we predicted that rules without that property, like "2 of 4" or "3 of 4", would keep some Φ when
every mistake is shared.

**That guess was wrong.** Both 4-party rules fall to exactly zero at ρ = 1, as does the 5-party
majority. On the way down the 4-party rules match each other exactly: Φ is 0.035822 with no
shared mistakes, 0.023882 when half are shared, and 0 when all are.

So the mirror property is not the reason. What we know now is narrower: every in-between quota we
have tried loses all integration when mistakes are fully shared, while the all-or-nothing rules
(OR and AND) did not at three parties. Next we will check OR and AND at four parties.

Numbers: `org_frontier/studies/correlated_errors_n4/results/run_output.txt`.
