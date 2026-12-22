# Findings: Coalition Blackboxing vs. Coarse-Graining (Wave 105, IIT 4.0 2026)

## Method
PyPhi 2.0 `main` `929093f0`, `IIT_4_0_2026`, `eps = 0.05`. PyPhi 2.0 has no `Blackbox`/`CoarseGrain` classes; `macro.blackbox(k, grain, outputs)` and `macro.coarse_grain(k, on_counts)` return mapping tables. For every state we enumerate all valid macro systems with `macro.valid_systems` (n=3: `EXHAUSTIVE` mappings; n=4: `FAMILIES`) and classify each multi-constituent macro unit's table:
- **CG_ONLY**: coarse-graining that is not a blackbox (OR, parity, count thresholds).
- **BB_ONLY**: blackbox that is not a coarse-graining (single designated output, projections).
- **CG_AND_BB**: AND of all constituents (both families).
- **EXH_ONLY**: exhaustive tables outside both families.

A system is **CG** if its macro units are CG_ONLY/CG_AND_BB, **BB** if BB_ONLY/CG_AND_BB. `TRUE_CG` / `TRUE_BB` mass = stationary mass of states where the best CG (resp. BB) system beats the best all-micro valid system.

Architectures (0=W, 1=S, 2=C): `oracy_ring` = canonical `oracy_direct_dyad`; `literacy_moderator` = canonical `literacy_moderated_dyad`; `algorithmacy_mediator_{and,maj,xor}`; `algorithmacy_mediator_w_and_not_c` (S' = W AND NOT C, Wave 95). n=4 (W, M1, M2, C): `two_mediators_xor` = Wave 93 `dual_mediators_adversarial_xor`; `two_mediators_maj` = Wave 93 `dual_mediators_cooperative_maj`.

## Results (stationary expectations)

| Architecture | E_pi[phi_s] full micro | best micro system | best CG | best BB | TRUE_CG mass | TRUE_BB mass | Winning CG system | Winning BB system |
|---|---:|---:|---:|---:|---:|---:|---|---|
| oracy_ring (n=3) | 0.00000 | 0.14800 | 0.14401 | 0.00000 (AND: 0.04851) | 0.0% | 0.0% | none wins | none wins |
| literacy_moderator (n=3) | 0.00000 | 0.11100 | 0.07290 | 0.00000 (AND: 0.02407) | 0.0% | 0.0% | none wins | none wins |
| algorithmacy_mediator_and | 0.01482 | 0.05522 | 0.06762 | 0.08077 | 13.8% | 27.6% | (W,S,C):CG 6.9% | W \| (S,C):BB 22.9% |
| algorithmacy_mediator_maj | 0.05550 | 0.06624 | 0.07684 | 0.11211 | 34.5% | 34.5% | (W,S):CG 27.4% | W \| (S,C):BB 29.7% |
| algorithmacy_mediator_xor | 0.20091 | 0.20091 | **0.35172** | 0.16152 | **90.5%** | 1.7% | (W,S,C):CG 90.5% | (W,S,C):BB 1.7% |
| algorithmacy_mediator_w_and_not_c | 0.00000 | 0.13930 | 0.14551 | 0.22842 | 82.1% | **95.2%** | (W,S):CG 74.3% | (W,S):BB \| C 81.9% |
| two_mediators_xor (n=4) | 0.26826 | 0.28455 | 0.32014 | 0.34786 | 46.7% | **83.9%** | (W,M1,M2):CG 13.8% | (W,M1,M2):BB 44.0% |
| two_mediators_maj (n=4) | 0.00391 | 0.03338 | 0.03676 | 0.04777 | 7.1% | 15.7% | (W,M1,M2):CG 4.8% | (W,M1,M2):BB 4.8% |

## Takeaways
1. **Oracy and Literacy never produce a winning macro unit** under either family: the best micro subsystems (0.148 and 0.111) beat every coarse-grained or blackboxed system.
2. **Blackboxing wins for conjunctive and asymmetric mediators.** For AND, MAJ, W∧¬C and both n=4 multi-mediator organizations, the best blackboxed system has higher stationary phi_s than the best coarse-grained system, and its winning form is an **opaque human–mediator pair or triple with one output visible**: `W | (S,C):BB` for AND/MAJ, `(W,S):BB | C` for W∧¬C, `(W,M1,M2):BB` for n=4.
3. **Coarse-graining wins only for the parity (XOR) mediator**, where the whole triad is summarized by a symmetric count mapping: `(W,S,C):CG` on 90.5% of stationary mass, while blackboxing reaches only 1.7%.
4. Neither family favors the human–human coalition (W, C) as the winning unit in any architecture.
5. **Complexes ties caveat:** `macro.complexes` leaves tied candidates out of its iteration and reports them in `.ties`. Stationary mass of states with ties: AND 18.1%, MAJ 25.0%, two_mediators_xor 12.2%, two_mediators_maj 15.7%. Macro mass read from `list(complexes)` vs. including ties: AND 16.4% vs 34.5%, MAJ 9.5% vs 34.5%, two_mediators_maj 4.75% vs 15.7%. This is documented behavior, not a bug, but scripts that iterate only `complexes` undercount macro emergence. This study enumerates `valid_systems` and is unaffected.

## PyPhi 2.0 bug watch
No genuine PyPhi 2.0 bug, crash, or wrong answer was found in the blackboxing/coarse-graining APIs.
