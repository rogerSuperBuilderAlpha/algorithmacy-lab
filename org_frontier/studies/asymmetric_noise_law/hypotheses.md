# Hypotheses (committed before the grid ran): the closed form still holds when a 0 turning into a 1 is not as likely as the reverse

**Question.** `system_phi_closed_form` gives the whole-network score of a hub that needs all its people, in the all-on state, when each flip (0 to 1, or 1 to 0) has the same chance. `spare_person_cut` (PR #1210) derived why a one-person cut is free, and recovered that same closed form in the two twin cases, still with equal flip chances. This study asks whether both results survive when the two directions have different chances.

**Claim.** Write p10 for the chance the hub stays off when it should fire, and p01 for the chance it fires when it should stay off; q10 and q01 for the same two chances on each person's copy of the hub. A cut of a link replaces that source with a fair coin, *then* the receiver's own channel still applies. So a cut hub->person link makes the chance the person is on equal to q_cut = ((1-q10)+q01)/2, which is 1/2 only when the two people-rates are equal.

From the same link rule as `system_phi_closed_form`, for the all-on state and a hub that needs everyone (k = m):
- a = (1-q10)^m, P = (1-p10) a, r = 2^{-m}, h = r(1-p10)+(1-r)p01, D = 2^m h (a + q01^m),
- Lh = log2((1-q10)/q_cut), Ls = log2((1-p10)/h),
- system phi = P min(1, 1/D) min(m Lh, Ls). The reported family is hub->people iff m Lh < Ls. Cause binds iff D > 1.

When p01 = p10 and q01 = q10 this is exactly the old closed form. The 0/1 swap sends the k = 1 all-off network to this same formula with the four rates flipped. The free-cut rule does not use the rates: system phi is 0 when the one-person cut is free (all-on and k < m, or all-off and k > 1).

**Predictions (from `laws.py`, stored in `predictions.json`, no PyPhi call).** Fresh official settings, eight 4-tuples of (p10, p01, q10, q01), none used in the exploratory probes below:
- two symmetric controls: (0.11, 0.11, 0.13, 0.13) and (0.27, 0.27, 0.19, 0.19);
- commit asymmetric, and flipped: (0.07, 0.24, 0.13, 0.13) and (0.24, 0.07, 0.13, 0.13);
- people asymmetric, and flipped: (0.11, 0.11, 0.08, 0.25) and (0.11, 0.11, 0.25, 0.08);
- both asymmetric, and flipped: (0.07, 0.24, 0.08, 0.25) and (0.24, 0.07, 0.25, 0.08).

For each setting, m = 2, 3, 4, 5: the k = m all-on network, the k = 1 all-off twin, and the k = m-1 all-on zero (96 networks). Smallest predicted twin phi on the grid: 0.1090. Of the 32 all-on twins, 29 are predicted people->hub and 3 hub->people; 22 bind on the cause side and 10 on the effect side (the 32 all-off twins have the same counts after the rate swap).

**Disclosure of what I had seen before writing this.** I ran PyPhi at six 4-tuples that are *not* on this grid: (0.12, 0.12, 0.18, 0.18), (0.08, 0.25, 0.15, 0.15), (0.10, 0.10, 0.05, 0.30), (0.08, 0.22, 0.12, 0.28), (0.05, 0.40, 0.06, 0.35), and the one-way people channel (0.10, 0.10, 0.20, 0.00). Those probes, on m = 2, 3, 4 and (for one setting) m = 5, plus four zero cells at m = 3, first missed when I treated a cut hub->person link as a fair coin *after* the people channel (the symmetric Lh = log2(2(1-q))). They matched, to float precision, once Lh used q_cut as above. The official 4-tuples had not been run.

Systems per cell, PyPhi pinned at b78d0e342: `new_big_phi.sia` of the named network.

Controls (run first; any miss means stop and write no result post):
- **C1** for each of the two symmetric settings, m = 2..5, all-on k = m: system phi equals the old `system_phi_closed_form` law (<= 1e-6). 8 cells.
- **C2** for those same 8 cells, the new formula equals the old law and the observed phi (<= 1e-6). (This is the reduction check.)

Hypotheses (every bar must be met in all cells; a miss is a refutation as written):
- **H1 (all-on closed form).** For every official setting and m = 2..5, in the k = m all-on network: system phi equals the new formula (<= 1e-6), and the reported cut is the predicted family (hub->people iff m Lh < Ls). 32 cells.
- **H2 (all-off twin).** For every official setting and m = 2..5, in the k = 1 all-off network: system phi equals the new formula with the four rates flipped (<= 1e-6), and the reported cut is the family that formula names. 32 cells.
- **H3 (binding).** In those 64 twin cells, the smaller of the reported cut's cause and effect values is cause iff D > 1, and effect iff D < 1 (<= 1e-6 on the two values against P min(1,1/D) times the winning family's length). 64 cells.
- **H4 (free-cut zeros).** For every official setting and m = 2..5, the k = m-1 all-on network has system phi 0 (<= 1e-9). 32 cells. (For m = 2 this is k = 1 all-on, which the free-cut rule says is free.)

Refutation: any bar missed counts as refuted as written. A failed control means I stop. Post-hoc looks are labelled.
