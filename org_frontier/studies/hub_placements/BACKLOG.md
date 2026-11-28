# Backlog: hub_placements

1. Derive the parity people-side repair from PyPhi's definitions: why min(a, F(m, q)) with a = (1 − q)^m, i.e. which partition is the minimum on each side of q*.
2. Run commit noise at n = 2 and check whether it also gives g(x) (the pair of one person and a hub).
3. Test the conjunctive hub with reading noise above 0.20, where `noise_formula` found the coordinator-side effect φ drops below the formula.
4. Larger parity hubs (n ≥ 8) near q*, to confirm the largest ratios (0.631192 for 6 → 7 was never run).
5. Two kinds of noise at once (people and reading) for the parity hub: does the formula compose?

Status: items 1–5 open as of 2026-11-28.

Note: item 2 refers to the n = 2 cells in results/results.json, where commit noise was not run.

Note: item 3 refers to the conjunctive reading cells at 0.05, 0.10, 0.20 in results/results.json.
