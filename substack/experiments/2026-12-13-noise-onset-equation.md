# When does noise flip the sign? One equation answers it

*Experiment FS-40, algorithmacy-lab, 2026-12-13.*

Earlier studies (#1460, #1472) found that a voting hub whose inputs are misread with probability η gets a negative Φ once η passes a certain point, and
measured that point for 12 rules to five decimals. This study asked whether we could predict that point from the rule alone.

**We can, but my first guess was wrong.** The point where Φ goes negative is where the system's most likely "next step," as IIT picks it, changes
from "the hub stays at no" to "the hub flips to yes." Writing that switch down gives one equation with two numbers from the rule: f, the share of
input patterns that give a yes, and p1(η), the chance the hub reads a yes when every voter actually said no.

The version I pre-registered gave the voters n bits of weight (one each). It missed all 12 measured points, every time too early. The data said the
voters count for 1 bit together, not n: they all copy the hub, so they move as one. With that fix, all 12 predictions land inside the measured
intervals. That fit was found from the same data, so it is not a test by itself. I then predicted a rule nobody had measured, weights (2,2,1,1,1)
with quota 2: 0.376719. A fresh exact PyPhi run put the onset between 0.376709 and 0.376719. The prediction held.

It is not a formula you can write in one line: the equation has to be solved numerically. But it needs no PyPhi run, and it explains why rules that
treat yes and no symmetrically never go negative: for them f = 1/2 and the switch never happens below η = 0.5.

Study: [`org_frontier/studies/onset_closed_form/`](../../org_frontier/studies/onset_closed_form/)
