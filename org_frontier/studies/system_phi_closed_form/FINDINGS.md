# Findings: a closed form for the system phi of an all-yes hub, and the switch point

Pinned PyPhi b78d0e342. 35 cells: 32 all-yes (m = 2..5, k = m, p in {0.05, 0.20}, four q each) and 3 spare-voter cells. PyPhi's own `sia` was run on each; predictions (`predictions.json`, commit 8f0be72e) came from the closed form in `laws.py`, with no PyPhi call.

## All seven hypotheses held
| | Held |
|---|---|
| H1 system phi = P min(1,1/D) min(m Lh, Ls), within 1e-6 | 32/32 (largest difference 1.1e-15) |
| H2 normalized phi = phi / m^2, within 1e-9 | 32/32 (1.1e-16) |
| H3 reported cut removes exactly the predicted family, m^2 cells | 32/32 |
| H4 cause and effect values of the winner; cause binds iff D > 1 | 32/32 (5.3e-15); cause binds in 12 cells, effect in 20 |
| H5 switch point q*: person->hub at q*-0.03, hub->person at q*+0.03 | 16/16 |
| H6 spare-voter cells have system phi exactly 0 | 3/3 |
| H7 PyPhi's cut list: 22 matrices for 3 nodes, 7896 for 6 nodes, set-equal | 2/2 |

## The result
- System phi of an all-yes hub = P x min(1, 1/D) x min(m log2(2(1-q)), log2((1-p)/(2^-m (1-2p) + p))), with a = (1-q)^m, P = (1-p)a, D = 2^m h (a + q^m), h = 2^-m(1-2p)+p.
- Switch point (hub->person above it, person->hub below it): q* = 1 - 2^(Ls/m - 1): 0.070680 / 0.244071 (m=2, p=.05/.20), 0.099273 / 0.286234 (m=3), 0.135393 / 0.322629 (m=4), 0.175944 / 0.351965 (m=5). It rises with p and with m.
- The side that binds flips at D = 1, which is a different point than the family switch: for example 2-of-2 at p=.05, q=.0407 cause binds (1.541835 vs effect 1.5636) and at q=.05 effect binds (1.533412 vs cause 1.5403) while the family stays person->hub.
- Examples: 2-of-2, p=.05, q=.45: 0.07903; 5-of-5, p=.20: 0.213796 (q=.05), 0.208752 (q=.322), 0.110222 (q=.382), 0.027681 (q=.45).

## Limits
Threshold hub with k = m only; the closed form for k < m is just "zero". Disclosure: `--quick` was run once on 2 cells (3-of-3 at p=.05, q=.0693, and 2-of-1 at p=.05, q=.10), both matched. Full run: under a minute. The 22 and 7896 cut counts were obtained from my own enumeration before the run.
