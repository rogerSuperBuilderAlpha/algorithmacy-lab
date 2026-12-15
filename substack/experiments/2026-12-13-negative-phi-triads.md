# Negative Φ is a warning about impossible states, not a broken measure

*Study: [`org_frontier/studies/negative_phi_triads`](../../org_frontier/studies/negative_phi_triads/) (FS-31). Every number below comes from `run.py` in that folder.*

Two studies this week reported something odd: PyPhi gave a negative Φ for some states of a three-person setup.
Φ is supposed to measure how much a whole is more than its parts, so a negative value sounds like the whole is
*less* than its parts. We checked where the minus sign comes from.

**Where it comes from.** For each state, PyPhi asks two questions: how well does the whole system pin down
where it came from (the cause side), and where it goes next (the effect side)? It then tries every way of cutting
the system and keeps the cut that loses the least. Φ is the smaller of the two sides. On each side the score is a
weighted log of a ratio: the probability the intact system gives its best-guess state, divided by the probability
the cut system gives it. If the cut system makes that state *more* likely, the log is negative, and PyPhi reports it
as is.

In all 104 negative states in the two earlier studies, and all 140 in a new census of 416 states, the minus sign
came from the cause side. One example: in the platform triad, state (1,1,0), the intact system gives its best
past state a 0.081 chance; after the cut, 0.225. The score is 0.375 × log2(0.081 / 0.225) = −0.552724.

**When it happens.** Every one of those states is a state the setup can never reach without noise: no past
state leads there under the rules. Noise makes them possible but rare. The intact system says "almost nothing
leads here"; the cut system is less sure of that, so it looks less surprised. It is a quirk of scoring states that
should not happen, not a sign that real coordination is pulling apart. It shows up in plain AND and OR setups too,
not just in parity rules.

**Does it change any conclusion?** Using the best state (max Φ) or the core: no. Clamping negatives to zero left
every max, every ranking by max and every core the same. Averaging Φ over all states: yes. For a simple AND triad at
1% noise the average is 0.315285 with negatives kept and 0.712053 with them set to zero. Any result built on
averages should say which rule it used.
