# Being in the core does not give a system more ways to settle down

*We checked every small three-person setup and 400 four-person ones. Whether the go-between is part of the tightly bound center tells you almost nothing about how many different steady patterns the setup can end up in.*

## The question

Take three people who pass yes/no signals to each other in rounds: a worker, a go-between, and a
client. Each round, each person's next signal depends on what the other two just sent. Run it long
enough and it falls into a steady pattern: a state it never leaves, or a short loop it repeats. Some
setups have only one such pattern. Others have two or three, and which one you land in depends on
where you started.

The lab also measures which part of a setup is bound together most tightly, the part that cannot be
split into independent pieces without losing something. We call it the core. An open question on the
lab's list asked: when the go-between is part of that core, does the setup have more steady patterns?
If so, being bound in with a go-between would go hand in hand with outcomes that depend on history.

## What we ran

Every three-person setup where each person reads the other two: 4,096 of them. Plus 400 randomly
drawn four-person setups. For each one we counted the steady patterns and found the core. We wrote
the predictions and the pass mark down and published them before running anything. The pass mark:
setups with the go-between in the core must average at least half a steady pattern more than the
rest, and the gap must hold up when we compare only setups where the go-between listens to the same
number of people.

## What we found

**The prediction failed, at both sizes.**

| | three people | four people |
|---|---:|---:|
| go-between in the core | 1.79 patterns on average | 2.02 |
| go-between not in the core | 1.35 | 1.90 |
| gap | 0.44 | 0.12 |

At three people the gap is real (it is far too consistent to be chance) but smaller than the half
pattern we set as the bar. At four people it is small and could be chance.

**Most of the three-person gap comes from setups with no core at all.** 1,088 of the 4,096 setups have
no tightly bound part anywhere. They average 1.07 steady patterns. The 798 setups that do have a core
but leave the go-between out average 1.73, almost the same as the 1.79 for setups that include the
go-between. Among setups that have any core, whether the go-between is in it shifts the count by only
0.06. (We noticed this split after the run; it was not one of our written predictions.)

## Why it matters

The idea we tested was that a go-between who is bound in with the parties makes outcomes depend more
on history. On these small setups that is not what we found. What goes with more steady patterns is
whether the setup has any bound part at all, not whether the go-between belongs to it.

## Limits

These are small yes/no models on a computer, not real organizations. Four-person results come from a
sample of 400, not every setup. Each person reads everyone else; setups where people ignore some
others were not separated out.

*Study: [`org_frontier/studies/ergodic_core_components/`](../../org_frontier/studies/ergodic_core_components/). Every number above comes from `results/analyze_output.txt` in that folder.*
