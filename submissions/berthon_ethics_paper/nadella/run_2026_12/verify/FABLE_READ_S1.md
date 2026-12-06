# FABLE_READ_S1: the final read of the ten S1 cards (run_2026_12)

*Agent-drafted by the Fable reader for sitting S1 (Claude, a Fable agent), 2-3 Dec 2026. The author has not reviewed
it and none of the text is his. The reader drafted and verified none of these cards. Nothing here is written for
the manuscript.*

## How each card was read

- **File.** The sha256 of the file at `local_path` was recomputed and matched the card on all ten.
- **Text.** The reader made its own page-by-page extraction of each PDF (`pdftotext`, one file per PDF page, kept in
  the session scratchpad outside the repo) and its own tag-stripped text of each saved HTML page. Where a table,
  a figure or an image-only page was at issue, the PDF page was rendered to an image and read as an image.
- **Order.** Each card was read against its source first. V-2's row and the precheck rows were read after that,
  as Brief F asks.
- **Locators.** "Opened" lists the printed pages the reader itself read. A page is not listed unless it was read.
- **Record.** Crossref was queried for each DOI with a generic client and the output filtered to title, authors,
  dates and venue (see the note after the table).
- `verified` values: `true` (nothing changed), `corrected` (V-2 or the reader changed the card; the card says
  what under Critical notes), `rejected` (moved to `cards/_rejected/`).

## Rows

| citekey | verified | passages opened (locators) | what changed and why | for the lead |
|---|---|---|---|---|
| girdharry2026literacy | corrected | pp. 46-52 entire, Works Cited included (PDF pp. 1-7). Searched: "Graff" 0, "literacy myth" 0, "ChatGPT" 1 (p. 49); no AI firm is named. Works Cited counted: 9 items | Two Summary locators. "networked theory of sponsorship" is the conclusion's heading, printed in capitals (p. 50), and is now cited as a heading. The uneven gains are on pp. 49-50, where the Summary had pp. 50-51. All nine quotations in Key facts are exact on the pages given. No fact, quotation or bearing changed. V-2: VERIFIED, with the same two points offered as optional | The essay softens Brandt's asymmetry and says so (pp. 47, 50); the card's note that this may repeat the benign reading is the drafter's inference and is labelled as one |
| hoffman2026echoes | true | The saved AERA programme page entire: title, session line ("Wed, April 8, 3:45 to 5:15pm PDT", JW Marriott Los Angeles), the four-sentence abstract, the author line ("Alexander M. Hoffman, AleDev Research") | Nothing. Each paraphrase matches the abstract. The card carries no quotation, as an abstract card must. V-2: VERIFIED | UNVERIFIED beyond the abstract, as the card says. The abstract's words are "echoes" and "parallels"; "supports E13" rests on "parallel lack of potential efficacy" and "lacked even a mildly developed theory of action", which is an inference from an abstract. The burdened party is the school, not the user |
| kalantzis2024literacy | true | pp. 1-9 entire; p. 19 ("A Metalanguage of AI Literacy", opening); p. 20 (end of the glossary and "In the time of AI literacy…"); p. 22 entire; p. 25 foot; p. 26 entire; p. 27 to the funding note; p. 31 (dates); reference entry for Graff 1987 (p. 28). Searched: "sponsor" 0, "literacy myth" 0, "Brandt" 0 | Nothing. All 18 quotations are exact on the pages given. The Graff passage is second-hand and labelled so. The source says "several different scenarios" and names two (p. 27). V-2: VERIFIED | (1) Year: the card has 2025 (issue; p. 1 prints "2025 60:e591"), `references.bib` has 2024, and the citekey says 2024; the indexer needs one value. (2) "The duty they place on anyone else is small" (Critical notes) is the drafter's judgement on the pages read; pp. 9-19 and 20-25 were not read by the drafter, V-2 or this reader beyond the passages named. (3) The DRAFT_v3 points in `facets/S1.md` §5 stand on the page: the subject of "serve as interlocutors" is the chants, robes, icons and architecture (p. 3), and "the ideology of opportunity" names how mass schooling regulated inequality (p. 4) |
| martin2022algorithmic | corrected | pp. 653-654 entire; pp. 660-668 entire (design, Tables 5-7, results, Figs. 2-5, discussion, public policy, declarations); Tables 5-6 (pp. 661-662) and Figs. 3-4 (p. 664) read on rendered page images, since the extracted table text is jumbled; reference entries Martin 2018 and Martin 2019 (p. 669). Not opened: pp. 655-659, Tables 1-4 | The Summary said "Only the appeal raised perceived legitimacy" and that arbitrary factors "erased the gains … from appeals". Both follow the article's summary sentences (pp. 663, 666) and both are wider than its results. Table 6 (p. 662): the pattern holds in Survey 5 only; in Surveys 6 and 8 (arbitrary factor present) no governance coefficient is significant; in Survey 9 the audit is positive (2.96, p = 0.03) beside the appeal (8.33). P. 664: an appeal still gave a "modest but significant" gain for day-of-the-week decisions. The Summary now says this; the Table 5-6 and Fig. 3-4 values and the appeal condition's wording (p. 660, "an internal review board") were added to Key facts; one ambiguous fact reworded; "most common" corrected to the authors' "more commonly"; `pages_read`, notes and bearing aligned. All 11 original quotations exact. V-2: VERIFIED; its Table 6b reading was marked UNVERIFIED and was misassigned (1.10 and 1.40 are Survey 6's appeal and audit) | Bearing narrowed, not reversed: "notice fails, appeal works" holds where governance alone is varied; the appeal's gain is not significant once an arbitrary factor is named. In Table 6 notice is the baseline, so the table prints no test of notice itself. The article's abstract, discussion and tables disagree in three places (listed on the card); cite the table. Year: card 2023 (issue), `references.bib` and citekey 2022 (online) |
| nama2026agentic | corrected | arXiv PDF pp. 1-9 entire (text, declarations p. 7, Publication note p. 8, references pp. 8-9). Searched "histor" (1 hit, in the account of Ladson-Billings, p. 3) and "print" (0) | (1) V-2's FIX stands: the file's own Publication note reads "This arXiv version is the author's accepted manuscript." (p. 8), so "preprint" was wrong. (2) By this reader: the remedy note and the bearing's last clause said the closing section moves work onto the artifact ("scoped permissions, visible logs, and no irreversible action before report"). The paper faults those three defaults and calls design defaults "literacy interventions"; it does not prescribe their opposites, and the remedies it names (transparency-by-design that embeds literacy, AI tutoring, micro-learning) stay on the user's side (p. 7). Both lines narrowed. (3) Summary: "curriculum reform cannot close the gap" gained the paper's "alone" (p. 5). All 11 quotations exact on the pages given | The `correction` tag now holds only in part; whether to keep it is the lead's call. Body quotations remain UNVERIFIED against the version of record (AI and Ethics 6(3), art. 291), which no one in the run has opened. The paper's gloss of AI Act art. 4 ("among persons affected by AI systems", p. 6) has not been checked against the Act's text on any card: check it against `eu2024aiact` before use. `record_check` still calls the arXiv copy "the submitted version" (OpenAlex's label); the file's own note outranks it. The author declares an Amazon affiliation (p. 7) |
| oleart2026why | corrected | pp. 1, 2, 4, 6, 10, 11, 12, 14, 15 entire; p. 16 to the references; the sentence on p. 7 with the four lines before and after it; reference entry for Rapanta et al. (p. 17). Searched the whole file: "article 4"/"art. 4" 0, "Graff" 0, "literacy myth" 0, "Luddite" 1 (p. 15). Not opened: pp. 3, 5, 8, 9, 13 and the rest of p. 7 | (1) The Summary spoke of "the art. 4 duty". The article never names Article 4; it cites art. 3(56) (p. 4) and recitals 4, 6, 20, 56 (p. 10) and says providers and deployers "were required to ensure AI literacy" (p. 10). The number came from outside the source, so the Summary now gives the duty without it and says the article does not number it. (2) The p. 15 quotation was introduced as "The EU's approach"; the subject of "reinforces" is "the administrative and depoliticised conception of democracy that characterises the EU", now quoted. All 15 original quotations exact. V-2: VERIFIED, nothing flagged | `facets/S1.md` §3 (`law` row) says this card carries "AI Act art. 4 … as the authors read them"; the authors do not cite art. 4. Anyone citing Oleart and Flores Moleón for art. 4 must take the number from `eu2024aiact`. The article quotes the Omnibus proposal as having Member States and the Commission "encourage" providers and deployers to provide AI literacy (p. 10, quoting the proposal pp. 12-13); "would no longer be obliged" is the authors' reading. The article predates the amending regulation's adoption (card note, from the scout row) |
| proctor2025song | corrected | pp. 135-148 entire, read on page images rendered by this reader from the PDF at `local_path` (the PDF has no text layer; printed page = PDF page + 134, confirmed in the running heads); reference list pp. 148-149 for Brandt and Graff. Own OCR used for searching only: "sponsor" 0, "Kamperman" 0, "Brandt" 2 (p. 137 and the reference list). Saved portal record and author's page read for the editors, publisher and ISBN | (1) Summary: "applied to AI, will justify blaming" and "they predict" were stronger than the pages. P. 138 is a statement about literacy in general; p. 147 opens the AI case with "it is easy to imagine how the tired song may repeat itself". Summary, the p. 147 fact and the bearing line now present it as a scenario, and the introducing words are quoted. (2) The note on what the chapter leaves out now lists the passing mentions on pp. 137, 145 and 148 that it had omitted. (3) Editors' order flagged UNVERIFIED: the saved records give two orders. The seven original quotations are exact on the page images; the six lessons match the six section heads (pp. 137, 139, 141, 142, 144, 145). V-2: VERIFIED; it had not read pp. 139-143 or 146 | Material for the novelty claim: this is the closest carded prior statement that "AI literacy repeats the literacy myth", and it dates from Feb 2025 (Crossref print date). What it offers on the gap statistic is an imagined repetition, not a prediction with evidence; `facets/S1.md` §3 and §6 say "predicted". It does not cite or name Kamperman. Reference-list entry for the volume needs the title page for the editors' order |
| paljor2026preparing | corrected | The saved University at Buffalo portal record entire: citation metadata, the five-sentence abstract, host publication, publisher, pages (207-213), state ("Published - Jun 8 2026"), event (Chicago, 8-10 June 2026), keywords, the APA citation. Crossref record for the DOI (pp. 206-212; "Conference on Research on Equity…") | One note widened: the two records differ on the proceedings title ("on" in Crossref, "for" on the portal and in the card's venue line) as well as on the pages; the card had flagged only the pages. Each paraphrase matches the abstract; the card carries no quotation. V-2: VERIFIED | UNVERIFIED beyond the abstract: no one in the run has opened the paper (ACM returned 403 to the drafter and to V-2; this reader did not fetch). DRAFT_v3 l. 300 quotes "prepares learners for compliance with AI systems": the words are exact to the abstract on the portal record and have no page. "Supports E12" is an inference from "displacing responsibility … onto individual learners". The saved portal records for this paper and for proctor2025song give the same institutional e-mail address for Chris(topher) Proctor (address not reproduced), so the two are the same author |
| schade2023dark | corrected | Accepted manuscript: cover (PDF p. 1); ms pp. 1-8 entire; ms pp. 14-38 entire, with footnote 3 (ms p. 36); head of the reference list (ms p. 39). Not opened: ms pp. 9-13 ("The European regulatory solution"), Figure 1, references. Searched the whole file: "literac" 0; "algorithm" 1 (ms p. 11, unread section); "automated decision" 1 (ms p. 16). The Crossref record's abstract for the DOI, compared with the card's abstract quotation | No quotation changed: all 12 are exact on the manuscript pages given, and the second-hand figures match (244 hours, ms p. 19; 680 sites, 12.6%, 11.8%, 22-23%, ms pp. 21-22; 2,000 sites, 92%, 4%, 2.5%, ms p. 23; 231 and 144,376, ms p. 30). Four small changes: "cookies were erased" now "at least some cookies were erased" (ms p. 23); the first note records that the abstract quotation stands in the version of record's abstract (Crossref); the scope note adds the one "automated decision-making" in the pages read; the bearing line now names E13 (ms p. 35), which the card was tagged with. V-2: VERIFIED as an accepted-manuscript card | Ten body quotations remain UNVERIFIED against BEQ 33(3), 473-501, and none has a BEQ page; the manuscript says it was "published in a revised form". Nothing from this card should be quoted in the paper until the published pages are checked (library fetch). The lead's ruling on the fetch route (STATUS.md) is unaffected. Every figure is second-hand, from studies of websites around 2018-2020 that no one in the run opened. Schade's conclusion is conditional: transparency can serve the person under three conditions (ms pp. 26-28, 38) |
| wang2025artificial | corrected | Repository cover (PDF p. 1); pp. 3867-3874 entire; pp. 3876-3877 entire with Tables 1-3; pp. 3881-3884 entire (conclusion, limitations, funding, note, head of references). Not opened: pp. 3875, 3878-3880. Searched the whole file: "generative" 0, "ChatGPT" 0, "designer" 3 (pp. 3868, 3882 twice). Recomputed: (99 + 72) / 1059 = 16.15% | (1) The article contradicts itself on the sample's education: "slightly older and less educated than the general Dutch population" (p. 3873) against "a larger proportion of highly educated and older people" (p. 3882). The card gave only the second. Both are now quoted as a Key fact and the Summary flags it. V-2 found the same and left it for the lead; this reader found it before reading V-2's row. (2) Summary: access was said to be set aside "as inadequate for a country with near-universal internet"; the authors' stated reason is the spread of AI (p. 3871). Reworded. (3) The note that designers appear in one sentence and are not developed was wrong: they return on p. 3882 (explainable AI). Rewritten. (4) Bearing: "the AI-divide literature" narrowed to this one study; E14 named as a caution only. The seven original quotations are exact | The sample's education cannot be settled from the article; do not characterise the sample's skew in the paper without both statements, or check the supplement. Data are Dutch, from 2021, on recommender systems: nothing here bears on who uses generative AI or agents. The three-level definition is Carter et al.'s at second hand; Carter et al. 2020 remains blocked. Measures and regression tables (pp. 3875, 3878-3880) remain unread by drafter, V-2 and this reader |

## Tally

| verified | Count | Cards |
|---|---|---|
| true | 2 | hoffman2026echoes; kalantzis2024literacy |
| corrected | 8 | girdharry2026literacy; martin2022algorithmic; nama2026agentic; oleart2026why; paljor2026preparing; proctor2025song; schade2023dark; wang2025artificial |
| rejected | 0 | |

No card moved to `cards/_rejected/`. Each corrected card says what changed in a "Corrected by the Fable read (S1)"
note under Critical notes. I found no inexact quotation on any card. The corrections are to summaries, paraphrases,
locators, labels and bearing lines.

The bearing changed materially on two cards:

- **martin2022algorithmic.** The card said that only an appeal earns legitimacy. Table 6 (p. 662) prints that
  result for Survey 5 alone. Surveys 6 and 8 show no significant governance coefficient, and in Survey 9 the audit
  is also positive and the impact assessment negative. The card still supports `E11` and `correction`, in that
  narrower form. Notice is the baseline category in Table 6, so the table prints no coefficient for notice itself.
- **nama2026agentic.** The `correction` tag holds only in part. The paper faults three design defaults and calls
  design defaults "literacy interventions" (p. 7); the remedies it names stay on the user's side.

The bearing line was narrowed in wording on two more. On proctor2025song, the gap statistic is a scenario the
authors call "easy to imagine" (p. 147), not a prediction. On wang2025artificial, the line now speaks for one
study, not for "the AI-divide literature", and the card records that the article contradicts itself on the
sample's education (pp. 3873 and 3882).

The read finished on 3 Dec 2026.

## Checks run after the edits

I ran the helper functions of `tools/precheck.py` (`front`, `quotes_in`, `texts_for`, `locate`, `norm`) on the ten
S1 cards from a script kept in the session scratchpad. I did not run the tool's `main()`, so no `PRECHECK_*.tsv`
was written or changed, and the script made no network request. It also searched my own page-by-page extraction. The output follows, with two file-count columns and the lines
that name each string not found left out.

```
girdharry2026literacy   verified=corrected fields=ok sha=match keyfact_quotes=8  NF=0 | all_quotes=10 NF=0
hoffman2026echoes       verified=true      fields=ok sha=match keyfact_quotes=0  NF=0 | all_quotes=0  NF=0
kalantzis2024literacy   verified=true      fields=ok sha=match keyfact_quotes=18 NF=0 | all_quotes=18 NF=0
martin2022algorithmic   verified=corrected fields=ok sha=match keyfact_quotes=14 NF=0 | all_quotes=18 NF=1
nama2026agentic         verified=corrected fields=ok sha=match keyfact_quotes=9  NF=0 | all_quotes=14 NF=4
oleart2026why           verified=corrected fields=ok sha=match keyfact_quotes=14 NF=0 | all_quotes=17 NF=0
paljor2026preparing     verified=corrected fields=ok sha=match keyfact_quotes=0  NF=0 | all_quotes=2  NF=1
proctor2025song         verified=corrected fields=ok sha=match keyfact_quotes=8  NF=0 | all_quotes=10 NF=1
schade2023dark          verified=corrected fields=ok sha=match keyfact_quotes=12 NF=0 | all_quotes=14 NF=0
wang2025artificial      verified=corrected fields=ok sha=match keyfact_quotes=9  NF=0 | all_quotes=13 NF=1
{'cards': 10, 'kf': 92, 'kf_nf': 0, 'all': 116, 'all_nf': 8}
```

- All 92 quoted strings of 25 characters or more under Key facts are in the saved source. The count is of strings,
  not of facts: a fact that quotes two passages counts twice.
- Eight of the 116 quoted strings in the whole card bodies are not in the saved source, and none should be. Five
  quote a card's own earlier wording inside a "Corrected by" note (martin2022algorithmic; nama2026agentic, two;
  proctor2025song; wang2025artificial). One is the proceedings title as Crossref gives it (paljor2026preparing).
  Two are the publisher's wording "This correspondence names", which the nama2026agentic card gives twice (V-2's
  note and mine); I checked it as described below.
- The output above is from the last run, made after my final edit to a card.
- The check covers strings of 25 characters or more. I read shorter quotations on the page myself.

## Record note

Crossref returned a record for each of the ten DOIs, and each matches its card on title, authors and venue. I kept
the responses in the session scratchpad and printed only these fields.

| Card | Crossref | For the lead |
|---|---|---|
| girdharry2026literacy | Literacy in Composition Studies 12(2); online 2026-04-28; no pages | |
| hoffman2026echoes | Proceedings of the 2026 AERA Annual Meeting; issued 2026; no pages | The record is the meeting's, with no paper behind it that anyone in the run has seen |
| kalantzis2024literacy | Reading Research Quarterly 60(1), e591; online 2024-11-23; print 2025-01 | The citekey and `references.bib` say 2024; the card says 2025. Both dates are real. The lead should choose one |
| martin2022algorithmic | Journal of Business Ethics 183(3), 653-670; online 2022-02-10; print 2023-03 | The same two-date question |
| nama2026agentic | AI and Ethics 6(3), article 291; online 2026-05-06; no abstract in the record | See below |
| oleart2026why | Social Sciences 15(7), 430; online 2026-06-29 | |
| paljor2026preparing | Proceedings of the 2026 Conference on Research on Equity and Sustained Participation in Engineering, Computing, and Technology, pp. 206-212; 2026-06-08 | The portal has "Conference for Research" and pp. 207-213. The paper's first page will settle both |
| proctor2025song | Reimagining Literacy in the Age of AI, pp. 135-151; publisher Chapman and Hall/CRC; print 2025-02-06 | Editors' order is UNVERIFIED (two orders in the saved files; the title page was not seen) |
| schade2023dark | Business Ethics Quarterly 33(3), 473-501; online 2023-01-20; print 2023-07 | The record's abstract contains the card's abstract quotation word for word |
| wang2025artificial | New Media & Society 27(7), 3867-3889; online 2024-02-26; print 2025-07 | |

**One fetch beyond Crossref.** The nama2026agentic card carries V-2's statement that the publisher's abstract
reads "This correspondence names" where the manuscript reads "This paper names". Nothing in the saved file could
confirm it, so on 3 Dec 2026 I fetched the publisher's page for the DOI with the generic client and saved it in
the session scratchpad. The page prints "Correspondence", "Published: 06 May 2026", volume 6, article number 291,
and the abstract with "This correspondence names". The card's two abstract quotations stand there word for word.
The seven body quotations are not on the page, which shows the abstract only; they remain UNVERIFIED against the
version of record. The card now says so.

I did not fetch the Cambridge page for schade2023dark. The card reports V-2's reading of it and labels it V-2's.

## Lines in facets/S1.md that the cards no longer support

I may not edit `facets/S1.md`. These lines repeat wording that the corrected cards have dropped.

| S1.md | What it says | What the source supports |
|---|---|---|
| §3 `novelty` and `E12` rows; §6 table, Proctor row | "a gap statistic is predicted (p. 147)"; "Proctor and Rish predict the statistic"; "the autonomous model will justify blaming the marginalized; a gap statistic will follow" | P. 138 speaks of literacy in general, not of AI. P. 147 offers the AI case as a scenario: "it is easy to imagine how the tired song may repeat itself" |
| §3 `E11` and `correction` rows | Martin and Waldman: "notice and impact statements earn no legitimacy; only an appeal to a human does"; appeal is "the one procedure observers credit" | True of Survey 5 only (Table 6a, p. 662). In Survey 9 the audit is also positive. Notice is the baseline category, so the table prints no coefficient for notice itself |
| §3 `correction` row | Nama: "design defaults as the place to move the burden" | The paper faults three defaults and calls design defaults "literacy interventions"; its named remedies stay on the user's side (p. 7) |
| §3 `law` row | Oleart: "AI Act art. 4" | The article never gives the duty's article number ("article 4" and "art. 4": 0 hits in the file). It cites article 3 for the definition of AI literacy |
| §1, §2, §3, §6 | nama2026agentic read as an "arXiv preprint" | The file's own Publication note says "This arXiv version is the author's accepted manuscript." (p. 8) |
| §3 `F1` row | Wang: group membership follows gender, age and education (p. 3881) | Holds. The lead should add that the article contradicts itself on whether the sample is more or less educated than the Dutch population (pp. 3873, 3882) |
| §7, schade row | The Cambridge page returned 404 | V-2 reports that the page later returned the abstract to its client. I did not fetch it |

## Closing note: the novelty claim

**The claim.** `facets/S1.md` §6 states it this way: "In the sources searched on 2 December 2026, I found no work
that sets episodes of literacy's distribution against AI's distribution, or against the AI-ethics remedies, error by
error, and none that tests the comparison on one firm's design." It adds that the result is "'not found in these
sources', not 'does not exist'".

**Judgement.** As worded in §6, the claim is no stronger than the logged search supports. A date, a list of
sources and the verb "found" bound it, and §6 lists the two blocked databases and the unsearched ones beside it.
The short form in my brief, "no work comparing literacy's and AI's distribution error by error", is stronger than
the search supports. Four things I opened show why.

1. **Kamperman and Graff 2026 compare by error.** They write that technological-literacy campaigns "repeat many
   of the conceptual errors of 19th- and early 20th-century print literacy campaigns, reiterating two harmful
   myths" (p. 36 by the page map of the earlier card kamperman2026ai; I confirmed the string in the saved text,
   whose sha256 matches that card). The §6 wording survives this passage for two reasons: the essay compares the
   myths of campaigns, not episodes of distribution, and it names two errors where the plan lists fourteen. A
   wording that drops "episodes" or "distribution" does not survive it. I read that passage and the earlier card
   and no more of the essay.
2. **Hoffman 2026 is a comparison of shortcomings, and no one has read it.** By its abstract it "addresses their
   similar social contexts, similar shortcomings and parallel lack of potential efficacy" (abstract, saved AERA
   programme page), where "their" refers to calls for AI literacy and for financial literacy. Its title adds
   digital literacy. Among the ten cards its form is the nearest to "error by error", and the run has read four
   sentences of it. Its analogue is financial literacy, not the history of reading and writing, so it does not
   contradict §6. It does bar any wording that says "literacy" without saying which literacy.
3. **The facet ran no OpenAlex or Semantic Scholar search.** Both returned HTTP 429 (`facets/S1.log.md` §2.1).
   The scout's twelve OpenAlex queries earlier the same day (`scout/SCOUT.log.md` §7) are the run's only OpenAlex
   coverage of the question.
4. **The searches that ran were title searches.** Crossref has no exact-phrase search, and the drafter read the
   top 20 titles of each of 20 queries, limited to 2019 and later (`facets/S1.log.md` §2). A work whose title does
   not name both the history of literacy and AI would not surface, and neither would an earlier work on computer
   or digital literacy. The ERIC, arXiv and DOAJ results are zero hits for joined phrases; they show that the
   phrase pairs are absent from those indexes, not that the argument is. No query was aimed at the claim's
   second clause, a test of the comparison on one firm's design. That clause rests on the first.

Two rows of the "Closest prior works" table in §6 need the corrections listed above (Proctor and Rish; Nama).
Neither correction brings a prior work nearer to the claim.

**What was not searched.**

- Blocked: OpenAlex search; Semantic Scholar search.
- Not searched (`facets/S1.log.md` §5): Google Scholar; Scopus; Web of Science; the ACM Digital Library's search;
  SSRN; PhilPapers; JSTOR; ProQuest dissertations; MLA International Bibliography; CompPile; the signed-in
  connectors (Consensus, Scholar Gateway).
- Not done, by my reading of the log: any citation search, forward or backward, from Graff, Brandt, Street, or
  Kamperman and Graff 2026; any full-text search of a scholarly database; any search in a language other than
  English; any Crossref search for works before 2019; any search of books and chapters beyond what Crossref
  indexes; any by-journal search outside Business & Society, Business Ethics Quarterly and the Journal of
  Business Ethics.
- Found and not opened (§6 and the log's §5): Chen 2026, "Toward Generative AI Literacy: Historical Perspectives
  on Media Literacy Education's Response to Media Technologies" (10.3102/2271305), which by its title is a
  historical comparison; Kamperman and Graff, "Contradictions without Dialectics"; Graff's 2022 chapter on
  financial literacy (10.1007/978-3-030-96981-3_11); Arastoopour Irgens and Burriss 2026; Tadimalla et al. 2025;
  Rapanta et al. 2025; Shapiro et al. 2026; Sano-Franchini 2025; MLA-CCCC working paper 3; Jamal Eddine et al.
  2026; Ma et al.; Robert and McCormack 2025; eight Journal of Business Ethics titles; harraca2023how (downloaded,
  unread); himmelreich2023against (not attempted).
- Read by the drafter and never verified: the MLA Task Force essay of 10 July 2026. §6 reports that it applies
  Brandt's sponsorship to named firms and ties the present campaign to earlier ones. It has no card, and neither
  V-2 nor I read it.
- Read on the abstract only: hoffman2026echoes and paljor2026preparing. Read in part: kalantzis2024literacy,
  oleart2026why, martin2022algorithmic, schade2023dark, wang2025artificial.

**What follows for the lead.** The claim can stand in the form §6 gives it. Any shorter statement of it needs
three things the search requires: the date and the sources searched; the terms that separate it from Kamperman
and Graff (episodes of distribution, and a comparison error by error across the whole set); and "found", not
"exists". Chen 2026 and the full Hoffman paper should be opened before the claim is made in print. I have written
no sentence for the paper.
