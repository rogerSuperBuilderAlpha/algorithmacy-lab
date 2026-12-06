# State of the model-paper search

Read this file first after any break. Then read `SPEC.md` and `LEDGER.tsv`. Do not rely on the chat.

- **Stage:** done, twice (6 Dec 2026). Round one produced `SHORTLIST.md`. Round two, which Roger asked for the same day, skimmed 13 more papers, updated `SHORTLIST.md` and added `STRUCTURES.md`. On 7 Dec Roger delegated the choice; the model is Vera and Crossan (2004) (`../library/triage/DECISIONS.md`, R40, M1–M4).
- **Spec:** frozen in `SPEC.md`. One departure by Roger's instruction: the cap of 12 on the skim was lifted for round two.
- **Shortlist:** 1 Vera and Crossan 2004 (19 of 20); 2 Kamoche and Cunha 2001 (19); 3 Barrett 1998 (18). Alternates, both new in round two: Chang and Ungar 1993 (17; carded in the DXD library, distance 0); Weick 1998 (16). Displaced: Singh and Sonnenburg 2012 (16); Sawyer 2004 (16). Nearest miss: Hatch 1999 (15).
- **Recommendation:** Vera and Crossan as the model, with Chang and Ungar read beside it for the strategies section (`STRUCTURES.md`, "Which one to explore").
- **Counts:** queries 271; long list 63; screened 63 (40 passed, 23 out). Round one: skimmed 12; out on length 1; scored 11; read in full 6. Round two: of the 28 left, copies of 13; skimmed 13; out on length 7; scored 6; read in full 2. Both rounds: skimmed 25; out on length 8; scored 17; read in full 8; not obtained 15.
- **Recall test:** 3 of 5 after wave 1 (the blind figure); 5 of 5 after wave 1b, which was written knowing the misses.
- **What the result does not show:** four of the five shortlisted papers draw on improvisation and the fifth is from our own field; three of the five were controls named in the plan; 15 papers were never read (table in `STRUCTURES.md`).
- **Checks (6 Dec):** all 25 skimmed papers have Crossref records with no update notice (24 journal articles, one proceedings article); none of the 25 DOIs is on the exclusion list; two are carded in the DXD library (L16, L42); `tools/qc.py --all` reports 0 quotations not found in 25 notes.
- **Reading copies:** `~/iit-playground/dxd_animation_local/pdfs/model_search/<key>/`, outside the repository; `<key>_flow.txt` is the reading-order text. Five copies are scans read from OCR (L21, L20, L42, L16, L37). L62 is a preprint.
- **Departures from the plan:** channel B split in two; raw returns kept outside the repository; wave 1b searched Crossref; ten searchers, not seven; five skim papers replaced by reserves for want of a copy; a second skim round; eight full reads, not six.
- **Fetching, for the next run:** publishers, PubMed Central and Europe PMC refuse scripted requests; PubMed Central opens in the browser. The browser saves one scripted download a tab. `tools/fetch_ms.py` now sends a generic client name; round one's fetches sent the library tool's name, which names this project.
- **Commits:** local only, on `submission/dxd-animation-model`; nothing pushed.
- **Next action:** none in this run. Open for Roger: the 15 unread papers (six he can download, nine by interlibrary loan). Cornelissen (2004) was read on 7 Dec: it does not count against Vera and Crossan's form, but it sets two tests R34's opening reframe should answer (`STRUCTURES.md`).
