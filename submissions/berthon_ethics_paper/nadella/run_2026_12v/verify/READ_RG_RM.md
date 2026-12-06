# READ_RG_RM: the final read of the nineteen RG and RM cards (run_2026_12v)

*Agent-written by reader R-2 (Claude, Opus 5.5), 5 Dec 2026. The author has not reviewed it and none of the text is his.
R-2 drafted and verified none of these cards, did all the work itself and spawned no agents. Nothing here is written
for the manuscript. No git command was run.*

## How each card was read

- **File.** R-2 recomputed the sha256 of the file at `local_path` for all nineteen cards: 19/19 match.
- **Text.** For each of the thirteen PDFs R-2 made its own per-page extraction with `pdftotext -raw`, one file per
  PDF page, in the session scratchpad (outside the repo). The six abstract cards were read from the hashed
  `abstract_openalex.txt` / `abstract.txt` whole. Page offsets were read from running heads or footers: kobis printed =
  PDF + 125; riedl printed = PDF + 2188; sticht printed = PDF + 18; smithgreenaway printed = PDF + 1012; kirsch "Page n
  of 22" = PDF page; durovic, fernandes, huang, jin, lintner, markus, spitzer, waltzer PDF = own page.
- **Quotations.** A read-only script pulled every double-quoted string from each card and searched it page by page
  after normalising quotes, dashes, soft hyphens, line-end hyphens and whitespace, then with spaces removed. Every
  hit's page was read in context and every miss by hand. Misses were all DRAFT_v9 phrases, the card's own terms, or
  the known page-break quotation on spitzer pp. 3-4.
- **Figures and paraphrases.** Each figure, sample size and paraphrase was searched with a keyword-in-context script
  and read on its page. Cross-card claims were checked in the other hashed file: Sticht p. 33 for hamilton; Spitzer
  pp. 16-17 for pinski; glat.pdf and aicos.pdf for lintner; Busch `busch2025consumer_refs/paper.txt` (introduction, n. 5)
  for riedl and weitzenboeck; V-1's saved OpenAlex JSON for baird's citation count.
- **Order.** Each card was read against its source first, then V-1's row (RG) or V-2's row (RM). Each OVERSTATED or
  FIX item was applied only after R-2 confirmed it on the page.
- **Precheck.** `tools/precheck.py RG --no-net` and `RM --no-net` were run on a copy of the run in the scratchpad, so
  nothing was written to `verify/`. Result: 0 field issues, 19/19 sha256 match. The only NOT FOUND row is spitzer q2,
  which is exact across the pp. 3-4 page break (as V-1 settled).
- `verified` values: `true` means nothing changed. `corrected` means V-1, V-2 or R-2 changed the card. Each card ends
  with a "Read by R-2" paragraph under Critical notes that says what changed and on which pages. No card was
  rejected.

## Rows

| key | file | quotations checked / exact | changes | verified |
|---|---|---|---|---|
| baird2021next | abstract_openalex.txt | 0 / 0 (abstract paraphrase) | V-1 OVERSTATED applied: the coordination inference is labelled the drafter's, and the Bearing becomes "may narrow R5, pending the full text". **R-2:** key fact 1 now says "assume responsibility", the abstract's phrase. "No data" becomes "the abstract reports no data" | corrected |
| durovic2023legal | paper.pdf pp. 1-2, 14, 30-31 | 6 / 6 | **R-2:** the Summary's "the law should require ... pause" becomes "will often" mean pausing (p. 30), with "must be legally mandated" (p. 31). "A contract the trader set up" becomes "a business-to-consumer contract, p. 1" | corrected |
| fernandes2026ai | fernandes_arxiv.pdf pp. 1-3, 5, 6, 11, 15, 17, 19 | 4 / 4 | The card now says it rests on arXiv v2 and that no figure is checked against the CHB version of record. V-2 OVERSTATED applied: all three SNAIL factors go with mean confidence and none with performance. Only TU goes with overestimation in Study 1 (0.21**), and TU and CA in Study 2 (0.20**, 0.14*). **R-2:** the sample is Prolific (274 recruited, p. 5). The "likely copy error" on df = 243 is withdrawn, since Study 2's 452 were split into AI and no-AI groups (p. 15). The F4 Bearing phrase "most self-assured are the least calibrated" is replaced with what the tables show | corrected |
| fugener2022cognitive | abstract_openalex.txt | 0 / 0 (abstract paraphrase) | **R-2:** "the abstract's own conclusion is that AI may do the delegating better" now quotes the abstract ("humans might switch roles with machines"). The "hard to teach" step is labelled the drafter's inference. The Bearing becomes "may contest R5" | corrected |
| gervais2026phantom | abstract_openalex.txt | 0 / 0 (abstract paraphrase) | None. Every paraphrase is in the abstract, and the blocked attempts are in RG.log.md row 26 | true |
| hamilton2000international | abstract.txt | 0 / 0 (abstract paraphrase) | **R-2:** "Darcovich's defence of IALS" characterised an unread article. It becomes "Darcovich's article on IALS" (pp. 367-376, from the RM log). The Sticht cross-reference checks (printed p. 33) | corrected |
| huang2026from | huang.pdf pp. 1-6, 9-10, 13-14 | 4 / 4 | **R-2:** "AI training does not work" was in quotation marks but is no one's words, so it is now unquoted and labelled the card's own paraphrase. "Only for the untrained" becomes "mainly", with the slopes and the authors' "preliminary" (p. 14). The Bearing loses "only". Every figure checks | corrected |
| jin2025glat | glat.pdf pp. 1-5, 8-9, 11-12 | 6 / 6 | **R-2:** "a single lab learning task" becomes a single online learning task (p. 9; Prolific, p. 4). Every figure checks | corrected |
| kirsch2017piaac | kirsch2017.pdf pp. 1-6, 9, 11, 21 | 4 / 4 | Guard 1: "The authors led the design of these surveys at ETS" is removed, since no page read says so. V-2's narrower wording is applied **with corrected locators**: the ETS address is on p. 1, and the "previous ETS work" passages are on **pp. 9 and 11, not V-2's pp. 10 and 12**. No competing interests are declared (p. 21). The Bearing's "designers' own framing" becomes "the ETS authors' own framing" | corrected |
| kobis2025delegation | paper.pdf pp. 126-138 | 7 / 7 | **R-2 found:** the harm in the tax protocol falls on a "charitable donation to the Red Cross" (pp. 130-131, 138), not on "the tax authority". "Thirteen preregistered experiments" becomes thirteen experiments, with all human-participant studies preregistered (p. 127). "Laboratory ... small stakes" becomes Prolific (p. 135) and "low-stakes task" (p. 132). "Changes the outcome more than any later step" is unsupported and is removed | corrected |
| lintner2024systematic | lintner.pdf pp. 1-8 | 4 / 4 | V-2's FIX is confirmed. **R-2:** the jin2025glat citation locator becomes glat.pdf pp. 1-3, 12. Lintner has 0 hits in aicos.pdf (confirmed) | corrected |
| markus2025objective | aicos.pdf pp. 1-11 | 5 / 5 | V-2's minor point is settled: p. 5 says participants "then completed" the H&P items, MAILS and the follow-up test, so the quiz followed in the same sitting, and the card now quotes that. **R-2:** "the most-cited self-report scale" becomes "widely cited" (p. 2). Every figure checks | corrected |
| pinski2023ai | abstract_openalex.txt | 0 / 0 (abstract paraphrase) | Now says only what the abstract says. V-1 OVERSTATED applied ("knowledge given to participants"; one experiment, n = 111; timing, place and duration not given). **R-2:** "what suited the AI" becomes "their own appraisal of whether a task suited a human or the AI". The Bearing's "in a lab" becomes "in one experiment". Spitzer's two descriptions are confirmed on pp. 16-17 | corrected |
| riedl2025ai | paper.pdf pp. 2189-2193 | 7 / 7 | **R-2 found:** (1) Busch 2025 does not carry the agency framing; he cites Desai and Riedl at n. 5 and then says his article "chooses a different perspective". (2) The authors' disciplines come from their affiliations (College of Computing; Scheller College of Business, p. 2189), not "law scholar". (3) "A specification can never be complete" becomes "may be impossible" (p. 2191) in the R5 paragraph and the Bearing. (4) That the deployer carries liability is labelled the drafter's inference | corrected |
| smithgreenaway2015educational | sg.pdf pp. 1015-1029 | 6 / 6 | **R-2:** the "less than one-third" sentence runs over pp. 1020-1021, and the locator is fixed. Everything else checks | corrected |
| spitzer2025human | arxiv.pdf pp. 1-12, 16-17, 20 | 5 / 5 | **R-2:** the mediators now follow p. 4 (AI efficacy and difficulty; more delegation when instances are hard). Over-delegation is prior work cited on p. 2. "Workplace-style" becomes a structured-data income classification. "Lab task with low stakes" becomes an online Prolific task with stakes not stated. The cognitive load comes from AI information only (p. 17). The Bearing's counter now says team performance (p. 12) | corrected |
| sticht2001international | sticht.pdf pp. 19-34 | 7 / 7 | V-2's FIX is confirmed. **R-2:** "headline counts ... the public did not believe" becomes the NALS count mocked as "so unbelievable" (p. 28) plus the enrolment mismatch (pp. 32-33). "The designers' own account (kirsch2017piaac)" becomes an ETS account | corrected |
| waltzer2024can | waltzer.pdf pp. 1, 5-11, 13-14 | 5 / 5 | **R-2:** the trial-level confidence figures are on p. 9 (locator now pp. 8-9). The essays are two prompts in one subject area (p. 6). "Role ... bought some accuracy" becomes "group membership predicted accuracy; the study does not show why". The Bearing now says "group (instructor vs student)" | corrected |
| weitzenboeck2001electronic | abstract_openalex.txt | 0 / 0 (abstract paraphrase) | V-1 OVERSTATED applied: the doctrinal claim is not in the abstract (guard 1) and is removed. The "narrows R5" clause, which rested on the same inference, is also removed. **R-2 found:** "the route Busch 2025 ... take" is wrong, since Busch "chooses a different perspective" | corrected |

## Bearing changes of direction

- **weitzenboeck2001electronic:** counter becomes **possible counter, unverified**, and the "narrows R5" clause is
  removed. RG.md still says "contested as present law" (l. 46, l. 51) and "counter to envelope" (l. 28). R-2 did not
  edit the facet report.
- Softened but not reversed: baird2021next (narrows becomes may narrow R5) and fugener2022cognitive (contests becomes
  may contest R5). Every other Bearing keeps its direction and was only reworded.

## Notes for the lead

- **Busch 2025 misread on two cards.** riedl2025ai and weitzenboeck2001electronic both said Busch takes the agency-law
  route. His introduction cites agency-law work (n. 5) and then says "This Article chooses a different perspective"
  (EU consumer law). Both cards are corrected. Any synthesis line that groups Busch with the agency route should be
  checked.
- **V-2 locators for kirsch2017piaac.** V-2's narrower wording cited pp. 10 and 12. The PDF's own "Page n of 22"
  headers put the passages on pp. 9 and 11, and the card uses those.
- **RM.md l. 17** still calls kirsch2017piaac "a short report by the surveys' designers". The card no longer says this
  (guard 1).
- **fernandes2026ai.** Every figure is from arXiv v2. The CHB version of record (PII S0747563225002262) was BLOCKED
  (HTTP 429). Check the figures there before any use.
- **Conflict with the repo CLAUDE.md.** It asks every session to branch, commit and push. The brief and Roger's rule
  say no git. R-2 followed the brief.
- **Still UNVERIFIED after this read.** The full text of the five RG abstract cards and of hamilton2000international;
  the CHB version of fernandes2026ai; the OpenAI Model Specification as described by Riedl and Desai; Sticht's
  secondary claims about Kolstad (1996, 1998) and NCES; whether Table 4 in fernandes covers the AI group only.

## Tally

| verified | Count | Cards |
|---|---|---|
| true | 1 | gervais2026phantom |
| corrected | 18 | baird2021next; durovic2023legal; fernandes2026ai; fugener2022cognitive; hamilton2000international; huang2026from; jin2025glat; kirsch2017piaac; kobis2025delegation; lintner2024systematic; markus2025objective; pinski2023ai; riedl2025ai; smithgreenaway2015educational; spitzer2025human; sticht2001international; waltzer2024can; weitzenboeck2001electronic |
| rejected | 0 | none |

Bearing direction changed: 1 (weitzenboeck2001electronic: counter becomes possible counter, unverified).
