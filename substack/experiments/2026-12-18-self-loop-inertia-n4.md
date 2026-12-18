# Who Remembers Their Last Move Decides Who Belongs to the System

**Study:** [`org_frontier/studies/self_loop_inertia_stickiness_n4/`](../../org_frontier/studies/self_loop_inertia_stickiness_n4/)  
**Date:** December 18, 2026

In human–algorithm governance, people and institutions carry memory: precedent, procedure, and habit mean a human decision-maker (`H`) or a regulator (`R`) partly repeats its previous decision instead of responding fully to new inputs. Algorithms (`A`) and outcomes (`O`) can carry memory too, but usually on a different time scale. We call this **stickiness**: how much a node's next state copies its own previous state.

We asked, using Integrated Information Theory (IIT 4.0) and PyPhi, whether institutional stickiness pushes humans and regulators out of the integrated system, and whether moderate memory helps or hurts integration. The four nodes sit on a cycle with feedback, and we varied institutional stickiness `s_H` and algorithmic stickiness `s_A` across three coordination rules (`AND`, `XOR`, `MAJ`).

Across **105 unique 4-node networks** and **19,888 exact `pyphi.new_big_phi.sia()` evaluations** (all 3 controls passing), four findings stand out.

---

### 1. A Frozen Bureaucracy Drops Out of the System

When the human and regulator are fully sticky (`s_H = 1.0`) and the algorithm and outcome respond normally (`s_A = 0.0`), `H` and `R` are in the winning complex **0%** of the time under all three rules. The algorithmic–operational pair `{A, O}` wins every positive-Φ state (`AND` 4/4, `XOR` 16/16, `MAJ` 8/8), and 4-node integration is `0.000000` bits. An institution that only repeats itself stops taking part in the joint decision, even though others still read it.

### 2. The Same Thing Happens in Reverse

When instead the algorithm and outcome are frozen (`s_A = 1.0`, `s_H = 0.0`), the human–regulator pair `{H, R}` wins every positive-Φ state under all three rules, and `A` and `O` drop to 0% inclusion. When every node is frozen, no subset has positive Φ at all. **Whichever side stops responding loses its place in the system.**

### 3. Moderate Memory Hurts Integration

We predicted that moderate institutional memory (`s_H = 0.25–0.50`) might stabilize 4-node integration. It does not. With `s_A = 0.0`, average 4-node Φ falls from `s_H = 0.0` to the `s_H = 0.25–0.50` average: `AND` `0.182093 → 0.052086`, `XOR` `0.115111 → 0.071490`, `MAJ` `0.476421 → 0.117676` bits. With sticky institutions and a fast, stateless algorithm, the full 4-node system `{H, A, O, R}` is the unique winner in at most 1 of 16 states.

The rules also ranked differently from what we expected: across the 45-cell grid, mean 4-node Φ ordered `MAJ (0.054514) > AND (0.028989) > XOR (0.023424)` bits.

### 4. PyPhi 4.0 Upstream Audit

The run reproduced **9/10** upstream PyPhi 4.0 defects (pinned `b78d0e342`), including 3,060 negative raw `sia.phi` values (min `-0.675149` bits), 46/704 raw relabeling asymmetries (0 after clamping negatives to zero), 38/48 `maximal_complex()` results that change under node reversal, a 17.17× slowdown from `Network(tpm, cm=None)`, and 641 `StateUnreachableError` pickle round-trips that doubled the error message. All 77 PyPhi source files were unchanged.
