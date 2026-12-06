> Agent-drafted (indexer C, Fable 5.2, 2026-12-03). Not reviewed by the author. The card table is copied from the card files and the totals from the build scripts' output; no card content was changed. Nothing here is for the manuscript.

# Index delta: run 2026-12 cards (indexer C)

## Counts

| | Before | After |
|---|---|---|
| Cards in `literature/CARD_INDEX.md` | 796 | 858 |
| Clusters in `literature/DUPLICATES.md` | 47 | 49 |
| Entries in `literature/references.bib` | 809 | 861 |
| `literature/NO_CARD.md` | cited 134, carded 58, no card 76 | the same (sha256 unchanged) |

"Before" is the library on 3 Dec 2026, before I copied anything. The index header and its row count both gave 796, and `build_cards_index.py --check` and `dedup_report.py --check` both exited 0.

The 62 added rows are the new section `run_2026_12`. Per subfolder after: algorithmacy_design_ethics 188, algorithmacy_scaffolding 6, berthon_ethics_course 193, berthon_ethics_paper 145, dxd_foundation 196, run_2026_11 68, run_2026_12 62. Basis moved by the same 62: abstract 53 to 59, full 443 to 471, partial 269 to 297. No existing row changed: a diff of the old index against the new one shows the two header lines and the new section, nothing else.

## Cards added (62)

Copied unchanged from `nadella/run_2026_12/cards/` into `literature/cards/run_2026_12/`. Each copy's sha256 matches its original (62 of 62, checked at the copy and again after the last script run). Selection: `verified` is `true` (3 cards) or `corrected` (59). Every citekey has a row in one of the six Fable-read logs (`verify/FABLE_READ_*.md`). By facet: V1 10, V2 10, P1 10, H1 12, S1 10, D1 10.

| citekey | facet | basis | verified | structure_sections |
|---|---|---|---|---|
| aft2025aft | V2 | full-text | corrected | programme; voice; correction; F2; F5; E9; E14 |
| aft2026ai | V1 | full-text | corrected | counter; correction; law; programme; F3; F4; E7; E8; E9; E11 |
| altman2025gentle | V2 | full-text | corrected | voice; F1; F2; F3; F5; E13; counter |
| amodei2024machines | V2 | partial-text | corrected | voice; F1; F2; F3; E1; E5; E12; E13; counter |
| amodei2026adolescence | V2 | partial-text | corrected | voice; counter; F2; F3; F4; E7; E10; E12 |
| anthropic2025economic | D1 | partial-text | corrected | diffusion; F1; counter |
| barakat2016improving | D1 | partial-text | corrected | E14; F5; method |
| bhola1984campaigning | H1 | partial-text | corrected | programme; correction; counter; E5; E6; E14 |
| bick2024rapid | D1 | partial-text | corrected | diffusion; counter; F1 |
| brynjolfsson2025generative | D1 | partial-text | corrected | counter; diffusion; F2; E13 |
| chamberlain2014looking | H1 | abstract | corrected | E4; E8 |
| chatterji2025how | D1 | partial-text | corrected | diffusion; counter; F1; E14 |
| desimone2025from | D1 | partial-text | corrected | programme; diffusion; F1; F2; correction |
| dol2026artificial | P1 | full-text | corrected | programme; F2; F4; F5; E5; E6; E9 |
| elman2014unintended | H1 | full-text | corrected | E1; E2; E5; F1; counter |
| emberson2026plunging | D1 | partial-text | corrected | counter; F1 |
| eo14277 | P1 | full-text | corrected | programme; law; F1; F2; F4; F5; E5; E9; E14 |
| europeancommission2026ai | P1 | full-text | corrected | law; programme; correction; F1; F2; F4; F5; E14 |
| ferguson2015womens | H1 | abstract | corrected | E14 |
| fraillon2025international | P1 | partial-text | corrected | diffusion; counter; F2; F5; E10; E13; E14 |
| girdharry2026literacy | S1 | full-text | corrected | novelty; E9; F3 |
| hanemann2005nicaraguas | H1 | full-text | corrected | programme; correction; counter; E6; E14; F5 |
| hassabis2026ai | V2 | full-text | corrected | voice; F1; F2; F3; E13; counter |
| hoffman2026echoes | S1 | abstract | true | novelty; E13; F4 |
| huang2026transcript | V2 | partial-text | corrected | voice; F1; F2; F3; E7; E10; counter |
| hubbard2015reading | H1 | abstract | corrected | E4; E14; counter |
| kalantzis2024literacy | S1 | partial-text | true | novelty; F1; F3; E6; E7; E10; E13 |
| keele2021suppressing | H1 | abstract | corrected | E1; F1 |
| koreatimes2025national | P1 | full-text | corrected | law; programme; counter; correction; F1; F4; E13 |
| liu2026who | D1 | partial-text | corrected | diffusion; counter; F1 |
| marsden2026school | H1 | full-text | corrected | E3; E1; F1; F4 |
| martin2022algorithmic | S1 | partial-text | corrected | E11; F4; correction; law |
| meierzuselhausen2019missions | H1 | partial-text | corrected | counter; E4; E5; E6; E9; E14; F4 |
| microsoft2026global | D1 | full-text | corrected | diffusion; F1; F5; E14; counter |
| microsoft2026services | V1 | partial-text | corrected | law; counter; F3; F4; E7; E8; E11 |
| moe2025guide | P1 | full-text | corrected | programme; correction; F1; F2; F3; F4; E6; E8; E10 |
| nadella2025how | V1 | partial-text | corrected | voice; F1; F3; F5; E7; E10; E13; counter |
| nadella2025microsofts | V1 | partial-text | corrected | voice; F1; F4; F5; E13; E14; counter |
| nadella2025shareholder | V1 | full-text | corrected | voice; programme; F1; F2; F5; E5; E13; E14 |
| nadella2026building | V1 | full-text | corrected | voice; programme; F1; F3; F5; E7; E9; E13; E14; counter |
| nama2026agentic | S1 | full-text | corrected | novelty; F4; F2; E11; E7; correction |
| oecd2026empowering | P1 | partial-text | corrected | programme; F2; F4; F5; E9; E14; counter |
| oleart2026why | S1 | partial-text | corrected | novelty; F4; E6; E12; law |
| openai2025ai | V2 | full-text | corrected | programme; voice; F1; F2; F4; F5; E5; E9; E14 |
| otis2025uneven | D1 | partial-text | corrected | diffusion; programme; F2; F4; E4; E13 |
| paljor2026preparing | S1 | abstract | corrected | E6; E12; F2; F4 |
| pib2025soar | P1 | full-text | corrected | programme; F1; F2; F5; E5; E13; E14 |
| pichai2025remarks | V2 | full-text | true | voice; programme; F1; F2; F5; E9; E14 |
| proctor2025song | S1 | full-text | corrected | novelty; F2; F4; E12; E13 |
| sanders2002literacies | H1 | full-text | corrected | E10; E4; F1; E14; counter |
| schade2023dark | S1 | partial-text | corrected | E11; E13; F4; F5; law |
| smith2025golden | V1 | full-text | corrected | voice; programme; F1; F2; F3; F5; E5; E7; E9; E13; E14 |
| smith2026we | V1 | full-text | corrected | voice; programme; diffusion; F1; F2; F3; F5; E9; E13; E14; correction; counter |
| spelhaug2026ai | V1 | full-text | corrected | programme; voice; counter; correction; F2; F3; E9; E11; E14 |
| spelhaug2026microsofts | V1 | full-text | corrected | voice; programme; F2; F5; E5; E13; E14; counter; correction |
| unesco2024students | P1 | partial-text | corrected | correction; counter; novelty; F1; F2; F3; F4; F5; E5; E9; E14 |
| unescoundp1976critical | H1 | partial-text | corrected | programme; E5; E12; E13; E14; F5 |
| wang2025artificial | S1 | partial-text | corrected | diffusion; F1; F2; E14 |
| whitehouse2025americas | P1 | partial-text | corrected | voice; programme; F1; F2; F3; F4; F5; E5; E7; E13 |
| you2022resurgence | H1 | partial-text | corrected | E4; counter |
| zuckerberg2024open | V2 | full-text | corrected | voice; counter; correction; F1; F3; E7; E9 |
| zuckerberg2025personal | V2 | full-text | corrected | voice; F1; F3; E7; E10; E13; counter |

## Cards held back

None. All 62 staged cards qualified, and `cards/_rejected/` is empty.

## Superseding pairs (2)

| superseding card (new) | superseded card (left in place) | the new card's `supersedes` field |
|---|---|---|
| `literature/cards/run_2026_12/microsoft2026services.md` | `literature/cards/run_2026_11/microsoft2026services.md` | `run_2026_11/microsoft2026services.md` |
| `literature/cards/run_2026_12/bhola1984campaigning.md` | `literature/cards/berthon_ethics_course/bhola1984campaigning.md` | `bhola1984campaigning (card written 2026-10-14, literature/cards/berthon_ethics_course)` |

No library script reads `supersedes`. `cardlib.py` takes citekey, title, authors, year, doi, source_basis and verified from the front matter and nothing else. `build_cards_index.py` lists every `.md` file in every subfolder. `dedup_report.py` pairs cards across subfolders by DOI, by title and year, or by filename.

I therefore followed the run_2026_11 precedent, the `microsoft2026copilot` upgrade: both superseded cards stay where they are, byte for byte, and the duplicates report records each pair. Nothing was deleted or moved. The `berthon_ethics_course` card has a second reason to stay: `PROVENANCE.md` tracks it as an identical copy of its origin.

The index now has two rows for each of the two keys, one per subfolder. `references.bib` has one entry for each.

Two index rows for `microsoft2026services` depart from the lead's ruling of 2 Dec in STATUS.md, "the indexer keeps one entry under that key". One index row per key needs either the superseded file removed or the index script changed, and my brief rules out both.

## Duplicates report: the lines that touch the new cards

Two lines, both new, quoted here without their inner backticks. No other line names a `run_2026_12` card.

> `| 5 | filename, title+year | berthon_ethics_course/bhola1984campaigning.md (partial; true) | run_2026_12/bhola1984campaigning.md (partial; corrected) |`

Reading: this is the Bhola superseding pair. The script's "primary" column names the superseded card. The script ranks by read depth, then card format, then a fixed subfolder rank; the two cards tie on the first two, and `berthon_ethics_course` outranks a run folder. The rank does not know about `supersedes`. The run_2026_12 card is the current one by its own `supersedes` field. Its `pages_read` adds the Preface and the USSR chapter (pp. 39-56) and re-opens passages on pp. 30-31, on the Cuba pages and on the Brazil pages; the superseded card read pp. 30-31, 88-105 and 126-136.

> `| 28 | filename, title+year | run_2026_11/microsoft2026services.md (partial; corrected) | run_2026_12/microsoft2026services.md (partial; corrected) |`

Reading: this is the Services Agreement superseding pair. The two cards tie on all three ranks, and the script keeps the first in sort order, which is the superseded run_2026_11 card. The run_2026_12 card is the current one: it is the merged card of the lead's ruling of 2 Dec, and ADJUDICATION CONF-40 confirms it kept the run_2026_11 corrections (§15, and the local-law wording of §§12-13).

Before running the script I matched all 62 new cards against the 796 library cards by filename, DOI, and title and year, and found these two pairs only. The script agrees: 47 clusters plus 2. The two insertions renumber the later clusters, so the `microsoft2026copilot` pair that the run_2026_11 delta calls cluster 26 is now cluster 27.

## BibTeX entries

### Route

Neither route named in my brief adds an entry.

- `merge_bibs.py` rebuilds `references.bib` from two origin bibs, `berthon_ethics_course/literature/references.bib` and `literature/dxd_part2/references.bib`. It has no input for run cards, and both inputs lie outside what I may write.
- `merge_bibs.py --check` reported "references.bib is stale" (exit 1) before I changed anything. The file differed from a fresh merge in two notes, on `guinn1915guinn` and `saunders1971anglia`, both rewritten for run_2026_11 (their text is dated 19 Nov 2026). A write run would revert those two notes. I did not run the script in write mode.
- The run_2026_11 delta records no bib additions. Of the 68 run_2026_11 keys, 23 have entries, and all 23 come from the origin bibs.

I appended one marked block to the end of `literature/references.bib`, written by hand, as my brief's write scope allows. The first 376,410 bytes, which are the whole earlier file, have the same sha256 before and after. The block opens with two comment lines that give its source and say that a `merge_bibs.py` rebuild drops it.

### Added (52)

aft2025aft, aft2026ai, altman2025gentle, amodei2024machines, amodei2026adolescence, anthropic2025economic, barakat2016improving, bhola1984campaigning, bick2024rapid, chamberlain2014looking, chatterji2025how, desimone2025from, dol2026artificial, elman2014unintended, emberson2026plunging, europeancommission2026ai, ferguson2015womens, fraillon2025international, girdharry2026literacy, hanemann2005nicaraguas, hassabis2026ai, huang2026transcript, hubbard2015reading, keele2021suppressing, koreatimes2025national, liu2026who, marsden2026school, meierzuselhausen2019missions, microsoft2026global, microsoft2026services, moe2025guide, nadella2025how, nadella2025microsofts, nadella2025shareholder, nadella2026building, nama2026agentic, oleart2026why, openai2025ai, otis2025uneven, pib2025soar, pichai2025remarks, proctor2025song, sanders2002literacies, smith2025golden, smith2026we, spelhaug2026ai, spelhaug2026microsofts, wang2025artificial, whitehouse2025americas, you2022resurgence, zuckerberg2024open, zuckerberg2025personal.

### How each entry was built

- Entry type follows the card's `type`: `article` gives `@article` (14); `book` and `edited book` give `@book` (2); `chapter` gives `@incollection` (3); every other type gives `@misc` (33).
- In a `@misc` entry, `howpublished` is the card's `venue`, verbatim.
- In the other three types, journal, volume, issue, pages, book title, publisher, place and chapter are split out of the card's `venue`, and whatever else the venue says goes verbatim into `note`.
- `author` is the card's `authors`, with "; " turned into " and " and corporate names in double braces. The interviewers on the two Nadella podcasts, and the translator and editor of `moe2025guide`, go verbatim into `note`. Fraillon, marked "(ed.)" on the card, is `editor`.
- `year` and `doi` are the card's. An entry has no `doi` field when the card has `doi: null` (30 entries; 22 carry a DOI).
- `url` is the card's `source_url`, verbatim, which is the copy that was read.
- Typography follows the existing file: `\&`, `--` in page ranges, LaTeX accents, `---` for the em dash. The Chinese title inside `moe2025guide` stays as UTF-8.

One field does not come from front matter: the `note` on `proctor2025song` labels the editor order UNVERIFIED, as the card's Critical notes and ADJUDICATION CONF-39 do.

Check: a script compared every field of the 52 entries with the card's front matter and found no mismatch apart from that label. It caught seven errors I planted to test it. The file now parses to 861 entries with no repeated key and no repeated DOI.

### What a reader of these entries should know

- `url` is not always the publisher's page. It is a Crossref or OpenAlex API record for chamberlain2014looking, ferguson2015womens and hubbard2015reading, and a supplementary file for keele2021suppressing. Other entries point to a repository, an author's page or an Internet Archive capture.
- `pages` holds an article number, not a page range, in liu2026who (107260), nama2026agentic (291) and oleart2026why (430). The existing file does the same for article-numbered journals.
- chamberlain2014looking has a first page only ("from p. 33", in `note`); its Crossref record has no end page.
- proctor2025song takes "CRC Press" from the card's venue. The card's Critical notes say Crossref names the publisher Chapman and Hall/CRC.
- Titles are not brace-protected. A style that lowercases titles will lowercase "AI"; some existing entries write `{AI}`.

### Not added (10): the key already has an entry

These entries come from the origin bibs. I left them as they are. Several now trail the verified cards.

| key | existing entry | card |
|---|---|---|
| brynjolfsson2025generative | third author "Raymond, Lindsey"; note says read in part in the NBER working-paper version (w31161) | "Raymond, Lindsey R."; read as arXiv:2304.11771v2 |
| eo14277 | Daily Compilation of Presidential Documents, DCPD-202500511; title without the date; note "Read in part (Sections 1 to 4(a))" | Federal Register 90(80), 28 April 2025, pp. 17519-17523 (FR Doc. 2025-07368); title "Executive Order 14277 of April 23, 2025: …"; full-text |
| hoffman2026echoes | author "Hoffman, Alexander"; note "Title and metadata only" | "Hoffman, Alexander M."; abstract |
| kalantzis2024literacy | year 2024; no volume or issue; note "Abstract only" | year 2025; Reading Research Quarterly 60(1), e591; partial-text. ADJUDICATION CONF-39 rules 2025 |
| martin2022algorithmic | year 2022; note "read: Abstract (OpenAlex); pdf: none" | year 2023; Journal of Business Ethics 183(3), 653-670, online 10 Feb 2022; partial-text. ADJUDICATION CONF-39 rules 2023 |
| oecd2026empowering | author "OECD and European Union" | authors "OECD; European Commission" |
| paljor2026preparing | "Xing, Grace (Yaxin)"; "Conference on Research on Equity…"; no pages | "Xing, Grace Yaxin"; "Conference for Research on Equity…"; pp. 206-212 per Crossref, 207-213 per the portal record. ADJUDICATION CONF-39 leaves pages and proceedings title UNVERIFIED |
| schade2023dark | fields agree; note "read: Abstract (…); pdf: none" | partial-text, read as the accepted manuscript |
| unesco2024students | fields agree; note describes a full read of an unofficial mirror | partial-text; `pages_read` lists the pages; `source_url` is the DOI |
| unescoundp1976critical | institution "UNESCO Press"; url at ERIC; note "Not accessible … Quoted only through Lind and Johnston (1986)" | partial-text, read from an Internet Archive capture of the unesdoc PDF; venue "The Unesco Press / UNDP, Paris; ISBN 92-3-101314-9" |

## Scripts run

Each ran as `python3 -I literature/<script>`.

| When | Script | Output | Exit |
|---|---|---|---|
| before any change | `build_cards_index.py --check` | 796 cards indexed | 0 |
| before any change | `dedup_report.py --check` | 47 duplicate clusters | 0 |
| before any change | `no_card_report.py --check` | cited 134 carded 58 no-card 76 copied 41 | 0 |
| before any change | `merge_bibs.py --check` | references.bib is stale | 1 |
| after the copy and the bib block | `build_cards_index.py` | 858 cards indexed | 0 |
| after | `dedup_report.py` | 49 duplicate clusters | 0 |
| after | `no_card_report.py` | cited 134 carded 58 no-card 76 copied 41 | 0 |
| last | `build_cards_index.py --check` | 858 cards indexed | 0 |
| last | `dedup_report.py --check` | 49 duplicate clusters | 0 |
| last | `no_card_report.py --check` | cited 134 carded 58 no-card 76 copied 41 | 0 |
| last | `merge_bibs.py --check` | references.bib is stale | 1 |

No script failed. The one non-zero exit is `merge_bibs.py --check`, which reported the same staleness before and after.

`no_card_report.py` in write mode re-copies 41 matched `dxd_foundation` and `algorithmacy_scaffolding` cards from their origins and rewrites `NO_CARD.md`. Its `--check` had already shown all of them identical, and the manifest below shows none changed.

Manifest: I took a sha256 of every file under `literature/`, and of `PROVENANCE.md`, before and after. Under `literature/` there were 832 files before and 894 after. Added: 62, all in `cards/run_2026_12/`. Removed: none. Changed: `CARD_INDEX.md`, `DUPLICATES.md`, `references.bib`.

### Not run

- **`merge_bibs.py` in write mode**, for the reasons under Route.
- **`build_provenance.py`, in either mode.** It calls `git log` for each file it tracks (703 at its last build), and my brief says to run no git command. Its output would not show this run in any case. It covers the four card folders named in `card_sources.json`, `sources/`, `nadella/sources/` and `literature/dxd_part2/`; `PROVENANCE.md` lists no `run_2026_11` card and would list no `run_2026_12` card. I changed no file it tracks. `PROVENANCE.md` is as it was: dated 24 Oct, 703 files, same sha256.

## Privacy and file checks

- No copied card contains a path beginning `/Users/` or an e-mail address.
- No PDF or HTML file sits beside any copied card. The folder holds 62 `.md` files.

## For the lead

1. **Provenance.** `build_provenance.py` needs git. Running it is the lead's call. `card_sources.json` has no entry for the run folders, so the script cannot record either run's cards until one is added.
2. **`merge_bibs.py`.** A write run now deletes the 52-entry block and reverts the two run_2026_11 notes. If the block should survive a rebuild, the script needs a third input or the entries need a place in an origin bib. I changed neither.
3. **Ten existing bib entries** trail their verified cards (table above). ADJUDICATION already lists two of them, Kalantzis and Cope to 2025 and Martin and Waldman to 2023.
4. **One index row per superseded key** is not reachable without removing a library card or changing the index script.
5. **Home-directory paths, older than this run.** Thirty lines of `references.bib` carry a path beginning `/Users/` in a note, and so does `local_path` on the superseded `berthon_ethics_course/bhola1984campaigning.md`. Run_2026_11's indexer brief screened new cards for such paths because the repo is public. I left these as they are.
