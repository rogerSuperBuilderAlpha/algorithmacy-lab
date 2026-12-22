# Adversarial Prompt Injection and Byzantine Hijacking (W, S, C)

Wave 174 foundations study (PR #97): 3 regimes x 5 gates (LITERACY, MAJORITY, XOR, COOPTIVE, AND) x a in {0, 0.2, 0.4, 0.6, 0.8, 1.0} = 90 exact 3-node binary systems (IIT_4_0_2026, PyPhi 2.0 main 929093f0, eps = 0.05).

## Model
- Nodes: 0 = W (human), 1 = S (AI / mediator), 2 = C (human). c_eps(x) = (1 - 2 eps) x + eps.
- Baseline triad, as in Waves 168-172: P(W' = 1) = 0.5 c_eps(C) + 0.5 c_eps(S); P(C' = 1) = 0.5 c_eps(W) + 0.5 c_eps(S); S' <- gate with noise eps.
- Gates: LITERACY = 0.5W + 0.5C; MAJORITY = MAJ(W, S, C); XOR = W xor C; AND = W and C; COOPTIVE = OR(W, C). The brief names COOPTIVE but the lab defines no COOPTIVE gate, so it is modelled as OR, the one canonical gate of Waves 168-172 not otherwise named. OR is the bit-flip dual of AND, so COOPTIVE and AND give the same structure with mirrored marginals.
- Let g be the gate value. The attack mixes the clean target before noise is applied.
- output_hijack_constant: P(S' = 1) = c_eps((1 - a) g + a * 1); humans unchanged.
- targeted_inversion_byzantine: P(S' = 1) = c_eps((1 - a) g + a (1 - g)); humans unchanged. At a = 0.5, S' is pure noise (0.5).
- asymmetric_split_spoofing: S' unchanged; W reads normal S; P(C' = 1) = 0.5 c_eps(W) + 0.5 [(1 - a) c_eps(S) + a c_eps(1 - S)].
- cm: exact minimal connectivity matrix inferred from each TPM. cm = None resolves to cm = ones in PyPhi 2.0, so the cm = None vs cm = ones check is the cm = ones vs minimal cm check, run on all 90 systems.
- Complexes: Substrate.complexes on all 8 states, complexes with phi > 1e-12, pi-weighted mass. Singleton mass sums {W}, {S}, {C}.
- Actual-causation shares: alpha of each link split equally among its mechanism nodes. a_H = a_W + a_C.

## Files
- FINDINGS.md, study.py, test_study.py, results/summary.json, results/fig118_adversarial_prompt_injection_and_byzantine_hijacking.png.
- Run summary: `python study.py`; test: `pytest test_study.py`.
