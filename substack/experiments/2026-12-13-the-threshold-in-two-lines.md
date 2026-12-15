# The threshold that decides the hub's next move now has a two-line formula

*2026-12-13 · study: `org_frontier/studies/theta_bracket/`*

A hub listens to a few voters and decides, and the voters copy the hub. We measure how tightly the setup holds together with one number, Φ (tightness). Last time we found that the hub's next move is yes when its chance of saying yes (with all voters saying no) is above a threshold, but we could only find that threshold by a numerical search. This time we wrote down a formula that traps the threshold between two numbers, and tested it on 10 decision rules and 300 settings that no earlier study had used. 180 of those settings sit as close as one hundred-thousandth to the threshold.

## What we found

- **The threshold is pinned between two formulas.** One uses the rule's share of yes answers and the two noise levels. The lower and upper formulas were never more than 0.0037 apart here, and a second round of the same idea brings them within 0.000024.
- **They decide the hub's next move.** If the hub's chance of yes is above the upper formula, the next move is yes; if below the lower one, it is no. That decided the next move correctly at 298 of the 300 settings. At the other two, which fall inside the tiny gap, the numerical threshold gave the right answer.
- **It held right at the edge.** At 180 settings we set the noise so that the hub's chance of yes lies 0.002, 0.0002 or 0.00001 above or below the threshold. The next move flipped on the predicted side every time, even at 0.00001.
- **The sign of tightness follows from the same numbers.** Tightness is negative exactly when cutting some set of voters would nudge the hub towards its own next move. That was right at all 300 settings: 156 negative and 144 positive.
- **A shortcut was wrong.** Last time we said it is enough to check each voter alone. At 33 settings no single voter pushes the hub that way, but a pair of voters together does, and tightness is negative. The set-of-voters rule was right at all 33.
- **The software's own answer did not always match the true weakest cut.** It did at all 144 positive settings and at 99 of the 156 negative ones. At the other 57 it reported a higher value. We report this but did not study why.

## Why it matters

The next move of the hub, and the sign of tightness, can now be read off two explicit inequalities on the rule's noisy yes-chance, without searching or running the software. We tested three and four voters, one starting state and equally reliable voters; the noise levels here make the threshold bracket especially tight, so the next test is where it is widest.

Numbers, controls and every hypothesis: [`FINDINGS.md`](../../org_frontier/studies/theta_bracket/FINDINGS.md).
