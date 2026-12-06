# Does the two-ends rule still predict which count profiles bind, at three and six parties?

Follow-up to `five_count_profiles` and `five_party_ties`. At five parties, the 14 count profiles that never bind are exactly the ones where a party is not pivotal at the all-off party state and not pivotal at the all-on party state (rule R). That reading was noticed after the fact on stored five-party rows. This study pre-registers the same rule and tests it with new PyPhi runs at three parties (all 14 non-constant profiles) and on a 48-profile six-party sample closed under reverse-complement.

```
python org_frontier/studies/rule_r_beyond_five/run.py --write --jobs 6
python org_frontier/studies/rule_r_beyond_five/score.py --write
```

**Result: H1–H6 held; H7 was refuted.** All 24 sampled six-party profiles that rule R says should fail did not bind (24 of 24), and all 24 that it says should bind did bind (24 of 24). At three parties the rule matched all 14 profiles: the only non-binders are 0011 and 1100. Reverse-complement pairs had equal best-tie Φ in all 24 sampled orbits. AND6, OR6, NOR6 and NAND6 each had best-tie Φ = 6.0. No profile had an effect-side tie. The 62 tables did not finish in under 40 minutes: the sum of per-table times is 272043.47 s.

Files: [hypotheses.md](hypotheses.md) (commit `0a09ecb1` on `study/rule-r-beyond-five`), [FINDINGS.md](FINDINGS.md), [results/results.json](results/results.json), [results/score.json](results/score.json), [BACKLOG.md](BACKLOG.md).
