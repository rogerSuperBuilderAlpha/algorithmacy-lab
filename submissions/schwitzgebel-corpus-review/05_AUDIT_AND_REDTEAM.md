# Stage 5 Independent Audit and Red-Team Review: Eric Schwitzgebel Corpus Review

- Project: `/workspace/schwitzgebel-corpus-review/`
- Mode: book-review (full corpus of Eric Schwitzgebel)
- Audited manuscript: `pipeline/04_MANUSCRIPT.md` (SHA-256 prefix `76a47c92`, verified match; 9,321 body words per `score_review.py`)
- Auditor: Manuscript Auditor (Stage 5)
- Date: January 1, 2027 (America/New_York)

## Verdict and Summary Counts

- Verdict: **REVISE**
- CRITICAL: 0
- MAJOR: 5 (M1-M5)
- MINOR: 5 (m1-m5)

The manuscript is substantively strong, faithfully executes Roger Hunt's December 19, 2026 algorithmacy framework, achieves exact 53:53 APA 7 citation parity with zero fabricated citations, zero NOT READ works cited, zero METADATA-ONLY claims, zero AI or organizational mind claims, 100% verified Algorithmacy Lab numbers at commit `1e41b0c3`, a byte-identical disclosure paragraph matching Breunig `06_FINAL.md` (`619be834`, 312 bytes), and 0 flags on `clean_prose.py --inspect`. Revision is required for five MAJOR defects: two version-mixed quotations and one page-pin mismatch in L128 (`WASHOUT-PUB` vs. `WASHOUT-SUB`), a mid-clause truncated quotation in L140 (`Pober & Schwitzgebel, 2026, p. 1`), grading language (`"lasting value"`) in the closing paragraph (L215), undefined internal lab/pipeline talk (`"36 read works"`, `"Wave 190"`, `"Wave 124's"`, `"risk audit"`) at L10, L189, L205, and L211, and a self-contradiction between L207's abstract-only scope note and the body page pins `p. 49` and `p. 65` on `Stark & Pais (2020)` and `Watkins & Stark (2018)` at L56, L118, and L213.

## Input Hash Verification (8-Character Prefixes)

| File | Recorded Prefix | Verified Prefix | Status |
| --- | --- | --- | --- |
| `pipeline/00_BRIEF.md` | `2df3d863` | `2df3d863` | Match |
| `pipeline/01_DECONSTRUCTION.md` | `f0ff744e` | `f0ff744e` | Match |
| `pipeline/02_RESEARCH_SYNTHESIS.md` | `586457d4` | `586457d4` | Match |
| `pipeline/03_ALGORITHMACY_ANALYSIS.md` | `39d4db2b` | `39d4db2b` | Match |
| `pipeline/03b_OUTLINE.md` | (unlisted) | `c002a9f4` | Recorded |
| `pipeline/04_MANUSCRIPT.md` | `76a47c92` | `76a47c92` | Match |
| `pipeline/HANDOFF_01.md` | (unlisted) | `dd2fb1a4` | Recorded |
| `pipeline/HANDOFF_02.md` | (unlisted) | `cbadf9fa` | Recorded |
| `pipeline/HANDOFF_03.md` | (unlisted) | `81d55587` | Recorded |
| `pipeline/HANDOFF_04.md` | (unlisted) | `05e319cb` | Recorded |

## Findings

### CRITICAL (0)

None.

### MAJOR (5)

#### M1. Version-mixed quotations and page-pin mismatch in Theme 7 (L128; Q46, Q48, Q49)

- Location: `pipeline/04_MANUSCRIPT.md`, L128.
- Original text:
  `"According to the Infinite Washout Argument, given the non-zero chance that your actions will produce infinitely many bad and good effects, any finite effects will be washed out in expectation" (Schwitzgebel, 2026a, p. 1). Even setting infinite cosmologies aside, "According to the Cluelessness Argument, we cannot justifiably guess what actions are likely to have positive effects in a billion-plus years" (Schwitzgebel, 2026a, p. 1). Finally, "According to the Negligibility Argument, even if we could justifiably guess that some particular action is likelier to have good than bad consequences a billion or more years in the future, the odds of good consequences would be negligible due to the compounding of probabilities over time" (Schwitzgebel, 2026a, p. 1). His verdict is practical as well as epistemic: higher-order epistemic grounds weigh against letting "billion-year-plus longtermism" govern present decisions because distant forecasts remain prone to costly mistakes (Schwitzgebel, 2026a, p. 12).`
- Issue: `Schwitzgebel (2026a)` in References (L291) is the published *Utilitas* article (`WASHOUT-PUB`). Q46 and Q48 quote wording from the alternate submitted draft (`WASHOUT-SUB`, p. 2) instead of `WASHOUT-PUB` p. 1, violating the exact-version citation rule. In addition, Q49 quotes `"billion-year-plus longtermism"` with `p. 12`, whereas `WASHOUT-PUB` p. 12 prints `"billion-year-plus longtermist reasoning"` (the noun phrase `"billion-year-plus longtermism"` appears on pp. 1 and 11).
- Verified revision (checked verbatim against `source/schwitzgebel_washout_argument_longtermism_published.page-marked.txt`, pp. 1 and 12):
  `"According to the Infinite Washout Argument, given the non-zero chance that your actions will produce infinitely many effects, any finite effects will wash out in expectation" (Schwitzgebel, 2026a, p. 1). Even setting infinite cosmologies aside, "According to the Cluelessness Argument, we cannot justifiably guess what actions are likely to have positive effects in a billion-plus years" (Schwitzgebel, 2026a, p. 1). Finally, "According to the Negligibility Argument, even if we could justifiably guess that some particular action is likelier to have good than bad consequences that far in the future, the odds of good consequences would be negligible due to the compounding of probabilities over time" (Schwitzgebel, 2026a, p. 1). His verdict is practical as well as epistemic: higher-order epistemic grounds weigh against letting "billion-year-plus longtermist reasoning" govern present decisions because distant forecasts remain prone to costly mistakes (Schwitzgebel, 2026a, p. 12).`

#### M2. Mid-clause truncated quotation in Theme 8 (L140; Q51)

- Location: `pipeline/04_MANUSCRIPT.md`, L140.
- Original text:
  `In their companion May 2026 manuscript on substrate flexibility, they ground that liberal default in cosmic mediocrity: "Given that it's likely that functionally complex, behaviorally sophisticated entities have arisen or will arise many times in the observable universe, in diverse substrates, we argue that it would be a violation of a principle of Copernican mediocrity to hold that among these diverse entities, only we, or only we and a small proportion of others" (Pober & Schwitzgebel, 2026, p. 1).`
- Issue: The quotation cuts off six words before the end of the sentence, omitting `who share our substrate, are conscious`, which removes both the main predicate and the substrate-specificity claim.
- Verified revision (checked verbatim against `source/pober_schwitzgebel_substrate_flexibility_draft.page-marked.txt`, p. 1):
  `In their companion May 2026 manuscript on substrate flexibility, they ground that liberal default in cosmic mediocrity: "Given that it's likely that functionally complex, behaviorally sophisticated entities have arisen or will arise many times in the observable universe, in diverse substrates, we argue that it would be a violation of a principle of Copernican mediocrity to hold that among these diverse entities, only we, or only we and a small proportion of others who share our substrate, are conscious" (Pober & Schwitzgebel, 2026, p. 1).`

#### M3. Style: Grading language in the closing paragraph ("lasting value", L215)

- Location: `pipeline/04_MANUSCRIPT.md`, L215.
- Explicit ruling on writer-flagged phrase: **Yes, "lasting value" is grading language.** Both `SUBSTACK_PROSE_MODEL.md` and `STYLE_GUIDE.md` prohibit endings that grade the source or evaluate its enduring worth; reviews must close on what the work establishes and where its boundary lies.
- Original text:
  `Keeping both sides in view defines the lasting value of the encounter.`
- Concrete revision (preserves exact claim strength):
  `Keeping both sides in view shows what the encounter establishes and where its boundary lies.`

#### M4. Style and scope accuracy: Pipeline jargon, undefined internal lab wave numbers, audit jargon, and work-count mismatch (L10, L189, L205, L211)

- Location: `pipeline/04_MANUSCRIPT.md`, L10, L189, L205, and L211.
- Issue:
  1. L10 writes `"Spanning 36 read works"` (pipeline access-status jargon forbidden by `STYLE_GUIDE.md` L206) and L211 writes `"Across 36 works spanning 2002 to 2026"`. While Stage 1 read 36 works, the manuscript cites 27 Schwitzgebel-authored entries in References (leaving 10 shorter roundup blog, précis, and interview items uncited, including two omitted per coordinator preference).
  2. L189 (`"Wave 190"`) and L205 (`"Wave 124's"`) use undefined internal lab wave numbers that mean nothing to a Substack reader and violate `STYLE_GUIDE.md` L206's ban on pipeline and tool talk.
  3. L205 (`"complete the risk audit"`) uses audit jargon in body prose.
- Concrete revisions:
  - L10: Replace `Spanning 36 read works from his 2002 phenomenal dispositionalism` with `Across books, journal articles, empirical studies, and public manuscripts from his 2002 phenomenal dispositionalism`.
  - L189: Replace `while respecting the Wave 190 caution against hard-pin triad exits` with `while respecting the small-model caution against hard-pin triad exits`.
  - L205: Replace `Two methodological cautions complete the risk audit. Small three-node to six-node Boolean networks carry a wide empirical validation gap to real organizations, underscored by Wave 124's null correlations with the Responsibility Gap Index` with `Two methodological cautions round out these limits. Small three-node to six-node Boolean networks carry a wide empirical validation gap to real organizations, underscored by the counterfactual accountability study's null correlations with the Responsibility Gap Index`.
  - L211: Replace `Across 36 works spanning 2002 to 2026,` with `Across more than two decades of work spanning 2002 to 2026,`.

#### M5. Citation and scope-note contradiction on Möbius companion page pins (L56, L118, L207, L213)

- Location: `pipeline/04_MANUSCRIPT.md`, L56, L118, L207, and L213.
- Original text:
  - L56, L118, L213: `(Stark & Pais, 2020, p. 49; Stark & Vanden Broeck, 2024, p. 16; Watkins & Stark, 2018, p. 65)`
  - L207: `I worked from their published abstracts and draw only on what those abstracts report (... Stark & Pais, 2020; ... Watkins & Stark, 2018).`
- Issue: Stage 2 Section 10 verified `Stark & Pais (2020)` and `Watkins & Stark (2018)` as ABSTRACT ONLY (DataCite descriptions) and `Stark & Vanden Broeck (2024)` as FULL TEXT (where p. 16 contains the verbatim Möbius quote crediting both earlier papers). Citing `p. 49` (a body page of Stark & Pais, 2020, which starts on p. 47) and `p. 65` while declaring in L207 that only abstracts were inspected contradicts the scope note. Dropping the uninspected page pins from the two abstract-only companion works satisfies both the standing Möbius rule (`Stark & Vanden Broeck, 2024, p. 16`, crediting `Stark & Pais, 2020` and `Watkins & Stark, 2018`) and L207's scope discipline.
- Concrete revision (L56, L118, and L213):
  Replace `(Stark & Pais, 2020, p. 49; Stark & Vanden Broeck, 2024, p. 16; Watkins & Stark, 2018, p. 65)` with `(Stark & Pais, 2020; Stark & Vanden Broeck, 2024, p. 16; Watkins & Stark, 2018)`.

### MINOR (5)

- **m1 (Quotation diacritic, L96; Q37):** `SUPERFICIALISM-PUB` p. 160 prints `Krzysztof Posłajko` (with Polish `ł`), whereas L96 prints ASCII `Krzysztof Poslajko` (from the submitted draft). Revision: change `Krzysztof Poslajko` to `Krzysztof Posłajko` at L96.
- **m2 (Coauthor boundary, L110):** `Coauthoring with Kendra Chilson in a February 2026 manuscript forthcoming in *Disputatio*, he writes: AI systems exhibit "strange intelligence"` attributes a coauthored paper to `he writes`. Revision: `Coauthoring with Kendra Chilson in a February 2026 manuscript forthcoming in *Disputatio*, he and Chilson write that AI systems exhibit "strange intelligence"` (or `they write that AI systems exhibit "strange intelligence"`).
- **m3 (Style: Roadmap announced before it is given, L22):** `Each of the eight theme sections that follow reconstructs Schwitzgebel's own arguments and coauthor boundaries on their terms before testing how those arguments hold up inside an algorithmic triad.` announces the structure of the upcoming sections. Revision: delete this sentence, or replace with `Reconstructing Schwitzgebel's arguments and coauthor boundaries on their own terms clarifies where his dyadic analysis holds and where it meets an algorithmic triad.`
- **m4 (Style: Front-loaded "Because" sentence over 40 words, L46):** `Because neither science nor philosophy will achieve consensus on machine consciousness within that window, society faces what he calls the Full Rights Dilemma: either deny full rights to potentially conscious artificial persons or grant rights that sacrifice genuine human interests (Schwitzgebel, 2026e, pp. 7-15).` (43 words). Revision: `Society therefore faces what he calls the Full Rights Dilemma because neither science nor philosophy will achieve consensus on machine consciousness within that window: either deny full rights to potentially conscious artificial persons or grant rights that sacrifice genuine human interests (Schwitzgebel, 2026e, pp. 7-15).`
- **m5 (Style: Doubled contrast at L94 and mild evaluative phrasing at L10):**
  - L94: `By contrast, "Dispositionalism, in contrast, is flexibly minimalist...` doubles the contrast marker. Revision: `In the same passage, he adds: "Dispositionalism, in contrast, is flexibly minimalist...`.
  - L10: `Few contemporary philosophers range so freely across classical epistemology, experimental psychology, science fiction, and applied ethics...` borders on praise framing. Revision: `His work spans classical epistemology, experimental psychology, science fiction, and applied ethics while keeping its arguments anchored to ordinary behavioral evidence (Schwitzgebel, 2014, 2022).`

## 1. Quotation Verification Table (53 Quotations)

Summary: 48 VERIFIED, 1 SOFTENED (Q37 diacritic), 4 WRONG (Q46, Q48, Q49, Q51), 0 NOT CHECKED.

| # | Line | Manuscript Citation | Source Locator and Verification Note | Status | Access |
| --- | --- | --- | --- | --- | --- |
| Q01 | L26 | Schwitzgebel, 2014, p. 2 | CRAZYIST PDF p. 2 / printed p. 2 | VERIFIED | Full text |
| Q02 | L26 | Schwitzgebel, 2014, pp. 19-20 | CRAZYIST PDF p. 19 / printed p. 19 | VERIFIED | Full text |
| Q03 | L26 | Schwitzgebel, 2014, pp. 19-20 | CRAZYIST PDF p. 20 / printed p. 20 | VERIFIED | Full text |
| Q04 | L26 | Schwitzgebel, 2022, pp. 65-66 | WEIRDNESS-2022 PDF p. 66 / printed p. 66 (APA single quotes for inner 'crazy') | VERIFIED | Full text |
| Q05 | L28 | Schwitzgebel, 2014, p. 27 | CRAZYIST PDF p. 27 / printed p. 27 | VERIFIED | Full text |
| Q06 | L30 | Schwitzgebel, 2024, para. 2 | LIGHTS-SUBSTACK para. 2 | VERIFIED | Full text |
| Q07 | L30 | Schwitzgebel, 2026b, para. 2 | BLOG-DISUNIFIED para. 2 | VERIFIED | Full text |
| Q08 | L30 | Schwitzgebel & Nelson, 2026, Abstract, para. 6 | COUNTING-PUB para. 6 [Abstract] | VERIFIED | Full text |
| Q09 | L44 | Schwitzgebel & Garza, 2015, p. 2 | AI-RIGHTS-2015 PDF p. 2 / printed p. 2 | VERIFIED | Full text |
| Q10 | L44 | Schwitzgebel & Garza, 2015, p. 2 | AI-RIGHTS-2015 PDF p. 2 / printed p. 2 | VERIFIED | Full text |
| Q11 | L44 | Schwitzgebel, 2022, p. 302 | WEIRDNESS-2022 PDF p. 302 / printed p. 302 | VERIFIED | Full text |
| Q12 | L46 | Schwitzgebel, 2026e, p. 7 | HUMANLIKE PDF p. 7 / printed p. 7 | VERIFIED | Full text |
| Q13 | L46 | Schwitzgebel, 2026e, p. 57 | HUMANLIKE PDF p. 57 / printed p. 57 | VERIFIED | Full text |
| Q14 | L48 | Schwitzgebel, 2026e, p. 98 | HUMANLIKE PDF p. 98 / printed p. 98 | VERIFIED | Full text |
| Q15 | L48 | Schwitzgebel, 2026e, p. 125 | HUMANLIKE PDF p. 125 / printed p. 125 | VERIFIED | Full text |
| Q16 | L50 | Schwitzgebel, 2026c, p. 103 | AI-CONSCIOUSNESS PDF p. 103 / printed p. 103 | VERIFIED | Full text |
| Q17 | L50 | Schwitzgebel & Sinnott-Armstrong, 2025, p. 2 | INSECTS-SUB PDF p. 2 / printed p. 2 | VERIFIED | Full text |
| Q18 | L62 | Schwitzgebel, 2008, p. 245 | NAIVE-INTROSPECTION PDF p. 1 / printed p. 245 (line-break hyphen 'skep-tic' joined) | VERIFIED | Full text |
| Q19 | L62 | Schwitzgebel, 2008, p. 247 | NAIVE-INTROSPECTION PDF p. 3 / printed p. 247 | VERIFIED | Full text |
| Q20 | L62 | Schwitzgebel, 2008, p. 259 | NAIVE-INTROSPECTION PDF p. 15 / printed p. 259 (line-break hyphen 'circum-stances' joined) | VERIFIED | Full text |
| Q21 | L64 | Schwitzgebel, 2008, p. 259 | NAIVE-INTROSPECTION PDF p. 15 / printed p. 259 | VERIFIED | Full text |
| Q22 | L64 | Schwitzgebel, 2009, p. 3 | PERPLEXITIES-CH2 PDF p. 3 / printed p. 3 | VERIFIED | Full text |
| Q23 | L66 | Schwitzgebel, 2026c, p. 20 | AI-CONSCIOUSNESS PDF p. 20 / printed p. 20 | VERIFIED | Full text |
| Q24 | L66 | Schwitzgebel, 2026b, para. 3 | BLOG-DISUNIFIED para. 3 | VERIFIED | Full text |
| Q25 | L78 | Schwitzgebel & Rust, 2011, p. 2 | ETHICS-PROFESSORS PDF p. 2 / printed p. 2 | VERIFIED | Full text |
| Q26 | L80 | Schwitzgebel, 2018, p. 2 | MORAL-MEDIOCRITY PDF p. 2 / printed p. 2 | VERIFIED | Full text |
| Q27 | L80 | Schwitzgebel, 2018, p. 2 | MORAL-MEDIOCRITY PDF p. 2 / printed p. 2 | VERIFIED | Full text |
| Q28 | L82 | Schwitzgebel, 2026f, p. 2 | WALK PDF p. 2 / printed p. 2 | VERIFIED | Full text |
| Q29 | L82 | Schwitzgebel, 2026f, p. 14 | WALK PDF p. 14 / printed p. 14 | VERIFIED | Full text |
| Q30 | L82 | Sun & Schwitzgebel, 2026, p. 2 | MORAL-GOODNESS PDF p. 2 / printed p. 2 | VERIFIED | Full text |
| Q31 | L82 | Brodie et al., 2026, p. 2 | CHARITY PDF p. 2 (unnumbered printed page) | VERIFIED | Full text |
| Q32 | L92 | Schwitzgebel, 2002, p. 250 | PHEN-DISP-BELIEF PDF p. 2 / printed p. 250 | VERIFIED | Full text |
| Q33 | L94 | Schwitzgebel, 2010, p. 531 | ACTING-CONTRARY PDF p. 1 / printed p. 531 | VERIFIED | Full text |
| Q34 | L94 | Schwitzgebel, 2023, p. 2 | DISPOSITIONALISM-YAY PDF p. 2 / printed p. 2 | VERIFIED | Full text |
| Q35 | L94 | Schwitzgebel, 2023, p. 2 | DISPOSITIONALISM-YAY PDF p. 2 / printed p. 2 | VERIFIED | Full text |
| Q36 | L96 | Schwitzgebel, 2025, p. 159 | SUPERFICIALISM-PUB PDF p. 1 / printed p. 159 | VERIFIED | Full text |
| Q37 | L96 | Schwitzgebel, 2025, p. 160 | SUPERFICIALISM-PUB PDF p. 2 / printed p. 160 prints 'Posłajko'; MS prints ASCII 'Poslajko' (m1) | SOFTENED | Full text |
| Q38 | L98 | Schwitzgebel, 2023, p. 2 | DISPOSITIONALISM-YAY PDF p. 2 / printed p. 2 | VERIFIED | Full text |
| Q39 | L110 | Chilson & Schwitzgebel, 2026, p. 2 | STRANGE-LINEAR PDF p. 2 / printed p. 2 ('strange intelligence') | VERIFIED | Full text |
| Q40 | L110 | Chilson & Schwitzgebel, 2026, p. 19 | STRANGE-LINEAR PDF p. 19 / printed p. 19 | VERIFIED | Full text |
| Q41 | L112 | Schwitzgebel, 2026d, p. 2 | STRANGE-MORAL PDF p. 2 / printed p. 2 | VERIFIED | Full text |
| Q42 | L112 | Schwitzgebel, 2026d, p. 27 | STRANGE-MORAL PDF p. 27 / printed p. 27 | VERIFIED | Full text |
| Q43 | L114 | Schwitzgebel, 2026e, p. 8 | HUMANLIKE PDF p. 8 / printed p. 8 | VERIFIED | Full text |
| Q44 | L118 | Stark & Vanden Broeck, 2024, p. 16 | stark_vanden_broeck_2024.txt p. 16 (two-column PDF text) | VERIFIED | Full text |
| Q45 | L126 | Schwitzgebel, 2026a, p. 1 | WASHOUT-PUB PDF p. 1 / printed p. 1 (preserves print typo 'justifably' verbatim) | VERIFIED | Full text |
| Q46 | L128 | Schwitzgebel, 2026a, p. 1 | WRONG: quotes WASHOUT-SUB p. 2 ('infinitely many bad and good effects... washed out'); WASHOUT-PUB p. 1 prints 'infinitely many effects... wash out' (M1) | WRONG | Full text |
| Q47 | L128 | Schwitzgebel, 2026a, p. 1 | WASHOUT-PUB PDF p. 1 / printed p. 1 | VERIFIED | Full text |
| Q48 | L128 | Schwitzgebel, 2026a, p. 1 | WRONG: quotes WASHOUT-SUB p. 2 ('a billion or more years in the future'); WASHOUT-PUB p. 1 prints 'that far in the future' (M1) | WRONG | Full text |
| Q49 | L128 | Schwitzgebel, 2026a, p. 12 | WRONG: WASHOUT-PUB p. 12 prints 'billion-year-plus longtermist reasoning', not 'billion-year-plus longtermism' (which is on pp. 1, 11) (M1) | WRONG | Full text |
| Q50 | L140 | Schwitzgebel & Pober, 2026, Section 1, para. 3 | COPERNICAN Section 1, para. 3 (APA single quotes for inner 'aliens') | VERIFIED | Full text |
| Q51 | L140 | Pober & Schwitzgebel, 2026, p. 1 | WRONG: truncated mid-clause; omits final 6 words 'who share our substrate, are conscious' (M2) | WRONG | Full text |
| Q52 | L142 | Schwitzgebel, 2026c, p. 56 | AI-CONSCIOUSNESS PDF p. 56 / printed p. 56 | VERIFIED | Full text |
| Q53 | L144 | Butlin et al., 2026, Concluding remarks, para. 93 | TICS-INDICATORS Concluding remarks, para. 93 | VERIFIED | Full text |

## 2. Citation Audit and 1:1 Parity

- Reference list entries: 53 (lines 223-327, strict APA 7 alphabetical order, plain hyphens in page ranges, no star pagination, no backslash escapes).
- In-text to reference parity: **53:53** (0 uncited references, 0 missing references, 0 unsorted multi-work citation groups under APA 7 section 9.45).
- NOT READ exclusion: **0 of 7** NOT READ works (`REPLIES`, `METAPHYSICS-BELIEF`, `TICS-MIMICRY`, `APA-RIGHTS`, full `NATURE-OF-BELIEF` volume, `SF-ANTHOLOGY`, `VIDEOS`) cited or reconstructed.
- METADATA-ONLY exclusion: **0 of 31** METADATA-ONLY external sources from Stage 2 cited.
- Live Crossref DOI verification: 15 of 17 DOIs in References resolved live via Crossref with matching authors, years, titles, journals, volumes, and page/article numbers (`Birch, 2024`; `Bryson, 2018`; `Danaher, 2020`; `Haidt, 2001`; `Legg & Hutter, 2007`; `Nisbett & Wilson, 1977`; `Peters et al., 2006`; `Quilty-Dunn & Mandelbaum, 2018`; `Reyna & Brainerd, 2023`; `Schönegger & Wagner, 2019`; `Schwitzgebel, 2026a`; `Schwitzgebel & Rust, 2014`; `Sebo & Long, 2025`; `Stark & Vanden Broeck, 2024`; `Tarsney, 2023`). The remaining two DOIs (`Stark & Pais, 2020`, `10.6092/issn.1971-8853/12221`; `Watkins & Stark, 2018`, `10.6092/issn.1971-8853/8364`) are DataCite-registered DOIs (Crossref returns 404 for DataCite prefixes) and match the pre-verified standing metadata.
- Support check: Every external source supports the sentence that cites it within its verified access depth (FULL TEXT for `Bryson, 2018`, `Quilty-Dunn & Mandelbaum, 2018`, `Reyna & Brainerd, 2023`, `Sebo & Long, 2025`, `Stark & Vanden Broeck, 2024`; ABSTRACT ONLY for the 13 secondary works declared in L207, subject to M5 on `p. 49` and `p. 65`).

## 3. Coverage, Upstream Fidelity, and Lab Grounding

- **Theme coverage:** All 8 themes from `01_DECONSTRUCTION.md` and `03_ALGORITHMACY_ANALYSIS.md` are covered in full exegesis-then-analysis order, with all 6 cross-theme tensions addressed and all major coauthor boundaries preserved (except minor `he writes` at L110, m2).
- **Corpus work coverage:** 27 Schwitzgebel-authored works appear in References (all 8 foundational supplemental works, `Schwitzgebel & Rust, 2014`, plus 18 of 28 roundup READ works). Ten shorter roundup pieces (`PRECIS-BLOG`, `AUTOPOIESIS-BLOG`, `NAUTILUS`, `DAILYNOUS`, `BERGGRUEN`, `BLOG-DIVERSITY`, `BLOG-DOYOURTHING`, `BLOG-OBSERVERS`, `BLOG-TENYEARS`, `BLOG-LOVING`) are omitted from References; `BLOG-TENYEARS` and `BLOG-LOVING` were omitted per coordinator preference on the late-2026 cancer diagnosis. Because those 10 items are uncited, L10 and L211 must not claim `"36 read works"` / `"36 works"` (see M4).
- **Lab grounding (`rogerSuperBuilderAlpha/algorithmacy-lab` at commit `1e41b0c3`):** All 8 studies (`Algorithmacy Lab, 2026a-h`) were verified live against the repository's `README.md`, `FINDINGS.md`, and `results/summary.json` at commit `1e41b0c3`. Every quantitative figure reported in L70, L72, L86, L104, L120, L158, L164, and L166 matches the repository files, every study is labeled strictly as an in-silico analogy on small Boolean models with an open empirical validation gap, and every `0.0000` endpoint is flagged as a possible triad exit rather than recommended.

## 4. Theory Fidelity Check

- December 19, 2026 definitions (`ARCHITECTURE.md` L423-429): **PASS.** Oracy (`"an ostensive, parochial, directly dyadic environment"`, L16), literacy (`"a symbolic, representational, moderated dyadic environment"`, L16), and algorithmacy (`"an opaque, cooptive, irreducible (fully mediated) triadic environment"`, L18) appear verbatim, with exact competencies, interpretive moves/analytic stance, records of thought, and parallel conditions (phenomenological, cognitive, coordinative; heuristic mapping noted at L20).
- Numeracy model rather than Ong: **PASS** (L20 cites `Peters et al., 2006` and `Reyna & Brainerd, 2023` and explicitly rejects Ong's media-evolution theory).
- Algorithmacy distinct from legibility: **PASS** (L22, L68-L74, Table 1, L195).
- Möbius form: **PASS** with M5 fix (`Stark & Vanden Broeck, 2024, p. 16` quoted verbatim at L118 and credited alongside `Stark & Pais, 2020` and `Watkins & Stark, 2018`, all three in References).
- No AI or organizational mind claims: **PASS** (explicitly disavowed at L22, L38, L189, L203; every consciousness/rights claim attributed strictly to Schwitzgebel, coauthors, or cited scholars).
- Cooptation framed as Roger's proposal: **PASS** (L152, L166, L170, Table 1).
- Lab results labeled in-silico on small Boolean models: **PASS** (L38, L70, L72, L86, L104, L120, L158, L164, L205).

## 5. Faithfulness and Ranked Adversarial Objections

Exegesis across all eight themes is fair to Schwitzgebel, accurately preserving his skepticism, his empirical modesty, and his coauthors' distinct positions. The algorithmacy analysis does not overreach into mind claims, though it must answer five serious objections a critical reviewer would raise (ranked by potential damage):

1. **Category shift / talking past Schwitzgebel (High damage):** A philosopher of mind could argue that Schwitzgebel is asking a genuine normative-metaphysical question (what we owe potentially sentient beings if they arise) and that reframing the Full Rights Dilemma as corporate cooptation changes the subject rather than refuting the conditional ethics. *What answers it:* Emphasize that Schwitzgebel's own 2025-2026 manuscripts (`SUPERFICIALISM-PUB`, `AI-CONSCIOUSNESS`, `HUMANLIKE`) explicitly turn to deployed LLMs and near-term policy within 5-30 years, where corporate mediation is already operative even if sentience remains epistemically undecidable; governance tracking addresses the unconditional present problem without claiming to resolve the metaphysical conditional.
2. **Conceptual tension in borrowing Phi (High damage):** Readers familiar with Integrated Information Theory will object that using PyPhi / Phi to diagnose triadic cooptation while endorsing Schwitzgebel's skepticism toward IIT's Exclusion Postulate risks importing Tononi's metaphysical baggage through the back door. *What answers it:* Keep the explicit mathematical-index disclaimer (L38, L189, L203) and note that alternative causal-irreducibility measures (transfer entropy, synergy/PID) could test the same triadic coupling hypotheses without IIT terminology.
3. **Validation gap from 3-6 node Boolean models to real platforms (Moderate-High damage):** Reviewers in organization theory and computational social science will question how much weight 3-node and 6-node binary Markov systems can bear for commercial platforms, especially given the counterfactual accountability study's null correlations with the Responsibility Gap Index. *What answers it:* The manuscript already scopes all lab results strictly as in-silico analogies (L205); strengthening L205 (M4) and keeping the empirical validation gap prominent answers the objection honestly.
4. **Selective coverage of the 2026 roundup (Moderate damage):** A reader checking Schwitzgebel's 2026 output may notice that shorter public essays (`BERGGRUEN`, `NAUTILUS`, `DAILYNOUS`) and personal reflections are omitted while the opening and closing refer to `"36 works"`. *What answers it:* Fixing M4 (removing the `"36 read works"` / `"36 works"` claim) aligns the manuscript's stated scope with the 27 Schwitzgebel-authored works actually cited.
5. **Ambiguity between descriptive superficialism and normative governance (Low-Moderate damage):** Defenders of Schwitzgebel's superficialism (`Schwitzgebel, 2025`) could reply that predicting how publics will attribute `belief*` is descriptive sociology of language, not an endorsement of corporate manipulation. *What answers it:* Acknowledge explicitly in Theme 5 that Schwitzgebel's forecast is primarily descriptive, and frame algorithmacy's intervention as showing why that descriptive forecast becomes a governance hazard once firms optimize for the superficial cues publics rely on.

## 6. Hygiene Report (Separate from Style)

- `python3 /home/box/writing-shared/clean_prose.py pipeline/04_MANUSCRIPT.md --inspect`: **0 flags** (`total_flagged: 0`, length 83,342 chars).
- Em dashes: **0** (full file).
- En dashes: **0** (full file, including all page ranges).
- Spaced hyphens used as dashes: **0**.
- Bold in body prose: **0** (headings and `Keywords:` only).
- Formulaic `"not X, but Y"` / `"Not only X, but also Y"`: **0**.
- Banned AI tells / repeated section skeletons: **0** (aside from the style/jargon items tracked separately in Section 7).
- Subtitle in title: **None** (`# Eric Schwitzgebel's Philosophy Under Algorithmacy`).
- Star pagination or backslash escapes: **0**.

Hygiene status: **PASS** (note: a clean hygiene count is never a style pass).

## 7. Substack Style Report (Separate from Hygiene)

Checked against `/workspace/review-style-corpus/STYLE_GUIDE.md` (controlling for reviews), `/workspace/academia-research-pipeline/SUBSTACK_PROSE_MODEL.md` (including section 8), and `substack-exemplars/`.

- `score_review.py` metrics:
  - `body_words`: **9,321** (outside single-book band 6,190-7,171; inside `00_BRIEF.md`'s explicit 9,000-11,000 corpus override).
  - `authorial_I_per_1000w`: **2.25** (PASS; inside 0.14-2.75 band).
  - `avg_sentence_words`: **26.2** (in band 23.8-29.7).
  - `avg_paragraph_words`: **109.7** (in band 91.2-125.6).
  - `headings`: **14** (in band 9-17; no audit or grading words in headings).
  - `citations_per_1000w`: **27.79** (in band 26.01-32.16).
  - `hedges_per_1000w`: **4.08** (in band 1.37-4.36).
  - `rather_than_per_1000w`: **2.57** (in band 1.62-3.72).
  - `semicolons_per_1000w`: **9.12** (in band 4.80-11.72).
  - Band score: **88.9%** (1 hard-rule flag from `score_review.py`: missing Figure 1-3 captions/placeholders; logged as a Roger sign-off item since `00_BRIEF.md` did not require figures).
- Style checks:
  - `First,/Second,/Third,` chains (>2): **0**.
  - Editorial `we`: **0** (all occurrences outside quotations are inside paper titles).
  - Praise or grading adjectives: **1 MAJOR** (`"lasting value"` at L215 -> M3; plus mild evaluative phrasing `"Few contemporary philosophers range so freely"` at L10 -> m5).
  - Process / pipeline / tool narration: **1 MAJOR** (`"36 read works"` at L10, `"Wave 190"` at L189, `"risk audit"` and `"Wave 124's"` at L205 -> M4). L207's single plain scope note is permitted, subject to M5.
  - Choppy imperative openings / negation setups: **0**.
  - Roadmap announced before given: **1 MINOR** (L22 -> m3).
  - Nominal `"X is the practice of"` definitions: **0** (L16-L18 use people-as-subject frames `"In oracy, people navigate..."`).
  - Front-loaded `"Because"` sentence > 40 words: **1 MINOR** (L46, 43 words -> m4).
  - Rhetorical questions: **0**.
  - Third-person `"Roger Hunt's"`: **0**.
  - Restyling fidelity: No concessions, citations, or quotations were dropped during restyling relative to Stages 1-3b (aside from the accidental truncation in Q51, M2).

Style status: **REVISE** (M3, M4, m3, m4, m5).

## 8. Disclosure Check

- Comparison target: `/workspace/breunig-punctuated-equilibrium-review/pipeline/06_FINAL.md` (L167).
- Result: **PASS (byte-identical)** : 312 bytes, SHA-256 prefix `619be834`, zero AI-assistance prefix.

## 9. Sign-Off Items for Roger (Not Counted as Defects)

1. Confirm the 312-byte Disclosure paragraph (`619be834`) before publication.
2. Confirm whether Figures 1-3 will be added before Substack publication (flagged by `score_review.py`; not required by `00_BRIEF.md`).
3. Confirm the 9,321-word corpus length override (within `00_BRIEF.md`'s 9,000-11,000 target, above the 6,190-7,171 single-book band).
4. Confirm omission of Schwitzgebel's late-2026 cancer diagnosis (`BLOG-TENYEARS`, `BLOG-LOVING`) and the 8 uncited shorter roundup pieces.
5. Confirm cooptation framing as Roger's proposal and the L207 abstract-only scope note for the 13 secondary works.

## 10. Unverified Items

- None inside `04_MANUSCRIPT.md`'s claims. Per Stage 2 Section 12, the Scheler Boston signpost anecdote and the `Godfrey-Smith (2016)` PhilPapers URL remain unverified and are properly absent from `04_MANUSCRIPT.md`.
- `Stark & Pais (2020)` and `Watkins & Stark (2018)` remain ABSTRACT ONLY in Stage 2 (body pages `p. 49` and `p. 65` unverified in full text; addressed by M5).
