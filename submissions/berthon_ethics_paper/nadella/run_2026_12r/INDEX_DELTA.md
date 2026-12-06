> Agent-drafted (indexer C, Opus 5.5, 2026-12-04). Not reviewed by the author. The card table is copied from the card files and the totals from the build scripts' output; no card content was changed. Nothing here is for the manuscript.

# Index delta: run 2026-12r cards (indexer C)

## Counts

| | Before | After |
|---|---|---|
| Cards in `literature/CARD_INDEX.md` | 908 | 971 |
| Clusters in `literature/DUPLICATES.md` | 50 | 50 (sha256 unchanged) |
| Entries in `literature/references.bib` | 910 | 970 |
| `literature/NO_CARD.md` | cited 134, carded 58, no card 76 | the same (sha256 unchanged) |

"Before" is the library on 4 Dec 2026, before I copied anything. The index header gave 908, and `build_cards_index.py --check`, `dedup_report.py --check` and `no_card_report.py --check` all exited 0. These match the run_2026_12g "after" figures.

The 63 added rows are the new section `run_2026_12r`: 63 card files, 63 new keys. No new card shares a filename or citekey with any existing card. Per subfolder after: algorithmacy_design_ethics 188, algorithmacy_scaffolding 6, berthon_ethics_course 193, berthon_ethics_paper 145, dxd_foundation 196, run_2026_11 68, run_2026_12 62, run_2026_12g 50, run_2026_12r 63. Basis moved by the same 63: abstract 63 to 65, full 496 to 519, partial 317 to 355. No existing row changed: a diff of the old index against the new one shows the two header lines and the new section, nothing else. The two `abstract` cards (ivic2026building, shapiro2026metacognitive) carry the index flag "abstract"; the other 61 rows have no flag.

## sha256 before and after

| file | before | after |
|---|---|---|
| `CARD_INDEX.md` | `0f533788e03e89b6e245a6370ccad5c82fde448a7de5a879afec4d3b5cb3349d` | `b323b7de0b2c1484ea2688dc9d7347802a9123fbf687e59e31e4003b3c7a3813` |
| `references.bib` | `2b304fedb939704088f5f2166db76895623d4c71cf71f7c46d4dbc8d52db7010` | `b9a28e27a0bcb0b79a2cee331cae164ff008215840c84bf9321d55c69148b4f1` |
| `DUPLICATES.md` | `a0b0a96f76ece9df6b7c0f8ab1ce088196ab32ee9de59b73cb787f1ebacb475e` | the same |
| `NO_CARD.md` | `af1828abb9b09ef677b611b6c5ff7547a7c2e88bd72775f196f8ea22bf2fc044` | the same |
| `card_sources.json` | `1111a7b5c3d14c25dcc4f2a320eae8eb9ce26c42d1af0e341c7b9e43679291e0` | the same |

`DUPLICATES.md` and `NO_CARD.md` were rewritten by the write-mode runs but came out byte-identical.

## Cards added (63)

Copied unchanged (`cp -p`) from `nadella/run_2026_12r/cards/` into `literature/cards/run_2026_12r/`. Each copy's sha256 matches its original (63 of 63, checked at the copy and again after the last script run; the originals also still match the sums taken before the copy). Selection: `verified` is `true` (18 cards) or `corrected` (45). Every citekey appears in `verify/VERIFY_V-1.md` or `VERIFY_V-2.md` and in one of the three `verify/READ_*.md` logs. By facet: RA 12, RC 12, RH 10, RL 12, RS 9, RV 8. Basis: full-text 23, partial-text 38, abstract 2.

| citekey | facet | basis | verified | structure_sections |
|---|---|---|---|---|
| antonio1672bibliotheca | RH | partial-text | corrected | E4; counter |
| au2024continental | RV | partial-text | true | voice; programme; F2; F3; F4; E12; correction; counter |
| ausloos2018shattering | RL | full-text | corrected | law; F3; E7; counter |
| balan2026skills | RS | full-text | corrected | novelty; programme; F2; F5; E5; E7; E13; E14 |
| beuc2026consumers | RL | full-text | corrected | law; F3; E11; counter |
| birkholz2026architecture | RC | partial-text | corrected | correction; counter; method |
| branch2015mockery | RH | partial-text | corrected | E1; E2; law |
| brenoe2026using | RA | full-text | corrected | programme; E14; F5; method |
| castillogomez2024writing | RH | partial-text | true | E4; E8; E10 |
| chile2024aprueba | RV | partial-text | true | voice; law; programme; F2; F4; E12 |
| cjeu2023ff | RL | full-text | corrected | law; F3; E7; counter |
| cjeu2023ft | RL | full-text | corrected | law; F3; F4 |
| cjeu2026brillen | RL | full-text | corrected | law; F3; F4; counter |
| congress1866globe | RH | partial-text | corrected | E1; E2; law |
| dexe2022explaining | RL | full-text | corrected | law; F3; E7; E11; counter |
| dominguez2023responsible | RS | partial-text | true | novelty; F2; F4 |
| dsit2026evaluation | RA | partial-text | corrected | programme; F4; F5; E14; counter |
| edpb2023guidelines | RL | partial-text | corrected | law; F3; E7 |
| edpb2025implementation | RL | full-text | true | law; F3; E7; counter |
| fmcide2025national | RV | partial-text | corrected | voice; programme; F2; F4; F5; E13; E14 |
| fpf2022automated | RL | partial-text | corrected | law; F1; F3; counter |
| galeano2025degrees | RA | full-text | corrected | F1; E1; diffusion; counter |
| garante2021foodinho | RL | partial-text | corrected | law; F1; E3; counter |
| garante2024foodinho | RL | partial-text | corrected | law; F1; E3; E8; counter |
| gluschenko2015sovetskiy | RH | partial-text | true | E6; programme; law |
| google2026cloud | RC | partial-text | corrected | F3; E7; E8; law |
| hansard1807poorlaws | RH | partial-text | corrected | E6; E10; counter |
| humlum2025unequal | RA | full-text | corrected | F1; F2; E4; diffusion; counter |
| hyman2025how | RA | partial-text | true | programme; F2; E13; counter |
| ivic2026building | RS | abstract | corrected | correction; F2; F4; novelty |
| japan2025act | RV | full-text | true | law; voice; F2; F4; E12; E13 |
| jcwyh2025shiyong | RV | full-text | true | programme; voice; F2; F3; E6; E8; E10; correction |
| jcwyh2025tongshi | RV | full-text | corrected | programme; voice; F2; F5; E6; E8; E14; F1 |
| kallaway2022knowledge | RH | partial-text | corrected | E6; programme |
| kenya2025ai | RV | partial-text | corrected | voice; programme; F2; F3; correction; counter |
| knaus2025why | RS | partial-text | true | novelty; counter; method; F2 |
| lazar2024automatic | RS | partial-text | corrected | F3; F5; correction; method |
| li2026accountability | RC | partial-text | true | counter; F3; E8; novelty |
| maas2022machine | RS | full-text | corrected | novelty; F3; F4; counter; method |
| maas2025making | RS | full-text | true | F3; counter; correction |
| mastercard2025unveils | RC | full-text | true | counter; correction; diffusion |
| mcti2025ai | RV | partial-text | corrected | voice; programme; F2; F3; F5; E5; E13 |
| microsoft2024ai | RA | full-text | corrected | voice; F1; E1; E13; counter |
| microsoft2026products | RC | partial-text | corrected | F3; E7; E8; law |
| microsoft2026request | RC | full-text | corrected | F3; E7; E9; E3 |
| murdoch1912duties | RH | partial-text | corrected | E6; programme; counter |
| openai2026data | RC | full-text | true | F3; E7; E8; law |
| openai2026services | RC | partial-text | corrected | F3; F4; E7; E10; law |
| phule1991slavery | RH | partial-text | true | E4 |
| pi2026push | RS | partial-text | corrected | novelty; counter; F3; F4; E8; E9; E11 |
| rcrobodebt2023report | RA | partial-text | corrected | E8; E11; E12; F3; F4; correction; law |
| roodman2026reviewing | RA | partial-text | corrected | programme; voice; E13; F5; counter |
| shapiro2026metacognitive | RS | abstract | true | novelty; F2; F4 |
| snk1919dekret | RH | full-text | corrected | law; programme; E6 |
| south2025authenticated | RC | partial-text | corrected | novelty; correction; counter |
| sporny2025verifiable | RC | partial-text | corrected | correction; counter; method |
| stephany2026ai | RA | partial-text | corrected | F1; E1; counter |
| tk2020ongekend | RA | partial-text | corrected | E8; E11; E12; F3; F4; law |
| vaccaro2021contestability | RA | partial-text | corrected | E9; E11; F3; correction |
| visa2025introduces | RC | full-text | true | diffusion; correction; E7 |
| visa2026expands | RC | full-text | corrected | diffusion; E7; E9 |
| wp292018guidelines | RL | partial-text | true | law; F1; E3 |
| yurrita2023disentangling | RA | partial-text | corrected | E11; F3; correction; counter |

## Cards held back

None. All 63 staged cards qualified. The run has no `cards/_rejected/` folder.

## Key collisions and superseding cards

None among cards. Before copying I matched the 63 filenames against every subfolder of `literature/cards/` and the 63 citekeys against every `citekey:` field and filename there: no match. Every card has `supersedes: none`. No card was overwritten and none was stopped.

## Duplicates report

No line names a `run_2026_12r` card. The script found 50 clusters before and after, and the file is byte-identical. No new card shares a DOI, a title-plus-year, or a filename with a card in another subfolder.

One near pair the script cannot see: `run_2026_12r/phule1991slavery` (1991 government English edition, trans. P. G. Patil) and `run_2026_12g/phule1873slavery` (the 1873 English preface of *Gulamgiri*) are two editions of the same work by Phule. Different years and title words keep them out of a cluster. I record it here only.

## BibTeX entries

### Route

As in run_2026_12 and run_2026_12g, `merge_bibs.py` has no input for run cards, and I did not run it in write mode (see Not run). I appended one marked block to the end of `literature/references.bib`, after the run_2026_12g block. The block opens with two comment lines that give its source and say that a `merge_bibs.py` rebuild drops it.

Append-only check: the old file was 422,741 bytes. The first 422,741 bytes of the new file have the old file's sha256 (`2b304fed…`), and the bytes after them are identical (`cmp`) to the block I wrote. So no existing entry changed. The new file parses to 970 entries (910 before), with no repeated key, no repeated DOI, and balanced braces.

### Added (60)

antonio1672bibliotheca, au2024continental, ausloos2018shattering, balan2026skills, beuc2026consumers, birkholz2026architecture, branch2015mockery, brenoe2026using, castillogomez2024writing, chile2024aprueba, cjeu2023ff, cjeu2023ft, cjeu2026brillen, congress1866globe, dexe2022explaining, dsit2026evaluation, edpb2023guidelines, edpb2025implementation, fmcide2025national, fpf2022automated, galeano2025degrees, garante2021foodinho, garante2024foodinho, gluschenko2015sovetskiy, google2026cloud, hansard1807poorlaws, humlum2025unequal, hyman2025how, ivic2026building, japan2025act, jcwyh2025shiyong, jcwyh2025tongshi, kallaway2022knowledge, kenya2025ai, knaus2025why, lazar2024automatic, li2026accountability, maas2025making, mastercard2025unveils, mcti2025ai, microsoft2024ai, microsoft2026products, microsoft2026request, murdoch1912duties, openai2026data, openai2026services, phule1991slavery, pi2026push, rcrobodebt2023report, roodman2026reviewing, snk1919dekret, south2025authenticated, sporny2025verifiable, stephany2026ai, tk2020ongekend, vaccaro2021contestability, visa2025introduces, visa2026expands, wp292018guidelines, yurrita2023disentangling.

### How each entry was built

The run_2026_12g rules, unchanged, with one reading made explicit:

- Entry type follows the card's `type`. A type whose head noun is "article" gives `@article`: 12 entries, counting the three typed "journal article" (ausloos2018shattering, dexe2022explaining, li2026accountability, whose type adds "(read as author's revised manuscript)"). This is how 12g counted "article (review article)". No card has type `book`, so there is no `@book`. Every other type gives `@misc` (48), including "book chapter" (lazar2024automatic) and the three conference papers (maas2025making, pi2026push, yurrita2023disentangling).
- In a `@misc` entry, `howpublished` is the card's `venue`, verbatim.
- In `@article`, journal, volume, issue and pages (or article number) are split out of the card's `venue`, and whatever else the venue says goes verbatim into `note`.
- `author` is the card's `authors`, with "; " turned into " and " and corporate names in double braces. Roles and extra parties go verbatim into `note`: "Ipsos (evaluator)" on dsit2026evaluation; "text from e-Gov 法令検索, Digital Agency" on japan2025act; "Patil, P. G. (trans.)" on phule1991slavery; "(Commissioner Catherine Holmes AC SC)" on rcrobodebt2023report; the three signatories on snk1919dekret; the Latin transliteration "(Gluschenko, Irina V.)" on gluschenko2015sovetskiy, whose `author` is the Cyrillic name.
- `year` and `doi` are the card's. An entry has no `doi` field when the card has `doi: null` (40 entries; 20 carry a DOI).
- `url` is the card's `source_url`, verbatim, which is the copy that was read.
- Typography follows the existing file: `\&` (cjeu2026brillen title, kallaway2022knowledge journal), `--` in page ranges, LaTeX accents in author names (`{\'a}`, `{\'e}`, `{\'o}`, `{\'i}`, `{\"o}`, `{\"a}`, `{\o}`, `{\~a}`) and in knaus2025why's journal (`f{\"u}r`), `---` for the em dash (knaus2025why title), and `--` for the en dash in two titles (ausloos2018shattering, gluschenko2015sovetskiy). Accented Latin letters in titles and `howpublished`, the Cyrillic, Chinese and Japanese text, the curly apostrophe in beuc2026consumers and the guillemets in snk1919dekret and tk2020ongekend stay as UTF-8, verbatim from the cards.

No field comes from outside the front matter.

Check: a script compared every field of the 60 entries with the card's front matter: title, year, doi and url exactly (after undoing the typography above); `howpublished` exactly; for split venues, every word of the venue present and no word added; author words; entry type against the rule above. It raised four flags, all expected: in branch2015mockery, castillogomez2024writing and dexe2022explaining the year comes from the card's `year`, not its venue; in gluschenko2015sovetskiy the `note` holds the author transliteration, which is not in the venue. It caught all seven errors I planted to test it (DOI, year, author name, `howpublished`, page range, entry type, title case).

### What a reader of these entries should know

- `url` is not always the publisher's page. It is a repository or archive copy for ausloos2018shattering (KU Leuven Lirias), li2026accountability (Zenodo, author's R1 manuscript, not the version of record), vaccaro2021contestability (author's site), yurrita2023disentangling (Zenodo), humlum2025unequal (Europe PMC XML), ivic2026building (PubMed record; basis abstract), lazar2024automatic and pi2026push (arXiv), rcrobodebt2023report and both Visa releases (Wayback Machine), the archive.org books, and jcwyh2025shiyong and jcwyh2025tongshi (third-party reprint on eol.cn).
- `pages` holds an article number, not a page range, in balan2026skills (1702457), humlum2025unequal (e2414972121), li2026accountability (515) and vaccaro2021contestability (318).
- ivic2026building and kallaway2022knowledge have no `pages`; gluschenko2015sovetskiy has no `volume`. The cards' venues give none.
- Titles are not brace-protected. A style that lowercases titles will lowercase "AI", "GDPR" and similar.
- sporny2025verifiable's `author` keeps the card's "Thibodeau Jr, Ted"; BibTeX will read "Thibodeau Jr" as the surname.

### Not added (3)

Two keys already have an entry:

| key | existing entry | card |
|---|---|---|
| dominguez2023responsible | `@article`; Big Data \& Society, 2023; doi 10.1177/20539517231219958; authors Dom{\'i}nguez Figaredo, Daniel and Stoyanovich, Julia; no volume, issue, pages or `url`; note "Crossref verified (Crossref lists two authors; Consensus listed one). Abstract only (via Consensus record)." | same authors, title, journal, year and DOI; read partial-text from the UNED repository copy in publisher layout; venue adds 10(2), July-December 2023, pp. 1-15, CC BY-NC-ND 4.0 |
| shapiro2026metacognitive | `@article`; Learning, Media and Technology, 2026; doi 10.1080/17439884.2026.2652638; same three authors; note "Crossref verified. Abstract only (via Consensus record)." | same authors, title, journal, year and DOI; basis abstract; venue adds online 13 April 2026, pp. 1-15, CC BY |

The fields agree. The dominguez2023responsible entry's note ("Abstract only") now trails the card, which read the article in part. I left both entries as they are.

One DOI already has an entry under another key:

| card key | existing entry | difference |
|---|---|---|
| maas2022machine | `maas2023machine`: `@article`; author `{Maas}` (surname only); AI \& Society 38, 1493--1500; year 2023; same DOI 10.1007/s00146-022-01400-7; note "Abstract only (OpenAlex). Springer PDF was bot-walled. Crossref title matched (online 2022)." | card key and year 2022 (online date; issue 2023), author "Maas, Jonne", issue 4, basis full-text |

Adding `maas2022machine` would put the same DOI in the file twice, and `merge_bibs.py`'s first-wins rule treats a repeated DOI as a duplicate, so I did not add it. A manuscript that cites `\cite{maas2022machine}` will not resolve against `references.bib`; the work is there as `maas2023machine`.

## Scripts run

Each ran as `python3 -I literature/<script>`, from `berthon_ethics_paper/`. I read each script's docstring and argument handling first. Each tests only for `--check` in `sys.argv`; no script was run with `--help` or any other flag.

| When | Script | Output | Exit |
|---|---|---|---|
| before any change of mine | `build_cards_index.py --check` | 908 cards indexed | 0 |
| before any change of mine | `dedup_report.py --check` | 50 duplicate clusters | 0 |
| before any change of mine | `no_card_report.py --check` | cited 134 carded 58 no-card 76 copied 41 | 0 |
| before any change of mine | `merge_bibs.py --check` | references.bib is stale | 1 |
| after the copy | `build_cards_index.py` | 971 cards indexed | 0 |
| after | `dedup_report.py` | 50 duplicate clusters | 0 |
| after | `no_card_report.py` | cited 134 carded 58 no-card 76 copied 41 | 0 |
| last (after the bib block) | `build_cards_index.py --check` | 971 cards indexed | 0 |
| last | `dedup_report.py --check` | 50 duplicate clusters | 0 |
| last | `no_card_report.py --check` | cited 134 carded 58 no-card 76 copied 41 | 0 |
| last | `merge_bibs.py --check` | references.bib is stale | 1 |

`merge_bibs.py --check` is read-only (it compares and prints; only the no-flag path writes). Its exit 1 is expected and was already 1 before I changed anything: the file holds three hand-appended blocks (run_2026_12, run_2026_12g, run_2026_12r) that the script's two inputs do not contain. It is not a failure of this run. No other script failed.

Manifest: I took a sha256 of every file under `literature/`, and of `PROVENANCE.md`, before my first change and again at the end. Under `literature/` there were 944 files before and 1,007 after. Added: 63, all in `cards/run_2026_12r/`. Removed: none. Changed: `CARD_INDEX.md` and `references.bib`. Every existing card, `NO_CARD.md`, `DUPLICATES.md`, `card_sources.json` and `PROVENANCE.md` are unchanged.

### Not run

- **`merge_bibs.py` in write mode.** A write run would drop all three appended blocks (52 + 49 + 60 entries).
- **`build_provenance.py`, in either mode, including `--check`.** It calls `git log` through `subprocess`, and my brief says to run no git command. `card_sources.json` has no entry for run folders, so it would not list these cards anyway.

## Privacy and file checks

- No copied card contains a path beginning `/Users/` or an e-mail address. `local_path` fields begin `~/`.
- No PDF or HTML file sits beside any copied card. The folder holds 63 `.md` files.

## For the lead

1. **maas2022machine has no bib entry under its own key.** The DOI is in `references.bib` as `maas2023machine` (surname-only author, abstract-only note). Either cite `maas2023machine` or replace that entry from the new full-text card; both are outside my brief.
2. **The dominguez2023responsible bib note** says "Abstract only"; the new card read the article in part.
3. **`merge_bibs.py`.** A write run now deletes three appended blocks (161 entries). Its `--check` will stay at exit 1 until the script gains an input for run cards.
4. **Provenance.** `build_provenance.py` needs git and a `card_sources.json` entry for the run folders.
5. **Phule.** `phule1991slavery` and `phule1873slavery` are two editions of one work; the duplicates script does not pair them.
