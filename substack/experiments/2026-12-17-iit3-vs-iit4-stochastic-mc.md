# Tiny execution noise breaks every 3-node vs 2-node major-complex tie in IIT 4.0—in favor of the triad—while leaving all 288 non-binding forms at zero

*Study: [`org_frontier/studies/iit3_vs_iit4_stochastic_mc/`](../../org_frontier/studies/iit3_vs_iit4_stochastic_mc/)*

In our full census of all 4,096 three-node Boolean wiring forms (`iit3_vs_iit4_4096`), IIT 3.0 and IIT 4.0 agreed on whole-system integration 93% of the time, yet disagreed sharply in three places:

1. On the 40 all-links-live strict-mediation forms, their strict 3-node major complexes had **0/40 overlap**—IIT 3.0 picked the 16 aligned AND/OR forms, while IIT 4.0 picked the 8 XOR/XNOR forms and tied a 2-node pair at `Φ = 2.0` on the 16 aligned AND/OR forms.
2. Across all 4,096 forms, **240 forms (7 orbits)** had exact 3-node vs 2-node major-complex ties in IIT 4.0.
3. **288 strongly connected non-binding forms (7 orbits)** had positive whole-system `Φ` in IIT 3.0 but exactly zero in IIT 4.0.

We pre-registered six hypotheses testing whether uniform execution noise (`ε ∈ {0.001, 0.01, 0.05, 0.10, 0.20}`) washes out or widens these splits. Five of the six hypotheses were refuted—and every refutation revealed something cleaner than we expected.

## 1. Every single IIT 4.0 tie breaks in favor of the 3-node triad—because of a 1-bit cliff in 2-node subsets

We predicted that noise would favor 2-node subsets over 3-node triads. The exact opposite happened: at `ε = 0.001`, **all 7 tied orbits (240/240 forms)** broke their ties with zero exceptions, and **all 7 resolved strictly in favor of the 3-node triad**.

Digging into why uncovered a genuine mathematical and software surprise inside PyPhi 4.0 (`pyphi/new_big_phi/__init__.py:291–295`):
- On a deterministic 2-node subsystem, cutting both links (`Φ = 2.0`, normalized `Φ = 1.0`) ties cutting one link (`Φ = 1.0`, normalized `Φ = 1.0`).
- PyPhi 4.0's `sia_minimization_key` breaks normalized-`Φ` ties by *maximizing* raw `Φ`, so it reports `Φ = 2.0` at `ε = 0`.
- The instant you add `ε = 1e-6` of noise (at PyPhi's default `PRECISION = 12`), the one-link cut's normalized `Φ` dips `2 × 10⁻¹²` below the two-link cut's, and the 2-node subset's `Φ` **drops discontinuously by a full 1.0 bit** (`2.000000 → 0.999997`), while the 3-node triad stays continuous (`1.999990`) and wins cleanly.

On the 40 strict-mediation forms, this immediately lifts IIT 3.0 vs IIT 4.0 strict 3-node overlap from **0/40 to 16/40** (all 16 aligned AND/OR forms) at every noise level from `0.001` to `0.20`.

## 2. The 288 non-binding forms never turn positive in IIT 4.0

We expected small noise to rescue IIT 4.0 whole-system integration on most of the 7 strongly connected non-binding orbits. Instead, **0 of 7 orbits (0/288 forms)** flipped positive at `ε = 0.01`, `0.05`, or `0.10`: IIT 4.0 stayed identically `0.000000`, while IIT 3.0 stayed positive on all 7/7 (and even jumped sharply on 6 of 7 as off-attractor states became reachable). The 288-form non-binding gap is not a zero-noise quirk—it is a noise-robust structural boundary between IIT 3.0 and IIT 4.0.

## 3. Only strict-mediation XOR/XNOR stays permanently IIT-4.0-only

Among the 3 IIT-4.0-only XOR orbits (120 forms), noise flips IIT 3.0 to strict 3-node major complex on 2 of 3 (96 forms), leaving only orbit 106 (24 forms, including all 8 strict-mediation XOR/XNOR forms) permanently IIT-4.0-only. Meanwhile, XOR turns out to be dramatically more noise-resilient than aligned AND/OR: at `ε = 0.20`, XOR still retains 52.3% of its `ε = 0.01` integration in IIT 4.0 and 77.9% in IIT 3.0, whereas aligned AND/OR drops to 32.2% in IIT 4.0.

## Upstream PyPhi findings

Running both versions across 167 noisy `(form, ε)` pairs also surfaced concrete upstream PyPhi 4.0 issues logged in `results/pyphi_audit.json`: the `PRECISION`-dependent 1.0-bit discontinuity in `sia_minimization_key`, 13 noisy negative-`Φ` permutation-symmetry breaks (down to `-3.971687`), 19 noisy `system_state` tie ambiguities with up to a `2.260673`-bit spread, and 265 noisy `NullPhiStructure` `AttributeError` hits in `maximal_complex()`.
