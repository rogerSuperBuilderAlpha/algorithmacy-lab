# Backlog — weighted_quorum_correlated_noise

1. **Map the exact `(η, ρ)` island where interior quorums break the membership law**: Fine-grid sweep around `η ∈ [0.30, 0.48], ρ ∈ [0.50, 0.95]` for `1111q2` and `2211q3` (and check whether `211q2` or `3221q4` also cross `ratio = 1.0` at intermediate `ρ`).
2. **Test whether `n = 5` interior counting quorums (2-of-5, 3-of-5) also gain a unique full-group core under partial correlation**: Does the `1111q2` disagreement-state (`10000`) mechanism generalize to higher `n`, or is it specific to non-self-dual even-`n` interior quorums?
3. **Compare common-shock mixture against pairwise/Gaussian-copula correlation**: Check whether the H3 full-group core and H2 mid-`ρ` spikes depend on the all-or-nothing shock structure or persist under smooth pairwise error correlation.
4. **Upstream PyPhi PRs**: Open focused PRs on `wmayner/pyphi` for `PYPHI-1` (negative `sia.phi` short-circuit asymmetry), `PYPHI-2` (`maximal_complex()` `NullSystemIrreducibilityAnalysis` default + tie exposure), `PYPHI-3` (`partition_scheme == "GENERAL"`), and `PYPHI-4` (lazy `graphillion` import for Python 3.13).
