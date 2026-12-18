# A triad only holds together where it can arrive

*Experiment post, 13 December 2026. Study: `org_frontier/studies/fixed_point_states/`.*

Earlier runs kept showing the same thing: a three-party system with a go-between (a mediator) acts as one system at only a few
of its eight possible states. We wanted to know which states, and why.

Our guess, written down before running anything: **the system hangs together only at states it would stay in**, the resting
points where, without noise, nothing would change. We tested this on 320 small systems: the mediator combines the two parties'
inputs by any of the 16 possible on/off rules, and the parties either just read the mediator (64 systems, at two noise levels) or read the mediator
and their own past (256 systems). For every system we measured integration (Φ, from integrated information theory) at all eight
states: 3,072 exact calculations.

**The guess was wrong, both ways.** Take the simplest case: a mediator that says yes only when both parties say yes, and two parties
who copy it. It has two resting points, everyone off and everyone on. It hangs together only at everyone on (Φ = 1.155). At everyone
off, Φ is zero. And a mediator that says yes when the parties disagree (XOR) has only one resting point, but it hangs together at four
states, the four where the two parties agree (Φ = 0.377 at each). Seven of our eight predictions failed. The one that held: noise changes
how much a system hangs together, not where.

**What we found instead (after the fact, so still to be tested).** Some states can never come about: no state leads to them.
Across all 3,072 calculations, 1,468 were at such states, and not one hung together. Every state that did hang together is one the system can really be pushed into, and the
calculation picks out a true past for it. Being reachable is not enough, though. States that many different pasts lead to also
tend not to hang together.

**What it means.** Where a triad acts as one is decided by where it comes from, not where it rests. A state that could only be
reached from many different situations tells you little about which one happened, and the system does not hang together there.

**Limits.** Three on/off parties, one mediator, two noise levels. The "only where it can arrive" rule was found after the run, so the
next study tests it in advance on new systems.
