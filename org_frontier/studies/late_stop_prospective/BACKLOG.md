# Backlog: late_stop_prospective

1. Run the two m = 6 tight-uniform cells (they should read all 61,888 cuts) and a first m = 7 grid (8 nodes, about 500,000 cuts in the list): the lazy generator makes late stops cheap, but a never-stop cell reads the whole list.
2. Derive the late class and the positions (22, 23, 24, 26, 152, 173, 1,063, 1,212): why "k = m - 1 with one person off" lands at 152, 173, 1,063 or 1,212 depending on which person is off. The formula in `cell_rule` fits; there is no derivation.
3. Prove that "tight uniform" is necessary for never stopping (tested now on 1,402 + 750 + 640 + 768 cells in total, never contradicted).
4. Hubs that are not threshold hubs: parity and conjunctive hubs (see `ring_gauge` for the parity networks with state-independent phi).

Status: items 1-4 open as of 2026-11-28 (none started yet).
