# Hypotheses: odd_counts_three_nodes (written before any run of run.py)

Question. In `flag_beyond_family`, 9 of 200 random 3-node networks had a default verdict that depends on how the nodes are numbered. Counting how many of the 6 renamings bind, those 9
gave 2, 3, 3, 3, 3, 3, 4, 4, 4: six of nine odd (3 of 6). Why odd? Reading to test: PyPhi's default takes the lowest-numbered tied cause state, and comparing two 3-bit states
numerically looks first at the highest-numbered bit where they differ. So after a renaming p (node m becomes position p[m]), the pick between two tied states that differ in exactly
two nodes {a, b} depends only on whether a is numbered before b (a 3-versus-3 split of the 6 renamings), and the pick between two states that differ in all three nodes depends only on which
node gets the highest position (three classes of 2 renamings). If so, a verdict pattern over the 6 renamings is made of those classes, and a 3-of-6 count means a single "order of two nodes" rule.

Definitions. For a network and renaming p (node m -> position p[m]), `binds(p)` = default Φ (lowest-index tie pick, from one tie table via
`numbering.default_phi_under`) > 1e-9. k = number of the 6 renamings that bind; a network is numbering-sensitive if 0 < k < 6. The top node of p is the m with p[m] = 2.
Pattern "pair": there is an ordered pair (a, b) of nodes with binds(p) = [p[a] < p[b]] for all 6 renamings. Pattern "top": there is a node c with binds(p) = [top(p) = c] or
binds(p) = [top(p) != c] for all 6. Otherwise "other". (Pair patterns have k = 3, top patterns have k = 2 or 4, so any k = 1 or 5 network is "other".)

Networks. 1,000 random 3-node networks (each node a random 8-entry truth table over the three nodes), generated with the `flag_beyond_family` generator and seed 6101 (new networks, not
those of flag_beyond_family). Networks with effect-side ties are set aside (the one-run model does not apply).

Disclosure of earlier peeks. I know k for the nine renaming-sensitive random 3-node networks of flag_beyond_family (2, 3, 3, 3, 3, 3, 4, 4, 4); the reading above was formed after seeing
those, so this study uses a fresh seed. I have not computed patterns (pair/top) on any network. Runs are chunked and cached in /workspace/gaps-notes/oc_cache (execution detail).

H1. Every numbering-sensitive network has k in {2, 3, 4}.
H2. At least half of the numbering-sensitive networks have k = 3.
H3. Every sensitive network with k = 3 has pattern "pair" (100%).
H4. At least 90% of the sensitive networks with k = 2 or 4 have pattern "top".
H5. The number of sensitive networks among the 1,000 is between 25 and 70 inclusive (base rate 9 of 200).
H6. No network has effect-side ties.
H7. The mean time of one tie table (summed per-network seconds over 1,000) is under 5 seconds.

Scoring rule: a prediction either holds or is reported refuted; ranges inclusive; anything beyond these is post hoc.
