# Looking slower or zooming out never made the three hang together better

*We took simple setups where two people reach each other through an app, and asked two questions.
If you only check on them every second or third step, do they still act as one unit? And if the app
is really two machines, does treating those two machines as one party change the answer?*

## The question

A worker and a customer each send the app a yes or no. The app combines them and sends one answer
back. We tried all 64 simple versions of this, once with no errors and once with every signal wrong
10% of the time. We scored each setup for how much it acts as one unit (a score of 0 means it does
not). Then we scored the same setups as if someone only looked every 2 steps, and every 3 steps.

Separately, we built three apps out of two machines each and compared the score of the four-piece
setup with the score after lumping the two machines into one "app".

## What we found

**Every second step, the unit falls apart.** In all 128 runs the 2-step score was 0. The worker and
customer end up talking only to each other's past, and the app only to its own.

**Every third step, most of it comes back.** The 16 setups that score 2.0 every step score 2.0 again
at 3 steps. But the 8 "exactly one of you" setups (score 0.5) do not come back at all. We had
predicted they would; we were wrong.

**Errors pile up.** With 10% errors, the 3-step score is about a third of the 1-step score (0.40 or
0.36 against 1.16).

**Nothing appears only at the slow scale.** No setup that scored 0 at one step scored above 0 at
two or three steps.

**Lumping two machines into one app never raised the score.** When two identical machines both
combine the inputs, the four-piece setup scores 4.0 and the lumped version 2.0. We had predicted
lumping would raise it; it halved it. When one machine takes the worker's input and the other the
customer's, lumping changes nothing (2.0 and 2.0). When each machine just passes a message along, lumping cuts the score from 2.0 to about 1.05.

## What it means

In these setups, being one unit is something you see at the finest grain. Checking in less often or
treating a platform's parts as one block can only keep it, shrink it, or hide it. So an observer who
samples a platform slowly, or treats it as a single black box, can miss integration that is there, but
in these runs never sees integration that is not.

## Limits

Small setups only: 64 three-piece forms and 3 four-piece ones. The slow and lumped versions drop some
correlations between pieces when they are scored. We scored only the whole setup, not its best part.

Study: [`org_frontier/studies/platform_grain/`](../../org_frontier/studies/platform_grain/)
