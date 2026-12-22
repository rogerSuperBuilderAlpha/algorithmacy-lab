# Channel Asymmetry and Feedback Bandwidth (W, S, C)

Wave 155 foundations study: 3 regimes x 5 S gates (LITERACY, AND, OR, XOR, MAJ) x 6 parameter values = 90 exact 3-node binary systems (IIT_4_0_2026, PyPhi 2.0 929093f0, eps = 0.05, p = (1-2eps) x + eps). S' <- gate(W, C); MAJ = MAJ(W, S, C).

- SURVEILLANCE_VS_NUDGE: W' <- s S + (1-s) W; C' <- s S + (1-s) C; S senses (W, C) at full fidelity. s in {0, 0.2, 0.4, 0.6, 0.8, 1.0}.
- NOISY_TELEMETRY_HARD_ENFORCEMENT: W', C' <- S; S reads W and C through independent bit flips d, with the gate marginalized exactly over the noisy inputs. d in {0, 0.1, 0.2, 0.3, 0.4, 0.48}.
- PARALLEL_PEER_BACKCHANNEL: W' <- (1-b/2) S + (b/2) C; C' <- (1-b/2) S + (b/2) W. b in {0, 0.2, 0.4, 0.6, 0.8, 1.0}.
- Row field `x`: the regime parameter (s, d or b).
- cm: exact minimal connectivity matrix inferred from each TPM; sensitivity check against cm = ones on all 90 systems.
- TRUE_MACRO strict: maximal macro complex multi-node and phi_macro > phi_micro + 1e-6; lenient adds TIED_UNRESOLVED states whose best record is multi-node and above micro.
- Complexes: Substrate.complexes on all 8 states, phi > 1e-12, pi-weighted; {W, C}, {S, C}, {W, S} complex mass and S-in-complex mass tracked explicitly; E_phi_WC = pi-weighted phi of the {W, C} complex.
- Actual-causation shares: alpha of each link split equally among its mechanism nodes; alpha_H = alpha_W + alpha_C.

Files: FINDINGS.md, study.py, test_study.py, results/summary.json, results/fig99_channel_asymmetry_and_feedback_bandwidth.png.
Run: `python study.py`; test: `pytest test_study.py`.
