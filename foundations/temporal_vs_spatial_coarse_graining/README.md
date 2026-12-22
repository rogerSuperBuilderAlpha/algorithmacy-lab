# Spatial vs. Temporal Coarse-Graining Duality ($P^\tau$, $\tau \in \{1..5\}$)

This foundations study maps pure temporal coarse-graining ($\mathbb{E}_\pi[\varphi_s^{\mathrm{micro}}(\tau)]$), joint spatiotemporal macro emergence ($\pi_{\mathrm{TM}}(\tau)$), full CES structure ($\mathbb{E}_\pi[\Phi(\tau)]$), and conditional-independence breakdown ($\Delta_{\mathrm{CI}}(\tau)$) across 6 canonical organizational architectures (`oracy`, `literacy`, `AND`, `MAJ`, `XOR` $n=3$ triads at $\epsilon \in \{0.05, 0.10\}$, plus $n=5$ `XOR_d1` majority ring at $\epsilon = 0.05$) under `IIT_4_0_2026`.

## Key Result
- **Bipartite cadence resonance & temporal causal emergence:** Even cadences ($\tau=2,4$) decouple the `W-S-C` mediator ($\varphi_s^{\mathrm{micro}}=0$), while odd cadences produce **2.43×** (`AND`, $\tau^*=5$) and **2.50×** (`MAJ`, $\tau^*=3$) pure temporal causal emergence.
- **Deadbeat parity collapse:** `XOR` mediator collapses completely ($\varphi_s = \Phi = |D| = 0$) for all $\tau \ge 3$ ($\tau^* = 1$).
- **PyPhi 2.0 audit:** Logged `repros/repro_wave100_timescale_sbs_ci_mismatch.py` documenting the `timescale.run_tpm` → `dense_time` → `Substrate` `ConditionallyDependentError` dead-end and silent marginalization under `validate_conditional_independence=False`.

## Layout
- `FINDINGS.md`, `study.py`, `test_study.py`, `results/summary.json`.
