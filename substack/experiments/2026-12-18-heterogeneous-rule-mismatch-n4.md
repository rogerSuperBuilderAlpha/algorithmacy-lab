# When Humans and Algorithms Run Different Rules, the Algorithm Takes Over the Core

*Study: [`org_frontier/studies/heterogeneous_rule_mismatch_n4/`](../../org_frontier/studies/heterogeneous_rule_mismatch_n4/)*

Most models of human–AI coordination assume every node in the network updates by the same kind of logic. Real organizations rarely work that way: human reviewers might use consensus or majority rules while an algorithmic ranking or gating layer runs a threshold or parity-like rule.

We tested all 16 combinations of four update rules (`AND`, `OR`, `MAJ`, `XOR`) split between two human nodes `(H1, H2)` and two algorithmic/outcome nodes `(A, O)` on a fixed 4-node recurrent ring-plus-chords network, using exact IIT 4.0 (`13,648` exact `sia()` calls across `67` unique networks, with all controls passing).

## What happened

1. **Matching rules integrate nearly four times more than mismatched rules.** At full coupling (`c = 1.0, eps = 0.05`), the four homogeneous pairs averaged **`0.2546` bits** of full 4-node integration (`Phi_4`), compared to **`0.0668` bits** across the 12 mismatched pairs — a **`3.81x`** drop (`+0.1879` bits, confirming H1). Worst of all were `(AND, OR)` and `(OR, AND)`, where full-system integration collapsed by `94.9%` to `0.0092` bits and human inclusion fell to **`0.0%`**.
2. **Under mismatch, the algorithmic pair captures the winning complex.** Across the 12 mismatched pairs, the higher-fanout algorithmic/outcome pair `{A, O}` belonged to the winning complex in **`56.5%`** of states, compared to **`29.4%`** for the human pair `{H1, H2}` — a **`+27.1` percentage-point** gap (confirming H3). Whenever `{A, O}` ran `XOR` against non-`XOR` humans, algorithmic inclusion jumped to `78.1%–87.5%` while human inclusion stayed at `15.6%–37.5%`.
3. **One surprise: a mismatched `XOR` algorithm can rescue a fragmented `MAJ` group.** Homogeneous `(MAJ, MAJ)` scored **`0.0000` bits** at the 4-node level (every state broke into 2- or 3-node pieces). Swapping only the algorithmic pair to `XOR` — `(MAJ, XOR)` — lifted 4-node integration to **`0.2045` bits**, the second-highest score in the entire 16-pair grid, beating homogeneous `(AND, AND)` and `(OR, OR)` (`0.1821` bits).
4. **Three predictions failed.**
   - `(AND, XOR)` beat `(XOR, AND)` (`0.0509` vs `0.0370` bits), but by only `+0.0139` bits — short of our `+0.05` pre-registered threshold (H2 refuted).
   - Even homogeneous `(XOR, XOR)` won the full 4-node system in only **`50.0%`** of states (8 of 16), below our `75%` bar, though all `12/12` mismatched pairs fragmented below `25%` (H4 refuted).
   - Noise never helped: all seven tested corners — homogeneous and mixed — decayed monotonically to `0.0000` as noise increased from `eps = 0.0` to `0.50` (H5 refuted).

## Upstream PyPhi 4.0 audit

Running the study also reproduced **`9/11`** catalogued PyPhi 4.0 upstream defects (confirming H6), including `770` negative raw `sia.phi` values (down to `-4.1187` bits), `67/704` raw relabeling asymmetries (eliminated by clamping to `max(0, sia.phi)`), `568/568` `StateUnreachableError` pickle message doublings, and `4` subset reachability false positives on states that are reachable in the full `(XOR, XOR)` `eps = 0.0` system. All `0/77` PyPhi source files remained unmodified.
