# platform_competency_four_node — findings

Hypotheses: `hypotheses.md` (commit ad27b192, pushed before `run.py` existed; `run.py` pushed in 871cf33d before
the full run). Output: `results/results.json` from
`python -m org_frontier.studies.platform_competency_four_node.run --jobs 2 --write` (full run about 6 s).
Noise 0.1, exact IIT 4.0 Φ (PyPhi `new_big_phi.sia`, pinned commit b78d0e342), Φ = maximum over all states,
nodes outside a subsystem held at the state's values. Controls: **C1 PASS** (triad reproduces 1.155438 / 0.376945 /
1.155438 / 0.618190), **C2 PASS** (under S+I a second worker and a second client give identical Φ).

## Part 2 — Keeping Track memory rules on the triad (A, P, C)

| worker rule | Φ, AND arbiter | K gain, AND | Φ, XOR arbiter | K gain, XOR |
|---|---:|---:|---:|---:|
| S+I, P' = A (no memory) | 1.155438 | — | 0.376945 | — |
| K_AND, P' = A AND P (original) | 1.155438 | 0 | 0.618190 | +0.241245 |
| K_OR, P' = A OR P | 0 | −1.155438 | 0.618190 | +0.241245 |
| K_XOR, P' = A XOR P | 0 | −1.155438 | 0.618190 | +0.241245 |

## Part 1 — four parties (A, P, C, X)

| fourth party | competencies | gate | whole-system Φ | max-Φ state | core (max-Φ subset) | core Φ |
|---|---|---|---:|---|---|---:|
| W2 | S+I | AND | 1.218911 | 1111 | {A,P,C,W2} | 1.218911 |
| W2 | S+I | XOR | 0.190538 | 0000 | {A,P,C,W2} | 0.190538 |
| W2 | S+I+K | AND | 1.423688 | 1111 | {A,P,C,W2} | 1.423688 |
| W2 | S+I+K | XOR | 0.556371 | 0111 | {A,P,C,W2} | 0.556371 |
| C2 | S+I | AND | 1.218911 | 1111 | {A,P,C,C2} | 1.218911 |
| C2 | S+I | XOR | 0.190538 | 0000 | {A,P,C,C2} | 0.190538 |
| C2 | S+I+K | AND | 1.423688 | 1111 | {A,P,C,C2} | 1.423688 |
| C2 | S+I+K | XOR | 0.342593 | 0111 | {A,P} | 0.503140 |

States are written in node order A, P, C, X. K gain at four nodes: AND +0.204777 (both W2 and C2);
XOR +0.365833 (W2) and +0.152055 (C2). Every subset's Φ is in `results/results.json`.

## Verdicts

- **H1 REFUTED.** K's zero gain under AND does not survive at four nodes. With either a second worker or a second
  client, K raises Φ under AND from 1.218911 to 1.423688.
- **H2 SUPPORTED.** K still raises Φ under XOR: 0.190538 → 0.556371 (W2) and → 0.342593 (C2).
- **H3 SUPPORTED.** All eight four-node networks have Φ > 0 (0.190538 to 1.423688).
- **H4 SUPPORTED.** Under XOR with K, two workers who keep track (0.556371) beat one (0.342593). Under AND with K the
  two extensions are equal (1.423688).
- **H5 REFUTED.** A fourth party under AND raises whole-system Φ above the triad's 1.155438 (1.218911 for S+I,
  1.423688 for S+I+K), for both extensions.
- **H6 REFUTED.** Under AND the core is all four nodes in all four networks (we predicted a strict subset). Under XOR
  the core is all four in three networks; with a second client and K the core is the worker–arbiter pair {A,P}
  (0.503140 > 0.342593).
- **H7 SUPPORTED, but as a loss.** Under the AND arbiter the OR and XOR memory rules change Φ, by dropping it from
  1.155438 to 0. The zero gain of the original rule is specific to that rule; the alternatives do not add, they break
  the triad apart.
- **H8 REFUTED.** P' = A XOR P gains under the XOR arbiter (+0.241245) but loses everything under AND (Φ = 0).
- **H9 SUPPORTED.** P' = A OR P gains under the XOR arbiter: 0.618190 > 0.376945.

## Unregistered observations

- Under the XOR arbiter all three memory rules give exactly the same Φ, 0.618190.
- Under S+I (no memory) the XOR arbiter's Φ falls when a fourth party joins (0.376945 → 0.190538), while the AND
  arbiter's rises (1.155438 → 1.218911).
- Four-node S+I+K AND: the pair {A,P} alone reaches 1.373755 (as in #1421), now below the whole system's 1.423688,
  so the client is inside the core again once a fourth party is present.
- In K_OR and K_XOR under AND, PyPhi returns negative Φ in some states (as low as −0.486295); the maximum over states
  is 0, reached in several states. No state raised an exception.

Not tested: five or more parties, mixed competencies across the two workers, memory rules for clients, noise levels
other than 0.1, and three-input gates other than all-on AND and parity XOR.

Disclosure: this box's PyPhi (commit b78d0e342) was installed with a stub `graphillion` (no Python headers to build
it). PyPhi uses graphillion only for relation computations, which this study does not use; the controls reproduce
#1407 to 1e-6. CI installs PyPhi normally.
