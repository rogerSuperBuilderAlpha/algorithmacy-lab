# five_count_profiles: which five-party count-only rules hang together?

Five parties copy a mediator S; S' = h(P1..P5) where h depends only on how many parties say 1 (a profile of six outputs
h(0)..h(5)). The 62 non-constant profiles were scored in `five_party_ties`. This study writes predictions about them, from the four-party
pattern, before scoring them against those stored numbers. No new PyPhi runs.

```
python org_frontier/studies/five_count_profiles/score.py --write     # scores H1-H6 from the stored rows
python org_frontier/studies/five_count_profiles/posthoc.py --write   # post hoc follow-up
```

**Result: four of six pre-registered predictions supported, two refuted.** 48 of 62 profiles bind under some tie choice (H1 held, 44-56).
All 10 profiles of the "middle" set fail to bind (H2 held), but four more fail too (H3 refuted: 14 non-binders, not 10). AND5, OR5, NOR5, NAND5
all bind (H4). A profile and its reverse-complement have the same best-tie Φ in 62 of 62 (H5) but the same default Φ in only 46 of 62 (H6 refuted).

Files: [hypotheses.md](hypotheses.md) (commit `7d68c79c`), [FINDINGS.md](FINDINGS.md), [results/score.json](results/score.json),
[results/posthoc.json](results/posthoc.json), [BACKLOG.md](BACKLOG.md).
