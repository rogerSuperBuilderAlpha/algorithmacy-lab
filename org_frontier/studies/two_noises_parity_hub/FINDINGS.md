# The product formula for two noises held exactly below the people-noise crossing and failed above it; two noises always hurt more than either alone

H1, H2 and H3 were refuted and H4 was supported. A product guess (commit-noise factor g(p) times the people-noise value) matched PyPhi's effect, cause and system φ in 35 of 47 cells, all at people-noise rates below the old crossing q* = 1 − 2^(1/m − 1), and missed the 12 cells above it. Commit noise also moved the crossing: three of the eight cells placed on either side of the old crossing chose the other cut. Both noises together gave a smaller system φ than either alone in all 47 cells.

Hypotheses were committed (`hypotheses.md`, first commit on the study branch) before any run, and nothing with both noises was inspected before. Exact IIT 4.0 φ, PyPhi pin `b78d0e342`, parity hub (hub plus m = n − 1 people) at the all-ones state. g(x) = (1 − x)(1 + log2(1 − x)), a = (1 − q)^m, F(m, q) = m · a · (1 + log2(1 − q)). Commit noise p flips the hub's output, people noise q flips each person's copy of the hub.

## Scores

- **H1 REFUTED, 35/47.** Effect φ = g(p) · min(a, F(m, q)). The 12 misses: n = 3 at q = 0.30 (all three p) and q = 0.45 (all three p); n = 4 and n = 5 at q = 0.45 (all three p). In every miss the observed value is higher than predicted. Observed/predicted at q = 0.45 is 1.079914 (p = 0.05), 1.179250 (0.10) and 1.474770 (0.20), the same at n = 3, 4 and 5; at n = 3, q = 0.30 it is 1.030021 for all three p.
- **H2 REFUTED, 35/47.** Cause φ = system φ = g(p) · 2^(2−n) · min(a, F) / (a + q^m): the same 12 cells.
- **H3 REFUTED, 5/8.** Commit noise does not leave the crossing in place. Held: n = 3 at q = 0.262893 (p = 0.10, 0.20), n = 4 at q = 0.340039 (p = 0.10, 0.20), n = 4 at q = 0.400039 (p = 0.10). Missed (chose the lower-q cut where the upper was predicted): n = 3 at q = 0.322893 for p = 0.10 and p = 0.20, and n = 4 at q = 0.400039 for p = 0.20.
- **H4 SUPPORTED, 47/47.** System φ with both noises is strictly smaller than with commit noise alone and strictly smaller than with people noise alone. For example n = 4, p = 0.10, q = 0.20: effect 0.390757, system 0.187864.

Examples where the product held: n = 3, p = 0.10, q = 0.20: effect 0.488446, system 0.359152; n = 4, p = 0.05, q = 0.30: effect 0.301737, system 0.203876; n = 6, p = 0.10, q = 0.10: effect 0.45066, system 0.047699.

Source: [results/results.json](results/results.json).

## Found after the scoring (post-hoc, not pre-registered)

**P1 (descriptive, 47/47):** over the 47 cells of H1 and H2, the product held exactly when q was at or below the old crossing and failed exactly when it was above. Because I had seen the misses before writing this, it is a description of this grid, not a test.

**P2 (a candidate repair, fitted):** after the misses, I evaluated Cut P and Cut H separately (the two cuts named in `which_cut_wins`) in five cells: (n, p, q) = (3, 0.10, 0.30), (3, 0.10, 0.45), (3, 0.20, 0.45), (4, 0.10, 0.45), (3, 0.05, 0.45). In those five cells Cut P's effect value equalled g(p) · a and Cut H's equalled (1 − p) · F(m, q). The candidate is: effect φ = min(g(p) · a, (1 − p) · F(m, q)); cause φ = system φ = 2^(2−n) · that / (a + q^m); crossing at q* = 1 − (2(1 − p))^(1/m) / 2 (which reduces to the old crossing at p = 0). It fits all 55 stored cells (47 grid and 8 crossing cells) to 1.6e-15. That is a fit to cells that suggested it; it has not been tested on new cells. The next study tests it prospectively.

## Limits

Parity hub only, state all-ones, n = 3..6, commit and people noise together, up to p = 0.20 and q = 0.45. The candidate in P2 is a fit, not a derivation.

## Reproduce

```sh
python org_frontier/studies/two_noises_parity_hub/run.py --quick           # CI subset, ~4 s
python org_frontier/studies/two_noises_parity_hub/run.py --write --jobs 4  # full run, ~5 min
python org_frontier/studies/two_noises_parity_hub/run.py --rescore         # re-score stored results
```
