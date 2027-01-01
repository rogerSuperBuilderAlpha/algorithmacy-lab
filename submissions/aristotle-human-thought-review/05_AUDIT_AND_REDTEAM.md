# Stage 5 Audit and Red-Team: Aristotle on Human Thought Under Algorithmacy

Project: aristotle-human-thought-review
Mode: book-review (full cover-to-cover algorithmacy book review)
Auditor: Manuscript Auditor (Stage 5)
Date: 2026-12-30
Audited manuscript: pipeline/04_MANUSCRIPT.md (SHA-256 prefix cd90f215, 221 lines, 8,034 words total, 7,279 words before References)
Upstream inputs verified: pipeline/00_BRIEF.md (53fca225), source/SOURCE_NOTE.md (965f0649), source/corcilius_2024_aristotle_human_thought.page-marked.txt, pipeline/01_DECONSTRUCTION.md (a47b3ad0), pipeline/02_RESEARCH_SYNTHESIS.md (5db89471), pipeline/03_ALGORITHMACY_ANALYSIS.md (89675b07), pipeline/03b_OUTLINE.md (edc711fa), pipeline/HANDOFF_04.md (c987d72a)

## 1. Verdict and Finding Counts

- Verdict: MINOR REVISION (REVISE on PASS/REVISE/BLOCK scale)
- CRITICAL: 0
- MAJOR: 0
- MINOR: 8 (6 citation, URL, primary-source count, and placement items: m1-m6; 0 prose hygiene items; 2 Substack style items: s1-s2)
- Prose hygiene (separate from style): PASS (0 findings; clean_prose.py --inspect returns 0 flags, 0 em dashes, 0 en dashes, 0 body bold spans outside Keywords)
- Substack style (separate from hygiene): 2 MINOR findings (s1, s2), 0 MAJOR findings

The manuscript is unusually accurate, well-structured, and disciplined. Every direct quotation (26 of 26), every sampled primary-source printed page pin (153 locators across 101 parenthetical groups), every Bekker citation (4 of 4), every body-prose author first name, all 14 Crossref DOIs, and all 8 commit-pinned algorithmacy-lab files at commit 5711f970 check out cleanly. Eight minor fixes remain before packaging: one dead publisher URL (Modrak, 1987, HTTP 404), one SEP edition/URL mismatch (Frede & Martijn, 2025 vs. live August 2026 URL), three small primary-source count slips inherited or conflated from Stage 1 (Ross 77 vs. 70/76, Philoponus 40 vs. 37/40, printed slips 15 vs. 14), one sentence with mid-sentence page parentheticals, and two minor style adjustments.

## 2. Quotations, Printed Page Locators, and Bekker Citations

- Pagination verified against source/corcilius_2024_aristotle_human_thought.page-marked.txt (336 PDF pages): frontmatter uses Roman numerals i-xviii (PDF pp. 1-18); body and backmatter run across printed Arabic pages 1-310 (PDF pp. 19-328, constant offset printed = PDF minus 18); PDF pp. 329-336 are trailing blank pages.
- Direct quotations: 26 of 26 VERIFIED verbatim on the cited printed pages (0 SOFTENED, 0 WRONG, 0 NOT CHECKED; access level: FULL TEXT READ). Two quotes (L35 p. xv, L53 p. 249) normalize the book's printed en dash in 'An. III 4-8' to an ASCII hyphen per house rules, and L43 (p. 109) converts the book's inner double quotes around 'uses' to single quotes inside a double-quoted quotation per APA 7.
- Printed page locators: 101 Corcilius et al. (2024) parenthetical pin groups containing 153 individual page or range locators, plus 2 standalone backmatter page parentheticals on L53. All checked against the page-marked text: 153 VERIFIED, 0 WRONG, 0 NOT CHECKED.
- Bekker citations in body prose: 4 of 4 VERIFIED (L69 accurately reports the book's three printed slips '1077b26-1078a8' on pp. 241, 244, 289 and the correct Nicomachean Ethics X 7 locus '1177b26-1178a8').
- Book-level counts verified: 0 mentions of Modrak across all 336 pages (confirmed), 0 Philoponus entries in References pp. 291-298 (confirmed), List of Figures p. ix omits Table 3.1 on p. 146 (confirmed), Metaphysics IV 20 slip on p. 87 (confirmed), unformatted Roreitner entries on p. 297 (confirmed). Three count descriptions need minor precision fixes (m3, m4, m5 below).

## 3. Citation Audit (APA 7 Parity, DOIs, URLs, First Names, and Access Bounds)

- Bidirectional APA 7 parity: 38:38 exact 1:1 match (38 reference entries on L146-L220; 38 distinct works cited across 163 parenthetical citations in L1-L143; 0 uncited references; 0 missing reference entries).
- Reference list alphabetical order: PASS (0 ordering errors).
- Multi-work parenthetical alphabetical order (APA 7 Section 8.12): PASS (0 ordering errors across all semicolon-separated parentheticals).
- APA 7 Section 9.8 multi-author lists: PASS (all references list full authors accurately, including Peters et al., 2006 with 6 authors; 0 APA 6th truncations).
- End-of-sentence parenthetical placement: 163 of 163 author-year parentheticals sit at sentence end; 2 standalone page parentheticals on L53 sit mid-sentence (flagged as m6).
- Author first names written in body prose: 100 percent verified, 0 guessed expansions (Klaus Corcilius, Andrea Falcon, Robert Roreitner, Aurelius Forster verified on p. 255/294, Deborah K. W. Modrak verified via Crossref, John Philoponus, John McDowell verified via lab README, Roger B. Hunt III / Roger Hunt).
- DOI resolution via Crossref: 14 of 14 DOIs resolved HTTP 200 with matching authors, titles, journals, volumes, issues, and pages. Note on L200 (Modrak, 2001): Crossref records published-print 2000-10-30 and published-online 2009-11-16, while the Cambridge University Press imprint/copyright year is 2001 (standard scholarly citation; no change required).
- Non-DOI, non-lab URL resolution: 14 of 15 URLs returned HTTP 200 with matching titles (Perseus x2, NDPR x7, BMCR x3, SEP x2); 1 URL returned HTTP 404 (Modrak, 1987 on L198, flagged as m1). Ross (1961) on L210 appropriately carries no URL.
- SEP date verification: Shields (2026, November 9) on L212 matches the live SEP revision date (Mon Nov 9, 2026) and Supplement G (active-mind.html) verbatim contains 'Rorschach Test for Aristotelians'. Frede and Martijn (2025) on L182 cites the Winter 2025 edition while linking the live unarchived URL, which was substantively revised on August 13, 2026 (flagged as m2).
- Access-level discipline: PASS. Claims for Peters et al. (2006, ABSTRACT ONLY, L27 and L97), Hobbs (2026, ABSTRACT ONLY, L59), and Tuominen (2026, METADATA ONLY, L59) stay strictly within verified bounds and disclose those bounds explicitly. Caston (1999, pp. 199, 201), Shields (2026), Stark and Vanden Broeck (2024, pp. 1, 5, 16), and Reyna and Brainerd (2023) are verified FULL TEXT READ.

## 4. Theory Fidelity and Lab Grounding

- Roger's December 19, 2026 definitions: Exact across L23-L29 (oracy, literacy, algorithmacy; three parallel conditions phenomenological, cognitive, coordinative; working-reading status of one-to-one adjective alignment explicitly flagged on L25; numeracy refactoring model rather than Ong via Peters et al., 2006 and Reyna & Brainerd, 2023; algorithmacy distinct from legibility; Phi strictly as causal irreducibility).
- Zero consciousness/mind claims: PASS. L31, L105, and L124 state explicitly that zero claims of consciousness, sentience, or mind are made for AI, algorithms, platforms, or organizations.
- Mobius attribution: L29 and L87 cite Stark and Vanden Broeck (2024, pp. 5, 16) and credit 'earlier work on Mobius organizations' without naming Watkins and Stark (2018) or Stark and Pais (2020) directly. Logged as a Roger sign-off item (consistent with recent reviews).
- Lab grounding at commit 5711f970 (rogerSuperBuilderAlpha/algorithmacy-lab, contrib): All 8 of 8 raw GitHub URLs returned HTTP 200 (7 results/summary.json files and 1 foundations/mind_and_world/README.md). Zero AI-drafted lab memos or unmerged PRs are cited.
- Independent verification of every lab number and metric label: PASS across all 8 studies.
  - 2026a (opacity, 90 systems, L79): asymmetric transparency E_pi_phi_s 0.1074 to 0.1259, support_FULL 0.3338; zero endpoints at output_noise_opacity=1.0 and mutual_black_box=1.0. Exact.
  - 2026b (asymmetric cooption, 50 cells, L89): 18/18 unilateral cells macro_triad_WSC_mass=0; 11/32 bilateral cells=0; AND (0.75, 1.00)=0.8529; XOR (0.50, 0.75)=0.7089, (0.75, 0.75)=0.2003, (0.75, 1.00)=0.3586 (35.9 percent). Exact.
  - 2026c (counterfactual accountability, 24 systems, L109): TM_strict vs. RGI Spearman -0.1321, Pearson -0.3478; largest RGI in literacy_moderator (0.2590, 0.2479, 0.2469) and noisy MAJ (0.1974), all TM_strict=0.0000; Pearl vs. Shapley Spearman 1.0000 across all 3 nodes; both vs. IIT 4.0 singleton actual-causation Spearman -0.3841. Exact.
  - 2026d (explainability disclosures, 90 systems, L77): PERFORMATIVE_LEGIBILITY x=0 to x=1 actual_share_H 0.6543 to 0.5306, complex_mass.WSC 0.4395, E_pi_phi_s 0.0906; MECHANISM_SIMPLIFICATION x=0 to x=1 complex_mass.WSC 0.6369, E_pi_phi_s 0.1183 to 0.1414, actual_share_H 0.6666. Exact.
  - 2026e (IIT beyond consciousness archival review, L31): n=40 sources. Exact.
  - 2026f (intent specification, 90 systems, L101): INTENT_SPECIFICATION x=0 to x=1 complex_mass.WSC 0.1476 to 0.6595, E_pi_phi_s 0.0768 to 0.1072, actual_share_H 0.6654 to 0.6459; full-strength IDEMPOTENT_INTEGRATION and JOINT_ALGORITHMACY E_pi_phi_s=0.0000. Exact.
  - 2026g (mind_and_world README, L107): Lean 4 formalization of John McDowell's Mind and World with passive actualization of conceptual capacities in the space of reasons. Exact.
  - 2026h (phase transition, 90 systems, L101): actual_share_H 1.0000 (oracy x=0), 0.6666 (literacy x=0), 0.5227 (cooptive algorithmacy x=1) with mass_TRUE_MACRO_strict=0.4465. Exact.

## 5. Coverage, Upstream Fidelity, and Adversarial Red-Team

- Cover-to-cover coverage: PASS. All 14 book units from Stage 1's coverage log (frontmatter, Chapters 1-7 with individual authorship correctly attributed, facing Greek text and English translation, 12-entry Glossary, 206-entry References, both indexes, 3 figures, Table 3.1) are covered.
- Upstream fidelity: PASS. All 8 open problems from HANDOFF_03.md are integrated transparently without overclaiming or hiding tensions. No claims were strengthened beyond upstream support.
- Adversarial red-team (from Corcilius, Falcon, and Roreitner's strongest defender and a Phronesis / ancient-philosophy referee), ranked by potential damage:
  1. Cross-level anachronism (Medium risk, well-mitigated): A Phronesis referee could argue that testing an ancient-philosophy commentary on individual human nous against commercial algorithmic platforms compares incompatible domains. Answer already present: L17 and L140 explicitly separate philological reconstruction from structural testing and never attribute algorithmic concepts to Aristotle or the three authors. No change needed.
  2. Lexical opportunism on 'co-opt' and 'representational and causal substitute' (Medium risk, well-mitigated): A defender of Corcilius and Falcon could argue that ordinary English phrasing ('co-opt' on pp. 109, 251; 'representational and causal substitute' on p. 183) is being stretched into organization theory. Answer already present: L83 and L140 explicitly disclaim any lexical equation and ground the contrast structurally in agency boundary, rule-setting, and perceptual tethering. No change needed.
  3. Overstating the Chapter 6 / Chapter 7 separability tension (Low-Medium risk, fair as written): A defender of Roreitner could argue that Chapter 7 (p. 250) summarizes ordinary embodied human nous while Chapter 6 (pp. 243-245) and the Glossary (p. 289) treat the limiting case of thinking separate substances, so the two passages are complementary rather than contradictory. L65 states the tension calmly and cites both passages accurately; a reviewer may still disagree, which is normal scholarly debate rather than an error.
  4. Small-model Boolean validation gap (Low risk, well-mitigated): Organization theorists could discount 3-node binary Markov chains as toy models. Answer already present: L31, L89, L101, L109, and L140 state the validation gap, triad-exit endpoints, noise-only intent scope, and Wave 124 nulls openly.

## 6. Prose Hygiene and Substack Style (Reported Separately)

### 6.1 Prose Hygiene: PASS (0 findings)

- clean_prose.py --inspect on pipeline/04_MANUSCRIPT.md: exitCode 0, length 59529, total_flagged 0, counts {}, samples {}.
- Em dashes: 0. En dashes: 0. Double hyphens in prose: 0 (3 occurrences are the Markdown table rule on L116).
- Body bold: 0 spans outside the permitted structural label Keywords (L7).
- Title: '# Aristotle on Human Thought Under Algorithmacy' (no subtitle).
- Formulaic 'not X, but Y' / 'Not only ... but also': 0.
- Banned AI words and praise adjectives outside verbatim quotes: 0 ('war-beacon' on L47, L65, L93 refers to Aristotle's literal beacon example on pp. 182-183; 'additionally' on L99 is inside a verbatim Glossary quotation).
- Disclosure placeholder intact verbatim on L9: 'This review was drafted with AI assistance. [Roger to state his own review and changes]'

### 6.2 Substack Style: 2 MINOR findings (0 MAJOR)

- Checked against /workspace/academia-research-pipeline/SUBSTACK_PROSE_MODEL.md (including Section 8) and the 4 book-review exemplars (adaptationism, causation, epistemic-ecology, privacy-and-surveillance).
- Passed checks: authorial 'I' used cleanly; 0 editorial 'we'; 0 'First,/Second,/Third,' chains; 0 praise/grading adjectives; 0 imperative or staccato scene openings; 0 negation setups; 0 grading endings; roadmap on L19 opens 'Below, I ...' per SUBSTACK_PROSE_MODEL.md line 208; three modes defined with people as subjects on L23; natural 'rather than' permitted per Section 8; L138 poses genuine research open questions in an Open Questions section rather than rhetorical questions in review prose.
- Two MINOR style findings logged below as s1 (mild reviewer-diligence framing on L15) and s2 (48-word front-loaded 'When' sentence on L87 and 69-word overloaded sentence on L89).

## 7. Detailed Findings

### m1 (MINOR, Citation / URL, L198): Dead publisher URL for Modrak (1987)
- Location: Line 198 (References).
- Original: Modrak, D. K. W. (1987). *Aristotle: The power of perception*. University of Chicago Press. https://press.uchicago.edu/ucp/books/book/chicago/A/bo3637470.html
- Evidence: Live HTTP GET returns HTTP 404 ('Page Not Found - University of Chicago Press'). Under APA 7 Section 10.2, print books without a DOI do not require a publisher URL.
- Concrete revision: Modrak, D. K. W. (1987). *Aristotle: The power of perception*. University of Chicago Press.

### m2 (MINOR, Citation / Metadata, L182): SEP edition and live URL mismatch for Frede and Martijn
- Location: Line 182 (References).
- Original: Frede, D., & Martijn, M. (2025). Alexander of Aphrodisias. In E. N. Zalta & U. Nodelman (Eds.), *The Stanford Encyclopedia of Philosophy* (Winter 2025 ed.). https://plato.stanford.edu/entries/alexander-aphrodisias/
- Evidence: The live unarchived SEP URL now points to the August 13, 2026 substantive revision ('First published Mon Oct 13, 2003; substantive revision Thu Aug 13, 2026'), whereas the Winter 2025 edition lives at the verified HTTP 200 archive URL https://plato.stanford.edu/archives/win2025/entries/alexander-aphrodisias/.
- Concrete revision (Option A, keeping 2025 in-text citation on L63): Frede, D., & Martijn, M. (2025). Alexander of Aphrodisias. In E. N. Zalta & U. Nodelman (Eds.), *The Stanford Encyclopedia of Philosophy* (Winter 2025 ed.). https://plato.stanford.edu/archives/win2025/entries/alexander-aphrodisias/
- Concrete revision (Option B, matching live URL and L212 Shields format): Update L63 to (Corcilius et al., 2024, pp. 250-251; Frede & Martijn, 2026) and L182 to Frede, D., & Martijn, M. (2026, August 13). Alexander of Aphrodisias. In E. N. Zalta & U. Nodelman (Eds.), *The Stanford Encyclopedia of Philosophy*. https://plato.stanford.edu/entries/alexander-aphrodisias/

### m3 (MINOR, Primary-Source Count, L57): Conflated W. D. Ross mention count
- Location: Line 57 (Section 4).
- Original: It rescues *De anima* III 6-8 from older patchwork readings, engaging Ross's standard commentary across 77 body mentions as its primary philological foil (Corcilius et al., 2024; Ross, 1961).
- Evidence: Independent count on source/corcilius_2024_aristotle_human_thought.page-marked.txt finds 77 occurrences of the substring 'Ross', of which 1 is a different scholar ('M. Rossetto'), 5 appear in References (pp. 291-298), and 1 appears in the General Index (p. 310). Actual mentions of W. D. Ross are 70 in the chapters and textual apparatus (27 in Chapters 1-7; 43 in the Greek text and translation, pp. 255-279) and 76 across the whole book.
- Concrete revision: It rescues *De anima* III 6-8 from older patchwork readings, engaging Ross's standard commentary across 70 mentions in the chapters and textual apparatus (76 across the whole book) as its primary philological foil (Corcilius et al., 2024; Ross, 1961).

### m4 (MINOR, Primary-Source Count, L67): Conflated John Philoponus mention count
- Location: Line 67 (Section 4).
- Original: John Philoponus appears 40 times in the body and footnotes yet receives zero entries in the reference list (Corcilius et al., 2024, pp. 291-298).
- Evidence: Independent count finds 40 occurrences of 'Philoponus' across the whole book: 37 in the chapters, translation, and footnotes (33 in Chapters 1-7; 4 in pp. 255-279), plus 1 in Abbreviations (p. xii), 1 in the Index of Passages (p. 305), and 1 in the General Index (p. 309), with 0 in References (pp. 291-298).
- Concrete revision: John Philoponus appears 37 times in the chapters, translation, and footnotes (40 times across the whole book) yet receives zero entries in the reference list (Corcilius et al., 2024, pp. 291-298).

### m5 (MINOR, Primary-Source Count, L69): Printed-slip count includes external metadata item
- Location: Line 69 (Section 4).
- Original: Fifteen verified printed slips also mark the published OUP text.
- Evidence: Stage 1 (01_DECONSTRUCTION.md Section 9.2) lists 15 items total, of which items 1-14 are printed slips, cross-reference errors, and formatting inconsistencies inside the published OUP text, while item 15 covers external repository and Crossref metadata discrepancies (Crossref publisher string, Unpaywall license label, OAPEN page count).
- Concrete revision: Fourteen verified printed slips and formatting errors also mark the published OUP text, alongside external metadata discrepancies at Crossref, Unpaywall, and OAPEN.

### m6 (MINOR, APA Placement, L53): Two mid-sentence page parentheticals
- Location: Line 53 (Section 3).
- Original: The backmatter supplies Aurelius Forster's 1912 Greek text with selective departures and a facing English translation (pp. 255-279), followed by a 12-entry Glossary that names literacy as Aristotle's paradigmatic example of first actuality (pp. 281-282) and insists that "a phantasma taken by itself is not representational in character" (Corcilius et al., 2024, p. 288).
- Evidence: Two mid-sentence page parentheticals break the house convention for end-of-sentence parenthetical placement. (Keep the exact diaeresis in Forster as printed in L53.)
- Concrete revision: The backmatter supplies Aurelius Förster's 1912 Greek text with selective departures and a facing English translation, followed by a 12-entry Glossary that names literacy as Aristotle's paradigmatic example of first actuality and insists that "a phantasma taken by itself is not representational in character" (Corcilius et al., 2024, pp. 255-279, 281-282, 288).

### s1 (MINOR, Substack Style, L15): Mild reviewer-diligence framing
- Location: Line 15 (Section 1).
- Original: My reading covers the frontmatter, all seven chapters, the facing Greek text and English translation of *De anima* III 4-8, the Glossary, the 206-entry reference list, both indexes, 721 footnotes, three figures, and Table 3.1 (Corcilius et al., 2024, pp. i-310).
- Evidence: SUBSTACK_PROSE_MODEL.md (line 253) advises against sentences about the reviewer's diligence; stating the volume's contents directly conveys the same bibliographic facts without self-narration.
- Concrete revision: The volume contains the frontmatter, seven chapters, the facing Greek text and English translation of *De anima* III 4-8, a 12-entry Glossary, a 206-entry reference list, two indexes, 721 numbered footnotes, three figures, and Table 3.1 (Corcilius et al., 2024, pp. i-310).

### s2 (MINOR, Substack Style, L87 and L89): Front-loaded 48-word 'When' sentence and 69-word multi-clause sentence
- Location: Line 87 and Line 89 (Section 6).
- Original (L87, 48 words): When a ranking feed, clinical triage engine, or generative assistant curates the very prompts and alerts that trigger human deliberation, an external platform converts the user's own desire to know into a coordination resource, joins reasons and incentives inside one interface, and retains unilateral control over the terms.
- Concrete revision (L87): A ranking feed, clinical triage engine, or generative assistant curates the very prompts and alerts that trigger human deliberation. By doing so, the external platform converts the user's own desire to know into a coordination resource, joins reasons and incentives inside one interface, and retains unilateral control over the terms.
- Original (L89, 69 words): Bilateral feedback is necessary for full-triad macro emergence, yet 11 of 32 two-sided cells still yield zero triadic mass, while triadic emergence peaks off-diagonal under asymmetric weights: the AND gate reaches 0.8529 at weights 0.75 and 1.00, while the XOR gate reaches 0.7089 at weights 0.50 and 0.75, drops to 0.2003 at symmetric 0.75 and 0.75, and reaches 35.9 percent (0.3586) at weights 0.75 and 1.00 (Algorithmacy Lab, 2026b).
- Concrete revision (L89): Bilateral feedback is necessary for full-triad macro emergence, yet 11 of 32 two-sided cells still yield zero triadic mass, and triadic emergence peaks off-diagonal under asymmetric weights (Algorithmacy Lab, 2026b). Specifically, the AND gate reaches 0.8529 at weights 0.75 and 1.00, while the XOR gate reaches 0.7089 at weights 0.50 and 0.75, drops to 0.2003 at symmetric 0.75 and 0.75, and reaches 35.9 percent (0.3586) at weights 0.75 and 1.00 (Algorithmacy Lab, 2026b).

## 8. Unverified Items

- Access-bounded secondary sources (explicitly bounded in the manuscript and verified by metadata/abstract only, not full text): Peters et al. (2006, ABSTRACT ONLY), Hobbs (2026, ABSTRACT ONLY), Tuominen (2026, METADATA ONLY), Modrak (1987, METADATA ONLY; 2001, ABSTRACT ONLY), Charles (2021, ABSTRACT ONLY, supplemented by Reece, 2022 NDPR full text), Cohoe (2013b, ABSTRACT ONLY), Frede (1992/1995, ABSTRACT ONLY), Kosman (1992/1995, ABSTRACT ONLY), Miller (2012, ABSTRACT ONLY), Ross (1961, METADATA ONLY), Roreitner (2025, METADATA ONLY).
- OpenAlex citing list for Corcilius et al. (2024) (W4405315534 reports cited_by_count = 10, but OpenAlex's citing-works filter returned HTTP 429 during Stage 2; only the 2 Semantic Scholar / Crossref 2026 citing articles, Hobbs 2026 and Tuominen 2026, are cited).

## 9. Sign-Off Items for Roger

1. Replace the AI-assistance disclosure placeholder on L9 ('[Roger to state his own review and changes]') with your own review and edit statement.
2. Decide whether L29 and L87 keep the general attribution to 'earlier work on Möbius organizations' (citing Stark & Vanden Broeck, 2024, pp. 5, 16) or explicitly name and add Watkins and Stark (2018) and Stark and Pais (2020) to References.
3. Confirm the interpretive working-reading alignment of 'opaque', 'cooptive', and 'irreducible' onto the three conditions (phenomenological, cognitive, coordinative) on L25.
4. Confirm treating zero-integration lab endpoints as triad exit (L79, L101) and retaining the critique of the lab's scalar phase-transition dial against the numeracy refactoring model (L101, L132, L138).
5. Accept reliance on the abstract-only and metadata-only secondary references listed in Section 8 (especially Peters et al., 2006).
6. Confirm whether 8,034 words total (7,279 before References) and the four open questions in Section 11 (L138) fit the intended Substack post.
