# State of the model-paper search

Read this file first after any break. Then read `SPEC.md` and `LEDGER.tsv`. Do not rely on the chat.

- **Stage:** S1 done; S2 (recall test) failed the rule, 3 of 5; wave 1b running since 10:45 on 6 Dec.
- **Spec:** frozen in `SPEC.md`. Controls confirmed from abstracts for seven of nine; two have no abstract in OpenAlex.
- **Exclusions:** 16 chosen models by author and year (SPEC §3) and 50 DOIs in `excluded_dois.tsv`.
- **Counts:** long list 28 (A 4, B1 15, B2 3, C 14, D 8, E 3, F 4, before merging duplicates); screened 0; skimmed 0; read in full 0; shortlisted 0.
- **What went wrong in S1:** OpenAlex's free daily budget for list queries ran out (it resets at midnight UTC; single-record lookups still answer). B1 ran 11 of 20 crafts, B2 10 of 24 sources, E 6 of 24 venues. Scholar Gateway refused every call; Consensus worked.
- **Recall test:** controls 1, 2 and 6 returned; 3 and 5 not. Control 3 has 135 citations and every wave-1 query carried the floor of 150, so it could not return. Control 5's venue and source were in no query.
- **Wave 1b (the one revision the spec allows):** three searchers on Crossref (`tools/cr.py`) with OpenAlex single-record lookups (`tools/oa.py rec`): B3 (crafts not yet run), E2 (venues not yet run, plus human-factors and intelligent-systems venues), G (crafts carried to the design of machines and interfaces).
- **Departures from the plan:** channel B split in two; raw returns kept outside the repository; wave 1b searches Crossref, whose citation counts are lower, so every kept row is checked against OpenAlex by DOI.
- **Next action:** when B3, E2 and G return, run `python3 -I tools/merge.py`, record the recall result, then screen the long list by hand (S3). Screening starts whatever the recall result: the spec allows one revision only.
