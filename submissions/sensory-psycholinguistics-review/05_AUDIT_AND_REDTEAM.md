# Stage 5 Audit and Red-Team Report: sensory-psycholinguistics-review

- Mode: book-review | Effort: full
- Source: Vanek, N. (2026), *Sensory Psycholinguistics*, Cambridge University Press, DOI 10.1017/9781009728027
- Manuscript: `/workspace/sensory-psycholinguistics-review/pipeline/04_MANUSCRIPT.md`
- SHA-256 before audit: `b1030921d49d748af4e0ea6efade911b716b3047603a348e15b7f22a54076989` (matches the coordinator's prefix `b1030921` and HANDOFF_04.md)
- Line numbers refer to `04_MANUSCRIPT.md`. Vanek page numbers are printed pages.

## 1. Verdict and Summary Counts

**Verdict: REVISE**

| Category | Count |
|---|---|
| CRITICAL | 0 |
| MAJOR | 2 (M1-M2) |
| MINOR | 9 (m1-m7 content and citations; s1-s2 style) |
| Hygiene findings | 0 |
| Style findings | 2 (both MINOR) |
| Total | 11 |

The two major findings are factual errors about external studies: the participants in Gandour et al. (2002) and the unit counted by Hörberg et al. (2025). All quotations and lab figures are accurate.

## 2. Citation and Reference Parity Audit

### 2.1 Bidirectional Parity, Ordering, and Placement

- INFERENCE: 45 of 45 sources have one-to-one bidirectional parity. The body contains 217 parenthetical citation groups with 235 individual citation items (133 of them to Vanek, 2026, the Element). Every cited source has a reference, and every reference is cited.
- The two 2026 works with Vanek as first author are distinguished correctly: the Element is cited as (Vanek, 2026), and the three-author article as (Vanek et al., 2026).
- Reference order is alphabetical under APA 7. Lab entries 2026a-2026g follow title order. In the group at L47, the single-author work (Vanek, 2026) precedes the multi-author work (Vanek et al., 2021), as APA 7 directs; other multi-source groups are alphabetical.
- All 217 parenthetical citations, including those in the table, end their sentences.
- SOURCE: Bushdid et al. (2014) is mentioned only through Vanek at L41 and L117, which is acceptable as a secondary citation. Crossref and Europe PMC confirm Bushdid, C., Magnasco, M. O., Vosshall, L. B., and Keller, A. (2014), "Humans can discriminate more than 1 trillion olfactory stimuli," *Science*, 343(6177), 1370-1372, DOI 10.1126/science.1249168. Vanek prints "Bushid" on p. 19 and the correct spelling on p. 74.
- The correction at L117 is right: Vanek p. 86 prints 107462 for Zhuang and Vanek (2026). Crossref confirms *Acta Psychologica*, 269, article 107432, DOI 10.1016/j.actpsy.2026.107432.

### 2.2 DOI and URL Resolution

| Group | Result |
|---|---|
| 36 references with DOI links | 36 of 36 resolved through Crossref; titles, venues, years, volumes, and pages or article numbers match |
| 2 publisher URLs | Croijmans et al. (2020): Cambridge URL returned HTTP 200; Crossref DOI 10.1017/s1351324919000500 matches the details. Hörberg et al. (2025): ScienceDirect returned HTTP 403; Crossref and OpenAlex identify the same ScienceDirect PII S0950329324002593 as DOI 10.1016/j.foodqual.2024.105357, March 2025, volume 124, article 105357 |
| 7 Algorithmacy Lab entries | 7 of 7 commit-pinned raw files at `2e6ab1579eb694886ef3d516e22f565c7b6b11fc` returned HTTP 200; titles and paths match |

Total: 45 of 45 references identified; none fabricated or unresolved. The long author lists of Alogna et al. (2014), de Leeuw et al. (2021), Majid et al. (2018), and Morey et al. (2022) follow the APA 7 rule of 19 authors, an ellipsis, and the final author. Incomplete optional or expected details are grouped in m5.

### 2.3 Source-Depth and Support Audit

Stage 2 records, for the 37 external scholarly sources in the manuscript, 19 FULL TEXT, 17 ABSTRACT ONLY, and 1 METADATA ONLY (Stark and Vanden Broeck, 2024). These add to the Element and seven lab files.

| Source lines | Source | Stage 2 depth | Access in this audit | Support |
|---|---|---|---|---|
| L310 | Vanek (2026), Element | full text | full text | supports |
| L250 | Alogna et al. (2014) | ABSTRACT ONLY | Europe PMC abstract | supports L33: 4 percent, 16 percent, 25 percent; L53, L67 |
| L252 | Arun and Lazar (2021) | FULL TEXT | abstract | supports L73; identified as a preprint |
| L254 | Brown et al. (2011) | FULL TEXT | abstract | supports L97 |
| L256 | Bylund et al. (2024) | ABSTRACT ONLY | full text, City, University of London copy | supports L61; L63 misplaces the correction for multiple comparisons (m1) |
| L258 | Cao et al. (2025) | FULL TEXT | full text, Cambridge/OSF | supports L49, including 80 participants |
| L260 | Casaponsa et al. (2024) | ABSTRACT ONLY | OpenAlex abstract | supports L101 |
| L262 | Croijmans et al. (2020) | FULL TEXT | abstract | supports L125 |
| L264 | de Leeuw et al. (2021) | ABSTRACT ONLY | OpenAlex abstract | mostly supports L99; omits that the semantic interpretation was exploratory (m7) |
| L266 | Dolscheid et al. (2020) | ABSTRACT ONLY | abstract | supports L85 first claim; the second sentence generalizes across studies, with Farsi evidence coming from Dolscheid et al. (2013) |
| L268 | Dolscheid et al. (2013) | ABSTRACT ONLY | abstract; Vanek pp. 53-54 | supports L87 together with Vanek's report |
| L270 | Firestone and Scholl (2016) | ABSTRACT ONLY | abstract | supports the general critique; specific pitfalls at L87 and L99 are broader phrasing than the abstract gives, see unverified items |
| L272 | Gandour et al. (2002) | ABSTRACT ONLY | abstract | **does not support** L91 (M1) |
| L274 | Gerkin and Castro (2015) | FULL TEXT | abstract | supports L41 |
| L276 | Hörberg et al. (2025) | ABSTRACT ONLY | Europe PMC and OpenAlex abstract | **does not support** L125 (M2); supports L11 |
| L292 | Miller et al. (2018) | ABSTRACT ONLY | abstract; Vanek p. 42 | supports L73; the abstract describes tactile patterns, and Vanek p. 42 specifies vibrotactile patterns |
| L282 | Majid and Burenhult (2014) | ABSTRACT ONLY | abstract | supports L43 |
| L284 | Majid et al. (2018) | FULL TEXT | abstract | supports L27, L131 |
| L286 | Marjieh et al. (2024) | FULL TEXT | Europe PMC full text | supports L169, L173 |
| L234 | Abdou et al. (2021) | FULL TEXT | ACL full text | supports L171 |
| L278 | Lee et al. (2023) | FULL TEXT | PMC full text | supports L171 |
| L288 | Martinovic et al. (2020) | FULL TEXT | abstract and local full text | supports L97 |
| L290 | Miller et al. (2025) | FULL TEXT | abstract; Vanek p. 44 | supports L75 and L77; the figure of 16 participants matches Stage 2's full-text record, which I could not reopen |
| L294 | Morey et al. (2022) | FULL TEXT | abstract | supports L109, including 18 laboratories |
| L296 | Peters et al. (2006) | ABSTRACT ONLY | abstract | supports L17, L181, L218 with the manuscript's analogy caveat |
| L298 | Reyna and Brainerd (2023) | FULL TEXT | abstract | supports the same lines |
| L300 | Sekiyama and Burnham (2008) | ABSTRACT ONLY | abstract | supports L89 |
| L302 | Speed and Majid (2018) | FULL TEXT | abstract | supports L29, L55 |
| L304 | Speed and Majid (2020) | ABSTRACT ONLY | abstract | supports L77, L79; L71 uses it only for a general caution |
| L306 | Stark and Vanden Broeck (2024) | METADATA ONLY | OpenAlex abstract | used only at L15 within the definition of platform coordination |
| L308 | Thierry et al. (2009) | FULL TEXT | abstract | supports L95 |
| L280 | Lupyan and Ward (2013) | FULL TEXT | abstract | supports L99 numerical comparison; see m2 for terminology |
| L312 | Vanek et al. (2024) | FULL TEXT | abstract | supports L109; the small size of the negation effect was not rechecked in full text |
| L314 | Vanek et al. (2021) | ABSTRACT ONLY | abstract; Vanek p. 21 | supports L47 |
| L316 | Vanek et al. (2026) | FULL TEXT | abstract | supports L65, including 40 participants |
| L318 | Winawer et al. (2007) | FULL TEXT | abstract | supports L95 |
| L320 | Yeomans et al. (2008) | ABSTRACT ONLY | abstract | supports L65 |
| L322 | Zhuang and Vanek (2026) | ABSTRACT ONLY | abstract | supports L67 and L117 |

- Metadata-only studies (Cao et al., 2024; Ji and Papafragou, 2026; Okada and Vanek, 2025; Vanek et al., 2025; Vanek and Zhang, 2024; Zhuang and Vanek, 2025) are not cited directly. L53, L63, L73, and L105 attribute those findings to Vanek. L73 keeps C12 as Vanek's claim.
- Stark and Vanden Broeck (2024) appears in the body only at L15, as the citation for Roger's definition of platform coordination.
- Zekrati appears nowhere in the manuscript or references.
- None of the unpublished drafts associated with PRs #1899, #1900, #1901, #1903, or #1905 is cited.

### 2.4 Numerical Checks

| Claim | Primary evidence | Result |
|---|---|---|
| L169, Marjieh et al. (2024): pitch 0.92, colors 0.84, taste 0.54, timbre 0.42 | Full text, Results: pitch .92 and colors .84 for GPT-4; taste .54 and timbre .42 for GPT-3.5; six modalities | VERIFIED. The manuscript does not name which model produced each value, but each value is correct. The statement on visual training also matches the abstract and discussion. |
| L171, Abdou et al. (2021): text-only models recover color structure, larger models align better, systematic gaps remain | ACL full text: larger language models align better; warmer colors align better than cooler ones | VERIFIED |
| L171, Lee et al. (2023): 400 new odorants, trained panel of 15, model closer to panel mean than median panelist | PMC full text: 400 novel odorants, trained panel mean n = 15; 55 odor labels supplied the vocabulary | VERIFIED |
| L125, Hörberg et al. (2025): about 68 million reviews | Abstract: "about 68 million words in total" | WRONG (M2) |

## 3. Verbatim Quotation and Page-Pin Audit

All 9 quotations are from Vanek (2026). Each was matched against `source/vanek_2026.page-marked.txt` after normalizing ligatures and rejoining line-break hyphenation, and again against the PDF. Access: full text. The manuscript contains no direct quotations from external sources.

| # | Line | Quotation | Cited | Found | Status |
|---|---|---|---|---|---|
| 1 | L25 | "can provide a uniquely potent boost to sensory perception" | p. 1 | p. 1 | VERIFIED |
| 2 | L29 | "linguistic cues penetrate all levels of sensory processing, including those thought to be the least verbal" | p. 2 | p. 2 | VERIFIED |
| 3 | L35 | "words shape what we see and how we see it" | p. 16 | p. 16 | VERIFIED |
| 4 | L47 | "even minimal linguistic input can profoundly influence olfactory categorisation" | p. 21 | p. 21 | VERIFIED |
| 5 | L61 | "flavour similarity judgements were statistically indistinguishable" | p. 31 | p. 31 | VERIFIED |
| 6 | L95 | "Where languages draw sharper boundaries, speakers perceive sharper differences" | p. 14 | p. 14 | VERIFIED |
| 7 | L101 | "language selectively enhanced sensitivity to lexically encoded contrasts while dampening sensitivity to equally real perceptual differences lacking linguistic categories" | pp. 61-62 | begins at the end of p. 61, ends at the start of p. 62 | VERIFIED; C21 is pinned correctly |
| 8 | L113 | "the reviewed findings argue against a simplistic view of linguistic relativity as either total determination or trivial post-hoc labelling" | p. 72 | p. 72 | VERIFIED |
| 9 | L117 | "Bushid" | p. 19 | p. 19 | VERIFIED |

Totals: 9 VERIFIED, 0 SOFTENED, 0 WRONG, 0 NOT CHECKED. The quotations total 98 words, a reasonable amount for scholarly review.

Paraphrases with Vanek page pins were checked against the cited pages and are accurate, with minor exceptions: the Abstract locator at L11 (m6), the term "visual masking" at L99 (m2), and "on the same pages" at L103 (m4). Figure 1 was rendered from PDF page 23: panel E has a solid arrow from verbal labels to the brain and dashed lines through diagnostic sounds. The caption on p. 18 does not explain the line styles, and the manuscript labels its reading as an inference. The Acknowledgments on PDF p. 93 support L117.

## 4. Coverage and Upstream Fidelity

Stage 1's coverage log records 40 of 40 units. The manuscript covers all 7 numbered sections, all 30 subsections, Figure 1, References, and Acknowledgments.

| Vanek section | Manuscript lines | Subsections |
|---|---|---|
| 1 Introduction, pp. 1-18 | L25-L37 | 1.1-1.5 and Figure 1 covered, including the caption |
| 2 Smell, pp. 19-28 | L41-L55 | 2.1-2.5 covered |
| 3 Taste, pp. 28-38 | L59-L67 | 3.1-3.5 covered |
| 4 Touch, pp. 38-50 | L71-L79 | 4.1-4.5 covered |
| 5 Sound, pp. 50-59 | L83-L91 | 5.1-5.5 covered |
| 6 Vision, pp. 59-71 | L95-L109 | 6.1-6.5 covered |
| 7 Conclusion, pp. 71-72 | L113-L117 | conclusion, two bibliographic corrections from References, Acknowledgments |

### Contested claims

| Claim | Handling | Assessment |
|---|---|---|
| C16 pitch interference, p. 54 | L87 calls it contested and gives Firestone and Scholl's alternative; L212 excludes it as a basis for changing perception | preserved |
| C19 early color perception, p. 14 | L95-L97 present positive and null studies, call it contested, and retain Vanek's concession that color effects are optional | preserved |
| C20 labels and suppressed images, pp. 15-16 | L99 calls it contested as evidence of early perceptual change | preserved; see m2 and m7 |
| C21 object categories, pp. 61-62 | L101 calls the interpretation contested; L103 keeps Vanek's limit | preserved |
| C24 negation, pp. 69-71 | L109 calls it contested because it rests on one study, and states that Morey et al. concerns a different paradigm | preserved |

### Overreached generalizations

| Flag | Vanek page | Handling | Assessment |
|---|---|---|---|
| G1 all levels of sensory processing | 2 | quoted and challenged at L29 | honest |
| G3 construction of flavor boundaries | 7 | contrasted with real-food null at L31 and L61 | honest |
| G4 calibration of tactile experience | 10 | challenged at L31, with Vanek's later limit on p. 48 | honest |
| G5 hearing and auditory overshadowing | 13 | L33 notes that Vanek marks the extension as an expectation | honest |
| G6 words shape vision | 16 | quoted at L35 with Vanek's limit on p. 14 | honest |
| G7 profound influence on odor categories | 21 | quoted and challenged at L47-L49 | honest |
| G8 sparse lexical domains generally | 22 | challenged at L51, which keeps the short-term limit | honest |
| G11 modality-general architecture | 43 | challenged at L77 | honest |
| G12 language amplifies perceptual learning | 45 | challenged at L77 | honest |
| G16 vision readily permeable | 61 | challenged at L103 | honest |

L212 lists all ten again: six pages (2, 7, 10, 13, 16, 61) and four others (21, 22, 43, 45). The partially constrained flags G2, G9, G13, G14, G15, and G17 are also treated with their limits at L45, L51, L71, L85, L89, and L105.

### Upstream fidelity

The manuscript follows `03b_OUTLINE.md` and retains Stage 3's concessions: Vanek discusses communication (L135); some buyers receive samples or encounter products later (L123); mediation alone is not cooptation (L137-L143); the lab models have no sensory content (L151); zero integration is ambiguous (L159); and the transition models conflict with reorganization (L185). The ten-row comparison table, three propositions, and formal and empirical open questions are carried over.

Dropped material is minor and does not weaken the argument: the fourth empirical question from Stage 3 about whether users notice model mismatches, and the printed tasting note as an additional non-cooptive example. The manuscript is more cautious than Stage 2 on platform standardization. L218 writes the third proposition with "may", whereas Stage 3 wrote "will"; this is a cautious expression of an untested proposition and is acceptable. The Hörberg error at L125 was carried over from Stage 2 and Stage 3. The Gandour error at L91 appears to combine Gandour et al. (2002), which compared Thai and Mandarin speakers, with Klein et al. (2001), which compared Mandarin and English speakers on p. 58.

## 5. Algorithmacy Lab Grounding Check

All seven cited files were read through commit-pinned raw.githubusercontent.com URLs at `2e6ab1579eb694886ef3d516e22f565c7b6b11fc`, together with each study's README. Values below are my recalculations, averaged over five gates where the study uses five gates.

| Lines | Lab file | Manuscript values | Live values | Result |
|---|---|---|---|---|
| L153-L155 | `foundations/ai_hallucination_fabrication_and_grounding_in_triads/results/summary.json` (2026a) | 0.10; 0.00; 0.00; 0.12; agreement 0.91 to 0.80 | 0.0974; 0; 0; 0.1230; 0.9050 to 0.7998 | VERIFIED |
| L157-L159 | `foundations/ai_persuasion_framing_and_epistemic_anchoring_in_triads/results/summary.json` (2026b) | agreement 0.75 to 0.91 or 0.10; human share 0.65 to 0.52, 0.50, 0.78; integration 0.11 to 0.10, 0.07, 0.00 | agreement 0.7521, 0.9050, 0.0950; share 0.6479, 0.5226, 0.4961, 0.7829; integration 0.1074, 0.0974, 0.0695, 0 | VERIFIED; intermediate values are nonmonotone as stated |
| L161-L163 | `foundations/asymmetric_cooption_phase_diagram/results/summary.json` (2026c) | no integration without feedback; one-sided feedback forms a pair; 35.9 percent at 0.75 and 1.00 | XOR: no triad at (0, 0); dyad at one-sided feedback; `macro_triad_WSC_mass` 0.358628 | VERIFIED for XOR; the manuscript omits that this is the XOR macro value (m3) |
| L163-L165 | `foundations/counterfactual_accountability/results/summary.json` (2026d) | 24 models; 0.16; -0.13; 1.00; -0.38 | 24 systems; 0.1562; -0.1321; 1.0000; -0.3841. RGI is defined as the share of actual-causation strength in mechanisms of two or more nodes | VERIFIED |
| L183-L185 | `foundations/oracy_literacy_algorithmacy_phase_transition_in_triads/results/summary.json` (2026g) | 0.04 to 0.00 and 0.67 to 0.52; hybrid 0.04 to 0.09 and 0.67 to 0.65 | 0.0423 to 0, 0.6666 to 0.5227; 0.0423 to 0.0871, 0.6666 to 0.6478 | VERIFIED |
| L183 | `foundations/literacy_to_algorithmacy_transition/results/summary.json` (2026f) | integration appears almost as soon as reciprocal interaction begins | onset bracket (0, 0.0063) for AND, MAJ, XOR | VERIFIED |
| L187, L222 | `foundations/intent_specification_and_idempotent_integration_in_triads/results/summary.json` (2026e) | 0.08 to 0.11; 0.18 to 0.07; 0.67 to 0.78; second condition 0.00 | 0.0768 to 0.1072; 0.1807 to 0.0682; 0.6705 to 0.7789; 0 | VERIFIED |

The discrepancy recorded upstream between `summary.json` (35.9 percent) and `FINDINGS.md` (30.8 percent) remains in the lab. FINDINGS.md line 34 gives 35.9 percent under the true-macro column and 30.8 percent under M(WSC) mass for the same XOR cell. The manuscript uses the instructed 35.9 percent.

The manuscript uses all seven computational studies foregrounded by Stage 3. It retains Stage 1's distinctions among different meanings of grounding (L155) and the Peircean point that a sign already joins sign, object, and interpretation (L137). Other Stage 1 leads are unused: `foundations/perceptual_order_hierarchy/`, `org_frontier/cognition/`, `org_frontier/research/cognition/literature/cards/`, `foundations/mind_and_world/`, and the Fodor-Churchland debate post. Stage 3 recorded reasons for leaving most of these aside, and the omission does not leave a gap that blocks publication.

## 6. Theory Fidelity and Consciousness Boundary

- L13 gives oracy as ostensive, parochial, directly dyadic; literacy as symbolic, representational, moderated dyadic; and algorithmacy as opaque, cooptive, irreducible (fully mediated) triadic. Competencies, interpretive moves, and records match the December 19, 2026 definitions. L15 and L147 keep the phenomenological, cognitive, and coordinative conditions separate and mark the adjective mapping as interpretive.
- L17 and L185: earlier modes reorganize. L17 follows the numeracy model rather than Ong, and L181 and L218 call the application to sensory descriptions an analogy.
- L15 and L141: Möbius form and cooptation. The user of a platform also supplies its inputs. Cooptation remains conditional on conversion, joinder, and retained terms, checked separately for each participant (L139-L143, L210, L216).
- L145 and L214: algorithmacy differs from legibility; transparency does not by itself resolve control.
- L151 defines Φ only as causal irreducibility. L173-L175 state that the comparisons give no basis for saying that any model perceives or experiences a sensory quality. No claim attributes consciousness or perception to a model or platform.
- L163 distinguishes lab cooption from cooptation. L187 names the lab's term idempotent integration without replacing Roger's idempotent interpretation.

## 7. Adversarial Red-Team Review

### Steelman of Vanek

Vanek wrote a short introductory Element that surveys a growing field for new and experienced readers. On p. 1 he already says that effects on smell, taste, and touch are often weaker and more context-dependent. Each broad opening statement is followed by a section that states limits, and Section 7 says the effects are neither uniform nor inevitable. The lexical evidence across languages shows that the absence of a specialized English vocabulary does not prove that a sense is cognitively poor. The experimental evidence shows that arbitrary labels can redirect attention during learning, which is a meaningful effect even if it does not prove that language determines perception. Firestone and Scholl's critique chiefly concerns vision, and Vanek answers part of it by reporting early neural responses and nonverbal tasks. The Element's focus on one perceiver gives these experiments their control. A review that repeatedly sets broad sentences against later limits can make a carefully qualified survey look more inconsistent than it is.

### Ranked objections

1. **The extension to platforms rests on evidence from a different setting.** The timing proposition at L216 moves from flavor similarity and taste expectations to choices among products online. Answer: L218 already says a failed proposition would limit the reviewer's extension. Adding a sentence to L216 that distinguishes expectations from purchasing choices would make the inferential step clearer. No change is required.
2. **The criticism of generalizations gives too little weight to the book's stated limits.** Vanek could say that the introduction previews a program and that the quoted phrases are ordinary survey rhetoric. Answer: the manuscript records many of his own limits (L33, L35, L71, L97, L103, L115). It could add one sentence after L25 citing p. 1, where Vanek says effects in smell, taste, and touch are often weaker. Optional.
3. **The Boolean models add little evidence about sensory language.** A reviewer may see L151-L187 as a detached section. Answer: the manuscript states the limits and uses the models only as analogies. Cutting some numerical detail would improve readability, but the lab grounding is required by the brief.
4. **The three conditions for cooptation are difficult to observe.** Conversion, joinder, and retained terms have no measurement procedure. Answer: L224 proposes documenting each condition for buyers, reviewers, and sellers. Defining observable indicators would strengthen the proposal.
5. **Repeated statements that a result lacks independent replication are uncited negative claims.** L47, L53, L63, and L101 say this. Answer: Stage 2 searched and found no independent replication. Wording such as "Vanek reports no independent replication" would be weaker than the current claim, so retain the wording unless Roger wants a different scope; see unverified items.
6. **The negation argument accepts a broad reading of Firestone and Scholl.** L87 extends a critique centered on vision to pitch. Answer: the manuscript presents it as a methodological concern about interference tasks, and L115 limits the conclusion to several senses being open.

## 8. Prose Hygiene and Substack Style

### 8.1 Prose Hygiene: 0 findings

`python3 /home/box/writing-shared/clean_prose.py pipeline/04_MANUSCRIPT.md --inspect` output:

```json
{
  "length": 69746,
  "counts": {},
  "samples": {},
  "total_flagged": 0
}
```

- Em dashes: 0. En dashes: 0. Spaced hyphens or double hyphens used as dashes: 0. Page ranges use plain hyphens.
- Bold: only the structural label Keywords at L5.
- Title: "Sensory Psycholinguistics Under Algorithmacy", with no subtitle.
- No formulaic "not X, but Y" in the author's prose. Uses of "rather than" state natural contrasts.
- No banned AI vocabulary found. British spellings occur only inside Vanek's quotations.
- The 88 prose paragraphs range from 76 to 113 words.

### 8.2 Substack Style Match: 2 MINOR

Compared with `SUBSTACK_PROSE_MODEL.md`, including Section 8, and with the adaptationism, causation, epistemic-ecology, and privacy-and-surveillance exemplars. The lead states the field's question, the introduction opens on a concrete shopping scene, definitions use people as subjects, the roadmap begins "Below, I", and the ending states what the Element shows and where its account stops.

- No "First,/Second,/Third," chain, editorial "we" outside a quotation, praise or grading adjectives, imperative or staccato opening, negation setup, or grading ending.
- No front-loaded "Because" sentence over 40 words, no rhetorical question, and no nominal "X is the practice of navigating" definition.
- The reconstruction subsections share a broad pattern of reporting findings and then limits, but their openings and endings vary with the evidence.
- No separate pre-restyling draft exists. Compared with the outline and Stage 3, restyling preserved concessions, quotations, and citations, as described in Section 4.
- A clean hygiene count is separate from this style assessment.

## 9. Mode Checks

The manuscript contains the required reconstruction, critical assessment, comparative table, synthesis, and open questions. No venue length was specified. At 8,882 words before references, it is comparable to the longer exemplars. No coauthor or reviewer comments were recorded. The AI-drafting disclosure at L230 contains the required placeholder. References follow APA 7 apart from m5.

## 10. All Findings

### CRITICAL (0)

None.

### MAJOR (2)

**M1. MAJOR. L91, Hearing, Pitch, and Speech.**
- Original: "Gandour and colleagues found differences in brain lateralization between Thai and English listeners for speech cues involving pitch and timing (Gandour et al., 2002)."
- Evidence: the Europe PMC abstract of Gandour et al. (2002) reports ten Thai and ten Chinese subjects. Vanek p. 58 says the study compared Thai and Mandarin speakers. The English comparison on the same page comes from Klein et al. (2001).
- Fix: "Gandour and colleagues found differences in brain lateralization between Thai and Mandarin listeners for speech cues involving pitch and timing (Gandour et al., 2002)."

**M2. MAJOR. L125, What the Conditional Account Gives Algorithmacy.**
- Original: "Hörberg, Kurfalı, and Olofsson mapped sensory vocabulary across about 68 million English online reviews of wine, perfume, and food (Hörberg et al., 2025)."
- Evidence: the abstract says the authors accessed reviews in English totaling "about 68 million words in total".
- Fix: "Hörberg, Kurfalı, and Olofsson mapped sensory vocabulary across about 68 million words from English online reviews of wine, perfume, and food (Hörberg et al., 2025)."

### MINOR (9)

**m1. MINOR. L63, Taste, Flavor, and Signal Strength.**
- Original: "In a picture task, Bylund and colleagues found few crosslinguistic differences after correcting for multiple comparisons, apart from one pair of garlic and white onion (Bylund et al., 2024)."
- Evidence: Bylund et al., Results: the picture task showed no difference "with the exception of garlic-white onion pairs"; follow-up tests with the Bonferroni correction "revealed no robust differences" for that pair among the bilinguals (p = .09 and p = .11). The manuscript's phrasing places the exception after the correction.
- Fix: "In a picture task, Bylund and colleagues found few crosslinguistic differences, apart from one pair of garlic and white onion, and follow-up tests corrected for multiple comparisons found no robust differences in the bilinguals' judgments of that pair (Bylund et al., 2024)."

**m2. MINOR. L99, Vision, Categories, and Color.**
- Original: "The introduction reports that a valid spoken label helped participants detect an image hidden from awareness by visual masking (Vanek, 2026, pp. 15-16)."
- Evidence: Vanek p. 15 and Lupyan and Ward (2013) describe continuous flash suppression, which suppresses an image through conflicting input to the two eyes.
- Fix: "The introduction reports that a valid spoken label helped participants detect an image hidden from awareness by continuous flash suppression (Vanek, 2026, pp. 15-16)."

**m3. MINOR. L161, Agreement and Framing in Formal Models.**
- Original: "When both human nodes fed back unevenly, at feedback levels of 0.75 and 1.00, the three-node group accounted for 35.9 percent of the long-run time (Algorithmacy Lab, 2026c)."
- Evidence: 35.9 percent is the XOR macro triad mass. In the same row, micro triad mass is 64.1 percent. With the AND gate at the same levels, macro triad mass is 85.3 percent.
- Fix: "In one version of this study, when both human nodes fed back unevenly, at feedback levels of 0.75 and 1.00, the three-node group formed a higher-level integrated group for 35.9 percent of the long-run time (Algorithmacy Lab, 2026c)." The lab's term is XOR; if the technical name is preferred, use "With the XOR mediator, when both human nodes fed back unevenly, at feedback levels of 0.75 and 1.00, the three-node group formed a higher-level integrated group for 35.9 percent of the long-run time (Algorithmacy Lab, 2026c)."

**m4. MINOR. L103, Vision, Categories, and Color.**
- Original: "Vanek adds on the same pages that these effects do not imply that language determines what people see, and that vision remains strongly constrained by incoming sensory evidence (Vanek, 2026, p. 62)."
- Evidence: both statements are on p. 62 only; the preceding quotation spans pp. 61-62.
- Fix: "Vanek adds immediately afterward that these effects do not imply that language determines what people see, and that vision remains strongly constrained by incoming sensory evidence (Vanek, 2026, p. 62)."

**m5. MINOR. L234, L250, L262, L276, L294, L306, L310, References.**
- Original and fix, verified against Crossref:
  - L234: `*Proceedings of the 25th Conference on Computational Natural Language Learning (CoNLL 2021)*.` Change to `*Proceedings of the 25th Conference on Computational Natural Language Learning (CoNLL 2021)* (pp. 109-132).` 
  - L250: "Delvenne, J., ..." Change to "Delvenne, J.-F., ...".
  - L262: Croijmans et al. (2020) has a publisher URL without its DOI. Replace the publisher URL with `https://doi.org/10.1017/s1351324919000500`.
  - L276: `*Food Quality and Preference*. https://www.sciencedirect.com/science/article/pii/S0950329324002593` Change to `*Food Quality and Preference*, *124*, 105357. https://doi.org/10.1016/j.foodqual.2024.105357`.
  - L294: `*Psychonomic Bulletin & Review*, *29*, 613-626.` Change to `*Psychonomic Bulletin & Review*, *29*(2), 613-626.`
  - L306: `*Organization Theory*, *5*.` Change to `*Organization Theory*, *5*(2).`
  - L310: `*Sensory Psycholinguistics*. Cambridge University Press.` Change to `*Sensory psycholinguistics*. Cambridge University Press.` APA 7 uses sentence case for book titles in reference lists, as in the earlier Messer review.

**m6. MINOR. L11, Introduction.**
- Original: "He reviews published studies and preprints, reports no new experiment, and asks whether words have a special role in perception or whether nonverbal cues can activate sensory knowledge similarly (Vanek, 2026, Abstract)."
- Evidence: the Abstract supports the question and the review of landmark experiments. It does not mention preprints. The preprint use is documented elsewhere in the book, for example p. 32.
- Fix: "He reviews published studies and preprints and reports no new experiment. He asks whether words have a special role in perception or whether nonverbal cues can activate sensory knowledge similarly (Vanek, 2026, Abstract)." The first sentence then stands as the reviewer's description of the Element, and the citation supports only the question stated in the Abstract.

**m7. MINOR. L99, Vision, Categories, and Color.**
- Original: "Researchers including de Leeuw recovered a behavioral advantage for labels in a related study but traced it to a later response associated with meaning, rather than the early responses first reported (de Leeuw et al., 2021)."
- Evidence: de Leeuw et al. say that exploratory analyses of the unpredicted N4 effect suggest that the advantage occurred during semantic processing.
- Fix: "Researchers including de Leeuw recovered a behavioral advantage for labels in a related study, and their exploratory analysis suggested that it occurred during a later response associated with meaning, rather than during the early responses first reported (de Leeuw et al., 2021)." This brings the sentence into line with the source's wording. If Roger prefers to keep the current strength, he can accept the sentence with the study's qualification recorded here.

**s1. MINOR style. L73, Touch and Spoken Labels.**
- Original: "He bases that claim on a single study by Okada and himself, so this review reports that claim only as Vanek presents it (Vanek, 2026, p. 40)."
- Fix: "He bases that claim on a single study by Okada and himself (Vanek, 2026, p. 40)." Keep the attribution to Vanek in the preceding sentence, which already says "Vanek also argues". This retains the evidential limit without narrating the review.

**s2. MINOR style. L191, Comparing Vanek's Framing and Algorithmacy.**
- Original: "I include ten dimensions drawn from the preceding reconstruction and assessment."
- Fix: delete this sentence. The table itself shows the ten dimensions, and no claim, citation, or concession is lost.

## 11. Unverified Items

- UNVERIFIED: Okada and Vanek (2025), the basis of C12; the manuscript reports it only as Vanek's claim.
- UNVERIFIED: the claim that particular experiments have not been independently replicated (L47, L53, L63, L101). Absence of replication cannot be established exhaustively.
- UNVERIFIED in this audit from primary full text: Miller et al. (2025) sample of 16 and the reason for combining datasets; Stage 2 records a full-text reading, and the abstract confirms the design and main result.
- UNVERIFIED in this audit: the small effect for sentential negation in Vanek et al. (2024), L109; Stage 2 records Cohen's d = 0.29 from full text.
- UNVERIFIED beyond abstracts: details of Firestone and Scholl (2016) concerning response bias and demand at L87 and L99. The abstract supports their general argument.
- The 17 sources listed by Stage 2 as ABSTRACT ONLY remain abstract-only except Bylund et al. (2024), whose full text I retrieved. Stark and Vanden Broeck (2024) remains unread beyond its abstract.
- The Hörberg publisher URL returned HTTP 403; its metadata were confirmed through Crossref and OpenAlex.

## 12. Items for Roger's Sign-Off

1. Replace `[Roger to state his own review and changes]` at L230.
2. Confirm use of 35.9 percent at L161 while the lab's FINDINGS.md still records 30.8 percent for M(WSC) mass in the same cell.
3. Decide whether zero integration in the lab models represents an exit from the triad or competence within it (L159).
4. Confirm or leave unconfirmed the mapping of definition adjectives to the three conditions (L15).
5. Accept the recorded tension between transition models and reorganization, and the difference between lab "idempotent integration" and Roger's "idempotent interpretation" (L185-L187).
6. Accept reliance on 17 abstract-only sources and one metadata-only source (Stark and Vanden Broeck, 2024), and the reporting of C12 only through Vanek.
7. Accept the publication date "December 2026" (L11), given the November 2026 date on the PDF abstract page.
