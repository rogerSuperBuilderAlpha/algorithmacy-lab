# negative_phi_anatomy — backlog

1. Ask whether negative φ_s should be clipped: check the IIT 4.0 paper's definition and PyPhi's issue tracker, and report upstream if PyPhi deviates.
2. Scan earlier studies' outputs for any other negative whole Φ (one in `quorum_noise_sweep`).
3. Check whether the classifier should treat φ_s < −PHI_EPS as its own flag rather than as dyadic.
4. Test the predicted sign-change points (ρ* ≈ 0.490 at η = 0.2, ≈ 0.351 at η = 0.1) on fresh ρ values (pre-registered as `zero_crossing_prediction`).
