# What happens to a voting group when one member fails or lies?

*Lab experiment, December 18, 2026. Study: [`org_frontier/studies/consensus_voting_quorum_adversarial_byzantine_n4/`](../../org_frontier/studies/consensus_voting_quorum_adversarial_byzantine_n4/).*

In distributed systems and small boards alike, a classic design uses four voters so the group can survive one bad actor. Three members are honest (`V1, V2, V3`) and one member (`B`) can fail or turn adversarial.

We asked a simple structural question using Integrated Information Theory (IIT 4.0, via PyPhi): when `B` breaks down or attacks the group, does the group cleanly quarantine `B` and hang together as an honest team of three? Or does a lying member stay wired into the group and split it apart?

We tested four ways `B` can misbehave — **freezing at zero**, **babbling at random**, **flipping every vote (contrarian)**, and **telling `V1` one thing while telling `V2` and `V3` the opposite (equivocation)** — across four voting rules: peer 2-of-3 majority, 3-of-4 supermajority, unanimous AND, and 4-way parity (XOR). We wrote down six predictions before running 200 networks (34,496 exact calculations). Five of our six predictions were wrong, and the reason is surprisingly clear.

## Passive failures expel the bad node, but split the honest three into pairs

We expected that when `B` freezes or babbles randomly, the whole four-person group would drop to zero integration and the three honest voters would step up as the new core.

Half of that happened. At full passive failure (`q = 1`), four-node integration dropped to **0.0000** everywhere. But on the three fault-tolerant rules, the honest trio `{V1, V2, V3}` won **0% of the time** (0 out of 8 positive states under freeze, 0 out of 21 under random noise). Instead, the honest voters fractured into **pairs** (`V1-V2`, `V1-V3`, `V2-V3`).

The only rule where the honest trio actually took over as a unified three-person core was **unanimous AND** — and only when `B` babbled randomly (`0.2875` bits). When `B` froze at zero under unanimity, `B` acted as a permanent veto and killed the entire group (`0.0000` bits), confirming our one supported prediction.

## Lying to both sides is far more corrosive than crashing

| Rule (`q = 1.0`, 5% noise) | Freeze at 0 | Random babble | Contrarian flip | Two-faced equivocation |
|---|---:|---:|---:|---:|
| Peer 2-of-3 majority (max subset Φ) | 0.2795 | 0.2795 | 0.7593 | **0.9987** |
| Peer 2-of-3 majority (whole 4-node Φ) | 0.0000 | 0.0000 | 0.0000 | **0.3118** |
| Unanimous AND (max subset Φ) | 0.0000 | 0.2875 | 0.2875 | 0.2089 |
| 4-way Parity XOR (whole 4-node Φ) | 0.0000 | 0.0000 | **0.0579** | **0.0579** |

Active adversaries behaved nothing like passive crashes:

- **The contrarian** (`Contrarian_Flip`) only restored full four-node integration on 4-way parity (an exact 100% V-shaped rebound after hitting zero at `q = 0.5`). On peer majority, the contrarian did not bind all four nodes; instead, it **captured two-person alliances** (`V1-B`, `V2-B`, `V3-B`) on 12 of 14 positive states.
- **The two-faced liar** (`Equivocating_Split`) was the strongest structural disruptor. By sending one vote to `V1` and the opposite vote to `V2` and `V3`, it split the group into two rival factions — the honest pair `{V2, V3}` and the compromised pair `{V1, B}` — while driving peak integration on peer majority to **0.9987 bits**, nearly 30% *higher* than the honest baseline (`0.7722`).

## What we take from it

Quarantining a bad actor is not automatic, even when the math cuts out a crashed member. Under ordinary majority voting, losing one member does not leave a tight triad; it leaves looser pairs. And an active two-faced adversary does not get pushed out of the system — it binds itself to one faction and makes the fractured conflict *more* tightly coupled than honest consensus.
