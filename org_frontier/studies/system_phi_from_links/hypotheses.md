# Hypotheses (committed before the run): system phi and the reported cut, from the link values alone

Setting: the threshold hub (hub = node 0, m people copy it, hub on iff at least k people on), present state all-ones, commit noise p on the hub, people noise q on each copy.
The last study (`cause_effect_link_cuts`) gave the cause and effect value of every set of links. PyPhi's system phi is a different thing: it tries every system cut, scores each, and reports the best one. Here I predict that whole answer from the link values, without calling PyPhi.

What PyPhi does (read from its source, no run): the system cuts are set partitions of the n = m+1 nodes into two or more parts; each part is cut 'in' (all links from outside into it), 'out' (all links from it to outside) or 'both'. The cut matrix counts every cut cell, including people-to-people cells that carry no real link. A cut's phi is the smaller of its cause and effect values; its score is phi divided by the number of cut cells N. PyPhi reports the cut with the smallest score, ties going to the larger phi; system phi is that cut's phi.

Prediction rule (`laws.py`): for each distinct cut matrix, take the real links it cuts (hub->j and j->hub), get the cause and effect value from the link rule of the last study, phi = min of the two, score = phi / N. The reported cut is the smallest score, ties to the larger phi (ties within 1e-9). `predictions.json` holds, for every cell, system phi, the score, N, the whole tied set of cut matrices, and the cause and effect values of the winner.

Disclosure: nothing here was peeked at in PyPhi. The only exploration was running my own formula over all cuts to write predictions.json; it showed that in the 16 cells with k < m some cut has value 0 (so system phi is 0) and in the 8 all-yes cells (k = m) system phi is positive.

Grid: rules (m, k) = 3-of-1, 3-of-2, 3-of-3, 4-of-2, 4-of-3, 4-of-4; p in {0.07, 0.20}; q in {0.10, 0.35}: 24 cells (16 with k < m, 8 with k = m).

- **H1.** System phi from PyPhi's full analysis equals the prediction within 1e-6 in all 24 cells: exactly 0 in the 16 cells with k < m, and positive in the 8 all-yes cells. Predicted values: 3-of-3 (p, q) = (.07,.10) 1.562753, (.07,.35) 0.096672, (.20,.10) 0.559439, (.20,.35) 0.083159; 4-of-4: 1.366517, 0.251348, 0.368801, 0.216213.
- **H2.** PyPhi's normalized phi (its smallest score) equals the predicted score within 1e-9 in all 24 cells, e.g. 0.173639 for 3-of-3 at (.07,.10) and 0.015709 for 4-of-4 at (.07,.35).
- **H3.** The cut PyPhi reports is one of the predicted tied cuts (same cut matrix) in all 24 cells. Where PyPhi returns no cut because system phi is 0, that cell is counted as not testable and reported as such.
- **H4.** In the 8 all-yes cells, the cause and effect values of the reported cut equal the predicted ones within 1e-6, and the smaller of the two is the binding one: cause at q = 0.10 (3-of-3 and 4-of-4, both p), effect at q = 0.35.
- **H5.** (Which links.) In the 8 all-yes cells the reported cut cuts only the people->hub links, all of them, when q = 0.10 (so 3 or 4 real links, N = 9 or 16); at q = 0.35 it cuts only hub->j links: one link (N = 3) for 3-of-3 and all four (N = 16) for 4-of-4.
- **H6.** The set of distinct cut matrices PyPhi enumerates equals the one in `laws.py`: 150 for n = 4 and 1061 for n = 5, set-equal.
- **H7.** (Ties.) Where the predicted tie set has more than one cut (3-of-3 at q = 0.35, 3 cuts; the 16 zero-phi cells), the reported cut is the first of them in PyPhi's own generation order.

Refutation: any cell off by more than the tolerance counts against the hypothesis; the post says so and gives the count.
