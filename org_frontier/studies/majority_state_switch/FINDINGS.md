# majority_state_switch — findings

Exact IIT 4.0 Φ, PyPhi pin `b78d0e342`. Hypotheses committed first (`f9bf357c`). Results:
`results/run_output.txt`, `results/results.json`. The scored run was the first run.

**Scores: H2 supported; H1 and H3 refuted.** C1 passed (all eight Φ values match #1372 REF).

Five-party majority (quota 3), shared mistake block k = 3, state 000000. States are written hub first (S, P1, ...).

| η | ρ | Φ | cause state | II_c | effect state | II_e |
|---:|---:|---:|---|---:|---|---:|
| 0.1 | 0.00 | 0.001770 | 000000 | 0.123161 | 000000 | 1.970584 |
| 0.1 | 0.50 | −0.011894 | **010000** | 0.116949 | 000000 | 1.815295 |
| 0.1 | 0.75 | −0.031564 | **010000** | 0.117979 | 000000 | 1.738838 |
| 0.1 | 1.00 | −0.050925 | **010000** | 0.119011 | 000000 | 1.663197 |
| 0.2 | 0.00 | 0.004260 | 000000 | 0.112692 | 000000 | 1.803067 |
| 0.2 | 0.50 | −0.001384 | **010000** | 0.098426 | 000000 | 1.568578 |
| 0.2 | 0.75 | −0.034810 | **010000** | 0.100770 | 000000 | 1.454428 |
| 0.2 | 1.00 | −0.067251 | **010000** | 0.103128 | 000000 | 1.342458 |

- **H1 REFUTED.** In all six negative cases the specified effect state stays 000000.
- **H2 SUPPORTED.** In both positive cases (ρ = 0), cause and effect states are 000000.
- **H3 REFUTED.** In all six negative cases the specified cause state switches to 010000 (P1 on).

## What this means

- The OR-hub mechanism from #1384 does not carry over. There, the effect state switched and the
  effect side went negative. Here the effect state does not switch.
- This fits #1368. That study found the negative Φ in this family is the effect φ, with the effect
  state 000000 made more likely by the cut {P1} | rest than by the intact system. The cause φ there
  stayed ≥ 0.
- The cause-state switch to "P1 on" lines up exactly with the sign of Φ in all eight cases, and P1 is
  the party in that cut. Whether the switch plays any causal part was not tested. On #1368's numbers
  the cause side is not the side that goes negative.
- So there are two different routes to a negative whole Φ on this pin: a switch of the specified
  effect state (OR hubs, #1384), and a cut that makes an unchanged effect state more likely
  (shared-block majority, #1368).

## Limits

One model family, eight cases, state 000000 only. The cause-side switch is reported, not explained.
