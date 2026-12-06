# Search log: model-paper search

Every query of the run, with its date, source and count. The full returns are in
`~/iit-playground/dxd_animation_local/model_search/raw/<channel>/`, one file a query, and each channel's
`_log.tsv` there holds its filter strings. They stay outside the repository because they hold publishers'
abstracts.

## Before the spec was frozen (6 Dec 2026, OpenAlex, planning)

| What | Query | Result |
|---|---|---|
| Control records | title search for nine known papers, one request each | 9 of 9 found; citation counts in SPEC §4 |
| Pilot, bare phrase | title "lessons from", ≥ 150 citations, articles and reviews | 2,300 works; the top eight are biomedical or general |
| Pilot, phrase with fence | title "lessons from" and abstract (design OR designers OR designing) AND (practice OR practitioners OR craft) | 65 works; none of the top twelve carries a craft to another field |
| Pilot, craft in title | title "jazz" and abstract (lessons OR implications OR metaphor), ≥ 150 citations | 8 works; 5 on target, control 1 among them |
| Pilot, loose craft words | title (magic OR magicians OR conjuring) AND (design OR interface OR science OR lessons), ≥ 100 citations | 37 works; the top eight are off target ("magic lenses", "magic bullets") |
| Control abstracts | `_controls/records.tsv` in the raw folder: the nine DOIs in one request | 9 records; 7 abstracts |

The pilots shaped the channels (SPEC §5): a craft named in the title is sharp, and a bare phrase is not.

## Wave 1 (6 Dec 2026, 09:52 to 09:56 EST): seven searchers, OpenAlex and Consensus

Every OpenAlex query carried a floor of 150 citations and was sorted by citations. The filter string of each
query is in `SEARCH_LOG_queries.tsv`.

| Channel | Source | Queries | Covered | Rows kept |
|---|---|---|---|---|
| A, fenced phrases | OpenAlex | 8 | all 8 planned | 4 |
| B1, performing and making crafts | OpenAlex | 16 | 11 of 20 crafts | 15 |
| B2, operations and professions | OpenAlex | 20 | 10 of 24 sources | 3 |
| C, finding aids | OpenAlex | 11 | 5 searches; reference lists of 6 aids | 14 |
| D, snowball from controls 1 and 2 | OpenAlex | 8 | both seeds and two second hops | 8 |
| E, venues | OpenAlex | 7 | 6 of 24 venues | 3 |
| F, semantic | Consensus | 6 | three fixed descriptions, three by target field | 4 |

- **OpenAlex stopped answering list queries at about 09:54.** Its message: requests with no key draw on a free
  daily budget shared by the IP address, and the budget was used up; it resets at midnight UTC. Single-record
  lookups by DOI kept answering. Channels B1, B2 and E were cut short.
- **Scholar Gateway refused all four calls** ("ACCESS_DENIED"), so channel F ran on Consensus alone.
- **Aids used by channel C:** 10.5465/amr.2005.18378876; 10.1046/j.1467-6486.2003.00410.x; 10.1111/ijmr.12047;
  10.1136/qhc.12.suppl_1.i7; 10.1111/j.1467-9310.2010.00591.x; 10.1136/qshc.2005.016444.
- **Channel F also listed 13 plausible papers under the citation floor**, in the comment lines of `rows/F.tsv`.

**Recall test after wave 1: 3 of 5** (controls 1, 2 and 6 returned; 3 and 5 not). The rule asks for 4.
- Control 3 has 135 citations. Every wave-1 query carried the floor of 150, so no query could return it. I
  set the floor and the test set on the same day and did not see the clash.
- Control 5 sits in a venue and carries a source (human teamwork) that no wave-1 query named.

## Wave 1b (6 Dec 2026, 10:01 to 10:15 EST): three searchers, Crossref with OpenAlex single records

Crossref ranks by relevance and cannot filter on citations. `tools/cr.py` fetched 100 results a query and
showed the searcher those with 60 or more Crossref citations (50 for channel G). Each kept row's citation
count is OpenAlex's, fetched by DOI.

| Channel | Source | Queries | Covered | Rows kept |
|---|---|---|---|---|
| B3, crafts not yet run | Crossref | 104 | 40 sources | 16 |
| E2, venues not yet run | Crossref | 70 | 28 venues, two queries each | 15 |
| G, crafts carried to machines and interfaces | Crossref | 25 | 20 planned pairings and 5 more | 9 |

- **What I changed after seeing the misses.** I added channel G, and I added human-factors and
  intelligent-systems venues to E2. I wrote G's query words knowing which controls had been missed, so wave 1b
  is not a blind test.
- **One slip.** The E2 searcher read the first three lines of `rows/A.tsv` to check the format. It reports that
  nothing from that file entered its rows.
- **One near miss, left out by gate 2:** 10.2307/41165914 (*California Management Review*, 1997), 148 citations.

**Recall test after wave 1b: 5 of 5.** Control 3 came back in G's raw return and was not kept, because it is
under the floor. The blind figure is wave 1's: 3 of 5, or 3 of the 4 controls that a query with the floor
could return.

## Long list and screen (S3)

63 papers after merging the ten channels (`LONGLIST.tsv`). I screened them by hand on 6 Dec against gates 1 to
3 and the six moves, from the abstract where OpenAlex had one: 12 go to the skim, 28 are kept in reserve and 23
are out. Each row's reason is in `LEDGER.tsv`. No row matched the exclusion list.

**Correction, 6 Dec 10:30 EST.** The clock times in the two wave headings and in the OpenAlex note were
estimates when I first wrote them, and they were wrong by up to an hour. I replaced them with the times of the
saved query files.

## Skim, full read and shortlist (S4 to S6)

- **Skim.** Four readers wrote one note for each of 12 papers (`reads/`). One paper failed the length gate. I
  scored the other 11 by hand and took six forward.
- **Full read.** I read the six in full on 6 Dec and added a section to each note. Two scores changed
  (`LEDGER.tsv`, score column).
- **Sibling lookups.** Three Crossref queries on 6 Dec named papers from the ranked papers' journals. They are
  not in `SEARCH_LOG_queries.tsv`, because they added no candidate.

| Journal (ISSN) | Query | Records |
|---|---|---|
| *Organization Science* (1047-7039) | every item published in September or October 1998 | 14 |
| *Organization Studies* (0170-8406) | "improvisation", 1999 to 2006 | 2 |
| *Organization Studies* (0170-8406) | "metaphor theatre lessons organizations", 1999 to 2006 | 51; I read the first 12 |

## Second skim round (6 Dec)

Roger asked for the rest of the papers to be scanned. That instruction replaced the spec's cap of 12 on the
skim. No new search was run; this round fetched and read papers already in the ledger.

- **Pool.** The 28 papers round one left unread: 23 reserves and 5 held for want of a copy.
- **Scripted fetch.** `tools/fetch_ms.py` looked for an open copy of each of the 23 reserves. It found one:
  the arXiv preprint of L62. For 16 it found no candidate. For six it found an address and was refused: five
  at PubMed Central, which returned a web page in place of the PDF, and one at a university repository
  (403). A second try at the five through Europe PMC was refused as well. Every attempt is a row in
  `FETCH_LOG.tsv`.
- **Browser fetch.** Through Chrome, with the Bentley proxy for publishers (R38): three papers from
  publishers (L06, L23, L37); six free or open copies from PubMed Central, which opens normally in the
  browser (L02, L05, L07, L25, L40, and L26, which was held in round one); and the publisher's version of
  L15 from the University of Michigan's repository. I accepted no terms page, passed no bot check and
  approved no browser prompt.
- **Library copies.** L16 and L42 are sources in the DXD library; I copied their PDFs from its local store.
- **Not obtained: 15.** The reason for each is in its `LEDGER.tsv` row and in `STRUCTURES.md`.
- **Client name.** The library's fetch tool sends a client name that names this project, and round one's
  fetches went out with it. `tools/fetch_ms.py` now replaces it with a generic name.
- **Skim.** Four readers wrote one note for each of the 13 papers, on round one's template plus a section on
  what each section does. All 13 notes pass `tools/qc.py`.
- **Scores.** By hand. Seven papers fail the length gate. Six were scored: 17, 16, 15, 14, 13 and 13.
- **Full reads.** I read L42 and L06 in full and added a section to each note.
- **Lookups.** Crossref by DOI, for the 13 obtained papers (type, pages, update notices) and for the 15 not
  obtained (authors, year, pages). They sought no new candidate, so they are not in
  `SEARCH_LOG_queries.tsv`.
- **Outputs.** `STRUCTURES.md` (new); `SHORTLIST.md`, `LEDGER.tsv` and `STATE.md` (updated).

## Cornelissen (2004), read on 7 Dec

One sibling paper, flagged in `SHORTLIST.md` as possibly critical of this kind of argument. The PDF came
through the Bentley proxy in Chrome; the proxy then asked for a fresh university sign-in, which I did not
attempt, but the file had already saved. OpenAlex lists no open copy. I read it in full and wrote
`reads/cornelissen2004what.md` by hand. It was not a candidate and was not scored.
