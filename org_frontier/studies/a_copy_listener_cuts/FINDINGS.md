# Findings: which cut decides the value with the A-copying listener

Hypotheses fixed in [hypotheses.md](hypotheses.md) and committed (5de3b644, branch `study/nov28-topo-batch17`) before any all-partition scan. PyPhi IIT 4.0 (pin `b78d0e342`).
Control passed (m = 2 AND-rule listeners, all-ones whole φ 2.0). The main scan was done once, nothing peeked. The post hoc script was written after seeing it and repeats the scan to list the tied partitions.

## Hypotheses

- H1 (full-scan chosen raw φ = 3.0, 1.245112, 4.0, 1.245112): **SUPPORTED**.
- H2 (OR with E4: chosen cut touches no link of E4): **REFUTED as written.** The chosen cut's link list includes E4>E1, E4>E2, E4>E3. Post hoc: of its 21 listed links only 6 are real connections, and all 6 are inputs of E1..E3; none of E4's real links is cut.
- H3 (AND with E4: chosen cut touches a link of E4): **SUPPORTED** (E4's links to P1, P2, P3, A and the other listeners are cut; one of them, E4>P1, is real).
- H4 (more than one partition at the minimum normalized φ): **SUPPORTED**: 7 (AND base), 7 (OR base), 17 (AND with E4), 7 (OR with E4).

| system | partitions | at the minimum | minimum normalized φ | chosen raw φ |
|---|---:|---:|---:|---:|
| AND, E1..E3 | 61888 | 7 | 0.166667 | 3.0 |
| OR, E1..E3 | 61888 | 7 | 0.069173 | 1.245112 |
| AND, E1..E3 + A-copy E4 | 510313 | 17 | 0.142857 | 4.0 |
| OR, E1..E3 + A-copy E4 | 510313 | 7 | 0.059291 | 1.245112 |

## Post hoc (not pre-registered; `post_hoc.py`, run after seeing the main scan)

- The tied partitions are the "isolate a set of listeners" cuts. Base: the 7 non-empty subsets of E1..E3, with raw φ k or k·0.415037 for k listeners. With E4 in the AND system: 17 tied partitions, which include isolating E4 alone (raw 1.0).
  With E4 in the OR system: exactly the 7 subsets of E1..E3; isolating E4 is not among them.
- Cost per cut link: isolating one listener cuts 7 links (the system has 8 nodes). In the AND system each listener, E4 included, has an isolation of raw φ 1.0 at 7 links, so all tie at 1/7 = 0.142857.
  In the OR system E1..E3 each have an isolation of raw φ 0.415037 at 7 links (0.059291 per link-normalized), while E4's cheapest isolation is raw φ 1.0 at 7 links (0.142857), which is worse. Any set containing E4 is therefore above the minimum
  (for example {E1,E2,E3,E4}: 0.080183).
- So the reported value is the sum of the isolation costs of all the listeners that tie at the cheapest cost per link, because PyPhi takes the largest raw φ among tied partitions. In AND all four cost 1.0; in OR three cost 0.415037 and E4 costs 1.0.
- This is read off the tables for one placement and one reader (P1), rests on four systems, and has not been tested ahead of the data.

## What this does and does not show

- It explains the 1.0 and the 0 of the previous study as a tie-family effect in a sample of four systems. It does not yet predict other systems; that is the next test.
- Only the all-ones state; reader P1 only.
