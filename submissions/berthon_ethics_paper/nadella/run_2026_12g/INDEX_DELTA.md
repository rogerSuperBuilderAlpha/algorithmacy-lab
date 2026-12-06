> Agent-drafted (indexer C, Opus 5.5, 2026-12-03). Not reviewed by the author. The card table is copied from the card files and the totals from the build scripts' output; no card content was changed. Nothing here is for the manuscript.

# Index delta: run 2026-12g cards (indexer C)

## Counts

| | Before | After |
|---|---|---|
| Cards in `literature/CARD_INDEX.md` | 858 | 908 |
| Clusters in `literature/DUPLICATES.md` | 49 | 50 |
| Entries in `literature/references.bib` | 861 | 910 |
| `literature/NO_CARD.md` | cited 134, carded 58, no card 76 | the same (sha256 unchanged) |

"Before" is the library on 3 Dec 2026, before I copied anything. The index header and its row count both gave 858, and `build_cards_index.py --check`, `dedup_report.py --check` and `no_card_report.py --check` all exited 0. These match the run_2026_12 "after" figures.

The 50 added rows are the new section `run_2026_12g`. They are 50 card files but 49 new keys: `brynjolfsson2025generative` already had a row (run_2026_12), so the row count rose by the number of copied cards, one more than the number of new keys. Per subfolder after: algorithmacy_design_ethics 188, algorithmacy_scaffolding 6, berthon_ethics_course 193, berthon_ethics_paper 145, dxd_foundation 196, run_2026_11 68, run_2026_12 62, run_2026_12g 50. Basis moved by the same 50: abstract 59 to 63, full 471 to 496, partial 297 to 317, secondary 26 to 27. No existing row changed: a diff of the old index against the new one shows the two header lines and the new section, nothing else.

## Cards added (50)

Copied unchanged from `nadella/run_2026_12g/cards/` into `literature/cards/run_2026_12g/`. Each copy's sha256 matches its original (50 of 50, checked at the copy and again after the last script run; the originals also still match their recorded sums). Selection: `verified` is `true` (11 cards) or `corrected` (39). Every citekey appears in one of the four Fable-read logs (`verify/FABLE_READ_*.md`). By facet: GV 12, GP 9, GH 11, GS 12, GD 6.

| citekey | facet | basis | verified | structure_sections |
|---|---|---|---|---|
| acostanavas2026ethics | GS | abstract | corrected | novelty |
| ahern2026directors | GS | partial-text | corrected | law; F3; F4; E12 |
| altman2026people | GV | full-text | corrected | voice; F3; E7; counter |
| amodei2026pace | GV | full-text | corrected | voice; F3; E7; counter |
| amodei2026pace2 | GV | full-text | corrected | voice; F3; F4; E7; law; counter |
| anthropic2026response | GV | partial-text | corrected | voice; F3; F4; E7; E11; correction; counter |
| anthropic2026trustworthy | GV | full-text | corrected | voice; F3; E7; E11; correction; counter |
| arnold1889reports | GH | partial-text | corrected | F5; E14; E13; counter |
| bale1546first | GH | partial-text | corrected | F1; F2; E10; E1; counter |
| bender2025ai | GS | secondary | corrected | E13; F5 |
| brynjolfsson2025generative | GD | partial-text | corrected | counter; diffusion; F2; E13 |
| casar2026letter | GP | full-text | corrected | voice; F1; F3; E7; E9; E13 |
| epoch2026five | GD | full-text | corrected | F3; E7 |
| gallup2026most | GD | full-text | corrected | F2; F4; E4 |
| google2025how | GV | full-text | corrected | F3; E7; correction |
| gundlach2025price | GD | full-text | true | counter; diffusion; F1 |
| hao2025empire | GS | abstract | corrected | E7; E9; F3 |
| hassabis2024transcript | GV | full-text | corrected | voice; F1; F3; E13; counter |
| himmelreich2023against | GS | abstract | corrected | counter; F3 |
| holdsworth1920press | GH | partial-text | corrected | F3; E7; E9; law; correction |
| hunter1883report | GH | partial-text | corrected | F1; E1; E3; E5; E10; correction; counter |
| iapqb2026proving | GS | full-text | true | law; F5; E14; E8 |
| kenez1980origins | GH | partial-text | corrected | F3; E7; E8; E14; counter |
| korea2025framework | GP | full-text | corrected | law; F3; F4; E8; E11; correction; counter |
| korea2026enforcement | GP | partial-text | corrected | law; F3; F4; E8; E11 |
| lang2026ai | GS | full-text | true | programme; F2; F4; E4; E5 |
| learnlm2026measuring | GD | full-text | true | counter; F2; E13; E14 |
| lee2026google | GS | full-text | corrected | programme; voice; F2; E9; diffusion |
| lowe1862revised | GH | partial-text | corrected | F5; E14; E13 |
| markey2026letter | GP | full-text | true | voice; F1; F3; E1; E9; E7 |
| meity2025india | GP | partial-text | true | law; programme; F3; F4; E11; E9 |
| microsoft2026data | GV | full-text | corrected | F3; E7; E8; E10; correction |
| microsoft2026product | GV | partial-text | corrected | F3; F4; E7; E10; E11 |
| mla2026ai | GS | full-text | corrected | novelty; F1; E9; E12; E13; programme |
| moe2026notice | GP | full-text | true | law; programme; F2; F5; E6; E14 |
| msit2026ai | GP | full-text | corrected | law; F4; F5; E13 |
| nama2026from | GS | abstract | true | novelty; F2; F4; correction |
| oleart2026how | GS | full-text | corrected | novelty; law; F3; F4; E9 |
| openai2025korea | GV | partial-text | corrected | programme; voice; F1; F2; F3; E5; E9; diffusion |
| operationhope2026ai | GV | full-text | corrected | voice; programme; F2; E5; E9; counter |
| phule1873slavery | GH | partial-text | corrected | F1; F4; E5; E10 |
| pib2026yuva | GP | full-text | true | programme; F1; F2; F5; E13; E14 |
| pichai2026ai | GV | full-text | corrected | voice; programme; F1; F2; E5; E13; diffusion |
| pole1815history | GH | partial-text | corrected | F2; E6; counter |
| quigley2021naming | GS | full-text | corrected | E12; E6; F1 |
| richey1922selections | GH | partial-text | true | F1; F2; E5; correction; counter |
| sharp1920selections | GH | partial-text | true | F1; F2; E5; E10 |
| sophia2026complaint | GP | partial-text | corrected | law; F1; F3; F4; E7; E9; E11 |
| washington1899future | GH | partial-text | corrected | F1; E1; E2; counter |
| worldbank2026world | GD | partial-text | corrected | diffusion; counter; F1; F2; F3 |

## Cards held back

None. All 50 staged cards qualified. The run has no `cards/_rejected/` folder.

## Superseding card (1)

| superseding card (new) | superseded card (left in place) | the new card's `supersedes` field |
|---|---|---|
| `literature/cards/run_2026_12g/brynjolfsson2025generative.md` | `literature/cards/run_2026_12/brynjolfsson2025generative.md` | `literature/cards/run_2026_12/brynjolfsson2025generative.md` |

I handled it as the run_2026_12 indexer handled `bhola1984campaigning` and `microsoft2026services`: the superseded card stays where it is, byte for byte, nothing was deleted or moved, and the duplicates report records the pair. No library script reads `supersedes`.

My brief asked for "one index entry under the key". As in run_2026_12, the scripts do not produce that: the index now has two rows for `brynjolfsson2025generative`, one per subfolder (run_2026_12 with third author "Raymond, Lindsey R.", run_2026_12g with "Raymond, Lindsey"). `references.bib` has one entry for the key. One index row per key needs either the superseded file removed or the index script changed, and my brief rules out both.

By its own Summary, the new card read the version of record (QJE 140(2), 889-942, the publisher's PDF hosted at MIT Economics) and supersedes the run_2026_12 card, which read the arXiv preprint.

## Duplicates report: the lines that touch the new cards

One line, new, quoted here without its inner backticks. No other line names a `run_2026_12g` card.

> `| 7 | DOI, filename, title+year | run_2026_12/brynjolfsson2025generative.md (partial; corrected) | run_2026_12g/brynjolfsson2025generative.md (partial; corrected) |`

Reading: this is the Brynjolfsson superseding pair, matched on all three grounds. The script's "primary" column names the superseded run_2026_12 card: the two cards tie on read depth and card format, and the script keeps the first in sort order. The rank does not know about `supersedes`. The run_2026_12g card is the current one by its own `supersedes` field.

Before running the script I matched the 50 new card filenames against the library and found this one collision only, and I found none of the nine new DOIs already in `references.bib`. The script agrees: 49 clusters plus 1. The insertion renumbers every cluster after 6 by one, so the `microsoft2026copilot` pair is now cluster 28 and the `microsoft2026services` pair cluster 29; the `bhola1984campaigning` pair keeps cluster 5.

## BibTeX entries

### Route

As in run_2026_12, `merge_bibs.py` has no input for run cards, and I did not run it (see Not run). I appended one marked block to the end of `literature/references.bib`, written by hand, after the run_2026_12 block. The first 399,569 bytes, which are the whole earlier file, have the same sha256 before and after (`4b2bc671…`). The block opens with two comment lines that give its source and say that a `merge_bibs.py` rebuild drops it.

### Added (49)

acostanavas2026ethics, ahern2026directors, altman2026people, amodei2026pace, amodei2026pace2, anthropic2026response, anthropic2026trustworthy, arnold1889reports, bale1546first, bender2025ai, casar2026letter, epoch2026five, gallup2026most, google2025how, gundlach2025price, hao2025empire, hassabis2024transcript, himmelreich2023against, holdsworth1920press, hunter1883report, iapqb2026proving, kenez1980origins, korea2025framework, korea2026enforcement, lang2026ai, learnlm2026measuring, lee2026google, lowe1862revised, markey2026letter, meity2025india, microsoft2026data, microsoft2026product, mla2026ai, moe2026notice, msit2026ai, nama2026from, oleart2026how, openai2025korea, operationhope2026ai, phule1873slavery, pib2026yuva, pichai2026ai, pole1815history, quigley2021naming, richey1922selections, sharp1920selections, sophia2026complaint, washington1899future, worldbank2026world.

### How each entry was built

The run_2026_12 rules, unchanged:

- Entry type follows the card's `type`: `article` gives `@article` (6, counting ahern2026directors, whose type is "article (review article)"); `book` gives `@book` (4: bender2025ai, hao2025empire, pole1815history, washington1899future); every other type gives `@misc` (39). Under that rule "book review", "report (book)", "early printed book", "book preface", "edited government records" and both conference papers are `@misc`.
- In a `@misc` entry, `howpublished` is the card's `venue`, verbatim.
- In `@article` and `@book`, journal, volume, issue, pages (or article number), publisher and place are split out of the card's `venue`, and whatever else the venue says goes verbatim into `note`.
- `author` is the card's `authors`, with "; " turned into " and " and corporate names in double braces. Where the card adds a role or a second party in parentheses or after a semicolon, it goes verbatim into `note`: Sandford "(ed.)" on arnold1889reports; Bale "(ed.)" and Basu "(modern ed.)" on bale1546first; Lowe "(speaker)"; "(drafting committee constituted July 2025)" on meity2025india; "(counsel for plaintiffs)" on sophia2026complaint; the KLRI translator on the two Korean statutes; "et al. (39 Members of Congress)" on casar2026letter, whose `author` ends "and others". Richey and Sharp, each the sole name on the card and marked "(ed.)", are `editor`, as Fraillon was.
- `year` and `doi` are the card's. An entry has no `doi` field when the card has `doi: null` (40 entries; 9 carry a DOI).
- `url` is the card's `source_url`, verbatim, which is the copy that was read.
- Typography follows the existing file: `\&`, `--` in page ranges, `{\'o}`, `---` for the em dash. The Chinese text in moe2026notice, the curly apostrophes in two titles, and "®" and "©" stay as UTF-8, verbatim from the cards.

No field comes from outside the front matter.

Check: a script compared every field of the 49 entries with the card's front matter (title, year, doi, url and `howpublished` exactly; for split venues, every word of the venue present and no word added; author words). It raised four flags, all expected: holdsworth1920press's year comes from the card's `year`, not its venue; the `{\'o}` in oleart2026how's author; and "ed." dropped on richey1922selections and sharp1920selections because the role became the `editor` field. It caught all seven errors I planted to test it. The file now parses to 910 entries with no repeated key, no repeated DOI, and balanced braces.

### What a reader of these entries should know

- `url` is not always the publisher's page. It is a repository or archive copy for holdsworth1920press (Yale Law School repository), the archive.org books and reports, and worldbank2026world (Open Knowledge Repository); a university news page for bender2025ai (basis secondary) and a publisher's catalogue page for hao2025empire (basis abstract).
- `pages` holds an article number, not a page range, in ahern2026directors (e7) and nama2026from (299).
- oleart2026how has no `pages`; the card's venue gives none.
- Titles are not brace-protected. A style that lowercases titles will lowercase "AI"; some existing entries write `{AI}`.
- The `howpublished` of microsoft2026product carries a file sha256, verbatim from the card's venue.

### Not added (1): the key already has an entry

| key | existing entry | card |
|---|---|---|
| brynjolfsson2025generative | `@article`; The Quarterly Journal of Economics 140(2), 889--942; doi 10.1093/qje/qjae044; authors Brynjolfsson, Erik; Li, Danielle; Raymond, Lindsey; no `url`; note "Read in part in the NBER working-paper version (w31161); section and page references in D_deskilling_debate.md are the working paper's, not the QJE's." | same authors, title, journal, volume, issue, pages and DOI; read as the version of record (partial-text, pages listed in `pages_read`); `source_url` the publisher's PDF at economics.mit.edu; venue adds "Advance Access 4 Feb 2025; CC BY-NC 4.0" |

The fields agree, and the author now matches the card (the run_2026_12 report listed "Raymond, Lindsey R." as a difference; the superseding card drops the "R."). The entry's `note` now trails the card: it names the NBER working paper as the copy read, where the superseding card read the QJE version of record. The entry has no `url`. I left it as it is.

## Scripts run

Each ran as `python3 -I literature/<script>`, from `berthon_ethics_paper/`.

| When | Script | Output | Exit |
|---|---|---|---|
| first (see note) | `build_cards_index.py --help` | 858 cards indexed | 0 |
| first | `dedup_report.py --help` | 49 duplicate clusters | 0 |
| first | `no_card_report.py --help` | cited 134 carded 58 no-card 76 copied 41 | 0 |
| before any change of mine | `build_cards_index.py --check` | 858 cards indexed | 0 |
| before any change of mine | `dedup_report.py --check` | 49 duplicate clusters | 0 |
| before any change of mine | `no_card_report.py --check` | cited 134 carded 58 no-card 76 copied 41 | 0 |
| after the copy | `build_cards_index.py` | 908 cards indexed | 0 |
| after | `dedup_report.py` | 50 duplicate clusters | 0 |
| after | `no_card_report.py` | cited 134 carded 58 no-card 76 copied 41 | 0 |
| last (after the bib block) | `build_cards_index.py --check` | 908 cards indexed | 0 |
| last | `dedup_report.py --check` | 50 duplicate clusters | 0 |
| last | `no_card_report.py --check` | cited 134 carded 58 no-card 76 copied 41 | 0 |

No script failed.

Note on `--help`: my brief said to read each script's `--help`. None of the three has one. Each tests only for `--check` in `sys.argv`, so `--help` ran it in write mode: it rewrote `CARD_INDEX.md`, `DUPLICATES.md` and `NO_CARD.md` and re-copied the 41 matched cards, before my first `--check` and before my "before" manifest. The outputs report the run_2026_12 "after" counts (858, 49, 134/58/76/41), the scripts are deterministic on the card files, and the run_2026_12 indexer's last `--check` runs passed on the same library. I cannot show by hash that those files were byte-identical before that call, because my manifest was taken just after it. I read the docstrings instead.

Manifest: I took a sha256 of every file under `literature/`, and of `PROVENANCE.md`, after the `--help` calls and before my changes, and again at the end. Under `literature/` there were 894 files before and 944 after. Added: 50, all in `cards/run_2026_12g/`. Removed: none. Changed: `CARD_INDEX.md`, `DUPLICATES.md`, `references.bib`. `NO_CARD.md` and every existing card are unchanged. `PROVENANCE.md` has the same sha256 (`48abb3f0…`).

### Not run

- **`merge_bibs.py`, in either mode.** The run_2026_12 report records that it was not run in write mode, and my brief allows only what that report ran. A write run would drop both appended blocks. Its `--check` (exit 1, "stale", in run_2026_12) was not re-run here.
- **`build_provenance.py`, in either mode.** It calls `git log`, and my brief says to run no git command. `card_sources.json` has no entry for run folders, so it would not list these cards anyway.

## Privacy and file checks

- No copied card contains a path beginning `/Users/` or an e-mail address. `local_path` fields begin `~/`.
- No PDF or HTML file sits beside any copied card. The folder holds 50 `.md` files.

## For the lead

1. **One index row per superseded key** is still not reachable without removing a library card or changing the index script. `brynjolfsson2025generative` now has two rows, as `bhola1984campaigning` and `microsoft2026services` do.
2. **The `brynjolfsson2025generative` bib note** names the NBER working paper as the copy read; the current card read the QJE version of record. Editing the entry is outside my brief.
3. **`merge_bibs.py`.** A write run now deletes both appended blocks (52 + 49 entries).
4. **Provenance.** `build_provenance.py` needs git and a `card_sources.json` entry for the run folders.
5. **`--help` on the library scripts** runs them in write mode. A future brief should say "read the docstring", or the scripts should reject unknown flags.
