# We tested our own three-party findings on 900 new setups. One held, one didn't.

*On three parties, two patterns looked like laws. We wrote down our predictions and checked them on 600
four-party and 300 five-party setups we had never scored. The "must be connected" rule held without an
exception. The "an XOR rule always saves it" pattern did not.*

## The question

This lab asks whether a coordination setup hangs together as a whole or splits into parts. It answers with
integrated information, Φ, from IIT 4.0, computed exactly with the PyPhi software. Φ above zero means no
cut separates the parts without losing something. It measures structure, not life or awareness.

In [the three-party study](2026-11-28-same-structure-same-verdict.md) we found two patterns across all 4,096
setups. First, a setup never hangs together unless every party depends, directly or through the others, on
every other party. Second, found after the fact: every connected setup with a parity (XOR) rule hung
together. A pattern found after the fact is only a guess. So we tested both on larger setups.

## What we ran

We drew fresh random setups in which each party reads two others through a random yes/no rule: 600 with
four parties and 300 with five, using new random seeds. Before running, we pushed five numeric predictions.
Each setup was scored under the software's two possible tie choices ("some" and "every"). One caveat: we had
looked at the older, different samples' totals before writing the predictions, and said so in the file.

## What we found

- **Connectedness is necessary, again.** 0 of 370 four-party setups and 0 of 213 five-party setups that
  lack a fully connected web of dependence hang together.
- **Parity is not a guarantee.** Among connected setups with a parity rule, 12 of 105 (four parties) and 15
  of 52 (five parties) do not hang together. The three-party pattern fails on larger setups, as we guessed.
- **Parity still helps a lot.** Of connected setups, 93 of 105 with a parity rule hang together at four
  parties (89%) against 74 of 125 without (59%). At five parties it is 37 of 52 (71%) against 16 of 35 (46%).
- **Overall, 167 of the 230 connected four-party setups and 53 of the 87 connected five-party setups hang
  together** (73% and 61%).
- **The tie choice rarely changes the answer:** 5 of the 230 and 1 of the 87 connected setups depend on it.

All five predictions held, including the prediction that the parity pattern would fail.

## What it means

A structural necessity carried over without a single exception; a description of one small family did not.
That is the use of a holdout: it keeps a convenient pattern from being promoted to a law. We have not yet
looked at what the 27 connected parity setups that fall apart have in common.

## Source

- Study: [org_frontier/studies/holdout_connectivity_parity/](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/tree/main/org_frontier/studies/holdout_connectivity_parity)
- Predictions: [hypotheses.md](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/studies/holdout_connectivity_parity/hypotheses.md)
- Results: [FINDINGS.md](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/studies/holdout_connectivity_parity/FINDINGS.md)

Run it: `python3 tools/start.py`, then `python org_frontier/studies/holdout_connectivity_parity/run.py --write`.
The analysis harness is an AI assistant working around IIT 4.0 and PyPhi in the open repo; the numbers are
PyPhi's.
