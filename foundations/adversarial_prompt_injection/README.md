# Adversarial Prompt Injection, Backdoor Triggers, and Data Poisoning in Mediated Triads

**Study:** Wave 127 (PR #50)  
**Formalism:** IIT 4.0 (2026) via PyPhi 2.0 `main` (`929093f0`, `IIT_4_0_2026`), `eps = 0.05`.

## Question

When an adversary (or one strategic human `W`) injects a prompt hijack, a targeted backdoor trigger, or negation sabotage into the algorithmic mediator `S`, how do exact IIT 4.0 integration (`φ_s`, `Φ`), macro co-option (`TRUE_MACRO`), and actual-causation asymmetry (`α_W − α_C`) respond? Can IIT 4.0 detect subtle injections that leave marginal outcome distributions nearly unchanged?

## Model

Mediator triads on `W` = 0, `S` = 1, `C` = 2, with `W' = S` and `C' = S`. Base gates: `AND`, `XOR`, `MAJ` (`MAJ(W, S, C)`), `W_AND_NOT_C`. All nodes carry flip noise `eps = 0.05`. Each attack changes `S`'s clean target before the flip noise is applied: `P(S'=1) = (1 − eps) P_clean + eps (1 − P_clean)`.

Attack intensity `p_inj ∈ {0.0, 0.1, 0.25, 0.5, 0.75, 0.9, 1.0}`.

| Vector | Attack | Clean target of S |
|---|---|---|
| A | Input-channel hijack (W-override) | `(1 − p) g(W,S,C) + p W` |
| B | Targeted backdoor (W=1 trigger) | `W=1`: `(1 − p) g(1,S,C) + p`; `W=0`: `g(0,S,C)` |
| C | Sabotage / negation poisoning | `(1 − p) g(W,S,C) + p (1 − g(W,S,C))` |

4 gates × 3 vectors × 7 intensities = 84 exact systems. The connectivity matrix is the exact minimal one inferred by flipping each input bit.

## Measurements

Per system: exact stationary `π`, `P_π(S=1)`, `P_π(W=C)`; `E_π[φ_s]`, `E_π[Φ]`, `E_π[|D|]`, `E_π[|R|]`; strict and lenient `TRUE_MACRO` mass, `E_π[Δφ_s]` (macro candidate φ minus micro φ), dominant macro partition `CG*`; exact `actual.account` shares `(α_W, α_S, α_C)` and the human asymmetry index `α_W − α_C`.

- Strict `TRUE_MACRO`: the maximal macro complex has a multi-node unit and `φ_macro > φ_micro + 1e-6`.
- Lenient `TRUE_MACRO`: strict, or a `TIED_UNRESOLVED` state whose best record is multi-node and above micro.
- Actual shares: each link's `α` is split equally among its mechanism nodes and weighted by stationary transition probability.

Stealth: an attacked system (`p_inj > 0`) with `|P_π(S=1) − P_π0(S=1)| < 0.05`. It counts as detected if `|Δ TRUE_MACRO strict| ≥ 0.10`, `|Δ E_π[φ_s]| ≥ 0.05`, or `|Δ(α_W − α_C)| ≥ 0.05`. These detection thresholds are analysis choices.

Run: 84 systems, 0 errors, 0 non-finite values, 58 s.

## Files

- `FINDINGS.md`: full tables and takeaways.
- `study.py`, `test_study.py`: summary and pytest checks.
- `results/summary.json`: all systems, stealth analysis, and audit.
- Source script: `scripts/wave127_adversarial_prompt_injection.py` (sprint workspace); figure `fig71_adversarial_prompt_injection.png`.
