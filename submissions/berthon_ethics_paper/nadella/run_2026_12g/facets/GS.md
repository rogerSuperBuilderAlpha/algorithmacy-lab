# GS facet report: scholarship and novelty (run_2026_12g)

Agent-drafted. The author has not reviewed it and none of the text is his.

Drafter GS (Opus 5.5), 3 Dec 2026. Log: `GS.log.md`. Downloads: `~/iit-playground/berthon_ethics_local/run_2026_12g/GS/`.

## 1. Counts by read status

| Basis | n | Cards |
|---|---|---|
| full-text | 6 | mla2026ai, quigley2021naming, oleart2026how, lang2026ai, iapqb2026proving, lee2026google |
| partial-text | 1 | ahern2026directors |
| abstract (abstract, publisher description or first-page preview) | 4 | nama2026from, himmelreich2023against, acostanavas2026ethics, hao2025empire |
| secondary | 1 | bender2025ai |
| **Total** | **12** | all 12 CARD rows carded; no RESERVE row used |

All 12 sha256 values and tag lists pass, and every quotation of 25 characters or more is found in the saved text by the `precheck.py` functions (run from /tmp; log, last line). Abstract and secondary cards carry no quotation.

## 2. Entries

| Citekey | Record verified by | Read | Tags | Bearing |
|---|---|---|---|---|
| mla2026ai | publisher page (date, byline) | full | novelty; F1; E9; E12; E13; programme | narrows (novelty); supports E9, E12, E13, F1 |
| quigley2021naming | Crossref | full | E12; E6; F1 | supports |
| oleart2026how | Crossref | full (refs searched) | novelty; law; F3; F4; E9 | supports F3, F4, E9; narrows novelty slightly beyond oleart2026why |
| lang2026ai | publisher PDF p. 1 (no DOI) | full | programme; F2; F4; E4; E5 | narrows E4; supports F2, F4, E5 |
| iapqb2026proving | publisher page (no DOI; Zenodo DOI not resolved) | full | law; F5; E14; E8 | supports F5, E14; interested source |
| lee2026google | Crossref | full (refs not read) | programme; voice; F2; E9; diffusion | supports E9; narrows F2; interested source |
| ahern2026directors | Crossref | partial (pp. 1-3, 11-12, 16-18, 20-21) | law; F3; F4; E12 | supports F3; shows F4/E12 in its own remedy |
| nama2026from | Crossref; OpenAlex closed | abstract | novelty; F2; F4; correction | narrows (novelty, correction) |
| himmelreich2023against | Crossref; OpenAlex closed | abstract | counter; F3 | contests a participatory reading of the duties |
| acostanavas2026ethics | Crossref; Cambridge page | abstract basis (p. 179 image) | novelty | none; BEQ positioning only |
| hao2025empire | publisher page | abstract basis (publisher description) | E7; E9; F3 | supports, at blurb level |
| bender2025ai | Open Library; publisher page 403 | secondary (UW news page) | E13; F5 | supports, at one-sentence level |

## 3. Novelty: how far each GS card already makes the paper's argument

The paper's claim (ARGUMENT_AND_OUTLINE.md "Novelty"; DRAFT_v4 L90-101): the resemblance between AI literacy and print literacy is in print, but no work tests the comparison error by error against the dated words and programmes of named voices, scoring what each gives the person on the receiving end.

| Card | Already does | Does not do |
|---|---|---|
| mla2026ai | Names firms (Oracle, Google, Intel, Apple, Alpha School, Magic School) and a dated federal programme (EO April 2025, DoL Feb 2026, pledge March 2026) as Brandt-style sponsors who "regulate, suppress, or withhold literacy—and gain advantage by it" (P6); places the campaign in a line of literacy campaigns back to 1955 (P2, P11); names unequal access by price (P7), consumer training (P9), remediation blame (P11) | No error-by-error test; American twentieth-century history only; no medium, record or recourse; subjects are learners, teachers, officials; no word for people an automated system acts on (searched); remedy is the learner's critical literacy (P9) |
| nama2026from | On its abstract: user literacy cannot carry agentic risk; "system design must compensate" rather than burden users. Moves part of the remedy onto the artifact and builder | No history; subject is the user as principal; body unread |
| oleart2026how | EU law puts responsibility for AI on individuals via AI literacy while firms co-write the rules (pp. 8, 14, 18) | No literacy history; no account of what the affected person gets; on literacy it defers to oleart2026why (p. 14) |
| lang2026ai, lee2026google, iapqb2026proving, ahern2026directors | Evidence for parts of the argument (what firm academies teach; firm in the sponsor's seat; art. 4 as a training record; employees without enforcement rights) | None makes the comparison |
| himmelreich2023against | A counter-case to participatory remedies | Not about literacy or competence |
| quigley2021naming, hao2025empire, bender2025ai, acostanavas2026ethics | - | Not prior work for the comparison |

Two cards narrow the paper's novelty claim and should be named next to Kamperman and Graff, Proctor and Rish, Girdharry, Lund and Teel, Oleart and Flores Moleón, and Nama 2026a: **mla2026ai** (named firms and a dated state programme read as interested literacy sponsors) and **nama2026from** (design must compensate for user literacy, on the abstract). The narrow claim in ARGUMENT_AND_OUTLINE ("error by error ... scoring the five goods") still stands against all twelve cards. The broader wording in STRUCTURE.md L103, that mapping errors onto AI-ethics remedies was found "in no prior work", is weakened by nama2026from's abstract, which already derives a design remedy from the failure of user literacy (abstract only; body unread).

## 4. What each section in scope can rest on

| Section | Can rest on (read depth) | Note |
|---|---|---|
| Intro / novelty paragraph | mla2026ai (full), nama2026from (abstract), oleart2026how (full) | mla2026ai should be added to the prior-work list; nama2026from only as "abstract" |
| F1 who gets in | mla2026ai P7 (full); quigley2021naming p. 42-45 ladder of resources (full) | |
| F2 / E4 / E5 competence given | lang2026ai pp. 6-9 (full); lee2026google pp. 2287-2293 (full) | both narrow E4: firm academies teach agent supervision (lang D7) and concepts and making (lee) |
| F3 medium, record | ahern2026directors p. 16 (partial); oleart2026how pp. 8, 18 (full); hao2025empire (blurb only) | |
| F4 burden / E12 blame | quigley2021naming pp. 42-44 (full); mla2026ai P11 (full); ahern2026directors p. 21 (partial); oleart2026how p. 14 (full) | Quigley's historical quotations are all second-hand (Pole via Verner; Coolidge via Quigley 1997) |
| E6 docility | quigley2021naming p. 43 (Pole, second-hand) | |
| E9 capture by intermediaries | lee2026google p. 2290 (full; interested source); mla2026ai P6 (full); oleart2026how (full) | |
| E13 oversold promise | mla2026ai P10 (full); bender2025ai (secondary, one sentence) | Bender: UNSUPPORTED beyond its existence and its framing |
| E14 / F5 mismeasured progress | iapqb2026proving §§2-3.4 (full; interested, grey) | quote the Commission Q&A via europeancommission2026ai, not via IAPQB |
| law | iapqb2026proving; oleart2026how p. 14 (recital 20); ahern2026directors pp. 16-18 | |
| counter | himmelreich2023against (abstract only) | the objection lands only on a participatory reading of the duties |

## 5. Claims the sources contradict, and Gemini checks

**Draft and plan claims touched**

- DRAFT_v4 L98-100 and ARGUMENT_AND_OUTLINE "Novelty": the prior-work list omits mla2026ai, which comes nearest of any card in this facet to "named firms and states as interested distributors of AI literacy". The narrow claim survives; the list should grow (author's call).
- STRUCTURE.md L103, "which the gap check found in no prior work": narrowed by nama2026from (abstract: design must compensate for baseline user literacy). Abstract only.
- DRAFT_v4 L517-519: Coolidge's "ignorance is the most fruitful source of poverty, vice, and crime" holds at Quigley 2021 p. 44, but Quigley quotes it from Quigley 1997, p. 92. The draft presents it as Quigley quoting Coolidge; it is a quotation at second hand. Pole at L367 likewise (Quigley p. 43 quoting Pole via Verner 1967, p. 19). Both pages hold.
- oleart2026how p. 14 quotes recital 20 of the AI Act naming "affected persons" among those AI literacy should equip. If `eu2024aiact` confirms the recital, any draft sentence saying EU AI-literacy law ignores the person acted on needs narrowing (the art. 4 duty itself covers staff, per iapqb2026proving §2 and europeancommission2026ai).

**GEMINI checks (GEMINI_CHECK.md §4, GS line, and the Gemini text on GS sources)**

| # | Gemini claims | Verdict | Locator |
|---|---|---|---|
| 1 | MLA essay is limited to learners, educators and active users and omits non-users acted on by automated systems (A.2) | **holds** | mla2026ai: subjects P3-P11, Q1-Q6; "affected", "record", "recourse", "contest", "automat" absent from page text; "decision" once (P12, "Key decision-makers") |
| 2 | MLA: Oracle, Google, Intel, Apple signatories; Alpha School $4,500; Magic School; *Why Johnny Can't Read* (1955) | **holds** | P6, P7, P8, P11 |
| 3 | MLA "Remediation Narratives" designed to "'fix' individuals who have fallen behind" (Part A) | **holds** | P11 |
| 4 | Same, worded "'fixing' individuals who have fallen behind" (Part B) | **fails** (wording) | P11 reads "fix" |
| 5 | Lund & Teel abstract: "enforce a 'consumer' orientation toward AI rather than fostering genuine epistemic agency" | **holds** | existing card lund2026powerknowledge, Key facts 1 (p. 1, abstract) |
| 6 | Nama 2026b is AI and Ethics 6(3): 299; author at Amazon General Intelligence | **holds** | nama2026from record; article page, Authors and Affiliations |
| 7 | Nama: debt "paid by the users, patients, consumers, and citizens the agents act upon" | **fails** for 2026b (not in its abstract); for 2026a already ruled a misquote in GEMINI_CHECK §2 | nama2026from landing.txt (searched "patients", "citizens") |
| 8 | Oleart & Flores Moleón 2026b p. 14: "Rather than relying on a more structural approach that situates Big Tech companies liable... the notion of 'AI literacy'..." | **holds** (the source sentence is itself incomplete) | oleart2026how p. 14 |
| 9 | ISCAP 6753 tiers are "User, Professional, Builder" | **fails** (label) | lang2026ai pp. 2, 5, 10: Fundamentals, Professional, Builder; Fundamentals covers "the skills expected of an AI user" (p. 2) |
| 10 | ISCAP: academies reach only Beginner in Social Impact Understanding and Legal and Regulatory Knowledge; mapped to Hackl, Mueller and Sailer 2026 | **holds** | lang2026ai p. 7; p. 5 |
| 11 | Gemini's reference gives the ISCAP paper's author as "ISCAP" (Part B references) | **fails** | lang2026ai p. 1: Lang, SaCouto, Etim, Asare, Sharp |
| 12 | IAPQB 34: "zero enforcement decisions under EU AI Act Article 4 as of November 2026" | **half** | iapqb2026proving §6: "No enforcement decision under Article 4 was found in the sources opened": a search result, not a count |
| 13 | IAPQB 34: Dutch AP call for input, 33% of respondents did not monitor AI literacy | **holds** | iapqb2026proving §3.2 (22% yes, 45% somewhat, 33% not; April 2025) |
| 14 | IAPQB 15: 517,477 enrolled in SOAR by 6 August 2026; trailing 100,664 unlabelled | **holds** on 517,477; the 100,664 is labelled "certified" on the page | iapqb2026indias page (RESERVE, not carded), "In one minute" and §3: "5,17,477 learners had enrolled and 1,00,664 had been certified by 6 August 2026" |
| 15 | Himmelreich abstract: AI should be democratized by increasing the democratic quality of the administrative and executive elements; participation redundant or weakly grounded | **holds** | himmelreich2023against, abstract |
| 16 | Hao 2025 rests on 300 interviews; Kenyan and Venezuelan data workers; Global South freshwater | **not found in pages read** for "300 interviews" and "Venezuelan"; Kenyan data workers **holds**; water is "Chilean water activists" on the page | hao2025empire, publisher description |
| 17 | Bender & Hanna expose AI hype as a mask for power | **holds** at the level of the UW description | bender2025ai, UW news page |
| 18 | "No Quigley 2021 exists" (A.3-9) | **fails** (already in GEMINI_CHECK §1) | quigley2021naming record and pp. 41-46 |
| 19 | Quigley 1997 p. 5 "lazy loafers"; Graff 2011 p. 24 "illiteracy is stigma" | **not found in pages read** (not in Quigley 2021; the cited works were not opened) | quigley2021naming searched "loafer", "stigma" |
| 20 | Ahern: board duties and "AI-washing" | **holds** | ahern2026directors pp. 3, 11-12 |

**Tally:** holds 12 (1, 2, 3, 5, 6, 8, 10, 13, 14, 15, 17, 20); fails 5 (4, 7, 9, 11, 18); half 1 (12); not found in pages read 2 (16 in part, 19). Item 16 is split: one part holds, two parts not found.

**Martin 2019 (DROP row):** already carded as `martin2019ethical` (literature/cards/berthon_ethics_course), partial-text pp. 835-836 and 844-846: firms accountable for designing the role individuals may take in an algorithmic decision (p. 835), the designer accountable where the algorithm precludes individuals taking responsibility (p. 835), design scripts users' reasonable expectations (p. 844), and the caution that tools letting users revisit the algorithm shift responsibility toward them (p. 845). Its "users" are the deploying decision-makers, not the people decided about (card note, p. 844).

## 6. Gaps and blocks (where a library user would find each)

| Item | Block | Where to find |
|---|---|---|
| nama2026from full text | subscription (Springer) | *AI and Ethics* 6(3), article 299 (2026), DOI 10.1007/s43681-026-01167-3; a library with Springer journal access |
| himmelreich2023against full text | subscription (Springer) | *AI & Society* 38(4): 1333-1346, DOI 10.1007/s00146-021-01357-z |
| acostanavas2026ethics pp. 180-183 | subscription (Cambridge) | *Business Ethics Quarterly* 36(1): 179-183, DOI 10.1017/beq.2026.10108 |
| hao2025empire | book not opened (no open copy sought) | Penguin Press 2025, ISBN 9780593657522; any public or academic library |
| bender2025ai | publisher page 403; MedieKultur review 404 on three routes | Harper 2025, ISBN 9780063418561; reviews in *Science* (10.1126/science.adw3900), *IEEE Technology and Society Magazine* (10.1109/mts.2025.3590885), *MedieKultur* (10.7146/mk.v42i80.166087) |
| ahern2026directors pp. 4-10, 13-15 | not read (budget), open access | Cambridge Forum on AI: Law and Governance 2, e7 (saved PDF) |
| iapqb2026proving primary pages | not opened | AP call for input (2025) and Commission repository: the report's refs [4], [5], [7], [19] |
| Semantic Scholar search | 429, not retried | - |

Unused RESERVE rows: iapqb2026indias (fetched only for the Gemini check), hu2026generative, li2025closer, nobel2026untangling, hemmerich2025intergenerational, hoeksema2024digital, kroehl2026trust, lovett2010general, dehart2025reimagining, pfeifer2023algorithmic, lics2026editors.
