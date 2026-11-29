# Why a third relay doubles φ: cut edges

Fixed before this study's computation (Nov 28, 2026).

## Gap

`relay_control_diagnosis` showed that with three relays the "or" chain (S → B1 → B2 → B3 → P1–P3 → S, mediator quota 1, r = 0) has whole Φ 2.0 in the
all-zero state, while zero, one and two relays give 3.0, 1.0, 1.0 (`delay_quorum`). Its backlog asks why a third relay doubles the value.

## What I did before writing this (disclosure, not blind)

I looked at PyPhi's per-cut values at k = 1 and 2 (all-zero state) and found that, for every one of the 1,061 and 7,896 cuts, φ (cause and effect) equals the
number of cut connections that are real edges of the network (not entries of the cut matrix that are not edges). I then ran the same comparison at k = 3 over all
61,888 cuts: **0 mismatches**; that comparison is therefore already known and not blind. I also computed with a formula only (no TPM evaluation, cut matrices from
PyPhi's partition enumerator) the cut PyPhi would choose: it minimises (real edges cut) / (cut-matrix entries) and, among ties, takes the largest edge count. That
gives 3, 1, 1, 2 at k = 0..3 (the stored values; a fit, not a test) and **2 at k = 4 (36 cut-matrix entries, ratio 1/18)**. No PyPhi call at k = 4 has been made.
The edge table L_e (largest cut-matrix size among cuts that cut exactly e real edges) at k = 0..3: L_1 = 3, 6, 9, 12; L_2 = 6, 10, 16, 26.
So a one-edge cut has ratio 1/(3(k + 1)) and a two-edge cut 2/L_2; the two-edge cut wins when L_2 > 2·L_1, which first happens at k = 3 (26 > 24).

## Model

Exactly `three_relays.run.net_for("OR3", 1, 0.0, (0,)*k)` (the `delay_quorum` chain), all-zero state. Real edges are the network's connectivity matrix.

Controls (a gate; the run stops as written otherwise): the stored `delay_quorum` whole Φ at d = 0, 1, 2 for OR3 r = 0 is 3.0, 1.0, 1.0 to 1e-6.

## Outcomes (threshold 1e-9 unless stated)

- H1 (known, not blind): at k = 1, 2, 3 the PyPhi φ of every cut at the all-zero state equals the number of cut real edges (0 mismatches over 1,061 + 7,896 + 61,888 cuts).
- H2 (a fit, not blind): the formula minimiser gives 3, 1, 1, 2 at k = 0, 1, 2, 3.
- H3 (fresh): PyPhi's full-group φ at the all-zero state for k = 4 (four relays, eight nodes) is 2.0 (to 1e-6).
- H4 (fresh): the cut PyPhi chooses at k = 4 cuts exactly 2 real edges and has 36 cut-matrix entries (normalised φ 1/18).
- H5 (fresh): the edge table has L_1(k) = 3(k + 1) for k = 0..4, and L_2(k) > 2·L_1(k) is false at k = 0, 1, 2 and true at k = 3 and 4.

Only the all-zero state is tested at k = 4; whole Φ over all reachable states is not computed. The result is scored as stated; a refuted outcome is reported as refuted.
