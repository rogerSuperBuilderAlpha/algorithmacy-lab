# State of the model-paper search

Read this file first after any break. Then read `SPEC.md` and `LEDGER.tsv`. Do not rely on the chat.

- **Stage:** S3 done (6 Dec 2026, 11:20). S4 next: fetch full texts of the 12 skim papers, then four readers.
- **Spec:** frozen in `SPEC.md`.
- **Recall test:** 3 of 5 after wave 1 (the blind figure); 5 of 5 after wave 1b, which was written knowing the misses. Detail in `SEARCH_LOG.md`.
- **Counts:** long list 63; screened 63 (12 to skim, 28 in reserve, 23 out); skimmed 0; read in full 0; shortlisted 0.
- **The 12 to skim (ledger keys):** L01, L09, L11, L14, L18, L19, L21, L22, L26, L32, L41, L58. First reserves: L31, L38, L06, L20.
- **Searching is closed.** The spec allows one revision and it has run. OpenAlex list queries are blocked until midnight UTC; single-record lookups work. Setting `OPENALEX_API_KEY` in the environment would lift the block (`tools/oa.py` reads it).
- **Departures from the plan:** channel B split in two; raw returns kept outside the repository; wave 1b searched Crossref; ten searchers in all, not seven.
- **Access so far:** OpenAlex marks 10 of the 12 as closed; L26 is free at the publisher and L14 has a repository copy.
- **Next action:** fetch the 12 (open copies first, then the Bentley proxy in Chrome under R38) into `~/iit-playground/dxd_animation_local/pdfs/model_search/`; then launch four readers, three papers each, to fill `reads/<key>.md`.
