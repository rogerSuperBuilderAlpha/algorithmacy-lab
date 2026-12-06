# The backward-looking zero is a next-state fact

Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`), r = 0.1, the six published networks from `incoming_zero_other_states` (pairs (2,1), (3,1), (3,2) in "and" e = 0.0 and "or" e = 0.5; every reachable state). Hypotheses committed first (`a2ab442add63add35f412a16599feecb9a972b37`). Control passed: at (2,1) "and" e = 0.0 state 00001, `sia` recovers the stored whole-group φ −0.16212407515427057 (1e-9) and the published MIP cut string `0000100001000010000111110`; `evaluate_partition` on the incoming-only cut recovers system φ = 0 (1e-12); and the intact forward cause probability equals the published cause-side forward_at_state 0.7289999999999999 (1e-12). The repo's C1 gate passed.

## Scores

- **H1 REFUTED.** The specified cause state equals the current state at only 12 of the 60 reachable L = 1 states (2 in each of the six networks: 00001 and 11111). In the "and" networks the other two L = 1 states swap: 10001 has specified cause 01111, and 01111 has specified cause 10001. In the "or" networks, 14 of 16 L = 1 states have a specified cause other than the current state (seven point at 00001 and seven at 01111, with 10001 and 11111 each matching themselves).
- **H2 SUPPORTED.** At all 60 reachable L = 1 states, the full next-state (effect) repertoire starting from that state is identical after the incoming-only cut (maximum absolute difference 0).
- **H3 SUPPORTED.** At all 60 reachable L = 1 states, the forward cause probability of the current state is identical after the incoming-only cut (absolute difference 0). This is an entry in the next-state repertoire that H2 already says is unchanged. The further remark in the hypotheses — that this is the number the cause-side GID score uses — holds only when the specified cause state equals the current state (the 12 states where H1 held). When it does not, see the post-hoc note below.
- **H4 REFUTED.** The full 32-slot cause repertoire (the distribution over previous states) is not different at every L = 1 state. It is identical after the cut at 6 of the 60 L = 1 states: 01111 and 11111 in each of the three "and" networks (maximum absolute difference 0). At the other two "and" L = 1 states it differs (featured (2,1) differences 0.22314396887159593 at 00001 and 0.11382674360260914 at 10001). At all 48 "or" L = 1 states it differs (minimum difference 0.00645132743362832, maximum 0.22186956521739165).
- **H5 SUPPORTED.** At all 54 reachable L = 0 states, the full next-state repertoire starting from that state is not identical after the incoming-only cut. In the "and" networks the difference is 0.06075 for (2,1) and 0.062437500000000035 for both (3,1) and (3,2). In the "or" networks the differences range from 0.00646875 to 0.9112500000000002 for (2,1), and from 0.005695312500000001 to 0.6834375000000001 for (3,1) and for (3,2).

The cause-side zero is therefore not "the list of previous-state chances is unchanged," and it is not "PyPhi always starts the backward-looking score from the current state." It is a next-state fact: cutting the links into L does not change anyone's next state when L is already on, so any number read from that next-state list stays the same.

## Featured cell: (2,1) "and" e = 0.0

| current | specified cause | incoming φ | next-state list identical? | P(current \| current) intact / after cut | cause-list difference |
|---|---|---|---|---|---|
| 00001 | 00001 | 0 | yes (diff 0) | 0.7289999999999999 / 0.7289999999999999 | 0.22314396887159593 |
| 10001 | 01111 | 0 | yes (diff 0) | 0.0 / 0.0 | 0.11382674360260914 |
| 01111 | 10001 | 0 | yes (diff 0) | 0.0 / 0.0 | 0 |
| 11111 | 11111 | 0 | yes (diff 0) | 0.999 / 0.999 | 0 |
| 00000 | 00000 | 0.011352526476231807 | no (diff 0.06075) | 0.972 / 0.91125 | 0.0034999999999999754 |
| 10000 | 01110 | 0.012877396281804211 | no (diff 0.06075) | 0.02800000000000001 / 0.02625000000000001 | 0.1215 |

## Post hoc (not scored)

In all 114 reachable states, the cause-side GID number (`cause_forward_at_state` from `evaluate_partition`) equals the forward cause probability of the current state given the specified cause state — that is, the current state's entry in the next-state repertoire that starts from the specified cause state (absolute difference ≤ 1e-12 in all 114). At every one of the 60 L = 1 current states, that specified cause state also has L = 1. Combined with H2, a natural reading is that the next-state list starting from the specified cause is also unchanged by the incoming-only cut, which is why the GID number stays the same even when the specified state is not the current state. We did not pre-register a direct comparison of the full next-state list started from the specified state when it differs from the current state.

## Limits

Six networks, one error rate (0.1), three vote-count pairs, two setups. Only the incoming-only cut was applied.

```
python org_frontier/studies/why_incoming_zero_cause/run.py --quick
python org_frontier/studies/why_incoming_zero_cause/run.py --write
```

`--quick` is the control cell only (about 5 seconds). The full run is about 10 seconds after the control.
