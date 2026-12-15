# The published link between "statistical togetherness" and integration was real, but one seed made it look too strong

An earlier lab experiment tested whether cheap measures can stand in for exact integrated information (Phi).
One of them, total correlation, which measures how much the parts of a system move together, came out
*negatively* related to Phi: rho = -0.355 across 270 small random networks. We re-ran that experiment on four
more random seeds, and on all five seeds under a second way of cutting the system into parts. We wrote down
seven predictions first. All seven held.

**What held.**

- Same seed, same answer. Seed 1 reproduces the published -0.355 and the published edge-count score exactly.
- The sign never flips. Total correlation is negative against Phi on all five seeds, under both cutting rules,
  and when we score each network by its highest Phi instead of its average.
- Counting connections is still the best way to tell integrated from non-integrated systems. It wins on all five seeds.
- Noise is not the explanation. Split the networks by noise level and the relation is negative in each group.
- Grading does not work. Among networks with Phi above zero, total correlation has no relation to how much Phi
  (+0.038 across 369 networks).

**What changed.** The size. The published -0.355 was the strongest of the five seeds. The others gave -0.185,
-0.224, -0.239 and -0.294. Pooled over all 1,350 networks the figure is -0.26. So "negative" is solid,
but "-0.355" should be read as one draw, and -0.26 is the better number.

**What we did not find out.** Why the relation is negative. Noise level does not explain it. We have not tested
anything that does.

Study and numbers: [`org_frontier/studies/proxy_replication/`](../../org_frontier/studies/proxy_replication/).
