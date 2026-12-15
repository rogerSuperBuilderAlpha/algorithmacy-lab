# noisy_voter_states — findings

Exact IIT 4.0, PyPhi pin `b78d0e342` (`1.2.1.dev1470+gb78d0e342`, built with a **stub `graphillion`** module; the `SET_UNI/BI` partitions and every quantity used here do not call it).
Hypotheses committed first (`c3df11f1`); one amendment (`d0a6326d`, the stop test in H12) committed before any code ran. Full run once: `--jobs 2 --write`; output `results/run_output.txt`, `results/results.json`. The CI output (`--quick`) has no timings.
Model: hub S and n voters; S' reads the voters through independent flips of probability η; **each voter' is S flipped with probability ε** (ε = 0 is #1502). No patch of PyPhi anywhere in this study.
Test points: the 8 rules with n ≤ 4, **all 168 disagreeing states**, ε = 1e-6, 0.01, 0.1, 0.25, 0.4, η = 0.15, 0.25, 0.45 and, where an effect-side onset exists, η*(x; ε) ± 5e-6: 2,820 points. Cut checks (**every partition scored by PyPhi's `evaluate_partition`**, 60,764 partitions in all): 248 disagreeing-state points and 54 agreeing-state points.

**Short answer.** Once the voters can miscopy the hub (ε > 0) the disagreeing states are reachable, PyPhi builds them with no patch, and they have a perfectly good cause. At ε = 0 they had none (#1502); at ε > 0 they are only improbable: the chance of reaching hub 0, voters 1 0 0 falls like ε^μ (μ = voters in the minority of x), but the cause PyPhi specifies does **not** fade with it. So the #1502 picture does not connect continuously to this one: **the effect side does** (specified state, ii, and the onset all converge to #1502's as ε → 0), **the cause side and Φ do not**. At every disagreeing state the true minimum over all cuts is **negative**, caused by a minority voter whose input from S is cut (the cut makes that voter's state *more* likely, ½ instead of ε), and it **diverges like μ·π*·log2(2ε) as ε → 0** (−2.5 to −11.6 at ε = 1e-6), against the −0.17 to −0.002 of #1502's counterfactual. PyPhi's `sia` reports a different, smaller-magnitude value at 246 of 248 disagreeing points (0.0003 to 2.64 higher than the true minimum).

## Scores

**All 13 pre-registered hypotheses SUPPORTED at every point of their sets (H1–H13); controls C1, C2, C3 passed.** I did not predict any failure and none occurred; the places where a failure was most plausible (ties in the cause state, the switch of the weakest cut with ε, ε = 0.4) are listed under Caveats.

## What was derived (hypotheses.md has it in full)

- **Effect side** depends on x only through P = P(x; η): specified state (a*, s0^n) with a* = 1 iff G_λ(P) > 0, ii_e = (1 − ε)^n · P_a [log2(P_a/f_a) + λ], λ(ε, n) = 1 − log2(1 + θ^n), θ = ε/(1 − ε). λ replaces #1502's "+1"; λ → 1 as ε → 0.
- **Onset** (effect hub value 0 → 1): exists iff t(x) = 0 (for the 8 monotone rules, f > ½), at the η* that solves G_λ(P(x; η*)) = 0. ε enters only through λ(ε, n): not through x, the hub value, or the disagreement.
- **Cause side**: p(s | c) = P_{s0}(y)·Π_j B(x_j | c0); cause state (c0*, y*) with c0* the majority of x, y* = 1^n if s0 = 1 else 0^n; π* = [P_{s0}(y*)/(2^n f_{s0})]/(1 + θ^{n − 2μ}); ii_c = π* log2(2^N π*). **π* does not go to 0 with ε**.
- **Cuts**: with M the voters whose input to S is cut and J those whose input from S is cut, φ_c = π*[log2(P_{s0}(y*)/g_c(M)) + Σ_{j∈J} log2(2 B(x_j | c0*))] (a minority voter in J contributes log2(2ε) < 0) and φ_e = (1 − ε)^n P_a [log2(P_a/g_e(M)) + |J| log2(2(1 − ε))] (negative only for J = ∅ and g_e(M) > P_a, #1502's condition).
- **Weakest cut (closed form)**: out(S ∪ R), R a set of r majority voters; Φ_true = π*[μ ℓ + (n − r* − μ) h] with ℓ = log2(2ε), h = log2(2(1 − ε)), r* the minimizer of the normalized value.

## Results

- **H1 SUPPORTED.** At 2,820 of 2,820 points every previous state has p(s | c) > 0 (from PyPhi's own TPM) and `pyphi.Subsystem(net, s)` is accepted with no patch and no config change (C2 repeats #1502's ε = 0 refusal: 168 of 168).
- **H2 SUPPORTED.** The specified effect state is (a*, s0^n) and ii_e equals the formula within 1e-9 at 2,820 of 2,820 points. (The unconstrained effect repertoire PyPhi uses is the *joint* mean over all 2^N states, which is what makes λ appear.)
- **H3 SUPPORTED.** The derived scan of the effect hub value over η changes sign exactly for the 15 of 84 voter patterns with t(x) = 0, at every ε of the grid; f > ½ for all 8 rules.
- **H4 SUPPORTED.** At the 300 onset probes the effect state is (0, s0^n) below η* and (1, s0^n) above; at the 2,070 points of patterns without an onset it is (1, s0^n).
- **H5 SUPPORTED.** η*(x; ε) is non-decreasing in ε, strictly increasing from ε = 0.01, and |η*(x; 1e-6) − η*(x; 0)| < 1e-9 for all 15 patterns. The shift from ε = 0 is at most 5.4e-8 at ε = 0.01, 7.2e-5 at ε = 0.1, 0.0007–0.0019 at ε = 0.25 and 0.0121–0.0196 at ε = 0.4 (table below).
- **H6 SUPPORTED.** PyPhi's cause state is (c0*, y*) and ii_c = π* log2(2^N π*) at 2,820 of 2,820 points; 980 of them have a tie 2k = n (see Caveats).
- **H7 SUPPORTED.** At ε = 1e-6 (504 points): ii_c is within 1e-5 of its ε → 0 limit and positive; max_c p(s | c) = P_{s0}(y*) ε^μ (1 − ε)^{n − μ}; ii_e is within 2nε (relative) of #1502's effect-side formula wherever the two hub values agree. The state's probability goes to 0, its cause does not.
- **H8 SUPPORTED.** The true minimum over all cuts is negative at 248 of 248 disagreeing-state points: −11.63 to −2.46 at ε = 1e-6, −1.94 to −0.159 at 0.05, −0.461 to −0.060 at 0.25, −0.119 to −0.025 at 0.4. The effect-side condition g_e(M) > P_a(x) plays no role in the sign.
- **H9 SUPPORTED.** At 302 of 302 points and for all 60,764 partitions PyPhi's cause φ equals φ_c(M, J) and its effect φ equals φ_e(M, J) within 1e-9.
- **H10 SUPPORTED.** (a) The derived list's minimum equals the closed form (Φ and tie set) in 3,480 of 3,480 (state, ε, η, c0) combinations over the whole cheap grid; (b) PyPhi's true minimum equals the closed form at 248 of 248 points, with one tied cut at every point. r* follows the derivation: for one minority voter r* = n − 1 (the cut in(minority voter)); for the n = 4 states with two minority voters r* switches from 0 (cut out(S), ε = 0.05, 4 points) to 2 (ε = 0.25, 4 points) exactly as the formula says.
- **H11 SUPPORTED.** At 54 of 54 points of the agreeing states A, B, C (n ≤ 3), every PyPhi φ_c ≥ 0 and Φ_true < 0 iff some M has g_e(M) > P_a(x). That is the case at 4 points (state B of 1of2 and 1of3, η = 0.45, ε = 0.05 and 0.25; Φ_true from −0.066 to −0.025) and Φ_true > 0 at the other 50 (up to +0.084).
- **H12 SUPPORTED (descriptive).** PyPhi's `sia` equals the list-order scan that stops at the first partition that is not positive at 302 of 302 points. It equals the true minimum at 56 of 302: all 54 agreeing-state points and 2 disagreeing ones (ε = 0.4). At the other 246 disagreeing-state points `sia` is higher than the true minimum by 0.0003 to 2.64 (never Null). Example: 1of3, hub 0, voters 0 0 1, ε = 1e-6, η = 0.15: true minimum −11.626, `sia` −8.988; w211q2, hub 0, voters 1 0 0, ε = 0.25, η = 0.15: true −0.2077, `sia` −0.0204.
- **H13 SUPPORTED.** At ε = 1e-6 Φ_true is below −0.1713 at 56 of 56 points, and Φ_true rises strictly with ε in 68 of 68 (state, η) groups.
- **C1, C2, C3 PASS.** The TPM builder equals `input_tpm` at ε = 0 and the derived columns at ε = 0.1; at ε = 0 PyPhi refuses all 168 disagreeing states and accepts O, A, B, C; the derived partition list equals PyPhi's as a sequence for N = 3, 4, 5.

### Onset η*(x; ε) (effect hub value switches 0 → 1), the 15 patterns with t(x) = 0

| rule, x | ε = 0 | 0.01 | 0.1 | 0.25 | 0.4 |
|---|---|---|---|---|---|
| 2of4, one voter 1 (4 patterns) | 0.400971649 | 0.400971650 | 0.400984024 | 0.401975703 | 0.417480612 |
| w211q2, 001 and 010 | 0.435375486 | 0.435375540 | 0.435447254 | 0.437322539 | 0.451611354 |
| w2111q2, 0001 / 0010 / 0100 | 0.380145951 | 0.380145952 | 0.380159811 | 0.381271097 | 0.398816614 |
| w3211q2, 0001 / 0010 | 0.366082791 | 0.366082792 | 0.366097285 | 0.367259628 | 0.385699198 |
| w3211q3, 0001 / 0010 | 0.427150765 | 0.427150765 | 0.427159877 | 0.427889874 | 0.439267278 |
| w3211q3, 0011 | 0.410770677 | 0.410770678 | 0.410780988 | 0.411607599 | 0.424644692 |
| w3211q3, 0100 | 0.373534030 | 0.373534031 | 0.373547432 | 0.374622857 | 0.391849115 |

(Full table, including ε = 1e-6 and 0.05, in `results/run_output.txt`.) The onset is the same for hub 0 and hub 1 and does not care that the voters disagree.

## What this says about #1502

- **Reachability.** "No possible cause" (probability exactly 0) holds only at ε = 0. At any ε > 0 the state is merely improbable (probability ∝ ε^μ).
- **Effect side: continuous.** Specified effect state, ii_e and the onset converge to #1502's (H5, H7c). The condition t(x) = 0 for an onset is unchanged.
- **Cause side and Φ: not continuous.** #1502's counterfactual took Φ = min(0, φ_e) with an empty cause. The ε → 0 limit of the noisy network has a finite cause and a Φ that goes to −∞; #1502's counterfactual values are not its limit.
- **Sign of Φ.** For disagreeing states the sign is set by the cause side (a minority voter exists at every disagreeing state) and is negative everywhere; #1502's effect-side condition g_e(M) > P_a(x) still gives the exact per-cut effect φ (H9) but no longer decides the sign. For agreeing states it still decides it (H11).

## Disclosures

- Before writing the hypotheses I read (did not run) PyPhi's `new_big_phi/__init__.py`, `subsystem.py`, `repertoire.py`, `tpm.backward_tpm` and `validate.state_reachable`, and #1502's output. No code of this study existed when the hypotheses were committed. Amendment 1 (committed before any run) fixes H12's stop test to PyPhi's `is_positive` (a φ below PyPhi's precision counts as 0), which I read after committing.
- One `--quick` run (2 rules, 280 points) was seen before the full run; it passed everything. The full run was run once; no code changed between them.
- `sia` is reported next to the true minimum, not studied (FS-65 audits it). H12 only re-checks #1500's stop rule.
- PyPhi was built with a stub `graphillion`. My local `git commit` of the hypotheses failed (no git identity on the box); the commits `c3df11f1` and `d0a6326d` were made by pushing the file through the GitHub connector.

## Caveats

- n ≤ 4, one family of rules (monotone threshold rules, f > ½, every voter pivotal). The cut checks cover 28 states for n ≤ 3 (ε = 1e-6, 0.05, 0.25, 0.4; η = 0.15, 0.45), 24 states for n = 4 (rules 1of4 and w3211q3; ε = 0.05, 0.25; η = 0.25) and the agreeing comparator for n ≤ 3. The derived-list check (H10a) covers all 168 states at all 15 (ε, η) pairs of the cheap grid, but without PyPhi.
- **Ties in the cause state.** When k = n/2 the two c0 values tie. PyPhi picks one by floating-point rounding: over the 40 tie points of the cut checks it picked c0 = 1 at 22 and c0 = 0 at 18 (for n = 4: c0 = 1 at ε = 0.05 and c0 = 0 at ε = 0.25, for both rules). All results are evaluated at the state PyPhi picked, and the closed form holds for each pick.
- ε = 0.4 and ε = 1e-6 are the edges of the tested range; the closed form is not tested for n ≥ 5 or between the grid values (it is derived for all 0 < ε < ½).
- The H12 stop rule is checked only at the 302 cut-check points, all with PyPhi's `SET_UNI/BI` list order.
