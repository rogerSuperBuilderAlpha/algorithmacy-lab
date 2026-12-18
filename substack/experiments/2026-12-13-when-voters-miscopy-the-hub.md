# When voters sometimes miscopy the hub, the impossible states become possible, and their score goes very negative

*13 December 2026 · from the lab's study [`noisy_voter_states`](../../org_frontier/studies/noisy_voter_states/)*

In our voting setup a coordinator (the hub) reads the voters through noise, and each voter then copies the hub. Last time the copying was perfect, so a state where the voters disagree, for example hub 0, voters 1 0 0, could not happen at all. This time each voter copies the hub wrongly with a small probability ε. That makes every state possible. We wrote down what should happen before running anything, then ran all 8 voting rules with up to 4 voters (168 such states).

## What we predicted, and what happened

- **The computer now builds these states.** It accepted all 2,820 test points with no workaround. Last time it refused all of them.
- **The state is rare, but its cause is not weak.** The chance of reaching it shrinks with ε, once for every voter who disagrees with the majority. The cause the computer specifies does not shrink: as ε goes to zero it settles at a fixed positive value. We predicted that, and it held at all 504 test points at ε = 0.000001.
- **The "what happens next" side barely changes.** The point at which the coordinator's next move flips from 0 to 1 exists exactly for the voter patterns where the rule says no (15 of 84, as before). It moves only a little: by at most 0.00007 at ε = 0.1, and by 0.012 to 0.020 at ε = 0.4. For tiny ε it matches the earlier study to nine decimal places.
- **The score is negative at every disagreeing state (248 of 248), and it gets more negative as ε shrinks.** The reason is simple. A voter who disagrees with the majority is better explained by a coin flip than by the hub, because a miscopy has probability ε and a coin has probability ½. Cutting that voter off from the hub therefore makes the picture fit better, and the score goes below zero. At ε = 0.000001 the best-fitting cut gives −2.5 to −11.6. At ε = 0.4 it is only −0.03 to −0.12. The earlier study's stand-in values were between −0.17 and −0.002, so they are not what you get as ε goes to zero.
- **We could write the weakest cut in closed form.** We predicted which cut is weakest and its exact value, and PyPhi matched at all 248 test points. The prediction even included a switch: with two disagreeing voters out of four, the weakest cut changes from one kind to another between ε = 0.05 and ε = 0.25, and it did.

## The software's own answer differs

PyPhi's shortcut analysis (`sia`) stops at the first cut whose score is not positive. At 246 of the 248 disagreeing points it reports a higher score than the true minimum, by 0.0003 to 2.64. For example, with hub 0 and voters 0 0 1 at ε = 0.000001 the true minimum is −11.63 and `sia` reports −8.99. We checked every one of the 60,764 cuts ourselves. We did not study why `sia` stops; another study does.

## What did not hold

Nothing failed this time: all 13 predictions held. The weakest points are that we only tested up to 4 voters, and that when exactly half the voters disagree the computer picks one of two equally good causes by rounding error, so we report results for whichever it picked.

*Every number here comes from `results/run_output.txt` in the study folder. Exact IIT 4.0, PyPhi pinned at `b78d0e342`, built with a stub for one unused library.*
