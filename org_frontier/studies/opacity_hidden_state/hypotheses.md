# opacity_hidden_state — pre-registered hypotheses

Written and committed before any script for this study exists.

## Question

Earlier opacity work (probe 24, `probes/probe_opacity.py`) treated opacity as how often a party sees the
other party directly. The memory threads (`threads/memory`, `threads/position_of_memory`) gave the
mediator a self-loop and measured credit share, not Φ. Neither asks what happens when the intermediary
has internal state the parties cannot see. This study gives the intermediary one hidden node and asks two
things: does the hidden state raise or lower the integration of the visible three-party system, and does
the main complex move into the intermediary?

## Family

Nodes W=0 (worker), S=1 (intermediary, visible part), C=2 (counterpart), H=3 (intermediary, hidden part).
Strict star: W' = S, C' = S. The intermediary's visible output S' = t(W, C, H), a 3-input truth table
t in 0..255. Two kinds of hidden state:

- **Memory (M).** H' = S: the hidden node holds the intermediary's previous output.
- **Hidden stage (R).** H' = W AND C: the hidden node is an internal processing step the parties feed
  but cannot see.

A rule t is *transparent* if S' does not depend on H; *opaque* if it does. Transparent rules are the
matched no-hidden-state triads.

## Measures (pyphi, IIT as configured in the repo venv)

For each system and each of the 16 states:

- **Visible Φ.** Φ of the subsystem {W, S, C} with H fixed at its current state as a background
  condition (`pyphi.Subsystem(network, state, (0,1,2))`).
- **Full Φ.** Φ of the major complex of the 4-node network, and which nodes it contains.

Per system, a form-level number is the maximum over states.

## Hypotheses

- **H1 (gate).** For every transparent rule, visible Φ equals the Φ of the 3-node triad
  W' = S, C' = S, S' = t(W, C) computed on its own, at every state, within 1e-6.
- **H2 (opacity lowers what the parties are part of).** Among opaque rules, the median form-level
  visible Φ is lower than the median form-level visible Φ among transparent rules, in both M and R.
- **H3 (the complex moves into the intermediary).** Among opaque rules with a nonzero major complex,
  at least 25% have a major complex that contains H and leaves out at least one party, in M and in R
  separately.
- **H4 (the full system holds more than the parties see).** Among opaque rules, form-level full Φ is
  greater than form-level visible Φ in at least 50% of rules.

Each hypothesis is scored as SUPPORTED or REFUTED with the counts. If the shared box is too loaded to
finish all 512 systems before the stop time, the script runs rules in index order, stops at a fixed
cap, and the cap is reported; hypotheses are then scored on the rules actually run.
