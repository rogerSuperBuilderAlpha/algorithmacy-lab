# External Environment Perceptual Matching vs. Internal Macro Emergence Across 6 Triads

**Study:** Wave 103A (PR #26)  
**Formalism:** IIT 4.0 (2026) via PyPhi 2.0 (`2.0.0rc5.dev206+g929093f0`, `pyphi.matching`, `IIT_4_0_2026`)

## Research Question

Does the internal macro-emergence winner (`W_AND_NOT_C` veto / `XOR` parity) also win **external world-matching** ($mathcal{M}$), or is there an **Internal-Cooption vs. External-Responsiveness Pareto trade-off** where opaque/asymmetric mediators decouple from structured external reality while consensus architectures track it?

## Experimental Design

All 6 canonical organizational triads (`oracy_direct_dyad`, `literacy_moderated_dyad`, `algorithmacy_mediator_and`, `algorithmacy_mediator_maj`, `algorithmacy_mediator_xor`, `algorithmacy_mediator_veto`) are coupled to a 2-bit external environment $(E_W, E_C)$ (5-node substrate: sensory `(0, 1)`, internal triad `(2, 3, 4)`). Each human balances their external cue, internal triad signal, and own state via `MAJ(E_i, f_i, own_i)`, while mediator/moderator `S` remains purely internal.

Using native `pyphi.matching.PerceptualSystem` and `MatchingAnalysis.exact_matching`, we evaluate exact IIT 4.0 Matching $mathcal{M}$ at $epsilon in {0.05, 0.10}$, $	au in {1, 2}$, $k in {1, 2, 3}$ under:
- **Correlated Structured World $W_{	ext{corr}}$:** marginally unbiased, 85% aligned cues ($P(0,0)=P(1,1)=0.425$, $P(0,1)=P(1,0)=0.075$)
- **Biased Coherent World $W_{	ext{bias}}$:** high-activity consensus ($P(1,1)=0.70$, others $0.10$)
- **Unstructured i.i.d. Noise World $W_{	ext{iid}}$:** uniform $0.25$

and compare against exact stationary internal macro emergence ($pi_{	ext{TM}}$, $mathbb{E}_pi[arphi_s^{	ext{macro}}]$) on each canonical 3-node triad.

## Files

- `FINDINGS.md` — Full empirical table, Pareto frontier analysis, and theoretical takeaway.
- `study.py` — Summary & verification entry point for `results/summary.json`.
- `test_study.py` — Fast `pytest` verification suite.
- `results/summary.json` — Complete 12-cell exact matching + internal macro dataset.

## Running Verification

```bash
python -m pytest -v foundations/external_environment_matching_triads/test_study.py
python -m foundations.external_environment_matching_triads.study
```
