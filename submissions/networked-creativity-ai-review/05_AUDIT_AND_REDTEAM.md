# Stage 5 Audit and Red-Team Report: networked-creativity-ai-review

Project: networked-creativity-ai-review
Stage: Stage 5 (Independent Audit and Red-Team Review)
Mode: book-review (full algorithmacy article review)
Audit date: 2026-12-30
Audited manuscript: pipeline/04_MANUSCRIPT.md (SHA-256 prefix f9a0763c, 231 lines, 8,751 words total, 7,872 words before References, 34 references)
Primary source: Karsizadeh [Kasirzadeh], A., & Moruzzi, C. (2026). A networked, process-first view of creativity in the age of generative AI. Philosophy of Science, 1-12. DOI 10.1017/psa.2026.10308. Accepted manuscript posted online December 28, 2026 (copyrighted by authors, Cambridge University Press on behalf of the Philosophy of Science Association, no open license recorded). Verified against source/karsizadeh_moruzzi_2026_networked_creativity.page-marked.txt (pp. 1-12, offset 0, SHA-256 prefix 8d73cb8c).
Upstream inputs verified: pipeline/00_BRIEF.md (c634a017), source/SOURCE_NOTE.md (ffcacd61), pipeline/01_DECONSTRUCTION.md (938a74d9), pipeline/02_RESEARCH_SYNTHESIS.md (3aa5ff43), pipeline/03_ALGORITHMACY_ANALYSIS.md (9100e32c), pipeline/03b_OUTLINE.md (66d43105), pipeline/HANDOFF_04.md (89493e33).

## 1. Verdict and Summary Counts

Verdict: MINOR REVISION (REVISE on the PASS/REVISE/BLOCK scale).

Finding counts by severity:
- CRITICAL: 0
- MAJOR: 1 (M1: wrong final author and improper APA 6th ellipsis truncation in Epstein et al., 2023 at L192)
- MINOR: 6 total (3 citation/bibliography/quotation: m1, m3, m4; 1 technical lab metric label: m2; 1 prose hygiene: h1; 1 Substack style: s1)

Summary of verification totals:
- Bidirectional APA 7 reference parity: 34 of 34 in-text citation keys match 34 of 34 reference entries (100 percent 1:1 parity, 152 parenthetical citations, 36 multi-work parentheticals all alphabetically ordered per APA 7 Section 8.12, 0 mid-sentence parenthetical citations, 0 reference-list alphabetical ordering errors).
- External and lab reference resolution: 34 of 34 resolved independently (25 of 25 DOIs via Crossref API HTTP 200; 2 of 2 non-DOI URLs via HTTP 200; 7 of 7 commit-pinned Algorithmacy Lab files at contrib commit 5711f970 via raw GitHub HTTP 200).
- Author first names in body prose: 5 of 5 verified against primary source and Crossref (Roger B. Hunt III, Atoosa Karsizadeh / Atoosa Kasirzadeh, Caterina Moruzzi, Allen Carlson, Walter Ong); 0 guessed first names.
- Direct quotations and quoted tokens: 66 double-quoted spans in body prose and table checked against source/karsizadeh_moruzzi_2026_networked_creativity.page-marked.txt and PMC full text of Abramson et al. (2024) (PMC11168924); 100 percent verified verbatim (all 21 distinct short primary-source quotes, 1 Abramson et al. quote, and all quoted bibliographic/editorial tokens; longest primary-source quote is 19 words, compliant with publisher copyright).
- Primary-source page locators: 100 percent verified against pp. 1-12 (offset 0), with 0 wrong page pins.
- Accepted-manuscript status and three first-author spellings: handled consistently throughout prose, table, references, and Sign-Off Notes (1 minor heading-consistency note under m4 for L19).
- Source depth bounds: 0 METADATA ONLY sources cited in 04_MANUSCRIPT.md; all 16 ABSTRACT ONLY sources remain strictly within verified abstract claims; full-text verification independently confirmed via PMC for Abramson et al. (2024) and Jumper et al. (2021), and on disk for Stark and Vanden Broeck (2024, pp. 1, 5, 14, 16) and Peters et al. (2006, PubMed XML abstract).
- Lab grounding: 7 of 7 commit-pinned files at 5711f970 fetched in full and verified to 4 decimal places; 1 minor metric-label conflation flagged under m2 (L107 reports complex_mass.WC 0.2813 to 0.0000 as direct human-to-human integration instead of human-only dyadic complex mass; E_pi_phi_WC is 0.0711 to 0.0000). Zero AI-drafted lab memos or unmerged PRs cited.
- Theory fidelity and COI neutrality: PASS (exact Dec 19, 2026 definitions of oracy, literacy, and algorithmacy; three parallel conditions with working-reading qualifier; Mobius attribution via Stark and Vanden Broeck, 2024; numeracy model rather than Ong; algorithmacy distinct from legibility; Phi as causal irreducibility only; zero consciousness/mind claims for AI, algorithms, platforms, or organizations; neutral handling of A.K.'s Google DeepMind disclosure on L89).
- Hygiene tool check (reported separately from style): clean_prose.py --inspect returned 0 flags (65,530 chars); 0 em dashes, 0 en dashes, 0 body bold spans (Keywords: only), 0 formulaic 'not X, but Y', no subtitle in title, disclosure placeholder intact. One soft-intensifier phrase ('More importantly,' at L75) is flagged under h1.
- Substack style check (reported separately from hygiene): 0 MAJOR style findings (0 First/Second/Third chains, 0 editorial 'we', 0 praise adjectives, 0 process narration, no imperative/staccato opening, no negation setup, boundary ending rather than grade); 1 MINOR style finding (s1: 2 overloaded sentences at L35 [88w] and L67 [79w], plus exemplar-alignment note on L152's 5 open questions).

## 2. Citation and Reference Parity Audit

### 2.1 Bidirectional Parity, Alphabetical Order, and Placement

Every parenthetical citation in pipeline/04_MANUSCRIPT.md (152 total across prose and comparative table, including 36 multi-work parentheticals) was extracted programmatically and cross-checked against all 34 entries in ## References (L164-L230):
- Unique in-text keys: 34. Unique reference entries: 34.
- Uncited references: 0. In-text citations missing from References: 0.
- Reference list alphabetical order: PASS.
- Multi-work parenthetical alphabetical order (APA 7 Section 8.12): PASS (36 of 36 ordered alphabetically).
- End-of-sentence parenthetical placement: PASS (0 mid-sentence parenthetical citations).

### 2.2 Independent Resolution and Metadata Verification (34 of 34 Resolved)

All 25 DOIs were queried directly against the Crossref API (HTTP 200), both non-DOI URLs (Still & d'Inverno, 2016; Yannakakis et al., 2014) were checked via HTTP HEAD (HTTP 200), and all 7 commit-pinned GitHub URLs at 5711f970 were fetched via raw.githubusercontent.com (HTTP 200, untruncated). Four bibliographic discrepancies were identified:

- MAJOR M1 (L192, Epstein et al., 2023): L192 prints 'Epstein, Z., Hertzmann, A., Investigators of Human Creativity, Akten, M., Farid, H., Fjeld, J., ... Russakovsky, O. (2023).' Crossref (10.1126/science.adh4451) records exactly 15 authors: Epstein, Ziv; Hertzmann, Aaron; the Investigators of Human Creativity; Akten, Memo; Farid, Hany; Fjeld, Jessica; Frank, Morgan R.; Groh, Matthew; Herman, Laura; Leach, Neil; Mahari, Robert; Pentland, Alex; Russakovsky, Olga; Schroeder, Hope; Smith, Amy. L192 both violates APA 7 Section 9.8 (which requires listing all authors in full for works with up to 20 authors) and prints the 13th author (Russakovsky, O.) as the final author, omitting Schroeder, H. and the actual final author Smith, A.
  Concrete fix (L192): Replace L192 with: Epstein, Z., Hertzmann, A., the Investigators of Human Creativity, Akten, M., Farid, H., Fjeld, J., Frank, M. R., Groh, M., Herman, L., Leach, N., Mahari, R., Pentland, A., Russakovsky, O., Schroeder, H., & Smith, A. (2023). Art and the science of generative AI. *Science*, 380(6650), 1110-1111. https://doi.org/10.1126/science.adh4451

- MINOR m1 (L164, L200, L208, APA 7 Section 9.8 author-list truncation): Three other reference entries use APA 6th 6-author ellipsis truncation instead of APA 7th rules (list all authors up to 20; for 21+, list first 19 authors, ellipsis, and final author):
  1. L208 (Liddell et al., 2024): Crossref (10.1145/3656156.3663693) lists 10 authors, including Caterina Moruzzi (co-author of the reviewed article). All 10 must be listed in full: Liddell, F., Tallyn, E., Morgan, E., Balan, K., Disley, M., Koterwas, T., Dixon, B., Moruzzi, C., Collomosse, J., & Elsden, C. (2024).
  2. L164 (Abramson et al., 2024): Crossref (10.1038/s41586-024-07487-w) lists 48 authors and issue 8016. Use first 19 + ellipsis + Jumper, J. M. (and optionally add issue 8016 for consistency with L200 and L204): Abramson, J., Adler, J., Dunger, J., Evans, R., Green, T., Pritzel, A., Ronneberger, O., Willmore, L., Ballard, A. J., Bambrick, J., Bodenstein, S. W., Evans, D. A., Hung, C. C., O'Neill, M., Reiman, D., Tunyasuvunakool, K., Wu, Z., Zemgulyte, A., Arvaniti, E., ... Jumper, J. M. (2024). Accurate structure prediction of biomolecular interactions with AlphaFold 3. *Nature*, 630(8016), 493-500. https://doi.org/10.1038/s41586-024-07487-w
  3. L200 (Jumper et al., 2021): Crossref (10.1038/s41586-021-03819-2) lists 34 authors. Use first 19 + ellipsis + Hassabis, D.: Jumper, J., Evans, R., Pritzel, A., Green, T., Figurnov, M., Ronneberger, O., Tunyasuvunakool, K., Bates, R., Zidek, A., Potapenko, A., Bridgland, A., Meyer, C., Kohl, S. A. A., Ballard, A. J., Cowie, A., Romera-Paredes, B., Nikolov, S., Jain, R., Adler, J., ... Hassabis, D. (2021).

- MINOR m3 (L41, L184, L188, L196, Brainard issue year and diacritic consistency): Crossref (10.1080/0020174X.2023.2261503) records published-online 2023 and published-print 2025 for Inquiry 68(4), 1133-1163. Citing the paginated 2025 issue with year (2023) mixes advance-online date and print-issue pagination. Concrete fix: update L41 '(Brainard, 2023)' and L184 'Brainard, L. (2023).' to 2025. Optionally restore Crossref diacritics on L188 ('Jürgens, S.', 'Plácido da Silva, H.') and L196 ('Glăveanu, V. P.') to match L216 ('Västfjäll, D.').

### 2.3 Source-Depth Bounds and Independent Full-Text Checks

- METADATA ONLY sources: 0 cited in 04_MANUSCRIPT.md (all 20 Stage 2 METADATA ONLY sources were properly excluded from the manuscript).
- ABSTRACT ONLY sources (16 cited: Amabile 1983, Brainard 2023/2025, Collomosse & Parsons 2024, Correia et al. 2022, Epstein et al. 2023, Gillespie 2010, Glaveanu 2013, Jeon et al. 2021, Khosrowi et al. 2023, Liddell et al. 2024, Moruzzi 2025, Moruzzi et al. 2025, Peters et al. 2006, Sawyer & DeZutter 2009, Seaver 2019, Zhao et al. 2020): every attributed claim remains within verified abstract scope. In particular, Peters et al. (2006) at L61 explicitly notes 'reviewed in the abstract of Peters and colleagues' and preserves the abstract's caution that precise affective responses can sometimes lead to worse decisions.
- Independent full-text verification: PMC full text confirmed 'the non-generative AF2 model' and 'spurious structural order (hallucinations) in disordered regions' in Abramson et al. (2024, PMC11168924), and 48 Evoformer blocks, 0.96 angstroms, and 100,000 PDB structures in Jumper et al. (2021, PMC8371605). Standing theory file stark_vanden_broeck_2024.txt on disk verified Mobius topology, co-opting, leveraging vs delegating, and Watkins & Stark (2018) / Stark & Pais (2020) citations on pp. 1, 5, 14, and 16.

## 3. Quotations, Page Locators, and Accepted-Manuscript Handling

- Quotations checked: 66 double-quoted spans across lines 1-161 (21 distinct short primary-source quotes repeated selectively in synthesis/table, 1 Abramson et al. quote at L87, and quoted terms/editorial tokens). All 66 are VERIFIED verbatim (standard ASCII apostrophe normalization in 'J.P. Guildford's presidential address' on p. 3). Maximum primary-source quotation length is 19 words (L25), appropriate for a copyrighted accepted manuscript with no open license.
- Page pins: 100 percent of Karsizadeh [Kasirzadeh] and Moruzzi (2026) locators verified against pp. 1-12 (offset 0), including: zero occurrences of 'opaque'/'opacity'/'black box', single occurrence of 'transparency' on p. 10, single passing mention of Midjourney/DALL-E/Stable Diffusion on p. 9, 'isolated genuis' on p. 9, 'J.P. Guildford's presidential address' on p. 3, 'distributional agency' on p. 8, unmatched parenthesis on p. 6, 'LATEX Supplement' on even pages 2-12, three spellings of the first author's name on pp. 1, 8, and 11, Carlson 1977/DOI slip and Collomosse third-author slip on p. 11, and 'A.K. works at Google DeepMind.' on p. 10.
- MINOR m4 (L19, L25, L29, L89, L91, quotation-citation punctuation and heading consistency):
  1. Five sentences place a period inside the closing quotation mark AND a second period after the parenthetical citation (L25 '...concept of creativity." (Karsizadeh...).', L29 '...one-shot sense." (Karsizadeh...).', L29 '...creative process." (Karsizadeh...).', L89 '...Google DeepMind." (Karsizadeh...).', L91 '...one-shot sense." (Karsizadeh...).'). Concrete fix: remove the inner period before the closing quotation mark so the single sentence-ending period sits after the closing parenthesis (APA 7 Section 8.25).
  2. Heading L19 ('## What Karsizadeh and Moruzzi Argue') omits '[Kasirzadeh]', whereas all prose and table references include it. Concrete fix: change L19 to '## What Karsizadeh [Kasirzadeh] and Moruzzi Argue' for strict uniformity.

## 4. Lab Grounding Audit (Commit 5711f970)

All 7 commit-pinned Algorithmacy Lab files at contrib commit 5711f970 were fetched live from raw.githubusercontent.com and verified against every reported statistic:
- 2026a (algorithmic_opacity_and_human_observability_in_triads/results/summary.json, L65): VERIFIED. Asymmetric transparency E_pi_phi_s 0.107441 -> 0.125900 (reported 0.1074 -> 0.1259), TRUE_MACRO_strict 0.291680 -> 0.913947 (reported 0.2917 -> 0.9139); output_noise_opacity and mutual_black_box_with_human_compensation E_pi_phi_s -> 0.0000.
- 2026b (asymmetric_cooption_phase_diagram/results/summary.json, L81): VERIFIED. 50 cells total, 18 zero-feedback cells all yield 0.0000 macro_triad_WSC_mass, 32 two-sided cells have 11 zero cells; AND peak 0.852918 at (0.75, 1.00); XOR 1.0000 at (0.50, 1.00), 0.708878 at (0.50, 0.75), 0.358628 (35.9 percent) at (0.75, 1.00).
- 2026c (counterfactual_accountability/results/summary.json, L109): VERIFIED. 24 systems; TM_strict vs RGI Spearman -0.1321, Pearson -0.3478; Pearl vs Shapley Spearman 1.0000; actual singleton vs Pearl/Shapley Spearman -0.3841; 18 mediator-gate systems assign 100 percent human-outcome attribution to mediator S.
- 2026d (explainability_disclosures_and_legibility_illusion_in_triads/results/summary.json, L107): PARTLY VERIFIED -> MINOR m2. Performative legibility actual_share_H 0.6543 -> 0.5306, mass_TRUE_MACRO_strict 0.2140 -> 0.2845; mechanism simplification mass_TRUE_MACRO_strict 0.2140 -> 0.0000, actual_share_H 0.6543 -> 0.6666; third regime actual_share_H 0.8520, E_pi_phi_s 0.0000. All verified EXCEPT L107 describes '0.2813 to 0.0000' as 'direct human-to-human integration'. In summary.json, 0.2813 -> 0.0000 is mean complex_mass.WC (human-only dyadic complex mass), whereas mean E_pi_phi_WC (direct human-to-human integrated information) drops from 0.0711 to 0.0000.
  Concrete fix (L107): Replace 'eliminates direct human-to-human integration from 0.2813 to 0.0000' with 'eliminates human-only dyadic complex mass from 0.2813 to 0.0000' (or 'eliminates direct human-to-human integration from 0.0711 to 0.0000').
- 2026e (org_frontier/reviews/iit_beyond_consciousness/README.md, L63): VERIFIED. 40 sources, 92 percent since 2015, 0 citation links to six-work coordination canon, 15 percent compute Phi on real data.
- 2026f (intent_specification_and_idempotent_integration_in_triads/results/summary.json, L121): VERIFIED. 90 systems; intent specification complex_mass.WSC 0.1476 -> 0.6595, E_pi_phi_s 0.0768 -> 0.1072, actual_share_H 0.6654 -> 0.6459, mass_TRUE_MACRO_strict 0.6030 -> 0.4175; idempotent-integration and joint regimes E_pi_phi_s -> 0.0000.
- 2026g (oracy_literacy_algorithmacy_phase_transition_in_triads/results/summary.json, L67): VERIFIED. actual_share_H 1.0000 (direct oracy) or 0.6666 (literacy) -> 0.5227 (cooptive algorithmacy).
- Zero AI-drafted lab memos or unmerged PRs cited. Scope boundaries (in-silico 3-node Boolean systems, triad-exit interpretation of 0.0000 endpoints, distinction between Boolean cooption and institutional cooptation) are stated clearly.

## 5. Coverage, Upstream Fidelity, and Theory Fidelity

- Coverage: 10 of 10 structural units from Stage 1's coverage log (Title/Abstract, Sections 1, 2, 3, 4, 4.1, 4.2, 5, Competing Interests/Acknowledgments, and References) are accurately reconstructed.
- Upstream fidelity: All core claims from Stages 1-3 and 03b_OUTLINE.md are preserved without claim-strength inflation or dropped concessions. The four-target structure, comparative table (10 dimensions), 5 testable propositions, and 5 open questions faithfully reflect Stage 3.
- Theory fidelity: Exact match to Roger's December 19, 2026 definitions (L51-L59), conditional cooptation (conversion, joinder, retained terms at L77), numeracy refactoring rather than Ong (L61, L117-L119), Mobius platform topology via Stark and Vanden Broeck (2024, pp. 1, 5, 14, 16 at L69), algorithmacy distinct from legibility (L103-L107), and zero consciousness/mind claims for AI, algorithms, platforms, or organizations (L63, L113-L115).
- Competing-interest neutrality: L89 quotes 'A.K. works at Google DeepMind.' (p. 10) neutrally as case-selection context without alleging improper bias.

## 6. Adversarial Red-Team Review

Ranked from highest to lowest potential damage from Kasirzadeh and Moruzzi's strongest defender and a Philosophy of Science referee:

1. HIGH DAMAGE (Symposium-scope and conceptual-generality defense): A Philosophy of Science referee could argue that a 12-page PSA symposium paper is an ontological reframing against product-first views (Currie & Turner, 2023), not an empirical ethnography of Midjourney studios, and that AlphaFold 2 and pre-LLM HCI prototypes suffice to establish that process-first networked explanation beats product-first evaluation.
   Assessment and answer: L97 explicitly states and engages this defense fairly. The manuscript's reply holds: the article's own title, abstract, and Section 4.2 opening claim to account for creativity 'in the age of generative AI' and 'With the development of large pre-trained text-to-content models' (pp. 1, 8). Choosing non-generative AlphaFold 2 and four bespoke pre-LLM lab prototypes excludes diffusion hallucinations, corpus extraction, opacity, and retained terms from the ontological model itself.

2. MEDIUM DAMAGE (Conflation of predictive AI vs. generative AI in AlphaFold 2): A defender might argue that AlphaFold 2 generates novel 3D structural hypotheses even if its architecture is not a diffusion model, so calling it 'non-generative' leans on a narrow ML taxonomy.
   Assessment and answer: L87 and L89 preempt this cleanly by quoting Google DeepMind's own AlphaFold 3 paper ('the non-generative AF2 model', Abramson et al., 2024) and showing the substantive epistemic consequence (diffusion-based AF3 introduces structural hallucinations in disordered regions, directly complicating 'robust, non-accidental novelty' on p. 7).

3. MEDIUM DAMAGE (Asymmetry between commercial platforms and open-weight/research systems): A referee could object that the review replaces flat-network universalism with cooptation universalism, ignoring open-weight local models or academic tools.
   Assessment and answer: L77-L79 and L150 explicitly prevent this overreach by making cooptation conditional on conversion, joinder, and retained terms holding together, and contrasting hosted commercial services against frozen local open-weight models.

4. LOW-TO-MEDIUM DAMAGE (Scale gap in 3-node Boolean lab evidence): A referee could question whether 3-node binary Boolean models (Algorithmacy Lab, 2026a-2026g) can bear weight against sociological claims about large creative networks.
   Assessment and answer: L63, L81, L109, and L121 repeatedly and honestly bound all lab findings as in-silico evidence on small Boolean triads separated by a validation gap from live studios, using them to test structural counterexamples (such as performative legibility lowering human causal share) rather than as empirical studio proof.

5. LOW DAMAGE (Selective charitable reading of Section 5 provenance claims): A defender might note that Section 5 explicitly defers normative and institutional groundwork to future research and says provenance tools 'could bring about' (not 'automatically cause') an ontological shift (p. 10).
   Assessment and answer: L33 accurately quotes 'could bring about' and notes that normative groundwork is left to future research, so the review does not strawman Section 5.

## 7. Prose Hygiene Audit (Reported Separately from Style)

- clean_prose.py --inspect on pipeline/04_MANUSCRIPT.md: exit 0, length 65,530, total_flagged 0, counts {}.
- Zero em dashes (0), zero en dashes (0), zero spaced hyphens (0); page ranges use plain ASCII hyphens.
- Zero body bold spans; only 'Keywords:' at L7 is bolded.
- Title (L1): '# Networked Creativity Under Algorithmacy' (no subtitle).
- Formulaic 'not X, but Y': 0 occurrences. Natural 'rather than' is used appropriately per SUBSTACK_PROSE_MODEL.md Section 8.
- Disclosure placeholder (L160): 'This review was drafted with AI assistance. [Roger to state his own review and changes]' intact verbatim.
- MINOR h1 (L75, soft-intensifier AI tell): L75 opens a sentence with 'More importantly, treating the prompt-and-feedback interface as a neutral channel ignores what platform scholars have documented for over a decade.' ('importantly' is a watched soft-intensifier tell in human-pangram-prose / ai-prose-hygiene). Note: 'leverage' at L105 ('licensing leverage') is an ordinary noun, not the banned corporate verb.
  Concrete fix (L75): Replace 'More importantly, treating the prompt-and-feedback interface' with 'Worse, treating the prompt-and-feedback interface' or 'Beyond that, treating the prompt-and-feedback interface'.

## 8. Substack Style Audit (Reported Separately from Hygiene)

Evaluated against /workspace/academia-research-pipeline/SUBSTACK_PROSE_MODEL.md (including Section 8) and the book-review exemplars (causation-under-algorithmacy.md, epistemic-ecology-under-algorithmacy.md):
- MAJOR style findings: 0.
  - 'First,/Second,/Third,' chains: 0.
  - Editorial 'we' outside verbatim quotes: 0 (consistent authorial 'I' at L5, L17, L51, L59).
  - Praise/grading adjectives about the source: 0.
  - Process narration: 0.
  - Imperative or choppy staccato scene opening: 0 (L11 opens with a concrete, well-paced brand-designer studio scene).
  - Negation setups denying claims nobody made: 0.
  - Endings that grade the source: 0 (L154 closes cleanly on what the article does and where its boundary lies).
  - Prose cadence: mean sentence length 25.8 words (within the 20-29 word review target); mean paragraph length 122.6 words (slightly above the 75-115 target, driven by dense evidence paragraphs).
  - Roadmap (L17): uses the sanctioned 'Below, I ...' frame.
  - Front-loaded 'Because' sentences over 40 words: 0.
  - Content preservation: restyling dropped no concessions, citations, quotations, or page pins.
- MINOR s1 (L35, L67, and advisory note on L152):
  1. L35 contains an 88-word run-on sentence listing four distinct bibliographic slips ('On the bibliographic side, page 3 cites...'). Concrete fix: split into two sentences after '(2005 Routledge book)' or after 'IEEE paper'.
  2. L67 contains a 79-word overloaded sentence ('Even within the lab's own formal work, capturing cognitive refactoring remains delicate:...'). Concrete fix: split into two sentences before 'Yet representing mode shifts on a single scalar axis...'.
  3. Advisory exemplar-alignment note (L152): L152 contains five explicit question-marked sentences under 'Five open questions mark the research agenda ahead.' These are genuine research questions rather than rhetorical questions, so they are not a rule violation, though Roger's book-review exemplars (causation, epistemic-ecology) generally keep reviews declarative with 0-1 questions. Convert to declarative agenda items only if Roger prefers a tighter exemplar match.

## 9. Unverified Items

- Still & d'Inverno (2016): exact consecutive page numbers inside the combined 40 MB ICCC 2016 proceedings volume remain unverified (the standalone official ICCC 2016 PDF is 8 unnumbered pages; URL verified HTTP 200).
- 16 ABSTRACT ONLY references: full texts were not obtained (all claims in 04_MANUSCRIPT.md stay strictly within verified abstracts).
- Final typeset version of Karsizadeh [Kasirzadeh] and Moruzzi (2026): volume, issue, final pagination, and whether Cambridge University Press corrects the byline spelling 'Karsizadeh' to 'Kasirzadeh' cannot be verified until the final issue is typeset.

## 10. Author Sign-Off Items for Roger

1. Replace the disclosure placeholder at L160 ('[Roger to state his own review and changes]') before publication.
2. Recheck Cambridge Core metadata before final packaging for the first-author byline discrepancy ('Atoosa Karsizadeh' vs. canonical 'Atoosa Kasirzadeh' vs. p. 11 'Kasirzadeh, Atooza') and check whether a final typeset issue supersedes the December 28, 2026 accepted manuscript.
3. Decide whether L69 keeps the general attribution '(crediting earlier work on Möbius organizations)' or explicitly names and adds Watkins and Stark (2018) and Stark and Pais (2020) to the reference list.
4. Confirm the interpretive working-reading qualifier mapping opaque, cooptive, and irreducible onto phenomenological, cognitive, and coordinative (L59, L158).
5. Confirm acceptance of the 16 abstract-only references (especially Peters et al., 2006) without obtaining full texts.
6. Confirm reading zero-integration endpoints as triad exit (L65, L107, L121, L152) and keeping the tension note between scalar phase transitions and numeracy refactoring (L67, L152).
7. Confirm whether 8,751 words total (7,872 before References) and the five question-formatted open questions at L152 fit the intended Substack post.
