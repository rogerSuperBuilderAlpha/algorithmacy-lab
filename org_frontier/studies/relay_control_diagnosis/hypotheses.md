# Why did three_relays fail its control? A diagnosis

Fixed before this study's computation (Nov 28, 2026).

## Gap

The `three_relays` run (hypotheses `aca6ce15`) stopped on its own control: with every relay's flip chance at 0 it gave whole Φ 2.000000 for
OR3 at r = 0 and 1.458000 at r = 0.1, where the control expected 1.0 and 0.729 ("`delay_quorum` d = 3"); MAJ3 matched (0.026981). The
OR3 values are exactly twice the expectation. Two explanations: (a) the control expectation was wrong, or (b) a factor-2 bug in the code.
This study decides between them by code inspection and a minimal, hand-checkable case. It does **not** re-score the original run.

## Model

The three-relay chain of `three_relays` at q = 0 (S, P1–P3, then relays B1–B3; the parties read the last relay), compared with
`delay_quorum`'s own code (`delay_tpm`, `read`). Case checked in detail: OR3, r = 0, state all zeros (0,0,0,0,0,0,0), at which the failed
run's whole Φ of 2.0 is reached (the failed run's log has whole 2.000000; this state gives 2.0 in a timing run done before this study was written,
which is the only number from the failed run's code that I have seen besides the log). The full-search comparison uses
`full_search_cut.run.analyse`: every cut of the group evaluated with PyPhi's `evaluate_partition`, and PyPhi's own `sia`.

Control (a gate; the run STOPS, writes the failure and scores nothing if it fails): `delay_quorum/results/results.json` still holds OR3 r = 0
whole Φ 3.0 at d = 0 and 1.0 at d = 1, and OR3 r = 0.1 0.729 at d = 1, to 1e-6.

## Outcomes (threshold 1e-6 unless stated)

- H1 (inspection): `delay_quorum/results/results.json` has rows for d = 0, 1, 2 only, so "`delay_quorum` d = 3" was never a computed value.
- H2: `three_relays` code reproduces `delay_quorum` where it has data: whole Φ at one and two relays with every q = 0 equals `delay_quorum`
  at d = 1 and d = 2 for OR3 r = 0 (1.0), OR3 r = 0.1 (0.729) and MAJ3 r = 0.1 (0.026981): all 6 comparisons.
- H3: `delay_quorum`'s own TPM builder (`delay_tpm`, d = 3), not `three_relays`' wrapper, gives φ = 2.0 for OR3 r = 0 at the all-zero state.
- H4: the full search over every cut at that state gives the same φ as PyPhi's `sia` (2.0), to 1e-9: no early-stop inflation.
- H5 (hand-checkable): at the all-zero state of OR3 r = 0, the number of links severed by PyPhi's reported cut (ones in its cut matrix) equals φ,
  at one, two and three relays (1, 1 and 2 links).

## Decision rule (stated now)

- Verdict "wrong control expectation": H1, H2, H3 and H4 all supported. The 3-relay value is a property of the system, `delay_quorum` never had d = 3.
- Verdict "code bug": H2 refuted (the code disagrees with `delay_quorum` where both have data) or H3 refuted (the wrapper and `delay_quorum`'s builder disagree).
- Verdict "PyPhi's early stop": H2, H3 supported and H4 refuted with the full search lower.
- Any other pattern: reported as unresolved.

Scored as written; a refuted outcome is reported as refuted. Anything computed afterwards is labelled post hoc.
