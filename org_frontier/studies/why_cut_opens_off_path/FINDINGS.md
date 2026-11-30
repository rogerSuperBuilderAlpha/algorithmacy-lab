# Why the cut opens an off-path

Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`), r = 0.1, the six published networks from `why_cut_on_lists_hold` (pairs (2,1), (3,1), (3,2) in "and" e = 0.0 and "or" e = 0.5). Hypotheses committed first (`b785f119ee1a582e5ce1c5d87811e28930d06ccf`). Control passed: at (2,1) "and" e = 0.0 state 00001, `sia` recovers the stored whole-group φ −0.16212407515427057 (1e-9) and the published MIP cut string `0000100001000010000111110`; incoming-only φ is 0 (1e-12) at that on-state; at 00000, incoming-only φ recovers the published 0.011352526476231807 (1e-12). The repo's C1 gate passed.

Some L = 0 inputs are not reachable, and PyPhi will not build a subsystem there. Next-state lists were read from one intact subsystem and one incoming-cut subsystem started at the reachable state 00001, with `mechanism_state` set to each of the 16 L = 0 inputs, as pre-registered.

## Scores

- **H1 SUPPORTED.** In all six networks, for every one of the 16 input states with L = 0, each party's P(next = 1) is identical after the incoming-only cut (maximum absolute difference 0 in each "and" network; 1.1102230246251565e-16 in each "or" network, within the 1e-12 identity bound).
- **H2 SUPPORTED.** In all three "and" e = 0.0 networks, for every one of the 16 L = 0 inputs, each of the three parties has P(next = 1) = 0, both intact and after the cut.
- **H3 SUPPORTED.** In all three "and" e = 0.0 networks, after the cut, every L = 0 input puts mass 0 on 01111 and on 11111, and at those two reachable current states the after-the-cut cause mass on previous L = 1 states is exactly 1.0.
- **H4 SUPPORTED.** In all three "or" e = 0.5 networks, after the cut, every reachable L = 1 current state has a positive chance of coming from at least one L = 0 input, and the after-the-cut cause mass on previous L = 1 states is not 1.0 (0 of 48 states have after-the-cut mass 1.0).

The cut does not change what the parties do next. In "and" e = 0.0 they turn off from every off-state, so current states with the parties on still cannot have come from an off-state, even after the cut. In "or" they can stay on from off-states, and after the cut some off-state can also turn the learner on, so every on-state has an off-path.

## Featured numbers

"and" e = 0.0, after-the-cut cause mass on previous L = 1, and the largest after-the-cut chance of the current state coming from any one L = 0 input:

| pair | 01111 mass | 01111 max from off | 11111 mass | 11111 max from off | 00001 mass | 00001 max from off |
|---|---:|---:|---:|---:|---:|---:|
| (2,1) | 1.0 | 0.0 | 1.0 | 0.0 | 0.6666666666666663 | 0.06075 |
| (3,1) | 1.0 | 0.0 | 1.0 | 0.0 | 0.533333333333333 | 0.0624375 |
| (3,2) | 1.0 | 0.0 | 1.0 | 0.0 | 0.8205128205128205 | 0.0624375 |

"or" e = 0.5, over all 16 reachable on-states per pair:

| pair | after-cut mass min | after-cut mass max | max-from-off min | max-from-off max |
|---|---:|---:|---:|---:|
| (2,1) | 0.7999999999999998 | 0.9655172413793104 | 0.00759375 | 0.06075000000000001 |
| (3,1) | 0.6956521739130431 | 0.9911504424778761 | 0.005695312500000001 | 0.0624375 |
| (3,2) | 0.9014084507042252 | 0.9846153846153847 | 0.005695312500000001 | 0.0624375 |

## Post hoc (not scored)

After the incoming-only cut, P(L next = 1) is 0.0625 from every one of the 16 L = 0 inputs, in all six networks. Intact, that chance is 1 only at 11110 and 0 at the other 15. So the cut gives every off-state a 1-in-16 chance of turning the learner on (1 of the 16 settings of S and the parties is the agree setting). That is the off-path the cut opens. It cannot produce 01111 or 11111 in "and", because the parties still turn off from every off-state. In "or" it can, and it can also produce the other on-states that 11110 itself could not produce when the links were intact.

## Limits

Six networks, one error rate (0.1), three vote-count pairs, two setups. Only the incoming-only cut was applied.

```
python org_frontier/studies/why_cut_opens_off_path/run.py --quick
python org_frontier/studies/why_cut_opens_off_path/run.py --write
```

`--quick` is the control cell only (about 5 seconds). The full run is about 8 seconds after the control.
