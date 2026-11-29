# Findings: the cut values of each listener isolation

Hypotheses fixed in [hypotheses.md](hypotheses.md) and committed (c71e0617, branch `study/nov28-topo-batch21`) before any isolation partition was read one by one. PyPhi IIT 4.0 (pin `b78d0e342`).
Control passed (m = 2 AND-rule listeners, all-ones whole φ 2.0). The run was done once; nothing was seen before it. As disclosed in the hypotheses, the AND, OR and copy values and the sum rule were visible in earlier tables; XNOR and the three-input OR are new.

## Hypotheses

- H1 (outputs-only isolation has raw, cause and effect value 1.0 for every listener): **SUPPORTED** (7 of 7).
- H2 (inputs-only isolation has raw φ −log2 of the stay-at-1 chance): **SUPPORTED**: AND 2.0, OR 0.415037, XNOR 1.0, OR3 0.192645, copy 1.0.
- H3 (both directions = outputs-only + inputs-only): **SUPPORTED** (7 of 7).
- H4 (one isolation partition of each kind per listener): **SUPPORTED** (7 of 7).

| listener | system | outputs only | inputs only | both |
|---|---|---:|---:|---:|
| E1 AND | Sa | 1.0 | 2.0 | 3.0 |
| E2 OR | Sa | 1.0 | 0.415037 | 1.415037 |
| E3 XNOR | Sa | 1.0 | 1.0 | 2.0 |
| E1 OR3 | Sb | 1.0 | 0.192645 | 1.192645 |
| E2 AND | Sb | 1.0 | 2.0 | 3.0 |
| E3 AND | Sb | 1.0 | 2.0 | 3.0 |
| E4 copy | Sb | 1.0 | 1.0 | 2.0 |

In every case the cause value equals the effect value.

## What this does and does not show

- Each step of the cost derivation is now checked: the output cut costs 1, the input cut costs −log2 of the stay-at-1 chance, and a listener's price is the smaller of the two.
- Only isolations of single listeners, in the all-ones state, with AND-rule platforms.
