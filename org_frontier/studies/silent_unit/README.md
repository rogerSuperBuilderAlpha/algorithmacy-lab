# Does an always-off unit change PyPhi's verdict about the other units?

Follow-up to `shared_flip`, whose pre-registered control failed: the six-unit system (with an always-off noise unit N) gave a different
value than the five-unit `noisy_readers` system for the same group. The untested explanation was that PyPhi treats a unit outside a
group as unconstrained in the past, so a silent unit still adds noise. This study tests it directly on the subgroup {S, P1, P2},
"and" readers, quota pair (2,1), r = 0.1, L = 1.

```
python org_frontier/studies/silent_unit/run.py --quick   # CI: the two controls only (REF and WIRE), ~3 s
python org_frontier/studies/silent_unit/run.py --write   # full run: 6 pre-registered outcomes + post-hoc exploration, ~6 s
```

The CI quick check is narrower than the full run: it recomputes only the two controls (REF 1.2363795, WIRE 0.2906019). The full
run stops without scoring if either control is off by more than 1e-6 (it did not stop).

**Result: H1, H3, H4 supported; H2, H5, H6 refuted.** An unconnected silent unit changes nothing (1.2363795 both ways). The value in
the shared-flip system, 0.2906019, is identical to 1e-9 for coin levels 0.1, 0.3, 0.5 and 0 (so it depends on the wiring, not on
the coin's behaviour). But an always-off unit wired in through an OR gate (P' = S AND (L OR Z)) changes nothing either, and the
"or" system shows no change at L = 0. The explanation as stated is therefore not confirmed: wiring a silent unit in only lowered φ
where the silent unit makes the parties' output depend on it (the XOR), and the post-hoc exploration shows it is state dependent.

Two amendments to `hypotheses.md` were made before any outcome was seen (unreachable states, see the file). Files:
[hypotheses.md](hypotheses.md), [FINDINGS.md](FINDINGS.md), [results/results.json](results/results.json), [BACKLOG.md](BACKLOG.md).
