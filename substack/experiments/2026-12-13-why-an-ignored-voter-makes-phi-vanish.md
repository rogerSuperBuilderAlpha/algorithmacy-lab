# Why an ignored voter makes Φ vanish

*Experiment FS-52, algorithmacy-lab, 2026-12-13.*

In #1489 ten of the voting rules we tried had a voter the rule never looks at, and for those PyPhi gave Φ = 0 at every noise level. This study explains why, and tests the explanation on 28 such rules and 22 rules without an ignored voter.

**The reason is simple.** The hub reads each voter's vote, and each voter copies the hub. A voter the rule ignores does not affect the hub, so nothing leaves that voter: it only listens. A system with a part that only listens is not one connected whole, and IIT gives such a system no integrated information. PyPhi returns zero straight away. That held for all 448 evaluations on dummy rules, and for none of the 44 on rules where every voter counts. At noise exactly 0.5 every voter is ignored in effect, and Φ is 0 for every rule.

**Where my first explanation was wrong.** I also claimed that, even without that shortcut, the best cut would give exactly 0, because cutting the ignored voter off from the rest severs nothing. That cut does give 0. But another cut can give a *negative* number, and the minimum is what counts. With the shortcut switched off, 19 of 22 systems gave 0 and 3 gave a negative value: exactly the value of the same rule with the ignored voter deleted. So the shortcut is what hides those negatives.

**What this means for the onset equation.** It applies to rules where every voter counts, below noise 0.5. Delete the ignored voters from a dummy rule and the equation's onset appears exactly where it predicts (8 of 8 reduced rules, within 0.000005).

Study: [`org_frontier/studies/dummy_voter_reducible/`](../../org_frontier/studies/dummy_voter_reducible/)
