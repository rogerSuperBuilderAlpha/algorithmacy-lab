# State of the model-paper search

Read this file first after any break. Then read `SPEC.md` and `LEDGER.tsv`. Do not rely on the chat.

- **Stage:** S4 running (6 Dec 2026): 12 copies in hand, four readers launched. Next: score the 12 from their notes and pick at most 6 for the full read.
- **Spec:** frozen in `SPEC.md`.
- **Recall test:** 3 of 5 after wave 1 (the blind figure); 5 of 5 after wave 1b, which was written knowing the misses. Detail in `SEARCH_LOG.md`.
- **Counts:** long list 63; screened 63 (12 to skim, 28 in reserve, 23 out); skimmed 0; read in full 0; shortlisted 0.
- **Copies.** Seven of the first twelve have a copy: L09, L11, L14, L19, L21, L22, L32. Five have none today and are held for Roger: L01 (no IEEE licence), L18 (purchase page), L26 (bot checks at PMC and the BMJ), L41 (no Nature licence), L58 (JSTOR terms page). Five reserves took their places: L17, L20, L33, L38, L43. Two more reserves were tried and had no copy: L31, L15.
- **Where the copies are:** `~/iit-playground/dxd_animation_local/pdfs/model_search/<key>/<key>.pdf` and `.txt`; rows in `FETCH_LOG.tsv`. L20 and L21 are scans; their `.txt` is OCR, so every quotation from them is checked against the page image.
- **Readers (S4):** R1 vera2004theatrical, sawyer2004creative, zagal2006collaborative. R2 barrett1998codacreativity, cahnmann2003craft, boland2008managing. R3 kamoche2001minimal, miller2007designing, dorst2015frame. R4 hatch1999exploring, singh2012brand, kapur2016aviation. Each writes `reads/<key>.md` and runs `python3 -I tools/qc.py <key>`.
- **Searching is closed.** The spec allows one revision and it has run.
- **Departures from the plan:** channel B split in two; raw returns kept outside the repository; wave 1b searched Crossref; ten searchers, not seven; five skim papers replaced by reserves for want of a copy.
- **Next action:** when the four readers return, run `python3 -I tools/qc.py --all`, read the notes, score the 12 on the scorecard, and read the top six in full by hand (S5).
