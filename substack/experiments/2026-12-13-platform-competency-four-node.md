# A memory that adds nothing for three parties adds something for four

*Experiment post, 13 December 2026. Study: `org_frontier/studies/platform_competency_four_node/`.*

Last week we gave a worker three skills on a platform: stating intent to the arbiter, reading the arbiter's
verdict, and keeping track of its own past. Keeping track did nothing when the arbiter needed both the worker and
the client to say yes (an AND rule), and it helped when the arbiter reacted to exactly one of them (an XOR rule).
This round asks two questions. Does that still hold when a fourth party joins? And was the "does nothing" result a
property of the particular way we wrote the worker's memory? We measured how much the parties act as one system
(Φ, integrated information) and wrote nine predictions down before running anything.

**Four parties.** We added either a second worker or a second client.

- Under the AND rule, keeping track now helps: Φ rises from 1.219 to 1.424, with a second worker or a second
  client alike. The "does nothing" result from last week does not carry over.
- Under the XOR rule, keeping track still helps: 0.191 to 0.556 with two workers who both keep track, 0.191 to
  0.343 with one worker and two clients.
- We expected a fourth party to lower Φ under AND. It raised it, from 1.155 to 1.219 without memory and to 1.424
  with memory.
- We expected the AND platform to have a tighter core that leaves someone out. It did not: all four parties are in
  it every time. The one case where the core shrinks is XOR with two clients and a worker who keeps track: there the
  worker and arbiter alone (0.503) score higher than all four (0.343).

**Other ways to remember.** On the original three parties we swapped the worker's memory rule.

- "Act if the verdict says so *and* I did last time" (the original): no change under AND, a gain under XOR.
- "Act if the verdict says so *or* I did last time": under AND the platform falls apart, Φ = 0. Under XOR, the same
  gain as the original (0.377 to 0.618).
- "Act if exactly one of the two is true": same as the "or" rule. Φ = 0 under AND, 0.618 under XOR.

So the zero gain was specific to the original memory rule. The other rules do not leave it unchanged; under AND they
destroy it. Under XOR all three rules give exactly the same number.

**What it means.** Whether keeping track helps depends on how many parties there are, on the arbiter's rule, and on
how the memory is wired, all at once. With three parties and an AND arbiter, the useful memory is the one that
waits for the verdict; the looser memories cut the worker off. With four parties, memory helps under both arbiters.

**Limits.** Four nodes at most, one noise level (0.1), the same skills for both workers, and only AND and parity
arbiters. Five of nine predictions held; H1, H5, H6 and H8 were refuted and are reported as such in `FINDINGS.md`.
