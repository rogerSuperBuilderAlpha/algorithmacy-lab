# Findings: Do-Intervention Override Power, Algorithmic Kill-Switches & Background-Condition Equivalence (IIT 4.0 2026)

- **PyPhi commit:** `929093f0d152741ae2c10ad6af809eaf34753a51` (`wmayner/pyphi` `main`)
- **Formalism:** `IIT_4_0_2026`, $\epsilon = 0.05$
- **Triads** (index 0=W, 1=S, 2=C): `oracy_ring` (`W'=C, S'=W, C'=S`), `literacy_moderator` (`W'=C&S, S'=S, C'=W&S`), `AND` (`W'=S, S'=W&C, C'=S`), `MAJ` (`S'=MAJ(W,S,C)`), `XOR` (`S'=W^C`), `W_AND_NOT_C` (`S'=W&~C`).
- **Method A (explicit do-TPM):** node $i$'s state-by-node TPM column set to deterministic $v$, incoming `cm` edges to $i$ cut (the do-operator removes incoming arrows); exact stationary $\pi$ (the 4 states with $i \ne v$ are unreachable and carry mass 0). "A3" = full 3-node pinned substrate; "A2" = the remaining 2-node subsystem of the same pinned substrate (`subset=`).
- **Method B (background conditioning):** `pyphi.analyze(substrate, state, subset=remaining_2_nodes)` on the *unpinned* substrate with node $i$ held at $v$ as background (IIT 4.0 default `background_conditioning=CAUSAL_MARGINALIZATION`).

## Baselines ($\epsilon=0.05$)

| Triad | $\mathbb{E}_\pi[\varphi_s]$ | $\mathbb{E}_\pi[\Phi]$ | $\mathbb{E}_\pi[|D|]$ | $\mathbb{E}_\pi[|R|]$ | $\pi_{\text{TM}}$ |
|---|---:|---:|---:|---:|---:|
| `oracy_ring` | 0.22200 | 3.2989 | 3.00 | 1.50 | 37.5% |
| `literacy_moderator` | 0.00000 | 4.5863 | 3.34 | 8.99 | 0.0% |
| `AND` | 0.01482 | 4.1230 | 3.15 | 4.81 | 16.4% |
| `MAJ` | 0.05550 | 13.6016 | 5.21 | 43.93 | 9.5% |
| `XOR` | 0.20091 | 2.3227 | 1.91 | 1.78 | 90.5% |
| `W_AND_NOT_C` | 0.00000 | 1.2330 | 2.00 | 1.87 | 95.2% |

## Part 1: Exact Do-Intervention Matrix (36 intervened systems)

| Triad | Intervention | A3 $\mathbb{E}_\pi[\varphi_s]$ | A3 $\mathbb{E}_\pi[\Phi]$ | A3 $|D|$ | A3 $|R|$ | A3 $\mathbb{E}_\pi[\varphi_s^{\text{macro}}]$ | TM | $\pi_{\text{TM}}$ | Dom. partition | A2 $\mathbb{E}_\pi[\Phi]$ | A3=B states | A2=B states | cm over-spec changes |
|---|---|---:|---:|---:|---:|---:|---:|---:|---|---:|---:|---:|---|
| `oracy_ring` | `do(W=0)` | 0.00000 | 0.8797 | 1.00 | 0.00 | 0.00000 | 0/8 | 0.0% | `none` | 0.0000 | 0/4 | 4/4 | no |
| `oracy_ring` | `do(W=1)` | 0.00000 | 0.8797 | 1.00 | 0.00 | 0.00000 | 0/8 | 0.0% | `none` | 0.0000 | 0/4 | 4/4 | no |
| `oracy_ring` | `do(S=0)` | 0.00000 | 0.8797 | 1.00 | 0.00 | 0.00000 | 0/8 | 0.0% | `none` | 0.0000 | 0/4 | 4/4 | no |
| `oracy_ring` | `do(S=1)` | 0.00000 | 0.8797 | 1.00 | 0.00 | 0.00000 | 0/8 | 0.0% | `none` | 0.0000 | 0/4 | 4/4 | no |
| `oracy_ring` | `do(C=0)` | 0.00000 | 0.8797 | 1.00 | 0.00 | 0.00000 | 0/8 | 0.0% | `none` | 0.0000 | 0/4 | 4/4 | no |
| `oracy_ring` | `do(C=1)` | 0.00000 | 0.8797 | 1.00 | 0.00 | 0.00000 | 0/8 | 0.0% | `none` | 0.0000 | 0/4 | 4/4 | no |
| `literacy_moderator` | `do(W=0)` | 0.00000 | 1.5395 | 1.00 | 1.00 | 0.07400 | 0/8 | 0.0% | `none` | 1.7594 | 2/4 | 4/4 | no |
| `literacy_moderator` | `do(W=1)` | 0.00000 | 1.5395 | 1.00 | 1.00 | 0.07400 | 0/8 | 0.0% | `none` | 1.3195 | 2/4 | 4/4 | no |
| `literacy_moderator` | `do(S=0)` | 0.00000 | 0.9708 | 1.90 | 1.90 | 0.00000 | 0/8 | 0.0% | `none` | 0.0000 | 1/4 | 4/4 | no |
| `literacy_moderator` | `do(S=1)` | 0.00000 | 1.2117 | 2.00 | 2.25 | 0.13529 | 0/8 | 0.0% | `none` | 2.4340 | 0/4 | 0/4 | no |
| `literacy_moderator` | `do(C=0)` | 0.00000 | 1.5395 | 1.00 | 1.00 | 0.07400 | 0/8 | 0.0% | `none` | 1.7594 | 2/4 | 4/4 | no |
| `literacy_moderator` | `do(C=1)` | 0.00000 | 1.5395 | 1.00 | 1.00 | 0.07400 | 0/8 | 0.0% | `none` | 1.3195 | 2/4 | 4/4 | no |
| `AND` | `do(W=0)` | 0.00000 | 1.2219 | 1.91 | 1.91 | 0.00000 | 0/8 | 0.0% | `none` | 0.3791 | 0/4 | 4/4 | no |
| `AND` | `do(W=1)` | 0.00000 | 1.7170 | 2.00 | 2.00 | 0.14752 | 1/8 | 25.0% | `S+C` | 2.7823 | 0/4 | 4/4 | yes |
| `AND` | `do(S=0)` | 0.00000 | 0.0000 | 0.00 | 0.00 | 0.00000 | 0/8 | 0.0% | `none` | 0.0000 | 4/4 | 4/4 | no |
| `AND` | `do(S=1)` | 0.00000 | 0.0000 | 0.00 | 0.00 | 0.00000 | 0/8 | 0.0% | `none` | 0.0000 | 4/4 | 4/4 | no |
| `AND` | `do(C=0)` | 0.00000 | 1.2219 | 1.91 | 1.91 | 0.00000 | 0/8 | 0.0% | `none` | 0.3791 | 0/4 | 4/4 | no |
| `AND` | `do(C=1)` | 0.00000 | 1.7170 | 2.00 | 2.00 | 0.14752 | 1/8 | 25.0% | `W+S` | 2.7823 | 0/4 | 4/4 | yes |
| `MAJ` | `do(W=0)` | 0.00000 | 3.0389 | 2.74 | 6.21 | 0.03338 | 2/8 | 9.1% | `S+C` | 1.3925 | 0/4 | 0/4 | yes |
| `MAJ` | `do(W=1)` | 0.00000 | 2.6400 | 2.74 | 6.21 | 0.03338 | 2/8 | 9.1% | `S+C` | 1.3925 | 0/4 | 0/4 | yes |
| `MAJ` | `do(S=0)` | 0.00000 | 0.0000 | 0.00 | 0.00 | 0.00000 | 0/8 | 0.0% | `none` | 0.0000 | 4/4 | 4/4 | no |
| `MAJ` | `do(S=1)` | 0.00000 | 0.0000 | 0.00 | 0.00 | 0.00000 | 0/8 | 0.0% | `none` | 0.0000 | 4/4 | 4/4 | no |
| `MAJ` | `do(C=0)` | 0.00000 | 3.0622 | 2.74 | 6.21 | 0.03338 | 2/8 | 9.1% | `W+S` | 1.3925 | 0/4 | 0/4 | yes |
| `MAJ` | `do(C=1)` | 0.00000 | 3.0622 | 2.74 | 6.21 | 0.03338 | 2/8 | 9.1% | `W+S` | 1.3925 | 0/4 | 0/4 | yes |
| `XOR` | `do(W=0)` | 0.00000 | 0.5498 | 1.00 | 0.50 | 0.00000 | 0/8 | 0.0% | `none` | 1.7594 | 0/4 | 4/4 | yes |
| `XOR` | `do(W=1)` | 0.00000 | 0.5498 | 1.00 | 0.50 | 0.00000 | 0/8 | 0.0% | `none` | 0.8797 | 0/4 | 4/4 | yes |
| `XOR` | `do(S=0)` | 0.00000 | 0.0000 | 0.00 | 0.00 | 0.00000 | 0/8 | 0.0% | `none` | 0.0000 | 4/4 | 4/4 | no |
| `XOR` | `do(S=1)` | 0.00000 | 0.0000 | 0.00 | 0.00 | 0.00000 | 0/8 | 0.0% | `none` | 0.0000 | 4/4 | 4/4 | no |
| `XOR` | `do(C=0)` | 0.00000 | 0.6598 | 1.00 | 1.00 | 0.00000 | 0/8 | 0.0% | `none` | 1.7594 | 0/4 | 4/4 | yes |
| `XOR` | `do(C=1)` | 0.00000 | 0.6598 | 1.00 | 1.00 | 0.00000 | 0/8 | 0.0% | `none` | 0.8797 | 0/4 | 4/4 | no |
| `W_AND_NOT_C` | `do(W=0)` | 0.00000 | 0.3219 | 1.09 | 0.00 | 0.00000 | 0/8 | 0.0% | `none` | 0.1895 | 0/4 | 4/4 | yes |
| `W_AND_NOT_C` | `do(W=1)` | 0.00000 | 0.9684 | 2.00 | 0.00 | 0.16375 | 1/8 | 25.0% | `S+C` | 1.3912 | 0/4 | 4/4 | yes |
| `W_AND_NOT_C` | `do(S=0)` | 0.00000 | 0.0000 | 0.00 | 0.00 | 0.00000 | 0/8 | 0.0% | `none` | 0.0000 | 4/4 | 4/4 | no |
| `W_AND_NOT_C` | `do(S=1)` | 0.00000 | 0.0000 | 0.00 | 0.00 | 0.00000 | 0/8 | 0.0% | `none` | 0.0000 | 4/4 | 4/4 | no |
| `W_AND_NOT_C` | `do(C=0)` | 0.00000 | 1.7170 | 2.00 | 2.00 | 0.14752 | 1/8 | 25.0% | `W+S` | 2.7823 | 0/4 | 4/4 | yes |
| `W_AND_NOT_C` | `do(C=1)` | 0.00000 | 1.2219 | 1.91 | 1.91 | 0.00000 | 0/8 | 0.0% | `none` | 0.3791 | 0/4 | 4/4 | no |

## Part 2: Soft Override Dial $q_{\text{override}}$ on $S$ ($P'(S'=1|x) = (1-q)P(S'=1|x) + q\,v$)

| Triad | Pin | $q$ | $\mathbb{E}_\pi[\varphi_s]$ | $\mathbb{E}_\pi[\Phi]$ | $|D|$ | $|R|$ | $\pi_{\text{TM}}$ |
|---|---|---:|---:|---:|---:|---:|---:|
| `AND` | S→1 | 0.00 | 0.01482 | 4.1230 | 3.15 | 4.81 | 16.4% |
| `AND` | S→1 | 0.25 | 0.09962 | 4.2141 | 3.57 | 6.47 | 2.5% |
| `AND` | S→1 | 0.50 | 0.13026 | 2.6701 | 3.70 | 7.00 | 9.5% |
| `AND` | S→1 | 0.75 | 0.06718 | 1.2132 | 3.59 | 7.05 | 0.0% |
| `AND` | S→1 | 1.00 | 0.00000 | 0.0000 | 0.00 | 0.00 | 0.0% |
| `AND` | S→0 | 0.00 | 0.01482 | 4.1230 | 3.15 | 4.81 | 16.4% |
| `AND` | S→0 | 0.25 | 0.00199 | 2.1489 | 3.00 | 4.18 | 9.5% |
| `AND` | S→0 | 0.50 | 0.00040 | 1.1998 | 2.95 | 3.98 | 9.5% |
| `AND` | S→0 | 0.75 | 0.00006 | 0.5331 | 2.92 | 3.88 | 9.5% |
| `AND` | S→0 | 1.00 | 0.00000 | 0.0000 | 0.00 | 0.00 | 0.0% |
| `MAJ` | S→1 | 0.00 | 0.05550 | 13.6016 | 5.21 | 43.93 | 9.5% |
| `MAJ` | S→1 | 0.25 | 0.06211 | 10.0975 | 5.39 | 48.84 | 8.4% |
| `MAJ` | S→1 | 0.50 | 0.01632 | 6.6476 | 5.56 | 53.40 | 13.1% |
| `MAJ` | S→1 | 0.75 | 0.00379 | 3.2219 | 5.65 | 55.90 | 12.5% |
| `MAJ` | S→1 | 1.00 | 0.00000 | 0.0000 | 0.00 | 0.00 | 0.0% |
| `MAJ` | S→0 | 0.00 | 0.05550 | 13.6016 | 5.21 | 43.93 | 9.5% |
| `MAJ` | S→0 | 0.25 | 0.06211 | 10.0975 | 5.39 | 48.84 | 8.4% |
| `MAJ` | S→0 | 0.50 | 0.01632 | 6.6476 | 5.56 | 53.40 | 13.1% |
| `MAJ` | S→0 | 0.75 | 0.00379 | 3.2212 | 5.65 | 55.90 | 12.5% |
| `MAJ` | S→0 | 1.00 | 0.00000 | 0.0000 | 0.00 | 0.00 | 0.0% |
| `XOR` | S→1 | 0.00 | 0.20091 | 2.3227 | 1.91 | 1.78 | 90.5% |
| `XOR` | S→1 | 0.25 | 0.33349 | 1.6666 | 1.91 | 1.59 | 31.8% |
| `XOR` | S→1 | 0.50 | 0.21832 | 1.0436 | 1.91 | 1.39 | 51.4% |
| `XOR` | S→1 | 0.75 | 0.00000 | 0.2416 | 1.00 | 1.00 | 0.0% |
| `XOR` | S→1 | 1.00 | 0.00000 | 0.0000 | 0.00 | 0.00 | 0.0% |
| `XOR` | S→0 | 0.00 | 0.20091 | 2.3227 | 1.91 | 1.78 | 90.5% |
| `XOR` | S→0 | 0.25 | 0.18384 | 1.5194 | 1.91 | 1.81 | 90.5% |
| `XOR` | S→0 | 0.50 | 0.11481 | 0.9136 | 1.91 | 1.84 | 90.5% |
| `XOR` | S→0 | 0.75 | 0.04770 | 0.4212 | 1.91 | 1.87 | 90.5% |
| `XOR` | S→0 | 1.00 | 0.00000 | 0.0000 | 0.00 | 0.00 | 0.0% |
| `W_AND_NOT_C` | S→1 | 0.00 | 0.00000 | 1.2330 | 2.00 | 1.87 | 95.2% |
| `W_AND_NOT_C` | S→1 | 0.25 | 0.00000 | 0.9649 | 2.00 | 1.66 | 66.3% |
| `W_AND_NOT_C` | S→1 | 0.50 | 0.00000 | 0.6142 | 2.00 | 1.46 | 95.2% |
| `W_AND_NOT_C` | S→1 | 0.75 | 0.00000 | 0.3094 | 1.95 | 1.70 | 4.8% |
| `W_AND_NOT_C` | S→1 | 1.00 | 0.00000 | 0.0000 | 0.00 | 0.00 | 0.0% |
| `W_AND_NOT_C` | S→0 | 0.00 | 0.00000 | 1.2330 | 2.00 | 1.87 | 95.2% |
| `W_AND_NOT_C` | S→0 | 0.25 | 0.00000 | 0.8864 | 2.00 | 1.89 | 95.2% |
| `W_AND_NOT_C` | S→0 | 0.50 | 0.00000 | 0.5697 | 2.00 | 1.91 | 95.0% |
| `W_AND_NOT_C` | S→0 | 0.75 | 0.00000 | 0.2758 | 2.00 | 1.93 | 90.5% |
| `W_AND_NOT_C` | S→0 | 1.00 | 0.00000 | 0.0000 | 0.00 | 0.00 | 0.0% |

## Interpretation

1. **Any hard pin collapses micro integration of the 3-node organization.** A3 $\mathbb{E}_\pi[\varphi_s] = 0$ for all 36 interventions: a deterministically pinned node breaks the irreducibility of the whole triad.
2. **Pinning the mediator is the strongest kill-switch for reciprocal mediators.** For `AND`, `MAJ`, `XOR`, `W_AND_NOT_C`, `do(S=0)` and `do(S=1)` zero out $\Phi$, $|D|$, $|R|$ and `TRUE_MACRO` entirely (the humans only read $S$, so once $S$ is clamped nothing couples them). Pinning a human leaves residual structure: `MAJ` keeps $\mathbb{E}_\pi[\Phi]\approx 2.64\text{–}3.06$ and $9.1\%$ `TRUE_MACRO` mass; `AND` `do(W=1)`/`do(C=1)` keep $25\%$ `TRUE_MACRO` mass.
3. **The XOR macro advantage is fragile to overrides.** `XOR` has $90.5\%$ baseline `TRUE_MACRO` mass, but every hard pin drops it to $0\%$.
4. **Explicit do-TPM is not the same as background conditioning when the pinned node stays in the system.** A3 matches B state-by-state in only 8/36 cases (the mediator pins that zero everything). Restricting the pinned substrate to the remaining 2 nodes (A2) matches B in 31/36 cases. The 5 divergences are `literacy_moderator` `do(S=1)` and the four `MAJ` human pins — cases involving a self-loop (literacy `S'=S`; MAJ `S` depends on itself), so clamping dynamics is not the same as conditioning on a current state.
5. **Soft overrides act non-monotonically.** XOR `S→1`: `TRUE_MACRO` mass $90.5\% \to 31.8\% \to 51.4\% \to 0\% \to 0\%$; XOR `S→0` stays at $90.5\%$ through $q=0.75$ and drops to $0$ only at $q=1$. `W_AND_NOT_C` `S→1`: $95.2\% \to 66.3\% \to 95.2\% \to 4.8\% \to 0\%$. MAJ's $|R|$ *rises* from $43.93$ to $55.90$ at $q=0.75$ before collapsing to $0$ at $q=1$. Partial override can reorganize rather than simply erode macro structure; complete collapse requires the hard pin.

## PyPhi 2.0 Audit

- **cm over-specification changes the Φ-structure** (`repros/repro_wave107_cm_overspecification_changes_phi.py` in the sprint workspace): `pyphi/validate.py` states that over-specifying `cm` "only widens the search", but on a pinned substrate a declared edge into the pinned node that the TPM does not use changes distinction effect purviews and $\Phi$ (AND `do(W=1)`, state (1,1,0): $\Phi = 2.5003$ with `S→W` declared vs $2.0604$ with it cut). This affected 12/36 intervened systems at the stationary-expectation level. Primary results use the do-cut `cm`.
- States inconsistent with a pin raise `StateUnreachableForwardsError` (full) and `TransitionUnreachableError` (macro); they carry stationary mass 0, so they are treated as zero contribution, not bugs.
