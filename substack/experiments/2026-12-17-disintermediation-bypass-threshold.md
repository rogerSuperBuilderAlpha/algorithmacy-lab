# When a direct channel kicks the platform out of the core

*Earlier work in the lab showed that a one-way side channel between two people entrenches a platform, while a two-way direct channel weakens it. Here we turned that direct channel from an on/off switch into a dial from 0% to 100% and tracked the exact point where the people's direct link overtakes the platform as the tightest unit.*

## The question

Start with a platform sitting between two people (`n = 3`: Worker, Platform, Client) or three people (`n = 4`: three peers plus Platform). At `γ = 0`, people only read the platform. As we turn `γ` up toward `1.0`, people shift smoothly from following the platform to following each other directly (with a small 1% error rate on every signal).

We tested five platform rules — unanimous (`AND`), inclusive (`OR`), asymmetric veto (`ASYM`), odd parity (`XOR`), and even parity (`XNOR`) — and asked three things:

1. At what exact bypass share `γ*` does the direct peer group overtake the platform and push it out of the tightest unit?
2. Do weak parity platforms lose their hold much earlier than strong unanimous platforms?
3. Does whole-group tightness keep rising as we add the direct channel, or does the platform get pushed out while the whole group is already falling apart?

## What we found

**Every platform gets pushed out cleanly, and one-way bypass never does it.** Under a two-way direct channel, all 10 setups (5 rules × 2 group sizes) hit a single clean cutoff `γ*` where the platform leaves the tightest unit and never comes back. Under a one-way control where only the client reads the worker, the platform is never pushed out (`0/5` rules) — in fact, for an `XOR` platform, one-way bypass multiplies whole-group tightness nearly fourfold (`0.4878 → 1.9125`).

**Adding a third peer raises the cutoff across the board.** With two peers (`n = 3`), every rule crosses in a tight band just above 50% bypass — between `γ = 0.514` (`ASYM`), `0.534` (`XOR/XNOR`), and `0.552` (`AND/OR`), all landing at `γ* = 0.6` on our `0.1` grid. With three peers (`n = 4`), splitting each person's direct channel across two other peers dilutes each link and pushes the cutoff up to `γ* = 0.7` (`ASYM`, `XNOR`) or `γ* = 0.8` (`AND`, `OR`, `XOR`).

**Three predictions failed — and each revealed a mechanism:**

- **Parity platforms don't fold early.** Even though `XOR` starts nearly four times weaker than `AND` at `n = 3` (`0.4878` vs `1.8988`), a moderate direct channel (`γ = 0.4`) more than doubles its whole-group tightness to `1.0518`. At `n = 4`, `XOR` surges **5.6×** (`0.2439 → 1.3624` at `γ = 0.6`) before collapsing at `γ = 0.7`. Moderate peer contact temporarily strengthens parity mediation before replacing it.
- **Pairs beat the full three-peer group at `n = 4`.** We predicted that at 100% bypass (`γ = 1.0`), all three peers together (`{P1, P2, P3}`) would form the tightest unit. Instead, in all 5 rules, **two-person pairs** beat the three-person group (`0.5115` vs `0.4627` for `AND/OR`, and `0.8041` on `{P1, P2}` for `ASYM`).
- **Passive platform watching still shapes the peer group after total bypass.** At `γ = 1.0`, the platform has zero outgoing effect on the peers, yet `{P1, P2}` scores `0.8041` under `ASYM` versus `0.5115` under `AND`. Because the platform still passively reads the peers, its current state acts as a background context in IIT 4.0 that sharpens what the peer pair's state tells you about the previous step.

**The platform gets pushed out before the whole group collapses.** Whole-group tightness never rises monotonically to `γ = 1.0` (where it falls to `0`), and in 9 of 10 setups the platform is already expelled from the tightest unit while the full group still has positive tightness (`whole_phi(γ*) > 0`).

## Why it matters

Disintermediation is not a cliff at 1% bypass and not a smooth free lunch. A platform can survive up to half of all coordination moving off-platform — and with three peers, up to 60–70% — partly because partial peer contact can temporarily strengthen the whole system, and partly because smaller platform-party sub-groups shield the platform before the peers finally take over. Even after nobody listens to the platform anymore, a platform that keeps watching still leaves a measurable imprint on which peer pair binds tightest.

## Limits

These are exact IIT-4.0 calculations on small 3- and 4-node Boolean systems with linear substitution bypass (`(1 - γ) platform + γ peer`) and 1% bit-flip noise. Real platforms combine substitution with additive features, unequal peer weights, and larger networks. Full code, pre-registered hypotheses, and results live in [`org_frontier/studies/disintermediation_bypass_threshold/`](../../org_frontier/studies/disintermediation_bypass_threshold/).
