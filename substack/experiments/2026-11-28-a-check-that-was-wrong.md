# Our three-relay run failed its own check. The check was wrong.

*One of our experiments, a chain of three relays between the voters and the coordinator, stopped itself on its first sanity check. We found out why.*

## What happened

Before the run we wrote down a check: with the relays never flipping anything, the answer should match an earlier study. It did not. For the "or" rule the new run gave 2.0 where the check expected 1.0, and 1.458 where it expected 0.729: exactly twice as much. The "majority" rule matched (0.026981). We had written that the run stops if the check fails, so it **stopped, and the three-relay experiment failed its control**. No predictions were scored. The record stays in the repo.

Two explanations: our code had a factor-of-two mistake, or our check expected the wrong number. We wrote down how we would decide (commit `f790f096`) before testing.

We measure integrated information Φ (IIT 4.0, computed exactly with PyPhi). It says how far a setup fails to split into independent parts. It is not a claim that anything is alive or aware.

## What we found

- The earlier study we compared against only ever ran zero, one and two relays. "Three relays equals 1.0" was a guess extended from those, not a number anyone had computed.
- Our code agrees with that earlier study everywhere it has data: six of six comparisons (for example 1.000000 and 0.729000 at one relay, 0.026981 for the majority rule).
- With the earlier study's own code, three relays give 2.0 for the "or" rule at the all-quiet state, the same as our run.
- Checking every one of the 61,888 ways of cutting the group at that state also finds 2.0, so PyPhi's usual early stop did not inflate it.

One prediction failed: we guessed the number of connections severed by PyPhi's chosen cut would equal Φ (1, 1 and 2). It severs 6, 9 and 26.

## What it means

The check was wrong, not the code: the 2.0 is what these models give at three relays. We have not explained why a third relay doubles the value. We also did not re-score the failed run, and we are not re-running it: its log printed every case, so new predictions for it could no longer be made blind. A study that depends on its code, with two different relay flip chances, stays on hold. This is about these models, not about real organisations.

## Limits

One state (all quiet), the "or" rule at zero error, for the three-relay check; the 1.458 value was not recomputed.

## The code

- Diagnosis: [org_frontier/studies/relay_control_diagnosis/](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/tree/main/org_frontier/studies/relay_control_diagnosis)
- Predictions and decision rule: [hypotheses.md](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/studies/relay_control_diagnosis/hypotheses.md)
- The stopped run: [org_frontier/studies/three_relays/](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/tree/main/org_frontier/studies/three_relays), with `FAILED_CONTROL.md`

Run it: `python3 tools/start.py`, then `python org_frontier/studies/relay_control_diagnosis/run.py --write`.
The analysis harness is an AI assistant working around IIT 4.0 and PyPhi in the open repo; the numbers
are PyPhi's.
