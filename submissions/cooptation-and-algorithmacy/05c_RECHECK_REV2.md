# 05c Recheck of REV2: cooptation-and-algorithmacy

- Manuscript: `04_MANUSCRIPT_REV2.md`
- SHA-256 before and after: `6bc036e20b031b66059edf43dc27c3b1248841db102e11f0971c30d2789060cc`
- Compared with `04_MANUSCRIPT_REV1.md` (`c921b138430044e8c79f1b2dda8e86db5dc86598055c520fe9c1665d9c42cf17`, unchanged)
- Mode: essay. Effort: full. Checked December 26, 2026 (ET). Line numbers refer to REV2.

## 1. Verdict

**ACCEPT (PASS)**

| Severity | Count |
|---|---:|
| CRITICAL | 0 |
| MAJOR | 0 |
| MINOR | 5 (4 content, 1 style; hygiene 0) |

The five fixes are one or two sentences or a reference line each. None changes the argument and none needs another recheck. Apply r1 and r2 before publication, because they concern what a source says.

## 2. Findings

### r1. MINOR, line 229: a limit on the portability right is missing

- Original: "Directive (EU) 2024/2831 gives people who work through such platforms a right to portable data, "including ratings and reviews," with tools to exercise it free of charge"
- Problem: Art. 9(6) grants the right "without adversely affecting the rights of the recipient of the service under Regulation (EU) 2016/679." Row V106 and blueprint section 5.16 both asked for this limit, and HANDOFF_04R does not report leaving it out. It matters here, because a buyer's review is partly the buyer's data.
- Fix: add one sentence after the Art. 9(6) citation: "The right holds "without adversely affecting the rights of the recipient of the service" under data protection law (European Parliament & Council of the European Union, 2024, Art. 9(6))."

### r2. MINOR, line 155: the Pettit citation sits on the wrong sentence

- Original: the sentence "Philip Pettit holds that a person is unfree when..." has no citation. The next sentence, on the entry's own example of slaves and a well-meaning master, ends with "(Pettit, 1997, as cited in Lovett, 2026, sec. 1.2)".
- Problem: the entry presents that example as standard in the republican tradition and does not credit it to Pettit (1997).
- Fix: end the first sentence with "(Pettit, 1997, as cited in Lovett, 2026, sec. 1.2)" and the second with "(Lovett, 2026, sec. 1.2)".

### r3. MINOR, lines 314 and 316: two references out of order

- Original: Blakeson (2020) comes before Blakeson (2019).
- Fix: put the 2019 screenplay first. The same order was in REV1 and I missed it there.

### r4. MINOR, lines 310 and 312: two links

- Becher and Benoliel (2023): the DOI is registered to the 2021 SSRN preprint. The volume, issue, and first page match the journal version. Link the Boston College version instead, or mark the DOI as the SSRN copy.
- Berman (1998): the article has a DOI, https://doi.org/10.2307/1600300, confirmed at Crossref. Use it in place of the repository link.

### r5. MINOR (style), line 86: a repeated sentence

- Original: "because a careless influence also has to move a person through some prospect or some view of the act." Line 84 ends in almost the same words.
- Fix: "I think my reply still holds, although it remains open to dispute. Carelessness describes how the influencer stands toward her, as hiding describes how the influence reaches her, and in both cases something still has to move her."

## 3. Citation parity and links

| Check | Result |
|---|---|
| Reference entries and works cited | 51 and 51, matched both ways by script |
| Uncited entries; citations with no entry | 0; 0 |
| Citation parentheticals | 115, all at the end of a sentence |
| Nozick (1969) | Cited as "Nozick, 1969, as cited in S. Anderson, 2023". No entry in References. PASS |
| Pettit (1997) | Cited through Lovett (2026). No entry. PASS |
| Two authors named Anderson | Initials used throughout. PASS |
| Order inside multi-work parentheticals | PASS |
| Order of References | One error (r3) |
| 26 DOIs | All redirect to a publisher or registry page |
| Other links | All return 200, except the EUR-Lex link, which returns 202 to automated requests |
| Algorithmacy Lab (2026a) to (2026e), and Hunt (2026) | Title order correct. All 6 pinned links return 200 at `cca0dd17` |
| Classical loci | Quoted wording found in the saved translations. The loci agree with standard numbering. Edition years match the Project Gutenberg release dates |

REV2 adds 13 works and drops 1 (the old memo 2026b), so 39 becomes 51.

New entries, against Crossref or the source page:

| Entry | Result |
|---|---|
| Ananny & Crawford (2018), Burrell (2016), Dogruel et al. (2022), Kellogg et al. (2020), Klenk (2022), Zhu & Feldman (2023) | Metadata VERIFIED |
| E. Anderson (2017), Selznick (1948) | Metadata VERIFIED. Crossref gives Selznick's start page only |
| Leese & Matzner (2016) | VERIFIED in the conference programme, Leese first |
| Lovett (2026) | VERIFIED. Revised August 12, 2026 |
| Directive (EU) 2024/2831 | VERIFIED in the Official Journal text |
| Becher & Benoliel (2023), Berman (1998) | VERIFIED, with r4. Berman's end page 878 fits the issue, whose next listed item starts at p. 879 |

## 4. DO-NOT-ADOPT guard

**PASS. 0 of 37 guarded claims were adopted.** I searched REV2 for the names, pages, numbers, and phrases in every row, then read each changed paragraph.

| Rows | Result in REV2 |
|---|---|
| V008, V009 | Selznick (1949) stays at pp. 13-16. No p. 34 |
| V018, V019 | "basic operation" stays at p. 5, and note 7 at p. 17 |
| V022 to V027 | Grant has chapter pins only and no page count |
| V030, V031, V033 | No Nozick p. 447, pp. 450-451, or p. 272 |
| V041, V043 | No page for Susser et al. No claim about Uber drivers from their other article |
| V045, V054 | Lindgren at abstract level. Vallas and Schor with no page |
| V005 | No 98 percent rule. "Suspend" appears only for the Directive |
| V049 | None of Holdo's inner page references |
| V060, V071, V082 | Ong and Havelock both named. Boethius loci given. 11 of 32 kept |
| V068, V077, V078, V113 | No exact film dates, scores, desk return claim, or publisher policy |
| V089 | Conference presentation, Leese first |
| V090, V094, V096, V100, V102 | Wertheimer, Dubal, Pfeffer and Salancik, Radin, and Calacci are absent |
| V091 | No platform ban is stated |
| V097, V099 | No count of ten limitations, no six Rs |
| V105, V107 | Art. 10(5) and Art. 11 kept apart. The Directive is "only an analogy" for sellers |

METADATA ONLY works: all 55 were checked against the text.

- E. Anderson (2017) is a pointer only, with no quotation, page, or finding. The Note says it was not read.
- Selznick (1948) is used only as the earlier statement, which note 3 on p. 13 of the 1949 book supports. The Note says it was not read.
- Nozick (1969) and Pettit (1997) appear only through the Stanford entries.
- Feinberg and Gorr appear only as Shaw (2012) reads them. This was in REV1.
- Ong is named only as something the earlier talk drew on.
- The rest are absent.

## 5. Forensic fixes

| Fix | Line | Result |
|---|---|---|
| Corentin Curchod | 165 | VERIFIED at Crossref. 77 sellers in France and Belgium, and the "implicit coalition" quotation, match the abstract |
| Curchod p. 667, through Stark and Pais | 165 | VERIFIED in Stark and Pais, p. 56, note 22 |
| Selznick (1948) | 11, 110 | VERIFIED. The 1949 note cites the 1948 article, pp. 33-35 |
| Raz (1986), pp. 372-373 and 377-378 | 44 | Wording matches the Stage 2R record. I could not open the book, so Roger should confirm the pages |
| Dean's doubled "No" | 58 | VERIFIED in the transcript and the script |
| Leese and Matzner (2016) | 193 | VERIFIED. "a new truth regime" is exact, and "I claim no coinage" is stated |
| Rahman (2021), p. 976 | 169, 227 | Quotation VERIFIED in the article text. 98 interviews, 80 with freelancers, VERIFIED. The page comes from Stage 2R's conversion from the online-first paging, which computes correctly |
| Directive Art. 9(6) | 229 | Quotation VERIFIED. The limit is missing (r1) |
| Directive Art. 10(5) | 229 | VERIFIED: "shall be taken by a human being" |
| Directive Art. 11 | 229 | VERIFIED: explanation and review |
| Directive Art. 2(2) | 231 | VERIFIED: both exclusions |
| 40 percent flip rate | 260 | VERIFIED in the synthesis, line 79. Line 170 calls the cases "field mocks", so REV2 is right to say the rate was not computed for the 50 cells |
| H11 | 260 | VERIFIED in the register, line 29 |
| `summary.json` figures | 252-258 | VERIFIED by recount: 50 cells; 16 one-sided, none with a triad; 11 of 32 two-sided without a coarse-grained triad, 5 of which hold a fine-grained one; 85.3, 16.4, 90.5, and 100 percent; pair at 0.5 and 0 holds all the mass |
| n1, n3, n4 | 153, 189, 254 | APPLIED |
| n2 | 173 | Correctly skipped. See below |

**n2.** I withdraw it. Retained terms means that someone else holds power over what the set contains. Where the modes do not come as a set, there is no set for anyone to control, so the condition fails along with joinder. Table 2 also says that each party holds the terms for itself. The sentence at line 173 is accurate.

Other new claims checked and supported: Klenk, Berman (OpenAlex abstract and Shaw's draft), Vallas and Schor, Dogruel et al., Burrell, Ananny and Crawford, Zhu and Feldman, Becher and Benoliel (Part I), Cameron's two tactics, and the memo's contrast with Selznick (2026c). The sentence on Steiner's conclusion rests on Stage 2R's reading (V035).

## 6. Hygiene (reported separately)

**PASS, 0 findings.**

- `clean_prose.py --inspect`: 0 flags
- Em dashes, en dashes, spaced hyphens, double hyphens: 0
- Bold: only `**Keywords:**`
- "Not X, but Y": 0. Banned vocabulary: 0. "Leverage" is a defined term here
- Title has no subtitle
- `[Roger to state his own review and changes]` is intact at line 286

## 7. Substack style (reported separately)

**PASS, 0 MAJOR, 1 MINOR (r5).**

- No ordinal chain. "Finally," appears once.
- "We" appears only inside quotations.
- No praise adjectives, process narration, staccato openings, negation setups, rhetorical questions, or graded ending.
- No broken sentences in the new passages. Only the lead runs past 150 words, and it is unchanged.
- No concession or argument from REV1 was lost. The one planned removal is the memo "Co-optation as control" with its quotation, now replaced by Rahman (2021, p. 976).
- Length: 11,515 words in the file, against 8,440 for the longest exemplar. The new material earns its place, but the essay is now about a third longer than any of the seven. If Roger wants it shorter, the Boolean section is the cleanest cut, because nothing else depends on it.

## 8. Theory

**PASS.**

- The December 19 definitions of oracy, literacy, and algorithmacy keep their REV1 wording (191), and the three conditions are intact. Oracy's sensemaking and memory do not appear in the essay. They were also absent from REV1.
- Earlier competencies are "carried into the new setting and reorganized there" (195), and numeracy is preferred to Ong (197-199).
- Möbius form and "basic coordinative operation" (185) are intact.
- Legibility stays distinct from algorithmacy (223). The new transparency sources end on the join remaining in place (225).
- The Pettit bridge states its own limit: "It does not show that every retained term is a threat" (157).
- No consciousness claim (252). The model's cooption is kept apart from the essay's cooptation (264).
- The remaining AI-drafted memo is disclosed (122, 183, 227).

## 9. Strongest remaining objections

1. **Philosopher.** If domination already explains retained terms, what does the join add? Lines 157 and 203 answer that Pettit covers her freedom, and the modes explain how she is moved and held.
2. **Organization theorist.** Ordinary employment may meet the definition. Line 177 concedes that some jobs do.
3. **Formal methods reviewer.** The section may carry too little weight to keep. Lines 260-264 disclose this, and Roger decides.

## 10. Roger sign-off items

1. His review and changes statement at line 286. Required before publication.
2. Keep "Bribery" as the mode name, or relabel the cell "Inducements".
3. Keep or cut the Boolean section.
4. Accept the final length.
5. Confirm dropping the memo "Co-optation as control", and rule on "Governed without a seat" or accept its disclosure.
6. Keep E. Anderson (2017) and Selznick (1948) as works cited unread, or drop the first.
7. Confirm Raz pp. 372-373 and 377-378 on his own copy.
8. Keep Nozick (1969) cited through the Stanford entry, or read it and add it.
9. Approve the note on prior use of "algorithmacy" (193).
10. Confirm the earlier choices: blackmail as a threat in the form of a bribe, the looser retained-terms condition, the glosses at lines 191 and 233, and the fourth logic question left open.
11. "The film was not viewed for this draft" (280).
12. Approximate ancient dates, the title, and "Algorithmacy Lab" as author name.

For packaging: `06_FINAL.md` still holds REV1.

## 11. Not verified here

- Raz's book, Grant's final text, Nozick (1969), Selznick (1948), E. Anderson (2017), and the full texts of Lindgren, Holdo, and Kellogg et al.
- The film itself.
- Steiner's conclusion and Scanlon p. 17, which rest on earlier stages.
- National transposition of the Directive.
