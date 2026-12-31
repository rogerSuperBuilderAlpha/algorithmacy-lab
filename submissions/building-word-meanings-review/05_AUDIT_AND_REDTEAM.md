# Stage 5 Audit and Red-Team Review: Building Word Meanings Under Algorithmacy

- Project: building-word-meanings-review
- Mode: book-review (full cover-to-cover algorithmacy review of a journal article)
- Audited manuscript: pipeline/04_MANUSCRIPT.md (SHA-256 prefix d4b3660a)
- Primary source: source/rodd_2026_building_word_meanings.page-marked.txt (Rodd, 2026, pp. 1-12, offset 0)
- Audit date: December 30, 2026 (America/New_York)
- Verdict: REVISE
- Finding counts: 0 CRITICAL, 2 MAJOR (M1-M2), 6 MINOR (m1-m3 citation/mechanical, h1 hygiene, s1-s2 Substack style)

## 1. Executive Summary and Verdict

Verdict: REVISE. The manuscript (8,659 words total; 7,251 words before References) is well structured, covers all twelve pages of Rodd (2026) accurately, maintains strict 51:51 APA 7 bidirectional citation parity, keeps all 24 direct quotation occurrences verbatim against the page-marked PDF text, honors advance-online status with zero placeholder volume or issue strings, stays inside verified FULL TEXT and ABSTRACT ONLY boundaries without citing any METADATA ONLY works, and verifies every numeric metric across all ten commit-pinned Algorithmacy Lab studies at commit 1e41b0c3.

Two MAJOR bibliographic errors carried over from Stage 2 require revision before acceptance: L181 assigns the wrong co-author list to Blott et al. (2022), and L207 duplicates the fourth author's surname onto the seventh author of Goldstein et al. (2022), writing Schain, S. A. instead of Nastase, S. A. Six MINOR findings also warrant cleanup: a comma-capital punctuation typo on L55 (m1), an over-broad page locator and minor paraphrase slip on L69 (m2), a missing issue number on Nation (2017) on L223 (m3), two uses of the watched verb highlight(s) plus trailing line spaces (h1), three dense sentences of 62 to 68 words (s1), and mild closing praise phrasing on L149 (s2).

## 2. Verified Input Hashes (8-Character Prefixes)

- pipeline/00_BRIEF.md: 5e8142fd
- source/SOURCE_NOTE.md: b2eccae5
- pipeline/01_DECONSTRUCTION.md: f87cc1da
- pipeline/02_RESEARCH_SYNTHESIS.md: 1c177601
- pipeline/03_ALGORITHMACY_ANALYSIS.md: 9bfcc4f8
- pipeline/03b_OUTLINE.md: af2234c4
- pipeline/04_MANUSCRIPT.md: d4b3660a
- pipeline/HANDOFF_04.md: d2a773bc

## 3. Findings by Severity

### CRITICAL (0)

None.

### MAJOR (2)

#### M1 (Citation / Author List): Wrong co-author list for Blott et al. (2022)
- Location: L181 (References)
- Original text: Blott, L. M., Gowenlock, A., Tan, S. Y., Qu, C., Rodd, J. M., & Warren, J. E. (2022). Learning about the meanings of ambiguous words: Evidence from a word-meaning priming paradigm with short narratives. *PeerJ*, 10, e14070. https://doi.org/10.7717/peerj.14070
- Evidence: Independent Crossref resolution of DOI 10.7717/peerj.14070 (PeerJ, vol. 10, e14070, published October 19, 2022) returns exactly four authors: Lena M. Blott, Oliver Hartopp, Kate Nation, and Jennifer M. Rodd. The six-author list in L181 came from an upstream Stage 2 slip mixing in co-authors from a different Blott et al. paper.
- Concrete revision: Replace L181 with: Blott, L. M., Hartopp, O., Nation, K., & Rodd, J. M. (2022). Learning about the meanings of ambiguous words: Evidence from a word-meaning priming paradigm with short narratives. *PeerJ*, 10, e14070. https://doi.org/10.7717/peerj.14070
- Note: All in-text citations (Blott et al., 2022) remain valid under APA 7 because four authors still take et al.

#### M2 (Citation / Author List): Wrong seventh author surname in Goldstein et al. (2022)
- Location: L207 (References)
- Original text: Goldstein, A., Zada, Z., Buchnik, E., Schain, M., Price, A., Aubrey, B., Schain, S. A., Feder, A., Emanuel, D., Cohen, A., Jansen, A., Gazula, H., Choe, G., Rao, A., Kim, C., Casto, C., Fanda, L., Doyle, W., Friedman, D., ... Hasson, U. (2022).
- Evidence: Independent Crossref resolution of DOI 10.1038/s41593-022-01026-4 (32 authors total) returns the seventh author as Samuel A. Nastase (Nastase, S. A.), not Schain, S. A. The fourth author's surname (Mariano Schain) was duplicated onto the seventh author in Stage 2 and copied into L207. The other eighteen of the first nineteen authors and the final author (Uri Hasson) match Crossref exactly under APA 7 Section 9.8.
- Concrete revision: On L207, replace Schain, S. A. with Nastase, S. A.

### MINOR: Citations, Source Precision, and Mechanics (3)

#### m1 (Mechanical / Punctuation): Comma instead of period before capitalized sentence start
- Location: L55
- Original text: Without explicit weighting rules, a verbal settling account can accommodate almost any behavioral speedup or delay after the fact, That gap matters acutely when examining how human comprehension fares inside algorithmically curated text.
- Evidence: Typographical punctuation error joining two independent sentences with a comma followed by capitalized That.
- Concrete revision: Replace after the fact, That gap matters acutely with after the fact. That gap matters acutely

#### m2 (Source Precision / Page Pin): Over-broad page locator and added detail on L69
- Location: L69
- Original text: Under the phenomenological condition, Rodd's recurring examples presuppose either an ostensive shared physical scene, such as recalling a friend's pink plastic suitcase from an earlier chat, or an authored passage whose provenance is visible to the reader, such as a sentence clarifying that an organ is loud (Rodd, 2026, pp. 4, 6).
- Evidence: In source/rodd_2026_building_word_meanings.page-marked.txt, both examples appear on p. 4: SUITCASE cuing an earlier conversation about a specific suitcase with bound features pink and plastic (p. 4), and 'the ORGAN is loud' (p. 4). The word organ does not appear anywhere on p. 6 (p. 6 uses BACKPACK with is pink and TRUNK). In addition, p. 4 says an earlier conversation about a specific suitcase without mentioning a friend.
- Concrete revision: Replace recalling a friend's pink plastic suitcase from an earlier chat ... (Rodd, 2026, pp. 4, 6) with recalling a specific pink plastic suitcase from an earlier conversation ... (Rodd, 2026, p. 4).

#### m3 (APA 7 Reference Formatting): Missing issue number for Nation (2017)
- Location: L223 (References)
- Original text: Nation, K. (2017). Nurturing a lexical legacy: Reading experience is critical for the development of word reading skill. *npj Science of Learning*, 2, 3. https://doi.org/10.1038/s41539-017-0004-7
- Evidence: Crossref metadata for 10.1038/s41539-017-0004-7 assigns volume 2, issue 1, article number 3. Under APA 7 Section 9.25, include the issue number in parentheses whenever the journal assigns one.
- Concrete revision: Change *npj Science of Learning*, 2, 3. to *npj Science of Learning*, 2(1), 3.

### MINOR: Prose Hygiene (1)

#### h1 (Hygiene / Watched AI Verb and Trailing Whitespace)
- Location: L5, L109 (watched verb); L41, L85, L89, L97, L133, L139, L145 (trailing spaces)
- Original text: L5: and highlights the effortful asymmetry of postdictive revision (Rodd, 2026, pp. 2-4). L109: Three commit-pinned lab studies highlight formal limits and unresolved tensions that algorithmacy itself must confront honestly.
- Evidence: highlight(s) is on the watched AI-tell verb list in ai-prose-hygiene.md (whereas Highlights on L23 and key figure on L39 are Rodd's own publisher labels and should stay unchanged). Seven paragraph lines also end with a stray trailing space.
- Concrete revision: On L5, replace highlights with identifies. On L109, replace highlight with expose. Strip trailing spaces on L41, L85, L89, L97, L133, L139, and L145.

### MINOR: Substack Style Match (2)

#### s1 (Style / Sentence Length): Three dense 62-to-68-word sentences
- Location: L39 (67 words), L47 (68 words), L111 (two consecutive sentences of 62 and 64 words)
- Original text: L39: Turning to lexical-semantic novelty on pages 9 and 10, Rodd traces how repeated encounters... L47: Across Rodd's own research program, recent narrative or experimental exposure reliably biases... L111: In the counterfactual accountability study across 24 triadic systems, strict macro-level capture actually correlates negatively...
- Evidence: SUBSTACK_PROSE_MODEL.md favors shorter, clearer sentences over packed 65-word multi-clause chains, especially when carrying multiple citations or statistical parentheticals.
- Concrete revision: Split L39 into two sentences after episodic traces. Split L47 into two sentences after 24 hours. Split the second sentence of L111 into two sentences after Pearson -0.3478).

#### s2 (Style / Closing Evaluative Adjectives): Mild grading phrasing in final paragraph
- Location: L149
- Original text: Rodd gives cognitive science a clear, compact synthesis of why human word meanings stay both shareable and adaptable across a lifetime
- Evidence: SUBSTACK_PROSE_MODEL.md flags endings that grade or praise the source. While mild, clear, compact synthesis leans toward book-jacket grading.
- Concrete revision: Replace a clear, compact synthesis of why with a unified dyadic account of why.

## 4. Detailed Verification Tables

### 4.1 Direct Quotations and Page Locators (Rodd, 2026)

All 24 direct quotation occurrences (19 unique strings plus 5 exact repeats) were checked directly against source/rodd_2026_building_word_meanings.page-marked.txt (FULL TEXT, offset 0, normalizing only PDF fi/fl ligatures and curly apostrophes). All 24 are VERIFIED verbatim on their cited pages:

| Line | Quotation (abbreviated) | Cited Page | Source Page | Status | Access |
| --- | --- | --- | --- | --- | --- |
| L23 | The FUSE (Flexible Use of Semantic and Episodic knowledge) model | p. 1 | p. 1 | VERIFIED | FULL TEXT |
| L23 | offers a unified account of stability and flexibility in word meaning | p. 1 | p. 1 | VERIFIED | FULL TEXT |
| L25 | aims to explain the coexistence of stability and flexibility in word meanings | pp. 1-2 | p. 1 | VERIFIED | FULL TEXT |
| L27, L53 | The mental lexicon remains at the heart of this framework | p. 2 | p. 2 | VERIFIED | FULL TEXT |
| L27 | complex constellations of semantic features within a highly structured semantic space | p. 2 | p. 2 | VERIFIED | FULL TEXT |
| L29 | they actively shape a word's interpretation | p. 3 | p. 3 | VERIFIED | FULL TEXT |
| L29, L75 | FUSE is currently underspecified regarding postdictive revision, which is likely to be less automatic and more effortful | p. 4 | p. 4 | VERIFIED | FULL TEXT |
| L31 | incoming words can act as retrieval cues | p. 4 | p. 4 | VERIFIED | FULL TEXT |
| L33 | a dynamic, competitive settling process | p. 5 | p. 5 | VERIFIED | FULL TEXT |
| L35 | over 80% of common English words have multiple dictionary entries | pp. 6-7 | p. 6 | VERIFIED | FULL TEXT |
| L37 | the meaning intended by the speaker | p. 7 | p. 7 | VERIFIED | FULL TEXT |
| L39 | contextual predictions must entirely compensate for absent lexical knowledge and episodic associations | p. 8 | p. 8 | VERIFIED | FULL TEXT |
| L41, L83 | contextualized embeddings that reflect a word's meaning in its current context | p. 7 | p. 7 | VERIFIED | FULL TEXT |
| L43 | have pervasive, obligatory roles in word-meaning access | p. 10 | p. 10 | VERIFIED | FULL TEXT |
| L43, L53 | stored lexical-semantic knowledge does not have a primary, privileged role | p. 10 | p. 10 | VERIFIED | FULL TEXT |
| L53 | Are the contributions of FUSE's three components automatic and obligatory, or are they subject to strategic control? | pp. 4, 10 | p. 10 | VERIFIED | FULL TEXT |
| L55 | While FUSE is largely shaped by evidence from studies of (concrete) nouns | pp. 8, 10 | p. 10 | VERIFIED | FULL TEXT |
| L83 | across diverse language tasks and their sensitivity to linguistic variables that also influence human behavior [21,78], although see [79,80] | p. 7 | p. 7 | VERIFIED | FULL TEXT |
| L83 | However, many deployed LLM systems incorporate external memory (e.g., conversation history) that allows recent, situation-specific information to influence processing without altering the model's underlying representations | p. 7 | p. 7 | VERIFIED | FULL TEXT |
| L87 | although see [79,80] | p. 7 | p. 7 | VERIFIED | FULL TEXT |

Additional Rodd (2026) factual checks: zero mentions of verbatim or gist across all 12 pages (VERIFIED); uncited over-80% figure on p. 6 (VERIFIED); unclosed parenthesis in Figure I diagram on p. 6 `(Orthography/Phonology e.g., 'feather'` (VERIFIED); mixed singular/plural declaration on p. 11 `I, the author, declare that we have no related financial...` (VERIFIED); seven Outstanding questions spanning pp. 10-11 (VERIFIED); Rodd cites Devlin et al. (2019) and Ethayarajh (2019) as arXiv preprints on p. 12 alongside Duan et al. (2024) and Grindrod & Grindrod (2025) (VERIFIED); advance online status with zero placeholder Vol. xx, No. xx strings (VERIFIED). One page-pin defect caught: L69 cites pp. 4, 6 when both examples appear on p. 4 only (m2).

### 4.2 Citations, APA 7 Compliance, and Source Depth Boundaries

- Bidirectional parity: 51 unique in-text citations to 51 Reference entries (10 Algorithmacy Lab commit-pinned data files + 41 external scholarly works). Zero uncited references; zero missing entries.
- Alphabetical ordering: References L155-L255 are strictly alphabetical under APA 7 Section 9.46 (including Nieuwland et al., 2020 [Arkhipova] before Nieuwland et al., 2018 [Politzer-Ahles] before Nieuwland & Van Berkum, 2006 [Van Berkum], and Algorithmacy Lab 2026a-2026j by title under Section 9.47). Every multi-work parenthetical citation in the body is strictly alphabetical under Section 8.12.
- Placement: Zero mid-sentence parenthetical citations or standalone mid-sentence page pins.
- Independent DOI and metadata resolution: All 41 external DOIs were resolved via Crossref, DataCite, Europe PMC, and arXiv. 38 of 41 matched all metadata fields cleanly (including Antonello & Huth, 2024, confirmed on Europe PMC as Neurobiology of Language 5(1), 64-79; Nieuwland et al., 2018, 23 authors formatted cleanly with first 19 + ellipsis + Huettig, F.; and all three arXiv preprints Azizpour et al. 2025 v2, Duan et al. 2024 v1, Grindrod & Grindrod 2025 v1 explicitly labeled as unrefereed preprints in body prose). Three discrepancies were found and logged above: M1 (Blott et al., 2022 wrong co-authors), M2 (Goldstein et al., 2022 wrong 7th author surname), and m3 (Nation, 2017 missing issue 1).
- Source depth boundaries: All 12 cited ABSTRACT ONLY works (Curtis et al., 2022; Devlin et al., 2019; Frisson & Pickering, 2007; Gaskell et al., 2019; Huettig et al., 2022; Mak et al., 2025; Nicenboim et al., 2020; Nieuwland & Van Berkum, 2006; Peters et al., 2006; Pickering & Gambi, 2018; Rodd, 2020; Rodd et al., 2016) stay strictly inside abstract-verified claims. Zero METADATA ONLY works from Stage 2 are cited.

### 4.3 Lab Grounding (Commit 1e41b0c3)

All 10 Algorithmacy Lab references (2026a-2026j) were fetched directly from raw.githubusercontent.com at commit 1e41b0c3 (HTTP 200 on all 10 summary.json files; zero AI-drafted memos or unmerged PRs cited). Every cited numerical value was independently recomputed from the raw JSON files and verified:
- 2026a (L97): 0.9050, 0.5226, 0.3451, 0.0000, 0.1230, 0.6088 (6/6 VERIFIED).
- 2026b (L79): 0.0688, 0.2917, 0.7307, plus uniform stale memory and catastrophic forgetting reset driving E_pi_phi_s to 0.0000 (VERIFIED).
- 2026c (L79): 0.6479, 0.4961, 0.7521, 0.0950, 0.2917, 0.7065 (6/6 VERIFIED).
- 2026d (L77): 35.9% (0.358628) XOR and 85.3% (0.852918) AND at asymmetric coupling (0.75, 1.00), with model cooption distinguished from coordinative cooptation (VERIFIED).
- 2026e (L99): 0.6478, 0.5150, 0.8065, 0.0762, 0.6592, and 0.0000 on unilateral regimes (VERIFIED).
- 2026f (L111): Spearman -0.1321, Pearson -0.3478, Pearl-Shapley Spearman 1.0000, IIT singleton Spearman -0.3841 across 24 systems (4/4 VERIFIED).
- 2026g (L95): 0.6543, 0.5306, 0.0711, 0.0000, 0.2140, 0.2845, 0.6369, 0.6666, 0.8520 (9/9 VERIFIED).
- 2026h (L97): 2.5416, 1.0063, 0.6982, 0.8467 (4/4 VERIFIED).
- 2026i (L109): 0.1476 (mean across 5 gates with MAJORITY WSC = 0) to 0.6595, 0.6654 to 0.6459, 0.6030 to 0.4175, 0.7854, 0.7340, and mediator-noise caveat stated (VERIFIED).
- 2026j (L111): 0.0974, 0.5227, 0.4465, plus slider-vs-refactoring tension explicitly flagged (VERIFIED).
- Scope discipline: All lab citations are framed strictly as minimal in-silico Boolean analogies with explicit validation gaps, zero-integration regimes are flagged as possible triad exits rather than remedies, and zero consciousness or mind claims are made.

### 4.4 Coverage, Upstream Fidelity, and Theory Fidelity

- Coverage: Covers abstract, Highlights, all sections and subsections of Rodd (2026), Boxes 1 and 2, Figures 1, I, and 2, Concluding remarks, all seven Outstanding questions, Declarations, and Box 2 reference patterns. Matches Stage 1 coverage log and 00_BRIEF.md inputs cleanly.
- Theory fidelity: Roger's December 19, 2026 definitions of oracy, literacy, and algorithmacy are stated accurately in people-as-subject form on L59; the three parallel conditions and interpretive mapping caveat appear on L61; numeracy refactoring (Peters et al., 2006; Reyna & Brainerd, 2023) is used rather than Ong; algorithmacy is explicitly separated from legibility (L63, L93, L107, L143); Möbius form is attributed to Stark & Vanden Broeck (2024, p. 16) noting earlier organizational work (L63); and zero consciousness, sentience, or mind claims are made for AI, algorithms, platforms, or organizations (L65, L93, L143).

### 4.5 Prose Hygiene vs. Substack Style (Reported Separately)

- Prose hygiene: clean_prose.py --inspect returned 0 flags (length 65,933 chars). Zero em dashes, zero en dashes, zero spaced-hyphen dashes, zero body bold outside Keywords, zero formulaic not-X-but-Y constructions, zero double periods, no subtitle in title, and disclosure placeholder `[Roger to state his own review and changes]` intact on L151. Two minor hygiene items: watched verb highlight(s) on L5 and L109 plus trailing whitespace on 7 lines (h1), and punctuation typo `, That` on L55 (m1).
- Substack style match (against SUBSTACK_PROSE_MODEL.md including Section 8, adaptationism-under-algorithmacy.md, and causation-under-algorithmacy.md): Zero MAJOR style defects (no First/Second/Third chains, no editorial we, no process narration, no choppy imperative scene opening, no negation setup, no rhetorical questions; the single `?` on L53 is inside Rodd's verbatim Outstanding question). Opening analyst scene (L11) and `Below, I ...` roadmap (L19) match the exemplars well. Two minor style items: three dense 62-68 word sentences (s1) and mild closing evaluative phrasing on L149 (s2).

## 5. Adversarial Red-Team Review (Rodd's Defender and Trends in Cognitive Sciences Referee)

Ranked from highest to lowest potential damage:

1. Scope-shift objection (High): A Trends in Cognitive Sciences referee will argue that Rodd wrote a 12-page psycholinguistic Opinion on human lexical-semantic comprehension, not a sociology of commercial platforms, so faulting FUSE for omitting cooptation, hidden system prompts, and retained platform terms attacks a model for failing to do work outside its declared scope. What answers it: The manuscript already handles this fairly on L139 by crediting FUSE as a strong dyadic baseline and anchoring the platform critique specifically in Box 2 (p. 7), where Rodd herself extends FUSE to deployed LLM systems and external conversation histories. Keep that boundary crisp and avoid implying that Rodd's core human experiments are invalid.
2. Empirical overreach on synthetic fluency and postdictive suppression (Moderate-High): A psycholinguist will note that while Rodd concedes postdictive revision is underspecified (p. 4) and pre-nominal prediction is contested (Nieuwland et al., 2018; Schönmann et al., 2026), no cited experiment directly tests whether low-perplexity LLM prose suppresses postdictive revision or induces provenance-severed priming relative to matched human prose. What answers it: L75 and L145 already label this explicitly as an open empirical question and a testable proposition rather than an established result; maintain that exact epistemic modesty.
3. Formal-analogy distance of three-node Boolean triads (Moderate): A cognitive modeler will ask what 3-node binary Markov networks under IIT 4.0 can say about high-dimensional distributed semantic attractors or transformer attention heads. What answers it: L65, L95, and L141 already bound the lab results strictly as minimal in-silico structural analogies with an explicit validation gap and zero consciousness claims; keeping the lab metrics subordinate to the psycholinguistic and institutional arguments prevents overclaiming.
4. Verbatim-versus-gist vs. graded feature semantics (Low-Moderate): A defender of Rodd might reply that FUSE's attractor clean-up and situation models already allow coarse-grained discourse meaning without using Reyna and Brainerd's exact terminology. What answers it: Note that the critique targets FUSE's lack of an explicit architectural dissociation between surface predictability and categorical gist verification (not a claim that Rodd denies discourse-level meaning), which L103-L105 already frame cleanly.

## 6. Unverified Items

- Full text of the 12 ABSTRACT ONLY secondary references (especially Peters et al., 2006; Gaskell et al., 2019; Mak et al., 2025; Rodd et al., 2016; Nicenboim et al., 2020; Pickering & Gambi, 2018; Huettig et al., 2022) was not inspected beyond verified abstracts and Crossref metadata; all manuscript claims citing them stay within abstract bounds.
- Final Elsevier volume, issue, and article pagination for Rodd (2026) remain unassigned as of December 30, 2026 (advance online corrected proof).
- Empirical propositions on L133-L137 (fluency-induced postdictive suppression and provenance-severed priming under synthetic prose) are explicitly marked as untested proposals awaiting experimental work.

## 7. Sign-Off Items for Roger

- Replace the disclosure placeholder `[Roger to state his own review and changes]` on L151 before publication.
- Decide whether L63 keeps the general attribution to earlier organizational work on Möbius structures (citing Stark & Vanden Broeck, 2024, p. 16) or explicitly names and adds Watkins and Stark (2018) and Stark and Pais (2020).
- Confirm keeping the L61 interpretive-reading caveat on mapping each mode's three opening adjectives onto the phenomenological, cognitive, and coordinative conditions.
- Confirm keeping the lab caveats on L109 and L111 (mediator-noise parameterization of intent specification, continuous coupling slider vs. numeracy refactoring, negative RGI correlation, and flagging zero-integration regimes as possible triad exits).
- Accept the 12 ABSTRACT ONLY secondary references (notably Peters et al., 2006) and the three explicitly labeled unrefereed preprints (Azizpour et al., 2025; Duan et al., 2024; Grindrod & Grindrod, 2025).
- Confirm whether 8,659 words total (7,251 before References) and the four open research questions on L145-L147 fit the intended Substack post.
