# quorum_correlated_errors — hypotheses (fixed before computing)

**Question (OPEN_QUESTIONS O01, the "correlated errors" remainder).** Probe 464
(`org_frontier/probes/weighted_quorum/input_noise/`) showed that independent
errors in how the mediator reads each party give the 2-of-3 majority hub a
positive whole-system Φ (0.026981 at η = 0.1), where the noiseless hub has
Φ = 0. Do the same errors still do that when they are correlated across
parties?

**Already known (cited, not reopened).**
- Probe 457 (`weighted_quorum/`): commit noise (S's output flipped with
  probability ε) gives zero whole-system Φ on every mixed class, majority
  included, at every ε < 0.5.
- Probe 464: independent input errors at η = 0.1: OR and AND whole Φ
  1.854569 with core {S, P1, P2, P3}; majority whole Φ 0.026981, core a
  dyad; weighted (1,1,2,2) quotas 2 and 5 whole Φ 0.015905, core
  {S, P3, P4}.

**Forms (fixed).** The five Probe 464 forms, built with that probe's
`table_of`, `labels_for`, `cm_numeric`: OR (1,1,1) quota 1; majority
(1,1,1) quota 2; AND (1,1,1) quota 3; weighted-2 (1,1,2,2) quota 2;
weighted-5 (1,1,2,2) quota 5. Node 0 is the mediator S; every party copies
the actual S.

**Error model (fixed).** Common-shock mixture. With probability ρ one shared
coin decides for all inputs at once: every observed bit is flipped
(probability η) or none is (1 − η). With probability 1 − ρ each observed
bit flips independently with probability η. Each single input's flip rate
is η at every ρ; ρ sets how correlated the flips are.

P(y | x) = ρ [η·1(y = ¬x) + (1 − η)·1(y = x)] + (1 − ρ) η^d (1 − η)^(n − d),
d = Hamming distance of x and y. P(S′ = 1 | x) = Σ_y f(y) P(y | x).

**Grid (fixed).** η ∈ {0.1, 0.2}; ρ ∈ {0, 0.25, 0.5, 0.75, 1}. 5 forms × 10
cells = 50 cases.

**Readings.** Whole-system Φ = max over reachable states (`classify`).
Selected core per reachable state from `new_big_phi.maximal_complex`;
the "maximizing cores" are the cores whose φ equals the largest core φ over
reachable states, as in Probe 464's `read_case`. PHI_EPS from the classifier.

**Controls (abort if any fails).**
- C1: Probe 457's `gate_c1` passes.
- C2: at ρ = 0, η = 0.1 the TPM equals Probe 464's `input_tpm` entrywise
  (1e-12), and whole Φ matches: majority 0.026981, OR and AND 1.854569.
- C3: at ρ = 1 the majority TPM equals the commit-noise TPM (deterministic
  majority output flipped with probability ε = η) entrywise (1e-12).

## H1 — perfectly correlated errors give majority zero Φ

Majority whole Φ ≤ PHI_EPS at ρ = 1, for η = 0.1 and η = 0.2.
(Reason: majority is self-dual, so a shared flip of every input flips the
output, which is commit noise; C3 checks the equality, and Probe 457 found
commit noise leaves majority at zero.)

## H2 — any independent share keeps majority positive

Majority whole Φ > PHI_EPS at every ρ ∈ {0, 0.25, 0.5, 0.75}, both η.

## H3 — majority Φ falls as correlation rises

Majority whole Φ is strictly decreasing across the five ρ values, at each η.

## H4 — OR and AND keep the full group

At every (η, ρ), every maximizing core of OR and of AND is {S, P1, P2, P3}.

## H5 — OR and AND read the same

|Φ_OR − Φ_AND| ≤ 1e-6 at every (η, ρ).

## H6 — majority never binds the full group

At no (η, ρ) is a maximizing core of majority equal to {S, P1, P2, P3}.

## H7 — the weighted rules keep the heavy pair

At every (η, ρ), every maximizing core of weighted-2 and of weighted-5 is
{S, P3, P4}.

## Predictions

H1–H7 all expected to hold. Any that fails is reported as refuted. Values not
named above (OR at ρ = 1, weighted whole Φ by ρ) are reported as descriptive.
