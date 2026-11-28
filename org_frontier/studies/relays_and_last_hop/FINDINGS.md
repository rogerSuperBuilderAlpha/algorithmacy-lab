# Relay noise and last-hop noise compose by multiplication

Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`), full group only, every reachable state. Hypotheses pushed in `45726241` before
computation. Controls passed: p = 0 reproduces `two_relays` and q = p = 0 reproduces `delay_quorum` d = 2.

## Setup

Mediator S reads three parties (misread r), the decision goes S → B1 → B2 → parties. B1, B2 flip with probability q; each party
flips its copy of B2 with probability p. 6 nodes, 64 states (16 reachable when p = 0). 12 cases.

## Whole Φ

| rule, r | q | p = 0 | p = 0.1 | p = 0.2 |
|---|---:|---:|---:|---:|
| OR3, r = 0 | 0.1 | 0.686877 | 0.500734 | 0.351681 |
| OR3, r = 0 | 0.2 | 0.433966 | 0.316361 | 0.222191 |
| OR3, r = 0.1 | 0.1 | 0.500734 | 0.365035 | 0.256376 |
| OR3, r = 0.1 | 0.2 | 0.316361 | 0.230627 | 0.161977 |
| MAJ3, r = 0.1 | 0.1 | 0.021854 | 0.021824 | 0.021518 |
| MAJ3, r = 0.1 | 0.2 | 0.017268 | 0.017244 | 0.017002 |

## Scores

- **H1 SUPPORTED.** OR3 r = 0: the whole-to-p=0 ratio is 0.729000000 at p = 0.1 and 0.512000000 at p = 0.2, i.e. (1 − p)³, in all 4 cells.
- **H2 SUPPORTED.** Same for OR3 r = 0.1 (4 cells).
- **H3 SUPPORTED.** MAJ3: ratio 0.998630137 at p = 0.1 and 0.984615385 at p = 0.2 (= 729/730 and 64/65) for both q.
- **H4 SUPPORTED.** At (q, p) = (0.2, 0.1) vs (0.1, 0.2): 0.316361 < 0.351681; 0.230627 < 0.256376; 0.017244 < 0.021518.
- **H5 SUPPORTED.** OR3 r = 0 at q = p = 0.1 is 0.500733693; OR3 r = 0.1 with p = 0 at q = 0.1 is 0.500734 (same to 1e-6).

## Post-hoc reading (seen after the run, not predicted)

H5's coincidence is a case of one product: three parties each making a copy cost the same factor whether the loss is a
misreading of S (r) or a flip of the last relay (p) when r = p. Two or three equalities do not establish a rule.

## Limits

Two relays, two values each of q and p, r ∈ {0, 0.1}. Only the full group was computed, so nothing here says which unit is
strongest. The CI check covers one state of two cases.
