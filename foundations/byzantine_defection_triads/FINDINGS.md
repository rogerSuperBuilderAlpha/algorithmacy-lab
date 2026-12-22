# Findings: Byzantine Defection & Contrarian Gaming of Algorithmic Mediators (IIT 4.0 2026)

- **PyPhi commit:** `929093f0d152741ae2c10ad6af809eaf34753a51` (`wmayner/pyphi` `main`); **Formalism:** `IIT_4_0_2026`; $\epsilon = 0.05$.
- **Triads** (0=W, 1=S, 2=C): `oracy_ring` (`W'=C, S'=W, C'=S`), `literacy_moderator` (`W'=C&S, S'=S, C'=W&S`), and mediator triads `W'=S, C'=S` with `S'=W&C` (AND), `S'=W|C` (OR), `S'=MAJ(W,S,C)` (MAJ), `S'=W^C` (XOR), `S'=W&~C`, `S'=~(W&C)` (NAND).
- **Defection model:** a defecting human X follows $P(X'=1|x) = (1-\beta_X)P_{\rm coop}(X'=1|x) + \beta_X(1-P_{\rm coop}(X'=1|x))$, where $P_{\rm coop}$ is its deterministic cooperative rule; $\beta=0.5$ ignores inputs (output 0.5), $\beta=1$ is fully contrarian. Channel noise $\epsilon$ is applied on top. The `cm` is the exact minimal dependency matrix inferred from the TPM (at $\beta=0.5$, `S->C` is cut).
- **TRUE_MACRO:** strict = maximal macro complex has a multi-node unit and $\varphi_{\rm macro} > \varphi_{\rm micro}$; tie-inclusive additionally counts `TIED_UNRESOLVED` states whose best macro candidate is a multi-node unit above micro (wave109 convention).
- **Actual shares:** $\alpha$ of each causal link split equally among the nodes in its mechanism.

## Part 1: Single-human defection ($\beta_C$, W cooperative)

| Triad | beta | E_pi[phi_s] | E_pi[Phi] | E_pi[D] | E_pi[R] | E_pi[phi_macro] | TM strict | TM tie-incl | Dom. partition | cm edges | W/S/C % |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|---|
| `oracy_ring` | 0.00 | 0.22200 | 3.2989 | 3.00 | 1.50 | 0.23627 | 37.5% | 37.5% | `W+S+C` | 3 | 33.3/33.3/33.3 |
| `oracy_ring` | 0.25 | 0.35075 | 1.9485 | 3.00 | 1.50 | 0.36457 | 75.0% | 75.0% | `W+S+C` | 3 | — |
| `oracy_ring` | 0.50 | 0.00000 | 0.8797 | 1.00 | 0.00 | 0.00000 | 0.0% | 0.0% | `none` | 2 | 50.0/25.0/25.0 |
| `oracy_ring` | 0.75 | 0.35075 | 1.9485 | 3.00 | 1.50 | 0.35075 | 0.0% | 0.0% | `none` | 3 | — |
| `oracy_ring` | 1.00 | 0.22200 | 3.2989 | 3.00 | 1.50 | 0.25218 | 75.0% | 75.0% | `W+S+C` | 3 | 33.3/33.3/33.3 |
| `literacy_moderator` | 0.00 | 0.00000 | 4.5863 | 3.34 | 8.99 | 0.11100 | 0.0% | 0.0% | `none` | 5 | 24.7/50.5/24.7 |
| `literacy_moderator` | 0.25 | 0.00000 | 3.6931 | 3.38 | 10.87 | 0.21174 | 15.0% | 15.0% | `W+C` | 5 | — |
| `literacy_moderator` | 0.50 | 0.00000 | 1.5395 | 1.00 | 1.00 | 0.07400 | 0.0% | 0.0% | `none` | 3 | 21.9/64.1/14.0 |
| `literacy_moderator` | 0.75 | 0.00000 | 2.2455 | 2.71 | 3.40 | 0.20555 | 13.3% | 13.3% | `W+C` | 5 | — |
| `literacy_moderator` | 1.00 | 0.00000 | 2.6123 | 2.71 | 3.42 | 0.11100 | 0.0% | 0.0% | `none` | 5 | 26.4/49.9/23.7 |
| `AND` | 0.00 | 0.01482 | 4.1230 | 3.15 | 4.81 | 0.04981 | 16.4% | 34.5% | `W+S+C` | 4 | 27.4/45.3/27.4 |
| `AND` | 0.25 | 0.00462 | 2.4054 | 2.75 | 3.82 | 0.09823 | 38.8% | 38.8% | `W+S|C` | 4 | — |
| `AND` | 0.50 | 0.00000 | 1.3009 | 1.92 | 1.92 | 0.07387 | 36.9% | 36.9% | `W+S` | 3 | 43.5/46.3/10.2 |
| `AND` | 0.75 | 0.00000 | 1.1998 | 2.00 | 1.92 | 0.15182 | 74.7% | 74.7% | `W+S|C` | 4 | — |
| `AND` | 1.00 | 0.00000 | 1.2330 | 2.00 | 1.87 | 0.22889 | 95.2% | 95.2% | `W+S|C` | 4 | 28.3/48.7/23.0 |
| `OR` | 0.00 | 0.01482 | 4.0526 | 3.06 | 4.71 | 0.04981 | 16.4% | 34.5% | `W+S+C` | 4 | 27.4/45.3/27.4 |
| `OR` | 0.25 | 0.00462 | 2.4054 | 2.75 | 3.82 | 0.09823 | 38.8% | 38.8% | `W+S|C` | 4 | — |
| `OR` | 0.50 | 0.00000 | 1.3009 | 1.92 | 1.92 | 0.07387 | 36.9% | 36.9% | `W+S` | 3 | 43.5/46.3/10.2 |
| `OR` | 0.75 | 0.00000 | 1.0853 | 2.00 | 1.02 | 0.15182 | 74.7% | 74.7% | `W+S|C` | 4 | — |
| `OR` | 1.00 | 0.00000 | 1.1200 | 2.00 | 0.96 | 0.22889 | 95.2% | 95.2% | `W+S|C` | 4 | 28.3/48.7/23.0 |
| `MAJ` | 0.00 | 0.05550 | 13.6016 | 5.21 | 43.93 | 0.08637 | 9.5% | 9.5% | `S+C|W` | 5 | 25.4/49.2/25.4 |
| `MAJ` | 0.25 | 0.03455 | 13.6856 | 4.72 | 39.25 | 0.11931 | 34.7% | 34.7% | `W+S` | 5 | — |
| `MAJ` | 0.50 | 0.00000 | 2.9896 | 2.68 | 6.04 | 0.16746 | 50.0% | 50.0% | `W+S` | 4 | 35.2/54.3/10.5 |
| `MAJ` | 0.75 | 0.00000 | 2.8923 | 2.86 | 6.28 | 0.25340 | 76.2% | 76.2% | `W+S` | 5 | — |
| `MAJ` | 1.00 | 0.00000 | 2.5475 | 2.87 | 5.79 | 0.31756 | 95.2% | 95.2% | `W+S` | 5 | 26.1/55.8/18.1 |
| `XOR` | 0.00 | 0.20091 | 2.3227 | 1.91 | 1.78 | 0.35172 | 90.5% | 90.5% | `W+S+C` | 4 | 25.3/49.4/25.3 |
| `XOR` | 0.25 | 0.30295 | 1.4050 | 1.70 | 1.47 | 0.30295 | 0.0% | 0.0% | `none` | 4 | — |
| `XOR` | 0.50 | 0.00000 | 0.6598 | 1.00 | 1.00 | 0.00000 | 0.0% | 0.0% | `none` | 3 | 37.5/50.0/12.5 |
| `XOR` | 0.75 | 0.20669 | 1.3157 | 1.70 | 1.27 | 0.20669 | 0.0% | 0.0% | `none` | 4 | — |
| `XOR` | 1.00 | 0.17369 | 2.2866 | 1.91 | 1.70 | 0.19937 | 67.5% | 67.5% | `W+S+C` | 4 | 25.3/49.4/25.3 |
| `W_AND_NOT_C` | 0.00 | 0.00000 | 1.2330 | 2.00 | 1.87 | 0.22842 | 95.2% | 95.2% | `W+S|C` | 4 | 28.3/48.7/23.0 |
| `W_AND_NOT_C` | 0.25 | 0.00000 | 1.1998 | 2.00 | 1.92 | 0.15182 | 74.7% | 74.7% | `W+S|C` | 4 | — |
| `W_AND_NOT_C` | 0.50 | 0.00000 | 1.3009 | 1.92 | 1.92 | 0.07387 | 36.9% | 36.9% | `W+S` | 3 | 43.5/46.3/10.2 |
| `W_AND_NOT_C` | 0.75 | 0.00462 | 2.4054 | 2.75 | 3.82 | 0.09277 | 38.8% | 38.8% | `W+S|C` | 4 | — |
| `W_AND_NOT_C` | 1.00 | 0.01482 | 4.1230 | 3.15 | 4.81 | 0.06415 | 27.6% | 27.6% | `W+S|C` | 4 | 27.4/45.3/27.4 |
| `NAND` | 0.00 | 0.04863 | 3.4148 | 3.38 | 2.33 | 0.09738 | 32.1% | 56.9% | `W+S+C` | 4 | 27.5/45.0/27.5 |
| `NAND` | 0.25 | 0.04075 | 2.1437 | 2.94 | 1.92 | 0.19611 | 46.5% | 46.5% | `S+C|W` | 4 | — |
| `NAND` | 0.50 | 0.00000 | 0.7383 | 1.68 | 0.00 | 0.08122 | 11.7% | 11.7% | `W+S` | 3 | 38.4/45.6/16.1 |
| `NAND` | 0.75 | 0.00000 | 1.1897 | 2.00 | 1.53 | 0.23681 | 73.6% | 73.6% | `S+C|W` | 4 | — |
| `NAND` | 1.00 | 0.00000 | 1.2359 | 2.00 | 1.87 | 0.25573 | 95.2% | 95.2% | `S+C` | 4 | 23.0/48.7/28.3 |

## Part 2: Mutual defection ($\beta_W = \beta_C$, mediator triads)

| Triad | beta | E_pi[phi_s] | E_pi[Phi] | E_pi[D] | E_pi[R] | E_pi[phi_macro] | TM strict | TM tie-incl | Dom. partition | cm edges | W/S/C % |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|---|
| `AND` | 0.00 | 0.01482 | 4.1230 | 3.15 | 4.81 | 0.04981 | 16.4% | 34.5% | `W+S+C` | 4 | 27.4/45.3/27.4 |
| `AND` | 0.25 | 0.01327 | 2.4563 | 2.77 | 3.86 | 0.14872 | 32.0% | 45.2% | `S+C` | 4 | — |
| `AND` | 0.50 | 0.00000 | 0.0000 | 0.00 | 0.00 | 0.00000 | 0.0% | 0.0% | `none` | 2 | 29.3/41.5/29.3 |
| `AND` | 0.75 | 0.05405 | 1.8110 | 2.56 | 1.68 | 0.15496 | 25.0% | 47.5% | `S+C|W` | 4 | — |
| `AND` | 1.00 | 0.04863 | 3.3796 | 3.28 | 2.33 | 0.09947 | 32.1% | 56.9% | `W+S+C` | 4 | 27.5/45.0/27.5 |
| `OR` | 0.00 | 0.01482 | 4.0526 | 3.06 | 4.71 | 0.04981 | 16.4% | 34.5% | `W+S+C` | 4 | 27.4/45.3/27.4 |
| `OR` | 0.25 | 0.01327 | 2.1609 | 2.37 | 3.46 | 0.14872 | 32.0% | 45.2% | `W+S` | 4 | — |
| `OR` | 0.50 | 0.00000 | 0.0000 | 0.00 | 0.00 | 0.00000 | 0.0% | 0.0% | `none` | 2 | 29.3/41.5/29.3 |
| `OR` | 0.75 | 0.05405 | 1.9588 | 2.96 | 1.68 | 0.15496 | 25.0% | 47.5% | `W+S|C` | 4 | — |
| `OR` | 1.00 | 0.04863 | 3.4148 | 3.38 | 2.33 | 0.09947 | 32.1% | 56.9% | `W+S+C` | 4 | 27.5/45.0/27.5 |
| `MAJ` | 0.00 | 0.05550 | 13.6016 | 5.21 | 43.93 | 0.08637 | 9.5% | 9.5% | `S+C|W` | 5 | 25.4/49.2/25.4 |
| `MAJ` | 0.25 | 0.08829 | 10.0085 | 4.31 | 31.43 | 0.25726 | 39.9% | 39.9% | `W+S` | 5 | — |
| `MAJ` | 0.50 | 0.00000 | 0.4372 | 0.75 | 0.75 | 0.03700 | 0.0% | 0.0% | `none` | 3 | 21.9/56.2/21.9 |
| `MAJ` | 0.75 | 0.00000 | 2.0679 | 2.45 | 4.51 | 0.12565 | 39.9% | 75.7% | `S+C` | 5 | — |
| `MAJ` | 1.00 | 0.00000 | 3.2007 | 3.71 | 6.94 | 0.02994 | 9.5% | 56.9% | `S+C` | 5 | 25.8/48.5/25.8 |
| `XOR` | 0.00 | 0.20091 | 2.3227 | 1.91 | 1.78 | 0.35172 | 90.5% | 90.5% | `W+S+C` | 4 | 25.3/49.4/25.3 |
| `XOR` | 0.25 | 0.23120 | 1.5893 | 1.60 | 1.34 | 0.23120 | 0.0% | 0.0% | `none` | 4 | — |
| `XOR` | 0.50 | 0.00000 | 0.0000 | 0.00 | 0.00 | 0.00000 | 0.0% | 0.0% | `none` | 2 | 25.0/50.0/25.0 |
| `XOR` | 0.75 | 0.23120 | 1.4856 | 1.60 | 1.11 | 0.23120 | 0.0% | 0.0% | `none` | 4 | — |
| `XOR` | 1.00 | 0.20091 | 2.2866 | 1.91 | 1.70 | 0.35172 | 90.5% | 90.5% | `W+S+C` | 4 | 25.3/49.4/25.3 |
| `W_AND_NOT_C` | 0.00 | 0.00000 | 1.2330 | 2.00 | 1.87 | 0.22842 | 95.2% | 95.2% | `W+S|C` | 4 | 28.3/48.7/23.0 |
| `W_AND_NOT_C` | 0.25 | 0.00000 | 1.0721 | 2.00 | 1.62 | 0.22981 | 61.7% | 61.7% | `W+S` | 4 | — |
| `W_AND_NOT_C` | 0.50 | 0.00000 | 0.0000 | 0.00 | 0.00 | 0.00000 | 0.0% | 0.0% | `none` | 2 | 29.3/41.5/29.3 |
| `W_AND_NOT_C` | 0.75 | 0.00000 | 0.9737 | 2.00 | 0.85 | 0.18177 | 61.7% | 61.7% | `S+C|W` | 4 | — |
| `W_AND_NOT_C` | 1.00 | 0.00000 | 1.1171 | 2.00 | 0.96 | 0.25620 | 95.2% | 95.2% | `S+C` | 4 | 23.0/48.7/28.3 |
| `NAND` | 0.00 | 0.04863 | 3.4148 | 3.38 | 2.33 | 0.09738 | 32.1% | 56.9% | `W+S+C` | 4 | 27.5/45.0/27.5 |
| `NAND` | 0.25 | 0.05405 | 1.9588 | 2.96 | 1.68 | 0.15496 | 25.0% | 47.5% | `W+S|C` | 4 | — |
| `NAND` | 0.50 | 0.00000 | 0.0000 | 0.00 | 0.00 | 0.00000 | 0.0% | 0.0% | `none` | 2 | 29.3/41.5/29.3 |
| `NAND` | 0.75 | 0.01327 | 2.1609 | 2.37 | 3.46 | 0.10154 | 32.0% | 45.2% | `W+S|C` | 4 | — |
| `NAND` | 1.00 | 0.01482 | 4.0526 | 3.06 | 4.71 | 0.05303 | 16.4% | 34.5% | `W+S+C` | 4 | 27.4/45.3/27.4 |

## Interpretation

1. **Single-sided defiance paradoxically amplifies macro emergence in consensus mediators.** With W cooperative and C contrarian ($\beta_C=1$), strict TRUE_MACRO mass rises AND 16.4% -> 95.2%, OR 16.4% -> 95.2%, MAJ 9.5% -> 95.2%, NAND 32.1% -> 95.2%. The contrarian C turns the AND triad into the asymmetric `W_AND_NOT_C`-type organization (baseline 95.2%).
2. **The asymmetric mediator loses under single-sided contrarianism:** `W_AND_NOT_C` falls 95.2% -> 27.6%.
3. **XOR is broken by partial defection but partly survives full contrarianism:** single $\beta_C$ 90.5% -> 0.0% (0.25) -> 0.0% (0.5) -> 0.0% (0.75) -> 67.5% (1.0).
4. **Ignoring the mediator ($\beta=0.5$) is the universal breaker under mutual defection:** all six mediator triads drop to 0% TRUE_MACRO mass at mutual $\beta=0.5$, where both humans are decoupled from S and the organization becomes feed-forward.
5. **Mutual full contrarianism restores symmetric structure:** mutual $\beta=1$ gives XOR 90.5% and W_AND_NOT_C 95.2% (equal to their cooperative baselines), but AND/OR only 32.1% and MAJ 9.5% strict (56.9% tie-inclusive).
6. **Actual causation:** under single-sided ignoring ($\beta_C=0.5$) the defecting C's share falls (AND 27.4% -> 10.2%; MAJ 25.4% -> 10.5%) while W's rises, and S stays near 45-56%.

## PyPhi 2.0 Audit

No crashes, NaNs, or exceptions across all 70 cells (`analyze`, `macro.complexes`, `actual.account`); 0 issues logged. Minimal-cm inference correctly removes `S->C` / `S->W` at $\beta=0.5$.
