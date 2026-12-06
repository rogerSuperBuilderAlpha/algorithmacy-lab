# I worked out the cause formula by hand: right for the people's cuts, wrong for the coordinator's

*Algorithmacy Lab, foundations stream. Study: `org_frontier/studies/cause_cut_repertoire/`.*

For a coordinator that says yes when at least k of m people said yes, I had a formula for the cause side of integrated information (Φ, computed exactly with IIT 4.0 in PyPhi), but I had fitted it to results rather than explaining it. This time I derived it on paper from the rules of the system alone: take every possible past, weight it by how well it explains the present, and compare with what is left when one node's outgoing links are cut. The derivation predicted four more things, so I wrote them down, committed them, and checked 48 new cases in PyPhi.

## What happened

Four of five parts held, and the one I was least sure about was wrong.

- **A person who is on in the past.** Cutting that person's links gives exactly the fitted formula. All 132 such cuts matched. Example: three people needing two, errors 0.05 and 0.10: 0.219624.
- **A person who is off in the past.** My derivation said cutting their links changes nothing, so the cause value is 0. It was exactly 0 in all 60 such cuts.
- **Cutting all the people's links.** The derivation gave a new formula, and it matched in 48 of 48 cases. Example: four people needing three, errors 0.15 and 0.25: 0.171459. This also explains why this cut is cheaper than the formula when more than half of the voter combinations say yes.
- **The past that explains the present** is the coordinator on and the first k people on (48 of 48).
- **Refuted: cutting the coordinator's links.** My derivation predicted values like 0.236706; PyPhi gave 0.603370, and every one of the 48 cases came out higher than predicted (by 1.26 to 4.24 times).

## What I noticed afterwards (fitted, not tested)

After seeing the first miss I found that the coordinator's cut follows a different expression, and that expression fits all 48 cases, including the one I looked at first. It is the same form I had fitted earlier for the all-yes coordinator. I have not derived it, so it counts as a fit.

## Limits

Up to five people, the all-yes present state, six combinations of noise, and only single-node cuts plus the cut of all the people. I do not yet know where my derivation went wrong for the coordinator's cut.
