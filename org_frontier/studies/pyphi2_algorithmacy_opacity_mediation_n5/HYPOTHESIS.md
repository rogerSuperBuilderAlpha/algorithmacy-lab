# Study 43: Five-Unit Full Phi-Structure Under Dyadic Oracy, Moderated Literacy, and Opaque Algorithmacy

## Motivation

Roger Hunt distinguishes three coordination regimes: oracy (direct dyadic environment), literacy (moderated symbolic dyadic environment), and algorithmacy (opaque, cooptive, irreducibly mediated triadic environment). This study evaluates full cause-effect structures (phi_s, big_phi, distinction counts, and relation counts) on 5-unit substrates across four coupling strengths (0.2, 0.5, 0.8, 0.95) on both PyPhi 2.0 main (bffcf18e) and PR #185 (20f48af6).

## Pre-Registered Hypotheses

- H1: At high coupling (c >= 0.8), mean big_phi and mean distinction count are strictly higher for moderated_literacy and dyadic_oracy than for opaque_algorithmacy.
- H2: Mean phi_s increases monotonically with coupling strength from 0.2 to 0.8 for dyadic_oracy and moderated_literacy, while opaque_algorithmacy stays near zero across coupling strengths.
- H3: PR #185 matches main to within 1e-12 on all phi_s evaluations and on all big_phi evaluations where phi_s > 0, with 0/4 permutation invariance failures.
