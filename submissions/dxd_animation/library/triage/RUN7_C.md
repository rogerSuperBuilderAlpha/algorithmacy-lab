# Triage, run 7, part C: F25

> **[Drafted by Claude (Opus subagent), 2026-12-04 10:10 EST; run `dxda-lib-2026-12e`, stage S2 triage, facet F25
> only.]** This note ranks candidates for cards. It holds no card prose and no manuscript prose. Every work below
> came back today as a record: a line of `search/F25.jsonl`, a Consensus row in `SEARCH_LOG.md` ("Run 7 …
> Consensus legs", rows F25 and F27), an `[R: id]` anchor in `FACETS_7_A.md`, F25, or a Crossref or arXiv API
> lookup I ran today. I list nothing from memory. "Abstract only" means I read the abstract in that record and
> nothing else. Words in quotation marks are the abstract's unless another locator follows them. Where Crossref
> carried no abstract I say "record only" and make no claim about the finding; the for/against column then rests on
> the title alone and is marked [unconfirmed]. What a construct does for or against the model is my reading of an
> abstract or title against PAPER_v3, and is marked so. I downloaded no PDF and passed no bot check. I checked each
> proposed key and each DOI against `~/iit-playground/dxd_animation_local/registry.tsv` and against `cards/`; none of
> the 14 keys in the two tables collides, and none is a key that `triage/RUN7_A.md` or `triage/RUN7_B.md` proposes. A
> work held at full_text depth in any lab library is a pointer and sits in the pointer list.

Run `dxda-lib-2026-12e` · date 2026-12-04 · stage S2 triage · drafted by Claude.

**Counts.** `search/F25.jsonl` holds 233 lines (Crossref 160, arXiv 73; no Semantic Scholar lines) from the eight
**Queries:** bullets in `FACETS_7_A.md`, F25. No line carries an abstract. Five lines already carry an
`in_registry` key (`sarterwoods1995`, `lee2004trust` twice, `endsleykiris1995`, `langer2024effective`). By title,
about 45 of the 233 are on topic. The rest are noise: sliding-mode control, phase-field systems, radio-signal
detection, KV-cache compression and technology-acceptance surveys that matched "effort expectancy". Of the facet's
named targets, the jsonl holds Sarter & Woods 1995, Endsley 1995, Endsley & Kiris 1995 and Lee & See 2004. The
others came from the `[R: id]` anchors in `FACETS_7_A.md` and from lookups I ran today: 31 Crossref DOI lookups,
2 Crossref bibliographic queries (Green & Swets; Macmillan & Creelman), 2 arXiv id lookups (8 ids) and 8 arXiv
searches for signal-detection studies of AI advice. The ranked table has 12 rows: 11 card, 1 card-if-room. The
upgrade table has 2 rows. The pointer list names 26 registry keys held at full_text and 6 held below it.

**Failures.**

- OpenAlex returned HTTP 429 on all 8 F25 queries (`SEARCH_LOG.md`, "F25 — API searches, 2026-12-04"). I did not
  use it for lookups, per the brief. **Known gap:** a rerun after 00:15 GMT on 2026-12-05 will add hits; this note
  does not wait for it. It is in "Open items" below.
- Semantic Scholar returned HTTP 429 on all 8 F25 queries (same log rows). The facet therefore rests on Crossref,
  arXiv and one Consensus query.
- Scholar Gateway returned `ACCESS_DENIED` on the F25 query (mode awareness and automation surprises; lead's log).
  Not retried.
- Crossref carries no abstract for 6 of the 14 rows in the two tables below (Sorkin & Woods, Stanislaw & Todorov,
  Wickens 2002, Norman 1986, Mosier et al. 1998, and the Green & Swets book, which has no Crossref record of its
  own). They are "record only". Three Consensus-row papers I kept in Reserve (Zijlstra & Payne 2025; Braun et al.
  2023; Qu et al. 2026) are record only too.
- Green & Swets 1966 has no Crossref work record. I list it on the strength of the Open Library anchor in
  `FACETS_7_A.md` ([R: OL5268329W]) and of three 1967–1969 reviews whose Crossref titles name the book, its
  authors, Wiley and 1966 (for example 10.1126/science.156.3775.632, Carterette 1967). I did not look up the Open
  Library record myself.
- Four of the eight arXiv searches returned nothing; the other four returned the same few ids (see "What the
  search says").
- I read no paper in full.

**Check run on this note.** The 31 Crossref DOIs and 8 arXiv ids resolved today. For each row I compared first
author, year and title with the record. I then compared every quoted fragment of 12 characters or more in the two
tables and the Reserve with the fetched records. The output is in "Open items" item 7.

The queries and anchors for this facet are in `FACETS_7_A.md`, F25. The query rows are in `SEARCH_LOG.md` under
"Run 7 (`dxda-lib-2026-12e`), Consensus legs", "Run 7, Consensus legs F27–F29" and "F25 — API searches,
2026-12-04".

## F25 Human factors foundations (m1, m3, p4, p5, c2)

Table 1 of PAPER_v3 rests each move on an HF construct: change detection (perception), the out-of-the-loop problem
(action) and mode awareness (cognition). P5a and P5b, and the study in §7.4, score supervision as signal-detection
sensitivity and bias: "error-free units yield false alarms, so detection is scored as sensitivity and bias, as Pak
et al. (2025) scored it" (PAPER_v3 §7.4). PAPER_v3 cites none of Sorkin & Woods, Stanislaw & Todorov, Green &
Swets, Wickens's multiple-resource or SEEV papers, Endsley 1995, Endsley & Kiris, Sarter & Woods 1995, Norman 1986,
Lee & See or Langer et al. (I searched PAPER_v3 for the author names; Wickens appears only as third author of
Mumaw et al. 2001). The column **does for / against the model** reads each row against the construct it would
source and the proposition it bears on. The ranking puts the SDT sources first, because the study's d′ and c rest
on them, then the recent SDT-on-AI-advice evidence, then the defining papers for Table 1's constructs, then
attention.

| rank | proposed key | full citation, as the record gives it | DOI or arXiv id | tags | what the abstract says it found | does for / against the model | OA status and copy route | rec |
|---|---|---|---|---|---|---|---|---|
| 1 | `sorkin1985systems` | Sorkin, R. D., & Woods, D. D. (1985). Systems with Human Monitors: A Signal Detection Analysis. *Human–Computer Interaction, 1*(1), 49–75. | 10.1207/s15327051hci0101_2 | p5, m1, c2 | Record only. | [unconfirmed] by title: the source for scoring a human who monitors an automated system as a detector, which is what P5 and §7.4 do. Whether it treats the aid's output as a second detector, and what it says limits the pair, is to be read. Not held anywhere. | T&F; paywalled [unconfirmed]; Bentley T&F proxy worked on 3 Dec (`BROWSER_LIST.md`, row `farmer2026artificial`) | card |
| 2 | `berger2026beyond` | Berger, J., Analytis, P. P., Satopää, V., & Kurvers, R. H. J. M. (2026). Beyond AI advice -- independent aggregation boosts human-AI accuracy. arXiv:2603.29866v2. | arXiv:2603.29866 (Consensus row gives 10.48550/arxiv.2603.29866) | p5, m5, c2 | Across "10 datasets from various domains, including medical diagnostics and misinformation discernment", a hybrid confirmation tree that keeps human and AI judgments independent beat the AI-as-advisor set-up in all datasets; read through signal detection theory, "people cannot discriminate well enough between correct and incorrect AI advice" (arXiv abstract). | **For P5's measure; mixed for P5b** (my reading). For: low discrimination between right and wrong advice is the bottleneck, so sensitivity, not reliance, is the outcome to score, as P5a–b do. Mixed: the fix that worked was procedural (an independent judgment before seeing the AI's), not a change of display. That resembles the action move (the person sets the keys first) more than any perception or cognition move, and it puts a high bar on P5b. The strongest SDT-on-AI-advice result found today. Abstract only. | OA, arXiv | card |
| 3 | `stanislaw1999calculation` | Stanislaw, H., & Todorov, N. (1999). Calculation of signal detection theory measures. *Behavior Research Methods, Instruments, & Computers, 31*(1), 137–149. | 10.3758/bf03207704 | p5 | Record only. | Neither for nor against: the methods source the §7.4 study needs to compute d′ and c from hits and false alarms. What it recommends for hit or false-alarm rates of 0 or 1 is to be read; that choice matters when errors sit in one unit in four. | Springer (Psychonomic); paywalled [unconfirmed]; Bentley likely [unconfirmed] | card |
| 4 | `sarter1995how` (designeth `sarterwoods1995`, abstract_only) | Sarter, N. B., & Woods, D. D. (1995). How in the World Did We Ever Get into That Mode? Mode Error and Awareness in Supervisory Control. *Human Factors, 37*(1), 5–19. | 10.1518/001872095779049516 | m3, p4, c2 | The supervisor must "track which mode the automation is in and what it is doing"; "When designers proliferate modes without supporting these new cognitive demands, new mode-related error forms and failure paths can result." Evidence from studies of "pilot-automation interaction in commercial glass cockpit aircraft" (abstract). | **For** m3 and P4 (my reading): the defining source for Table 1's third construct, and it locates the error in modes multiplied without support, which is what the bounded update and the staged cue address. Scope limit: trained pilots in glass cockpits, not lay users of an AI intermediary. Abstract only. A dxda card also lifts the designeth holding above abstract depth. | SAGE; paywalled [unconfirmed]; Bentley SAGE proxy worked on 3 Dec (`BROWSER_LIST.md`, rows `perry2020investigating`, `pattabhiramaiah2026agentic`) | card |
| 5 | `endsley1995out` (designeth `endsleykiris1995`, abstract_only) | Endsley, M. R., & Kiris, E. O. (1995). The Out-of-the-Loop Performance Problem and Level of Control in Automation. *Human Factors, 37*(2), 381–394. | 10.1518/001872095779064555 | m1, p5, c2 | "low SA corresponded with out-of-the-loop performance decrements in decision time following a failure of the expert system"; "Level of operator control in interacting with automation is a major factor in moderating this loss of SA"; "the shift from active to passive processing was most likely responsible for decreased SA under automated conditions" (abstract). | **For** the action move (my reading; tag m2 is not in the facet's claim set, so I have not used it): loss of awareness came from passive processing, and the level of control moderated it, which is the warrant for the person setting the keys. The outcome is decision time after a failure, not detection of a planted error, so it does not test P5 directly. Abstract only. | SAGE; paywalled [unconfirmed]; Bentley SAGE proxy (as row 4) | card |
| 6 | `marusich2026human` | Marusich, L. R., Kozuch Dhooghe, M. G., Bakdash, J. Z., & Kantarcioglu, M. (2026). Human Decision-Making with Persuasive and Narrative LLM Explanations. arXiv:2605.23867v1. | arXiv:2605.23867 | p5, m5, p0 | Persuasiveness of LLM narrative explanations "did not meaningfully impact decision accuracy over a simple AI prediction alone"; narratives "increased reliance on AI, but both when the AI prediction was correct and incorrect"; exploratory analyses suggest more persuasive narratives "may have had a detrimental effect on decision response times and the ability to discriminate between a correct and incorrect AI prediction" (arXiv abstract). | **For P5a** (my reading): reliance rose without a gain in discrimination, the dissociation P5a predicts. Two caveats: the treatment is explanation content and persuasiveness, closer to P0's content selection than to manner; and the discrimination result is exploratory. Found by an arXiv search today, not by the facet's queries. Abstract only. | OA, arXiv | card |
| 7 | `benk2026same` | Benk, M., & Miller, T. (2026). Same Performance, Hidden Bias: Evaluating Hypothesis- and Recommendation-Driven AI. arXiv:2603.15824v1. | arXiv:2603.15824 (Consensus row gives 10.48550/arxiv.2603.15824) | p5, m5, p3 | Web experiment, N = 290: "even when performance remains identical, recommendation-driven designs lower participants' thresholds for sufficient evidence", introducing what the authors call a hidden bias and "resulting in a shifted distribution of errors"; "experts are just as susceptible" (arXiv abstract). | **For** scoring bias as well as sensitivity (my reading): design moved the criterion with performance unchanged, which an accuracy or reliance score would miss. That is why P5a lists both. It also bears on the action move: hypothesis-driven designs, where the person forms the judgment, kept the evidence standard. Abstract only. | OA, arXiv | card |
| 8 | `endsley1995toward` | Endsley, M. R. (1995). Toward a Theory of Situation Awareness in Dynamic Systems. *Human Factors, 37*(1), 32–64. | 10.1518/001872095779049543 | c2, m1, m3 | A "theoretical model of situation awareness"; "attention and working memory are presented as critical factors limiting operators from acquiring and interpreting information"; "mental models and goal-directed behavior are hypothesized as important mechanisms for overcoming these limits"; it introduces "a taxonomy of errors in situation awareness" (abstract). | **For** c2 (the user's limits are cognitive) and as the parent construct of Table 1's out-of-the-loop column (my reading). It sources the levels of SA that `endsley2017from` and Endsley & Kiris assume. Not held anywhere (`RUN7_S0.md` row F25). Abstract only. Crossref also returns two 2017 Routledge reprints (10.4324/9781315087924-3; 10.4324/9781315092898-13); cite the 1995 article. | SAGE; paywalled [unconfirmed]; Bentley SAGE proxy (as row 4) | card |
| 9 | `wickens2003attentional` | Wickens, C. D., Goh, J., Helleberg, J., Horrey, W. J., & Talleur, D. A. (2003). Attentional Models of Multitask Pilot Performance Using Advanced Display Technology. *Human Factors, 45*(3), 360–380. | 10.1518/hfes.45.3.360.27250 | m1, p0, c2 | Visual scanning "was fit by an expected value model of selective attention", which "accounted for 94% of the variance in the scanning data and 90% of the variance in a second validation experiment"; visual presentation had "a modest cost" over auditory, and redundancy gave "no benefit" (abstract). | **Mixed** (my reading). For: a model in which where people look follows expectancy and value, so display placement is not neutral. Against the paper's use of salience: the abstract credits an expected-value model, not salience alone, which fits PAPER_v3 §3.4's own limit that "A moving display can draw a look; that it holds the viewer needs other evidence." Whether this is the paper that names SEEV is to be checked; the jsonl's later SEEV records (10.17077/drivingassessment.1509; 10.1037/e578462012-003) cite the model by name. Abstract only. | SAGE; paywalled [unconfirmed]; Bentley SAGE proxy (as row 4) | card |
| 10 | `wickens2002multiple` | Wickens, C. D. (2002). Multiple resources and performance prediction. *Theoretical Issues in Ergonomics Science, 3*(2), 159–177. | 10.1080/14639220210123806 | c2, m1 | Record only. Wickens (2008), 10.1518/001872008x288394 (Reserve), says in its abstract that the 4-D model is useful "as a means of predicting multitask workload overload" and that its main application is "to recommend design changes when conditions of multitask resource overload exist". | [unconfirmed] until read. Bears on whether reading a streamed reply while checking it overloads one resource, which would back the staging move's "one idea at a time" (my reading, by title and the 2008 abstract). Lower than row 9 because no proposition turns on it. | T&F; paywalled [unconfirmed]; Bentley T&F proxy (as row 1) | card |
| 11 | `green1966signal` | Green, D. M., & Swets, J. A. (1966). *Signal Detection Theory and Psychophysics*. Wiley. (No Crossref work record; author, title, publisher and year from the Crossref title of Carterette's 1967 review, 10.1126/science.156.3775.632, and from [R: OL5268329W] in `FACETS_7_A.md`.) | none; OL5268329W | p5 | Record only (review titles and an Open Library work id). | Neither for nor against: the theory source for sensitivity and bias. A book card would cite the theory, not a calculation. Hautus, Macmillan & Creelman (2021), *Detection Theory: A User's Guide* (3rd ed., Routledge), 10.4324/9781003203636 (Reserve), has a Crossref record and chapters, and may serve the study better as a methods source. Lead's call. | Book; library copy or ILL [unconfirmed]; not on Bentley's e-shelf [unconfirmed] | card |
| 12 | `peters2025interacting` | Peters, T. M., & Scharlau, I. (2025). Interacting with fallible AI: is distrust helpful when receiving AI misclassifications? *Frontiers in Psychology, 16*. | 10.3389/fpsyg.2025.1574809 | p4, p5, m1 | An instruction "to remain skeptical and to review each piece of advice" did "not improve but rather worsens the participants' performance"; trust fell and distrust rose after advice quality declined, "with no difference between the two instructions"; a "Bayesian Signal Detection Theory analysis" assesses "appropriate reliance" (abstract). | **Against** notices that ask for vigilance (my reading), and so for Hunt's (2026a) prediction of no gain from passive notices (PAPER_v3 P4a). Experiencing the decline moved trust; being told to doubt did not. That matches the Parasuraman & Manzey point PAPER_v3 §7.1 already draws. Its Bayesian SDT procedure is a second methods option for §7.4. Vicente & Matute (2026, Reserve) found the opposite for a framed warning; the two should be read together. Abstract only. | OA, CC BY 4.0 (Crossref licence field) | card if room |

Key notes: row 4's and row 5's dxda keys follow this library's pattern (first author, year, first content word);
the designeth keys differ. Row 5 takes "out" because the title opens "The Out-of-the-Loop". Row 8 and row 5 share
first author and year, so the keys differ only in the title word.

### Upgrades (held in a lab library at metadata or abstract depth)

| rank | proposed key | full citation, as the record gives it | DOI | tags | what the abstract says | does for / against the model | held now, and copy route | rec |
|---|---|---|---|---|---|---|---|---|
| U1 | `norman1986cognitive` (existing dxda key) | Norman, D. A. (1986). Cognitive Engineering. In *User Centered System Design* (pp. 31–62). CRC Press. (Crossref names no editors; a second CRC record, 10.1201/b15703-3, has the same title and pages.) | 10.1201/9780367807320-3 | c2, m1, m3 | Record only (both Crossref records). | [unconfirmed] until read. `FACETS_7_A.md` reads the gulfs of execution and evaluation as what the action and perception moves restate; that is S1's reading and not yet checked against the chapter. | dxda, metadata (card `cards/norman1986cognitive.md`); T&F/CRC ebook; Bentley e-book coverage [unconfirmed] | upgrade |
| U2 | `mosier1998automation` (designeth `mosier1998`) | Mosier, K. L., Skitka, L. J., Heers, S., & Burdick, M. (1998). Automation Bias: Decision Making and Performance in High-Tech Cockpits. *The International Journal of Aviation Psychology, 8*(1), 47–63. (Crossref gives the given names Kathleen L., Linda J., Susan and Mark.) | 10.1207/s15327108ijap0801_3 | p5, c2 | Record only. | [unconfirmed]. The aviation source for automation bias, which PAPER_v3 names as a keyword but sources only through Parasuraman & Manzey (2010). `skitka1999` (designeth, full_text) is a pointer and may make this card unnecessary. | designeth, abstract_only (Crossref holds no abstract, so that depth came from elsewhere); T&F; Bentley T&F proxy (as row 1) | upgrade (lower; skip if `skitka1999` suffices) |

**Reserve (not ranked; record only unless stated).** *SDT and AI advice.* Bartlett & McCarley (2017),
"Benchmarking Aided Decision Making in a Signal Detection Task", *Human Factors 59*(6), 881–900,
10.1177/0018720817700258: "Automation-aided sensitivity hewed closest to the predictions of the two least efficient
collaborative models, well short of statistically ideal levels" (abstract); a strong benchmark for aided d′, held
in part through the same lab's `bartlett2018no` (dxda, full_text). Vicente & Matute (2026), *Cognitive Research:
Principles and Implications 11*, 10.1186/s41235-026-00726-w (OA, CC BY): "emphasising the risk of AI errors, more
than its accuracy, reduced people's tendency to follow incorrect AI suggestions" (abstract), but aided participants
"still made more errors than participants who completed the classification task without any assistance" (abstract);
read with row 12. Zijlstra & Payne (2025), *Behaviour & Information Technology 44*(18), 10.1080/0144929x.2025.2478277
(OA, CC BY), and Braun, Greve, Brendel & Kolbe (2023), "Humans Supervising Artificial Intelligence – Investigation of
Designs to Optimize Error Detection", *Journal of Decision Systems 33*(4), 10.1080/12460125.2023.2260518: both Consensus
F25 hits, record only. Langer, Baum & Schlicker's 2023 PsyArXiv preprint, 10.31234/osf.io/ke256, is an earlier version
of the held `langer2024effective`. Schemmer et al. (2022), arXiv:2204.06916, proposes appropriate reliance as "a
two-dimensional construct that measures the ability to discriminate advice quality and behave accordingly" (arXiv
abstract); the held `schemmer2023appropriate` likely supersedes it [unconfirmed]. Zhou (2026), 10.1177/01466216261471171,
applies SDT to LLM essay scorers, not to people judging AI. Dugan et al. (2022), arXiv:2212.12672, human detection of
the boundary where text turns machine-generated: "annotators often struggle at this task" (arXiv abstract); bears on
F23 more than here. Parasuraman & Masalonis (2000), 10.1177/154193120004401303, SDT and fuzzy SDT for alerting
systems. Detection-theory methods: Hautus, Macmillan & Creelman (2021), *Detection Theory: A User's Guide* (3rd ed.),
Routledge, 10.4324/9781003203636 (see row 11). *Mode awareness.* Sarter & Woods (1997), "Team Play with a Powerful and
Independent Agent: Operational Experiences and Automation Surprises on the Airbus A-320", *Human Factors 39*(4),
553–569, 10.1518/001872097778667997: defines mode awareness as "the current and future status and behavior of the
automation" and automation surprises as when "the automation takes an unexpected action or fails to behave as
anticipated" (abstract). It is the closest record today to the "automation surprises" target; the cognition move's
"surprise gag" held back in Table 1 rests on this idea, so the lead may promote it over row 10. Sarter & Woods
(1992), 10.1177/154193129203600108, the HFS proceedings precursor of row 4, mentions "surprises created by
“uncommanded” mode changes" (abstract). *Attention.* Wickens (2008), "Multiple Resources and Mental Workload", *Human
Factors 50*(3), 449–455, 10.1518/001872008x288394 (abstract quoted in row 10). *Trust and reliance.* Qu, Zhang,
Liu & Zhou (2026), "State of science: Trust calibration and appropriate reliance in human-automation interaction",
*Ergonomics*, 10.1080/00140139.2026.2767601, record only; a current review that would update Lee & See for P4c.
Raees & Papangelis (2026), CHI EA 10.1145/3772363.3798835, and its arXiv version 2604.23896, a review of appropriate
reliance measures. *Mental-model updating (Consensus F27 row).* Li & Steyvers (2026), arXiv:2603.22634: over 50
trials participants learned to recalibrate AI confidence signals, but in a "reverse confidence" mapping "a
substantial proportion of participants struggled to override initial inductive biases" (arXiv abstract); this is the
F27 result closest to P4c, since a change that reverses an earlier rule was the hardest to learn. Kahr, Rooks,
Willemsen & Snijders (2024), *ACM TiiS 14*(4), 10.1145/3686164 (OA, CC BY): "reliance does not decline over the
trial sequence" and prior trust predicts later trust (abstract). Biswas, Erlei & Gadiraju (2026), CHI,
10.1145/3772318.3790775, record only in Crossref; the Consensus row summarises it as "conservative updating, beliefs
carry across tasks" (lead's summary, not an abstract). F27 is not this facet's; these are for whoever triages it.

**Pointers (already in the registry at full_text).** Trust and reliance: `lee2004trust` (dxdfound, full_text;
dxdanimator copy partial), `leesee2004` (designeth), `schemmer2023appropriate` (dxdfound), `bo2025to` (dxda),
`steyvers2025large` (dxdfound). Automation types, complacency and bias: `parasuraman2000types` (dxdfound),
`parasuraman2000` (designeth), `parasuraman2010complacency` (dxda, dxdfound, monograph), `parasuramanmanzey2010`
(designeth), `skitka1999` (designeth), `onnasch2014human` (dxdfound), `bainbridge1983ironies` (dxdfound, monograph),
`simkute2024ironies` (dxdfound), `klein2004ten` (dxdfound), `norman1990` (designeth; "the problem with automation",
10.1098/rstb.1990.0101). Situation awareness and monitoring: `endsley2017from` (dxda), `smith1995situation`
(dxdfound), `stanton2006distributed` (dxda), `metzger2001role` (dxdfound), `mumaw2001analysis` (dxda; no DOI in the
registry). Signal detection: `langer2024effective` (dxdfound), `bartlett2018no` (dxda), `pak2024polite` (dxda;
cited as Pak et al. 2025). Change detection: `riggs2016development` (dxda). Interface theory:
`vicente1992ecological` (dxdfound), `hutchins1985direct` (dxdfound). Held below full text and not ranked:
`parasuraman1997humans` (monograph, abstract) and `parasuramanriley1997` (designeth, abstract_only), `dzindolet2003`
and `hoffbashir2015` (designeth, abstract_only), `norman1988psychology` (dxdfound, partial), `mumaw2020analysis`
(dxdfound, partial).

**What the search says.** The defining HF papers are all real, all in *Human Factors* or *HCI*, and none is cited
in PAPER_v3. Sarter & Woods (1995) and Endsley & Kiris (1995) support the cognition and action moves, with the scope
limit that both studied trained operators. On SDT, three of the four recent studies with abstracts point the same
way: people discriminate poorly between right and wrong AI advice (Berger et al.), persuasive narratives raise
reliance whether the AI is right or wrong (Marusich et al., exploratory on discrimination), and design can shift
the criterion while leaving accuracy unchanged (Benk & Miller). That supports P5a and the choice to score both d′
and c. It also raises the bar for P5b: the one intervention that improved accuracy (Berger et al.) changed the
procedure, not the display. On notices, the records split: an instruction to stay sceptical hurt (Peters &
Scharlau), while a warning framed as risk of error helped (Vicente & Matute). No record seen today scores human
detection of errors in streamed or staged LLM text as sensitivity and bias, beyond the held `pak2024polite`. Every
judgement here rests on abstracts or titles.

## Open items for the lead

1. **OpenAlex and Semantic Scholar rerun.** All 8 F25 queries lack OpenAlex and Semantic Scholar results. Rerun
   after 00:15 GMT on 2026-12-05: the 8 `**Queries:**` bullets in `FACETS_7_A.md`, F25. The rerun should also fetch
   abstracts for the record-only rows (OpenAlex inverted index), above all rows 1, 3 and 10, and run the last two
   queries again, since signal-detection studies of LLM error detection are where Crossref and arXiv found least.
2. **P5b's bar.** Berger et al. (row 2) attribute poor aided performance to poor discrimination and fix it by
   procedure, not display. Marusich et al. (row 6) and Benk & Miller (row 7) support P5a. PAPER_v3 cites none of
   the three. I have not edited the paper.
3. **Notices, two directions.** Peters & Scharlau (row 12) and Vicente & Matute (Reserve) disagree on whether
   telling people about AI error helps. Both bear on P4a and on the label in P2a. Promote Vicente & Matute if row 12
   is carded, so both sides are held.
4. **SDT source choice.** Green & Swets (row 11) has no Crossref record and is a 1966 book. Hautus, Macmillan &
   Creelman (2021) has one. Stanislaw & Todorov (row 3) is needed either way for the calculation. Lead's call on
   whether to card both books.
5. **Sarter & Woods 1997.** It is the closest record to the "automation surprises" target and has an abstract. It
   sits in Reserve only because of the 12-row cap. It could replace row 10.
6. **Git.** The repository's `CLAUDE.md` asks every session to branch, commit and push. The lead's ruling D2 says to
   commit nothing for this run. I followed D2, and nothing here is committed.
7. **Quote check.** I took the 54 quoted strings in the F25 section (52 of 12 characters or more; line breaks
   joined) and searched for each, after normalising quotation marks, dashes and case, in the 31 Crossref JSON
   records and two arXiv Atom responses fetched today, `PAPER_v3.md`, `registry.tsv`, `SEARCH_LOG.md`,
   `BROWSER_LIST.md` and `FACETS_7_A.md`. All 52 matched on the final pass. Two earlier passes reported false misses:
   my checker's tag-stripping deleted PAPER_v3 text between a stray `<` and `>`, and short quotes threw off the
   pairing. I fixed the checker, not the note. Before the final pass I rewrote row 7's quotation, because the
   abstract's inner quotation marks around "hidden bias" made it ambiguous. The check shows that each quotation is
   in a record. It does not show that an abstract is a fair account of its paper.
8. **Not done.** No full text read, no PDF fetched, no card written. The Open Library record for Green & Swets was
   not looked up by me. The registry depth of `mosier1998` ("abstract_only") was not traced to its source. The
   SEEV naming question in row 9 is open.
