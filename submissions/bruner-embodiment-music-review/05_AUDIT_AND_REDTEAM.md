# Stage 5 Independent Audit and Red-Team Review: Bruner (2026)

Project: `/workspace/bruner-embodiment-music-review/`
Mode: `book-review` (applied to one online-first journal article: Emiliano Bruner, 2026, *Embodiment, Music, and Human Evolution*, *Biological Theory*, DOI `10.1007/s13752-026-00558-3`)
Audited manuscript: `pipeline/04_MANUSCRIPT.md` (SHA-256 prefix `b8172d5e`, `score_review.py` body_words: 6,538)
Audit date: January 1, 2027 (America/New_York)

## Verdict and Counts

- Verdict: **REVISE**
- CRITICAL: 0
- MAJOR: 1
- MINOR: 4

The manuscript is thoroughly grounded in Bruner's designated text, live-verified secondary sources, and `rogerSuperBuilderAlpha/algorithmacy-lab` at commit `1e41b0c3`. All 38 substantive quotations (including the three post-draft Morley 2014 quotations verified live against the publisher PDF at pp. 151-152 and the Stark & Vanden Broeck 2024 p. 16 quotation) are verbatim and accurately pinned. APA 7 in-text/reference parity is 50:50 with zero fabricated citations, zero metadata-only or NOT READ sources cited, zero dashes, zero body bold, zero `clean_prose.py` flags, and a byte-identical 312-byte disclosure (`619be834`). One MAJOR APA 7 reference-formatting defect (`et al.` used in two reference entries instead of the required APA 7 author lists) and four MINOR style/locator items require targeted edits before acceptance.

## Input Hash Verification

| File | Expected Prefix | Confirmed Prefix | Status |
| --- | --- | --- | --- |
| `pipeline/00_BRIEF.md` | `6627d2aa` | `6627d2aa` | MATCH |
| `pipeline/01_DECONSTRUCTION.md` | `3937e4ff` | `3937e4ff` | MATCH |
| `pipeline/02_RESEARCH_SYNTHESIS.md` | `f8dacb97` | `f8dacb97` | MATCH |
| `pipeline/03_ALGORITHMACY_ANALYSIS.md` | `ce3e786c` | `ce3e786c` | MATCH |
| `pipeline/03b_OUTLINE.md` | (recorded) | `571bbfb0` | RECORDED |
| `pipeline/04_MANUSCRIPT.md` | `b8172d5e` | `b8172d5e` | MATCH |
| `pipeline/HANDOFF_01.md` | (recorded) | `dc226f64` | RECORDED |
| `pipeline/HANDOFF_02.md` | (recorded) | `d1f75cfd` | RECORDED |
| `pipeline/HANDOFF_03.md` | (recorded) | `d10ca04c` | RECORDED |
| `pipeline/HANDOFF_04.md` | (recorded) | `099d8704` | RECORDED |

Note: `HANDOFF_04.md` recorded an earlier pre-edit prefix (`fe9f0610`) for `04_MANUSCRIPT.md` before the Stage 4 lead's post-draft Morley page-pin edit; the current manuscript on disk matches the dispatch prefix `b8172d5e`.

## Findings

### CRITICAL (0)

None.

### MAJOR (1)

#### M1. APA 7 section 9.8 violation: `et al.` used in two Reference entries (`Harmand et al., 2015` and `Mehr et al., 2019`)

- Location: `pipeline/04_MANUSCRIPT.md`, L198 and L214 (References).
- Why: APA 7 section 9.8 never permits `et al.` in a reference list entry. Works with up to 20 authors must list all authors; works with 21 or more authors must list the first 19 authors, followed by an ellipsis (`...`), followed by the final author (with no ampersand). Live Crossref resolution confirms that `Harmand et al. (2015)` (`10.1038/nature14464`) has 21 authors (currently truncated at author 15) and `Mehr et al. (2019)` (`10.1126/science.aax0868`) has 19 authors (currently truncated at author 13).
- Original (L198):
  `Harmand, S., Lewis, J. E., Feibel, C. S., Lepre, C. J., Prat, S., Lenoble, A., Boës, X., Quinn, R. L., Brenet, M., Arroyo, A., Taylor, N., Clément, S., Daver, G., Brugal, J.-P., Leakey, L., et al. (2015). 3.3-million-year-old stone tools from Lomekwi 3, West Turkana, Kenya. *Nature*, 521(7552), 310-315. https://doi.org/10.1038/nature14464`
- Exact revision (L198, verified live via Crossref):
  `Harmand, S., Lewis, J. E., Feibel, C. S., Lepre, C. J., Prat, S., Lenoble, A., Boës, X., Quinn, R. L., Brenet, M., Arroyo, A., Taylor, N., Clément, S., Daver, G., Brugal, J.-P., Leakey, L., Mortlock, R. A., Wright, J. D., Lokorodi, S., Kirwa, C., ... Roche, H. (2015). 3.3-million-year-old stone tools from Lomekwi 3, West Turkana, Kenya. *Nature*, 521(7552), 310-315. https://doi.org/10.1038/nature14464`
- Original (L214):
  `Mehr, S. A., Singh, M., Knox, D., Ketter, D. M., Pickens-Jones, D., Atwood, S., Lucas, C., Jacoby, N., Egner, A. A., Hopkins, E. J., Howard, R. M., Hartshorne, J. K., Jennings, M. V., et al. (2019). Universality and diversity in human song. *Science*, 366(6468), eaax0868. https://doi.org/10.1126/science.aax0868`
- Exact revision (L214, verified live via Crossref):
  `Mehr, S. A., Singh, M., Knox, D., Ketter, D. M., Pickens-Jones, D., Atwood, S., Lucas, C., Jacoby, N., Egner, A. A., Hopkins, E. J., Howard, R. M., Hartshorne, J. K., Jennings, M. V., Simson, J., Bainbridge, C. M., Pinker, S., O'Donnell, T. J., Krasnow, M. M., & Glowacki, L. (2019). Universality and diversity in human song. *Science*, 366(6468), eaax0868. https://doi.org/10.1126/science.aax0868`

### MINOR (4)

#### m1. Mild evaluative adjective in closing paragraph

- Location: `pipeline/04_MANUSCRIPT.md`, L142 (closing paragraph).
- Why: `SUBSTACK_PROSE_MODEL.md` (section 8) and `STYLE_GUIDE.md` require endings to state what the work does and where its boundary lies without grading the source. Removing `coherent` keeps the closing strictly descriptive.
- Original (L142, opening clause):
  `Bruner's article establishes a coherent somatic account of how human bodies recruit physical musical instruments through proprioceptive balance, parietal body schemes, mutual manipulability, and autotelic flow, adding tool sensing to evolutionary discussions long dominated by toolmaking and cranial anatomy (Bruner, 2026a, Abstract; "Conclusions: The Music of the Body" section).`
- Exact revision (L142, opening clause):
  `Bruner's article lays out a somatic account of how human bodies recruit physical musical instruments through proprioceptive balance, parietal body schemes, mutual manipulability, and autotelic flow, adding tool sensing to evolutionary discussions long dominated by toolmaking and cranial anatomy (Bruner, 2026a, Abstract; "Conclusions: The Music of the Body" section).`

#### m2. Mild evaluative praise phrase on a secondary source

- Location: `pipeline/04_MANUSCRIPT.md`, L61.
- Why: `especially instructive` leans toward evaluative praise rather than neutral description.
- Original (L61, third sentence):
  `Dor Shilton offers an especially instructive comparison because he also calls music a technology, yet defines it as an interactive technology centered on entrained temporal coordination between people rather than the haptic calibration between one body and one artifact (Shilton, 2022).`
- Exact revision (L61, third sentence):
  `Dor Shilton offers a direct comparison because he also calls music a technology, yet defines it as an interactive technology centered on entrained temporal coordination between people rather than the haptic calibration between one body and one artifact (Shilton, 2022).`

#### m3. Three front-loaded `Because` sentences exceeding 40 total words

- Location: `pipeline/04_MANUSCRIPT.md`, L23 (41 total words / 31 prose words), L33 (43 total words / 35 prose words), and L136 (44 total words / 34 prose words).
- Why: `SUBSTACK_PROSE_MODEL.md` flags front-loaded `Because` sentences over about 40 words as MINOR. De-fronting states the fact first without changing claim strength.
- Original (L23, final sentence):
  `Because human ecological, social, and cognitive niches strictly depend on extrasomatic artifacts, Bruner adopts the literal label "cyborgs" and frames early hominin stone use as occurring about 2 million years ago (Bruner, 2026a, "Parietal Cortex, Body Cognition, and Prosthetic Ability" section).`
- Exact revision (L23, final sentence):
  `Human ecological, social, and cognitive niches strictly depend on extrasomatic artifacts, so Bruner adopts the literal label "cyborgs" and frames early hominin stone use as occurring about 2 million years ago (Bruner, 2026a, "Parietal Cortex, Body Cognition, and Prosthetic Ability" section).`
- Original (L33, second sentence):
  `Because precentral and postcentral somatosensory maps devote disproportionate cortex to the hands and mouth, most instruments evolved for manual percussion, strings, or oral wind control, even when legs and feet join through pedals or shakers (Bruner, 2026a, "Extended Cognition and Embodied Instruments" section).`
- Exact revision (L33, second sentence):
  `Precentral and postcentral somatosensory maps devote disproportionate cortex to the hands and mouth, so most instruments evolved for manual percussion, strings, or oral wind control, even when legs and feet join through pedals or shakers (Bruner, 2026a, "Extended Cognition and Embodied Instruments" section).`
- Original (L136, fifth sentence):
  `Because human musical engagement readily shifts from exotelic effort to autotelic self-reward, platform firms can deploy inspiration-based cooptation more effectively than overt threat or blackmail to stabilize triadic participation while retaining asymmetric control (Algorithmacy Lab, 2026i; Bruner, 2026a, "Extended Cognition and Embodied Instruments" section).`
- Exact revision (L136, fifth sentence):
  `Human musical engagement readily shifts from exotelic effort to autotelic self-reward; platform firms can therefore deploy inspiration-based cooptation more effectively than overt threat or blackmail to stabilize triadic participation while retaining asymmetric control (Algorithmacy Lab, 2026i; Bruner, 2026a, "Extended Cognition and Embodied Instruments" section).`

#### m4. Incomplete journal locators in two Reference entries (`Huron, 2001` and `Shilton, 2022`)

- Location: `pipeline/04_MANUSCRIPT.md`, L202 and L242 (References).
- Why: Live Crossref metadata confirms issue `(1)` for `Huron (2001)` (`10.1111/j.1749-6632.2001.tb05724.x`) and article number `20592043221084710` for `Shilton (2022)` (`10.1177/20592043221084710`, matching L246's SAGE `Article` formatting).
- Original (L202):
  `Huron, D. (2001). Is music an evolutionary adaptation? *Annals of the New York Academy of Sciences*, 930, 43-61. https://doi.org/10.1111/j.1749-6632.2001.tb05724.x`
- Exact revision (L202):
  `Huron, D. (2001). Is music an evolutionary adaptation? *Annals of the New York Academy of Sciences*, 930(1), 43-61. https://doi.org/10.1111/j.1749-6632.2001.tb05724.x`
- Original (L242):
  `Shilton, D. (2022). Sweet participation: The evolution of music as an interactive technology. *Music & Science*, 5. https://doi.org/10.1177/20592043221084710`
- Exact revision (L242):
  `Shilton, D. (2022). Sweet participation: The evolution of music as an interactive technology. *Music & Science*, 5, Article 20592043221084710. https://doi.org/10.1177/20592043221084710`

## Check 1: Quotation Verification Table (38 of 38 VERIFIED)

All 38 substantive quotations (34 from Bruner 2026a, 3 from Morley 2014, 1 from Stark & Vanden Broeck 2024) were verified verbatim against primary sources. Two orthographic mentions of printed slips (`"Bruner et al. 2018b"` at L19 and `"Glaser"` at L33) are also confirmed verbatim in the designated text. Straight ASCII apostrophes are used in prose for typographic curly apostrophes in the source, and double quotation marks inside a Bruner quotation at L47 (`'adaptation'`) are properly converted to single quotation marks per APA 7.

| # | Line | Source | Locator Cited | Quotation Excerpt | Access Level | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | L5 | Bruner (2026a) | Abstract | "tool sensing" | FULL TEXT (section-marked) | VERIFIED |
| 2 | L5 | Bruner (2026a) | Abstract | "prosthetic ability" | FULL TEXT (section-marked) | VERIFIED |
| 3 | L13 | Bruner (2026a) | Abstract | "Technology is, in this sense, part of the process..." | FULL TEXT (section-marked) | VERIFIED |
| 4 | L13 | Bruner (2026a) | Abstract | "Music is a human universal and, as such..." | FULL TEXT (section-marked) | VERIFIED |
| 5 | L15 | Bruner (2026a) | A Natural History of Music | "bottlenecks and founder effects" | FULL TEXT (section-marked) | VERIFIED |
| 6 | L15 | Bruner (2026a) | A Natural History of Music | "adaptation" | FULL TEXT (section-marked) | VERIFIED |
| 7 | L17 | Bruner (2026a) | A Natural History of Music | "it relies at least on an additional human-only component: technology" | FULL TEXT (section-marked) | VERIFIED |
| 8 | L17 | Bruner (2026a) | A Natural History of Music | "can rely on the body alone (e.g., singing)" | FULL TEXT (section-marked) | VERIFIED |
| 9 | L19 | Bruner (2026a) | Abstract | "Interpreting the origin of music in terms of embodiment..." | FULL TEXT (section-marked) | VERIFIED |
| 10 | L21 | Bruner (2026a) | Parietal Cortex, Body Cognition, and Prosthetic Ability | "may be precisely associated with our species, Homo sapiens" | FULL TEXT (section-marked) | VERIFIED |
| 11 | L21 | Bruner (2026a) | Parietal Cortex, Body Cognition, and Prosthetic Ability | "body cognition" | FULL TEXT (section-marked) | VERIFIED |
| 12 | L23 | Bruner (2026a) | Note 1 | "includes at least two lineages, namely Homo sapiens and Homo neanderthalensis" | FULL TEXT (section-marked) | VERIFIED |
| 13 | L23 | Bruner (2026a) | Parietal Cortex, Body Cognition, and Prosthetic Ability | "cyborgs" | FULL TEXT (section-marked) | VERIFIED |
| 14 | L25 | Bruner (2026a) | Note 2 | "the only musical instrument that must be played without physical contact" | FULL TEXT (section-marked) | VERIFIED |
| 15 | L29 | Bruner (2026a) | Parietal Cortex, Body Cognition, and Prosthetic Ability | "prosthetic ability" | FULL TEXT (section-marked) | VERIFIED |
| 16 | L31 | Bruner (2026a) | Extended Cognition and Embodied Instruments | "Indeed, musical instruments accomplish a criterion of mutual manipulability (Kaplan 2012)..." | FULL TEXT (section-marked) | VERIFIED |
| 17 | L31 | Bruner (2026a) | Extended Cognition and Embodied Instruments | "constant and fine calibration between the musician and the instrument..." | FULL TEXT (section-marked) | VERIFIED |
| 18 | L35 | Bruner (2026a) | Extended Cognition and Embodied Instruments | "exotelic activities (namely, associated with productive aims)..." | FULL TEXT (section-marked) | VERIFIED |
| 19 | L37 | Bruner (2026a) | Note 3 | "as we can see the musical instrument as an extension of the musician's body..." | FULL TEXT (section-marked) | VERIFIED |
| 20 | L39 | Bruner (2026a) | Extended Cognition and Embodied Instruments | "singing and dancing could have represented the earliest forms of musical performance..." | FULL TEXT (section-marked) | VERIFIED |
| 21 | L41 | Bruner (2026a) | Conclusions: The Music of the Body | "a matter of body perception, additionally fueled by technological integration" | FULL TEXT (section-marked) | VERIFIED |
| 22 | L41 | Bruner (2026a) | Conclusions: The Music of the Body | "the natural history of music is not only a story of brains..." | FULL TEXT (section-marked) | VERIFIED |
| 23 | L47 | Bruner (2026a) | A Natural History of Music | "adaptation" | FULL TEXT (section-marked) | VERIFIED |
| 24 | L47 | Bruner (2026a) | A Natural History of Music | "in a wide sense, that is, as changes associated with natural selection..." | FULL TEXT (section-marked) | VERIFIED |
| 25 | L47 | Bruner (2026a) | Parietal Cortex, Body Cognition, and Prosthetic Ability | "can influence evolutionary fitness (reproductive success)... becoming an 'adaptation'" | FULL TEXT (section-marked) | VERIFIED |
| 26 | L49 | Bruner (2026a) | Abstract | "can have facilitated" | FULL TEXT (section-marked) | VERIFIED |
| 27 | L49 | Bruner (2026a) | Abstract | "can offer a complementary view" | FULL TEXT (section-marked) | VERIFIED |
| 28 | L49 | Bruner (2026a) | Extended Cognition and Embodied Instruments | "should also have played a crucial role in the evolution of music" | FULL TEXT (section-marked) | VERIFIED |
| 29 | L53 | Bruner (2026a) | Parietal Cortex, Body Cognition, and Prosthetic Ability | "first cyborg" | FULL TEXT (section-marked) | VERIFIED |
| 30 | L59 | Bruner (2026a) | A Natural History of Music | "human-only component" | FULL TEXT (section-marked) | VERIFIED |
| 31 | L59 | Bruner (2026a) | Extended Cognition and Embodied Instruments | "could have represented the earliest forms of musical performance" | FULL TEXT (section-marked) | VERIFIED |
| 32 | L59 | Morley (2014) | pp. 151-152 (exact: p. 152) | "constitute an accessory" | FULL TEXT (publisher PDF fetched live) | VERIFIED |
| 33 | L59 | Morley (2014) | pp. 151-152 (exact: p. 152) | "the origins of musical behaviour would not have relied upon the invention of instruments" | FULL TEXT (publisher PDF fetched live) | VERIFIED |
| 34 | L59 | Morley (2014) | pp. 151-152 (exact: p. 151) | "an embodied activity, not purely an auditory phenomenon" | FULL TEXT (publisher PDF fetched live) | VERIFIED |
| 35 | L77 | Bruner (2026a) | Extended Cognition and Embodied Instruments | "constant and fine calibration between the musician and the instrument" | FULL TEXT (section-marked) | VERIFIED |
| 36 | L77 | Bruner (2026a) | Extended Cognition and Embodied Instruments | "trust and reliability in the tool's response" | FULL TEXT (section-marked) | VERIFIED |
| 37 | L77 | Bruner (2026a) | Extended Cognition and Embodied Instruments | "a clear procedural transparency on how the sound is generated" | FULL TEXT (section-marked) | VERIFIED |
| 38 | L81 | Stark & Vanden Broeck (2024) | p. 16 | "a Möbius-like topology with no inside or outside" | FULL TEXT (PDF p. 16 verified) | VERIFIED |

Morley (2014) live PDF check: fetched `https://www.isita-org.com/jass/Contents/2014vol92/Morley/Morley.pdf` (HTTP 200, 32 pages). Verified exact wording and printed page numbers: `"an embodied activity, not purely an auditory phenomenon"` appears on printed p. 151 (PDF p. 5); `"constitute an accessory"` and `"the origins of musical behaviour would not have relied upon the invention of instruments"` appear on printed p. 152 (PDF p. 6). The combined pin `(Morley, 2014, pp. 151-152)` at L59 is accurate.

## Check 2: Citation Parity and Live Metadata Verification

- In-text to Reference parity: **50:50** (0 missing in references, 0 uncited references, 0 unsorted multi-work citation groups, strict APA 9.45 alphabetical reference order).
- 2026a/2026b disambiguation: **PASS**. `Bruner (2026a)` is the online-first *Biological Theory* target article (`Embodiment, music, and human evolution`); `Bruner (2026b)` is `Precuneus and superior parietal lobule: Morphology and evolution in the human genus`, *Brain, Behavior and Evolution*, 101(3), 161-183 (volume, issue, and pages verified live via PubMed ID `41662307`). Alphabetical title order (`E` before `P`) follows APA 7 section 9.47.
- Gaser & Schlaug (2003): **PASS**. Verified live via Crossref (`10.1523/jneurosci.23-27-09240.2003`): Christian Gaser & Gottfried Schlaug, *Journal of Neuroscience*, 23(27), 9240-9245. Body L33 accurately notes Bruner's running-text misspelling (`Glaser`) while citing the corrected form.
- `Bruner et al. 2018b`: **PASS**. Appears once (L19) strictly as an unresolved in-text citation in Bruner's article, never as a citation or reference entry.
- Live DOI / URL resolution: All 39 external DOIs resolved live via Crossref / `doi.org`; `Cashmore et al. (2008)` PDF URL verified HTTP 200; `Csíkszentmihályi (1990)` confirmed as Harper & Row book; all 9 `Algorithmacy Lab (2026a-i)` repo paths verified live on GitHub at commit `1e41b0c3`.
- Metadata-only / NOT READ guard: **PASS**. Cross-checked all 40 non-Lab external references against `02_RESEARCH_SYNTHESIS.md` (63-source registry). Zero `METADATA ONLY` or `NOT READ` sources are cited. The 21 `ABSTRACT ONLY` sources match the exact 21 listed in the manuscript's plain scope note at L140. All 19 full names of authors named in body prose match live Crossref/PubMed records.
- Plain page numbers and hyphens: **PASS**. Zero en dashes or star pagination in page ranges.
- Remaining citation defects: **M1** (`Harmand et al., 2015` and `Mehr et al., 2019` `et al.` truncation) and **m4** (`Huron, 2001` issue `(1)` and `Shilton, 2022` article number).

## Check 3: Coverage, Upstream Fidelity, and Lab Grounding

- Bruner section coverage: **COMPLETE**. Covers Abstract, *A Natural History of Music*, *Parietal Cortex, Body Cognition, and Prosthetic Ability*, *Extended Cognition and Embodied Instruments*, *Conclusions: The Music of the Body*, Notes 1-3, and Figures 1-3 (from captions only, with no invented visual details).
- Upstream fidelity (`01` through `03b`): **PASS**. Preserves all Stage 1 tensions (T1-T4, T6-T9), Stage 2 empirical/chronological checks (Shea 1.7 Ma / 0.3 Ma, Lomekwi 3.3 Ma, Hohle Fels 35 ka vs. 40 ka calibrated, Neanderthal comparative paleoneurology, Savage vs. Mehr vs. Morley vs. Fitch vs. Killin vs. Shilton), and Stage 3's two integrations, one revision, two rejections, four propositions, three open questions, and three methodological cautions without altering claim strength.
- Lab grounding (`rogerSuperBuilderAlpha/algorithmacy-lab`, commit `1e41b0c3`): **VERIFIED**. All 9 cited paths (`2026a` through `2026i`) exist at commit `1e41b0c3`, and every numerical figure in L89, L91, L93, L99, L107, L109, L111, and L140 matches `FINDINGS.md`, `README.md`, or exact 5-gate means in `results/summary.json` to the fourth decimal place (`2026a`: 150 systems, 16 states, 100.0%, 0.0%, 30.0%; `2026b`: 0.1480 to 0.0000, 1.0000 to 0.5227, 0.0974, 0.0871, 0.6478; `2026c`: 0.0063; `2026d`: 0.6543 to 0.5306, 0.0711 to 0.0000, 0.0423, 0.6666; `2026e`: 0.1807 to 0.0682, 0.0768 to 0.1072, 0.0000; `2026f`: 0.0000, 0.1074 to 0.1259, 0.5906 to 0.3338; `2026g`: 0.0%, 35.9%; `2026h`: 24 systems, -0.3841, 0.1562, -0.1321; `2026i`: 0.0000, 0.1489, 0.00, 0.0703, 0.7750). Every lab result is explicitly labeled in-silico on small 3-node to 6-node Boolean models with a wide empirical validation gap, zero `Wave N` labels appear in the body, and triad exits are explicitly never recommended.

## Check 4: Theory Fidelity

- Roger's December 19 definitions (`ARCHITECTURE.md`, L423-429): **PASS**. L65-67 preserve all three definitions verbatim in people-as-subject frames (oracy: `an ostensive, parochial, directly dyadic environment`; literacy: `a symbolic, representational, moderated dyadic environment`; algorithmacy: `an opaque, cooptive, irreducible (fully mediated) triadic environment`), with exact competencies, interpretive moves/stance, and records of thought, and accurately flag the adjective-to-condition pairing as a helpful heuristic rather than a settled rule.
- Numeracy model, not Ong: **PASS**. Uses Peters et al. (2006) and Reyna & Brainerd (2023) at L67, L97, L99, L134, L136, and L138, explicitly rejecting Walter Ong's media-evolution theory.
- Algorithmacy distinct from legibility: **PASS**. Stated explicitly at L9, L67, L85, L91, and L111.
- Möbius credit: **PASS**. Cited identically as `(Stark & Pais, 2020; Stark & Vanden Broeck, 2024, p. 16; Watkins & Stark, 2018)` at L67, L81, and L103, with no page pins on the two abstract-only companions and all three verified reference entries matching live metadata.
- No AI or organizational minds: **PASS**. Explicit commitment at L9 and L87; phi used strictly as a causal-irreducibility index.
- Cooptation framed as Roger's proposal: **PASS**. Explicitly framed as `my own theoretical proposal` at L103, ruled out for prehistoric instruments at L105, and stated as testable hypotheses for platform firms at L107-111.

## Check 5: Faithfulness and Adversarial Read

Exegesis fairness: The review is fair to Bruner's hedged claims. T1 (wide vs. selected sense of `adaptation`, L47), T2 (modal tightening from `can have facilitated` to `should also have played a crucial role`, L49), and T3 (2 Ma `first cyborg` vs. Shea's 1.7 Ma habitual / 0.3 Ma obligatory thresholds and Lomekwi 3.3 Ma, L53) are reconstructed accurately from Bruner's own wording without straw-manning. The algorithmacy analysis stays disciplined by ruling out cooptation for prehistoric instruments (L105), rejecting a crude physical-vs-digital binary (L79, L132), and stating the Pleistocene-to-platform timescale gap explicitly (L140).

### Ranked Adversarial Objections

1. **High damage (Domain-bridge overreach): Paleoneurological tool sensing operates on somatic-motor milliseconds and hominin evolutionary timescales, whereas algorithmic music platforms operate on commercial market-design and legal-governance timescales; using Bruner's procedural transparency as the analytical hinge risks treating an acoustic-ergonomic property as if it were a political-economic governance variable.**
   - What answers it: The manuscript already hedges this at L134 and L140, but the hinge holds only as a *negative boundary argument* (showing why an ergonomic criterion that works in dyadic sound production cannot be imported as a platform governance remedy), not as a claim that streaming platforms break human parietal cortex. Keeping that negative-boundary framing explicit prevents conflation.
2. **Medium-high damage (Empirical gap in the streaming analogy): The four-node streaming model (`Algorithmacy Lab, 2026a`) is a small Boolean network with no empirical royalty dataset, real streaming elasticity, or listener behavioral data, so claiming that payout reform alone cannot guarantee musician inclusion rests on a formal analogy rather than music-industry econometrics.**
   - What answers it: The manuscript appropriately labels all lab results as in-silico small-model analogies with a wide empirical validation gap (L87, L140) and frames the payout claim as a falsifiable proposition (L136). Empirical streaming-platform payout studies would be required to test the proposition in live markets.
3. **Medium damage (Abstract-only reliance on 21 secondary sources): Key evolutionary and neurophysiological counterweights (Shea 2017, Harmand et al. 2015, Conard et al. 2009, Neubauer et al. 2018, Schoenemann et al. 2026, Gaser & Schlaug 2003, Iriki et al. 1996, Miller et al. 2018) were read at abstract depth only, so subtle methodological caveats inside those full texts could nuance the critique of Bruner's chronology and parietal-expansion claims.**
   - What answers it: L140 discloses the 21-source scope boundary transparently and restricts every attribution to abstract-verified claims. Full-text verification of Shea (2017) and Schoenemann et al. (2026) would strengthen any subsequent journal revision.
4. **Low-medium damage (Hybrid electronic/networked instruments): Between standalone offline synthesizers and cloud streaming platforms sit networked collaborative DAWs, MIDI controllers with firmware telemetry, and live-coded generative instruments that blur the dyad/triad boundary.**
   - What answers it: L79-81 define the threshold by adaptive third-party firm mediation rather than electricity, which cleanly classifies networked telemetry systems according to whether an external firm adapts response rules mid-exchange.

## Check 6: Hygiene (Reported Separately)

- Em dashes (`U+2014`): **0** (PASS)
- En dashes (`U+2013`): **0** (PASS)
- Spaced hyphens / double hyphens in prose: **0** (PASS; only `| --- |` markdown table divider at L118)
- Bold in body prose: **0** (PASS)
- Formulaic `not X, but Y`: **0** (PASS; L132 uses natural `X, not Y`)
- `clean_prose.py pipeline/04_MANUSCRIPT.md --inspect`: **0 flags** (`length: 61518`, `total_flagged: 0`, PASS)
- Title subtitle check: **PASS** (`# Embodied Music Under Algorithmacy`, no subtitle)
- **Explicit ruling on H2 section heading colon (`From Embodied Dyads to Opaque Triads: An Algorithmacy Reading`, L63):** **NOT A DEFECT.** Per `/workspace/review-style-corpus/STYLE_GUIDE.md` (L207, L214), the no-subtitle norm governs the article title and Substack subtitle field, not H2 section headings. Multiple published late exemplars in `/workspace/review-style-corpus/roger_gemini_final/` use colons in H2 headings (for example, `Comparative Synthesis: FUSE and Algorithmacy` in *Building Word Meanings*; `Comparative Synthesis: Dyadic Attribution Versus Triadic Governance` in *Mental Capacities and Moral Standing*; `3. Reconstructing the Book: From Explanatory Essentialism to Embodied Rationalism` and `9. Comparative Matrix: Aristotle's Cognitive Soul and Algorithmacy` in *Aristotle on Human Thought*). No replacement is required.

## Check 7: Style (Reported Separately)

A clean hygiene count is not a style pass. Audited against `/workspace/academia-research-pipeline/SUBSTACK_PROSE_MODEL.md` (including section 8), `/workspace/review-style-corpus/STYLE_GUIDE.md`, and late exemplars (*Adaptationism Under Algorithmacy*, *Causation Under Algorithmacy*, *Building Word Meanings*, *Mental Capacities and Moral Standing*):

- `score_review.py` metrics: **100.0% band score** across all nine metrics; `body_words = 6,538` (inside 6,190-7,171 band); `authorial_I_per_1000w = 1.99` (inside 0.14-2.75 band); `avg_sentence_words = 28.6` (band 23.8-29.7); `avg_paragraph_words = 113.8` (band 91.2-125.6); `headings = 11` (band 9-17); `citations_per_1000w = 28.14` (band 26.01-32.16); `hedges_per_1000w = 2.6` (band 1.37-4.36); `rather_than_per_1000w = 2.29` (band 1.62-3.72); `semicolons_per_1000w = 10.86` (band 4.8-11.72).
- MAJOR style checks: 0 ordinal chains (>2), 0 editorial `we/our/us` outside quotes, 0 process narration (`Below, I`, `Next, I`, `cover to cover`), 0 choppy imperative openings, 0 negation setups, 0 tool/file/access-level/audit jargon in body or headings (`PyPhi` matches late exemplar `01_theoretical-phenomenology.txt`; one plain scope note at L140 is permitted), 0 third-person `Roger Hunt's`. (`score_review.py`'s two praise warnings, `beautiful` and `rewarding`, occur strictly inside Bruner's verbatim quotations at L35 and L41.)
- MINOR style findings logged above: **m1** (L142 `coherent` in closing paragraph), **m2** (L61 `especially instructive`), and **m3** (three front-loaded `Because` sentences >40 total words at L23, L33, L136).
- Proofreading: 0 lowercase sentence starts, 0 doubled words, 0 wrong page/section pins, nothing dropped in restyling.

## Check 8: Disclosure

- Status: **PASS**. The disclosure paragraph at L146 is **312 bytes**, SHA-256 prefix `619be834`, **byte-identical** to `/workspace/schwitzgebel-corpus-review/pipeline/06_FINAL.md` (and Breunig `06_FINAL.md`), with no AI-assistance prefix.

## Check 9: Figures

- Status: **CONFIRMED (no defect)**. No Bruner figures are reproduced in the manuscript; Figures 1-3 of Bruner (2026a) are referenced strictly from their captions.

## Sign-Off Items for Roger

1. **Disclosure statement (L146):** Confirm the standard 312-byte disclosure statement before Substack publication.
2. **Figures 1-3 and Table 1 caption/image:** Confirm whether to add original pipeline Figures 1-3 and convert Table 1 into a captioned image for Substack publication (`00_BRIEF.md` does not require them; `score_review.py` notes their absence).
3. **Cooptation framing (L103-111):** Confirm that the four-modality cooptation framework (threat, blackmail, inspiration, reason) is framed as your own proposal at the right register.
4. **Secondary-source scope note (L140):** Confirm you are comfortable publishing with the plain scope note disclosing abstract-level reading for 21 secondary references.

## Unverified Items

- None in the cited references or quotations: all 38 quotations, all 39 external DOIs, `Cashmore et al. (2008)`, `Csíkszentmihályi (1990)`, `Bruner (2026b)` print pagination, `Morley (2014)` pp. 151-152, `Stark & Vanden Broeck (2024)` p. 16, and all 9 `Algorithmacy Lab (2026a-i)` paths and metrics were verified live. The 21 `ABSTRACT ONLY` secondary works were not read in full text, as disclosed at L140.
