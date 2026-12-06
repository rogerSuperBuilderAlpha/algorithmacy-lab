# Hypotheses (committed before the run): a closed form for the system phi of an all-yes hub, and where the reported cut switches sides

Setting: threshold hub, k = m (every person must be on), present state all-ones, commit noise p, people noise q.
`system_phi_from_links` (PR #1084) found that in the all-yes cells the reported cut removes every link of one family: all person->hub links when q is small, all hub->person links when q is large. Here I turn that into a formula, predict a new grid of 32 all-yes cells (m = 2..5, 4 settings of q for each of 8 (m,p) pairs), and predict exactly where the winner switches.

Derivation (on paper, from the link rule of `cause_effect_link_cuts`; formula only, no PyPhi call): a = (1-q)^m, P = (1-p)a, h = 2^-m(1-2p)+p, D = 2^m h (a + q^m), Lh = log2(2(1-q)), lam = 2^-m(1-2p)+p, Ls = log2((1-p)/lam).
- all hub->person links cut: cause (P/D) m Lh, effect P m Lh.
- all person->hub links cut: cause (P/D) Ls, effect P Ls.
- a cut's phi is the smaller of cause and effect; both families get the same cell count N = m*m (the cut can also remove all m(m-1) person-to-person cells), so the family with the smaller phi has the smaller score.
- system phi = P min(1, 1/D) min(m Lh, Ls). hub->person is reported iff m Lh < Ls, otherwise person->hub. The side that binds is cause iff D > 1, effect iff D < 1.
- switch point: q* = 1 - 2^(Ls/m - 1). Predicted: m=2: 0.070680 (p=.05), 0.244071 (p=.20); m=3: 0.099273, 0.286234; m=4: 0.135393, 0.322629; m=5: 0.175944, 0.351965.
`laws.py` computes everything from these formulas; `predictions.json` holds each cell.

Disclosure: before writing this I ran my own formula against my own enumeration of all system cuts (`system_phi_from_links/posthoc.py`, no PyPhi) for m = 2..5 and the formula and the enumeration agreed. No new PyPhi call has been made for this grid. Cells were chosen as q* -/+ 0.03 plus q = 0.05 and 0.45, so the flanks sit on both sides of every switch point.

Grid: m in {2,3,4,5}, k = m, p in {0.05, 0.20}, q in {0.05, q*-0.03, q*+0.03, 0.45} (32 all-yes cells; 16 predicted hub->person, 16 person->hub; cause binds in 12, effect in 20), plus 3 spare-voter cells (2-of-1, 5-of-3, 5-of-4 at p=.05, q=.10).

- **H1.** System phi from PyPhi equals the closed form within 1e-6 in all 32 all-yes cells.
- **H2.** PyPhi's normalized phi equals phi / m^2 within 1e-9 in all 32 cells (PyPhi counts m^2 cut cells).
- **H3.** The reported cut removes exactly the predicted family (hub->person: all m hub->person links, no person->hub link; person->hub: the reverse), with m^2 cut cells, in 32/32 cells.
- **H4.** The reported cut's cause and effect values equal the predicted ones within 1e-6, and the smaller is cause in exactly the 12 cells with D > 1 and effect in the 20 cells with D < 1, in 32/32 cells.
- **H5.** (Switch point.) For each of the 8 (m,p) pairs, the reported family is person->hub at q* - 0.03 and hub->person at q* + 0.03 (16 checks; these cells are also in H3).
- **H6.** In the 3 spare-voter cells system phi is exactly 0.
- **H7.** PyPhi enumerates 22 distinct cut matrices for 3 nodes and 7896 for 6 nodes, equal as sets to the enumeration of `system_phi_from_links/laws.py`.

Refutation: any cell off by more than the tolerance counts against the hypothesis; the post says so and gives the count.
