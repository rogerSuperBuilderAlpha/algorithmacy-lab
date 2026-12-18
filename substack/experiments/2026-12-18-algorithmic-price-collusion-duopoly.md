# A shared pricing algorithm only ties two firms together when it tracks price differences

When two competing firms hand pricing to the same third-party algorithm, the worry is that the shared vendor becomes a hub that lets them coordinate without talking to each other. We modeled that setup exactly with Integrated Information Theory (IIT 4.0, via PyPhi) and asked a simple structural question: when does the market form one integrated unit, and who is left out?

## The setup

Four parts, each on or off:

- **F1** and **F2**: the two firms' prices (low or high).
- **P**: the shared pricing algorithm, which reads both firms' prices and recommends a price.
- **C**: the consumer, who stays or leaves.

Two dials:

- **h**, how much the firms delegate pricing to the shared algorithm (hub-and-spoke lock-in).
- **e**, how strongly consumers compare and leave when prices are high, and how strongly firms price to consumer demand (exit elasticity).

The algorithm uses one of three rules: **AND** (recommend high only if both firms are high), **MAJ** (recommend high if at least one firm is high), or **XOR** (signal high when the two prices differ). We ran 75 combinations of the dials and rules, plus 60 runs with different noise levels, for 39,072 exact calculations in total.

For each state we checked every group of two or more parts and recorded which group is the most integrated "complex".

## What we found

**1. Full delegation shuts the consumer out, but it does not always create a cartel.** With full delegation and a consumer who never leaves (h = 1, e = 0), the consumer is in none of the winning complexes. But the three-party group {F1, F2, P} wins outright on every positive state only under XOR (100%). Under AND and MAJ it wins outright on only 16.7% of positive states. There the winners are usually the separate spokes {F1, P} and {F2, P}. A monotone pricing rule lets each firm and the hub form their own loop. A rule that tracks price differences does not close on one firm alone, so all three end up in one complex.

**2. There is no clean delegation threshold.** We expected cartel integration to rise steadily with h and cross 50% at some point. Only XOR crosses 50%. AND and MAJ peak at 33.3% when h = 0.25 and then fall to 16.7% as delegation grows.

**3. Consumer exit brings the consumer back, but it cuts out the algorithm instead of uniting the market.** Raising e from 0 to 1 at full delegation lifts consumer inclusion from 0% to 100% in all three rules. But at e = 1 the winners are two tied pairs, {F1, C} and {F2, C}, and the algorithm is in none of them. The whole market {F1, F2, P, C} and the consumer market {F1, F2, C} win 0% there. Across the whole grid, the four-part market is a winning complex only in four XOR cells, and never on more than 7.7% of positive states.

**4. The rules do not rank as predicted.** We predicted XOR > MAJ > AND for cartel stability. XOR does have the highest share of outright cartel wins, but AND and MAJ tie, and their peak cartel integration (1.5334 bits) is higher than XOR's (0.4386 bits).

**5. Noise weakens integration smoothly.** As noise rises from 0.01 to 0.50, integration falls steadily and reaches zero at 0.50 in every case we checked.

All three checks passed: the consumer really is disconnected when e = 0, swapping the labels of the two firms leaves every positive result unchanged, and everything collapses at maximum noise.

## What this means

In this model, sharing a pricing algorithm does not by itself bind two firms into one coordinated unit. Whether it does depends on how the algorithm combines their prices. And giving consumers more power to compare and leave does not restore a single integrated market. It replaces the hub with separate firm-consumer pairs.

## PyPhi notes

While running these experiments we logged seven PyPhi 4.0 issues, including negative phi values (24.5% of calculations), a slowdown of up to 62x from tiny "ghost" connections, and `maximal_complex()` returning single-node complexes in 34.8% of calls and dropping ties. Details are in the study's `results/pyphi_audit.json`.

Study: [`org_frontier/studies/algorithmic_price_collusion_duopoly_n4/`](../../org_frontier/studies/algorithmic_price_collusion_duopoly_n4/)
