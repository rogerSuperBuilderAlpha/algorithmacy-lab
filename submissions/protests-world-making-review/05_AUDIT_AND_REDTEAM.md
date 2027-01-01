# Stage 5 Audit and Red-Team Review: Protests as World-Making Under Algorithmacy

Verdict: MINOR REVISION
Project: /workspace/protests-world-making-review/
Mode: book-review (full cover-to-cover algorithmacy review of an open-access journal article)
Manuscript audited: pipeline/04_MANUSCRIPT.md (SHA prefix 41e88333, 259 lines, 7,924 words total, 6,946 words before References)
Primary source: Lidal Dror and Sukaina Hirji (2026), "Protests as World-Making Projects", *Noûs*, advance online publication, pp. 1-14 (offset 0), DOI 10.1111/nous.70068
Upstream artifacts verified: pipeline/00_BRIEF.md (7f7e9543), source/SOURCE_NOTE.md (44ec1b44), pipeline/01_DECONSTRUCTION.md (1dd6ebbd), pipeline/02_RESEARCH_SYNTHESIS.md (d5aea9f5), pipeline/03_ALGORITHMACY_ANALYSIS.md (4e7524a5), pipeline/03b_OUTLINE.md (6e567b4d), pipeline/HANDOFF_04.md (8df64466)
Audit date: December 30, 2026 (America/New_York)

## 1. Executive Summary and Finding Counts

04_MANUSCRIPT.md is a well-structured, fair, and empirically grounded algorithmacy review of Dror and Hirji (2026). Independent verification against the page-marked Wiley PDF, Crossref and OpenAlex metadata, live polling and news sources, and all seven commit-pinned Algorithmacy Lab summary.json files (commit 5711f970) confirms strong overall fidelity. Every direct quotation from Dror and Hirji (2026) and Stark and Vanden Broeck (2024) matches verbatim, APA 7 citation parity holds at 48:48 with strict alphabetical order in References and multi-work parentheticals, end-of-sentence parenthetical placement is consistent throughout, and clean_prose.py --inspect reports 0 flags.

One MAJOR citation defect and seven MINOR findings block an immediate ACCEPT:

- CRITICAL: 0
- MAJOR: 1 (M1: sixth author Anca D. Dragan omitted from Milli et al., 2025 on line 212)
- MINOR (Citation, Factual, and Lab Precision): 4 (m1: standalone word "mediated" never appears in Dror & Hirji and fn. 5 says "representatives" rather than "elected representatives", lines 85 and 132; m2: "reaching" phrasing for XOR 0.3586 in Algorithmacy Lab 2026b obscures XOR's true off-diagonal peak of 1.0000 at 0.50 and 1.00, line 99; m3: over-pinned single-page locator p. 132 on Tufekci 2017 for a book-wide synthesis, line 89; m4: unverified page range 1-14 on Mundt et al. 2018 where Crossref records article identifier 2056305118807911, line 218)
- MINOR (Prose Hygiene, reported separately): 1 (h1: four watched AI filler words on lines 5, 39, 47, and 79)
- MINOR (Substack Style, reported separately): 2 (s1: staged objection opener "A tempting reply is that" on line 117 and "serve(s) as" phrasing on lines 39 and 43; s2: dense 69-word polling sentence on line 109)

All eight findings have exact, re-verified fixes below that preserve claim strength.

## 2. Citation Audit and APA 7 Verification

### 2.1 Bidirectional Parity, Ordering, and Placement

- Bidirectional parity: PASS (48 in-text citations : 48 Reference entries; 0 uncited references, 0 missing references).
- Reference alphabetical order: PASS (all 48 entries strictly alphabetical under APA 7 Section 9.44).
- Multi-work parenthetical alphabetical order (APA 7 Section 8.12): PASS across all multi-work parentheticals (including line 33: Dror, 2026 before Dror & Hirji, 2026, which follows APA 7 single-author-before-multi-author precedence).
- End-of-sentence parenthetical placement: PASS (0 mid-sentence parenthetical citations and 0 standalone mid-sentence page pins).
- Advance online publication format on Dror & Hirji (2026): PASS (line 186 omits the placeholder "00" volume from the Wiley proof footer and cites "Advance online publication" with DOI 10.1111/nous.70068).
- Author first names and initials: PASS across 47 of 48 entries; FAIL on line 212 (M1, missing sixth author Dragan, A. D.).
- APA 7 Section 9.8 multi-author lists: PASS on all entries except M1 (no APA 6 truncation at 7 authors; max author count is 6 on Peters et al., 2006 and Milli et al., 2025).

### 2.2 DOI Resolution and Live URL Checks

All 27 DOI-bearing references resolved via Crossref and OpenAlex (HTTP 200). All 7 GitHub Algorithmacy Lab data file URLs at commit 5711f970 resolved via raw.githubusercontent.com (HTTP 200). All 14 non-DOI external URLs were live-checked:

- HTTP 200 (12 of 14): ElGendy (2024), Horowitz et al. / Pew (2025), Mogelson (2020), Monmouth University Polling Institute (2020), Nolan (2020), Osterweil (2020), Saad / Gallup (2020), Sullivan & Forliti / PBS (2020), Taylor (2021), Tufekci (2017 PDF), Ulfelder (2024), Wang (2024).
- HTTP 200 with standard browser Accept header (1 of 14): Taíwo / Time (2025) returned HTTP 406 on a minimal Accept header and HTTP 200 with standard HTML Accept headers; the verbatim quote "low-hanging fruit of symbolic transformation" attributed to Keeanga-Yamahtta Taylor was verified on the live page.
- Verified via webFetch (1 of 14): Kingson / Axios (2020) returned HTTP 403 to raw HTTP fetch (Cloudflare interstitial) and loaded cleanly via webFetch, confirming the headline, author Jennifer A. Kingson, date September 16, 2020, and "$1 billion to $2 billion of paid insurance claims".
- Zero dead 404 URLs.

### 2.3 Empirical Polling and Study Figures Verification

Every empirical figure cited in 04_MANUSCRIPT.md was checked independently against primary pages, PMC XML, or OpenAlex abstracts:

- Monmouth University Polling Institute (2020), line 109: VERIFIED (FULL TEXT, live HTTP 200). June 2, 2020 poll: 57% view anger as fully justified; 17% view protester actions including burning the precinct as fully justified; 38% say not at all justified (45% White, 21% Black).
- Horowitz, Cox, & Hurst / Pew Research Center (2025), line 111: VERIFIED (FULL TEXT, live webFetch). U.S. adult support for Black Lives Matter: 67% in June 2020, 55% in September 2020, 51% in 2023, 52% in May 2025 with 45% opposed.
- Saad / Gallup (2020), line 111: VERIFIED (FULL TEXT, live HTTP 200). August 5, 2020: 81% of Black Americans want police to spend the same amount (61%) or more time (20%) in their local area; 19% want less time.
- Ulfelder / Crowd Counting Consortium (2024), line 57: VERIFIED (FULL TEXT, live HTTP 200). More than 3,700 pro-Palestinian protest days at over 500 U.S. schools, encampments at more than 130 campuses, more than 3,600 arrests, and only a few dozen protest days with property damage, much of it limited to graffiti. Confirms that Dror & Hirji (2026, p. 9, fn. 53) invert the cited report.
- Wang (2024), line 41: VERIFIED (FULL TEXT, live HTTP 200). Penn's Gaza Solidarity Encampment ran 16 days from April 25 to May 10, 2024 on College Green.
- Kingson / Axios (2020), line 93: VERIFIED (FULL TEXT, live webFetch). Insured property damage estimated at $1 billion to $2 billion.
- Brady et al. (2021), line 91: VERIFIED (FULL TEXT, PMC8363141). 7,331 Twitter users, 12.7 million tweets, two preregistered experiments; reinforcement learning and norm learning amplify moral outrage expression.
- Rathje, Van Bavel, & van der Linden (2021), line 91: VERIFIED (FULL TEXT, PMC8256037). 2,730,215 Facebook and Twitter posts from news outlets and U.S. members of Congress; political out-group posts shared about twice as often as in-group posts; each out-group term raises sharing odds by 67%.
- Milli et al. (2025), line 91: VERIFIED (FULL TEXT, PMC11894805). Preregistered audit of Twitter's engagement-based ranking vs reverse-chronological baseline; amplifies emotionally charged, out-group hostile content that leaves users feeling worse about political opponents and underperforms stated preferences. (Reference entry missing 6th author Dragan, A. D., logged as M1.)
- Wasow (2020), line 113: VERIFIED (FULL TEXT in Stage 2; OpenAlex abstract confirmed). Rainfall IV across 1960s Black protests; nonviolent protests raised Democratic presidential vote share 1.6-2.5%; protester-initiated violence shifted media framing toward social control and moved White voters 1.5-7.9% toward Republicans in 1968.
- Enos, Kaufman, & Sands (2019), line 113: VERIFIED (FULL TEXT in Stage 2; OpenAlex abstract confirmed). 1992 Los Angeles riot produced a durable local liberal shift on ballot measures driven by proximate mobilization lasting over a decade.
- Feinberg, Willer, & Kovacheff (2020), line 113: VERIFIED WITHIN ABSTRACT ONLY BOUNDS (OpenAlex abstract confirmed). Activist's dilemma across 6 experiments (3 preregistered); extreme tactics lower identification and support.
- Shuman et al. (2021), line 113: VERIFIED WITHIN ABSTRACT ONLY BOUNDS (OpenAlex abstract confirmed). Constructive disruption (nonnormative nonviolent action) distinguished from violent action as generating support for concessions among resistant advantaged-group members.
- Peters et al. (2006) and Reyna & Brainerd (2023), lines 77 and 107: VERIFIED against standing theory files on disk (/workspace/conceptualising-concepts-review/source/theory/). Peters et al. (2006) stays strictly within its ABSTRACT ONLY PubMed summary; Reyna & Brainerd (2023) stays within FULL TEXT bounds.

### 2.4 Access-Level Bounds Check

All ABSTRACT ONLY citations (including Peters et al., 2006; Feinberg et al., 2020; Shuman et al., 2021; Gillespie, 2010, 2019; Mundt et al., 2018; Stephan & Chenoweth, 2008; Celikates, 2016; Delmas, 2018; Dror, 2026; Gourevitch, 2018; Hirji, 2021; Lewis & Usmani, 2022; Medina, 2025; Pineda, 2021; Shelby, 2014; Smith, 2018; Marsden, 2012) remain strictly within verified abstract or bibliographic bounds, with one exception: Mundt et al. (2018) prints an unverified page range 1-14 (m4).

## 3. Quotations and Page-Pin Check Against Primary Source

Every direct quotation in 04_MANUSCRIPT.md was checked verbatim against source/dror_hirji_2026_protests_world_making.page-marked.txt (pp. 1-14, offset 0, cross-checked against layout.page-marked.txt) and Stark & Vanden Broeck (2024, p. 16) on disk:

- Line 21 (p. 2): "We won't go so far as to claim actions like this are good strategy" -> VERIFIED (FULL TEXT).
- Line 25 (p. 1): "this distinction does not do justice to a wide range of protest tactics, including encampments, riots, and strikes" -> VERIFIED (FULL TEXT).
- Line 29 (p. 1): "the communicative or persuasive value of the action depends on the parts of the action often deemed violent or uncivil" -> VERIFIED (FULL TEXT).
- Line 29 (p. 4): "what we have to say will largely be neutral to the content of any particular protest" -> VERIFIED (FULL TEXT).
- Line 35 (p. 5): "the way oppression reproduces itself in the world, and the way it reproduces itself through ideology, are intimately related" -> VERIFIED (FULL TEXT).
- Line 35 (p. 2): "one way to change people's beliefs about what is possible or inevitable is to actually change what the world is like" -> VERIFIED (FULL TEXT).
- Line 43 (p. 8): "the material action of burning of the police station was effective as an ideological intervention, allowing people to seriously imagine a world without police" -> VERIFIED (FULL TEXT; preserves the source's double "of").
- Line 47 (p. 8): "cannot be accomplished through purely symbolic elements" -> VERIFIED (FULL TEXT).
- Line 47 (p. 8): "sometimes the only way to change people's beliefs is to physically change, even just temporarily and in relatively small ways, what the world is like" -> VERIFIED (FULL TEXT; Stage 4 properly pinned to p. 8).
- Line 47 (p. 9, fn. 45): "In credal terms, if one thinks that something is impossible but then sees it happen, their credence that it is impossible should drop (close) to 0" -> VERIFIED (FULL TEXT).
- Line 57 (p. 9, fn. 53): "in many instances, there was also significant property damage" -> VERIFIED (FULL TEXT).
- Line 59 (p. 12): "low-hanging fruit of symbolic transformation" -> VERIFIED (FULL TEXT; also verified in Taylor 2021 / Taíwo 2025).
- Line 63 (p. 6): "President Liz Macgill" -> VERIFIED (FULL TEXT; confirms source misspelling of Magill).
- Line 63 (p. 14): Marsden subtitle missing "1972" -> VERIFIED (FULL TEXT; p. 14 prints "Findings From the General Social Survey Since, edited by P. Marsden").
- Line 79 (Stark & Vanden Broeck, 2024, p. 16): "Möbius-like topology" -> VERIFIED (FULL TEXT on disk; preserves attribution to Stark & Pais, 2020 and Watkins & Stark, 2018).
- Line 85 (p. 1): "In June of 2025, as images flooded social media of burning Waymo cars and protestors throwing rocks at ICE vans, many leaders again urged caution and restraint" -> VERIFIED (FULL TEXT; "social media" count = 1 verified).
- Line 85 (p. 2, fn. 5): "mediated" -> WRONG (m1). The standalone word "mediated" appears 0 times; "unmediated" appears once in fn. 5 ("unmediated by representatives", not "elected representatives").
- Line 85 (p. 12): "when we see students occupy a building or a space on campus saying things that have been deemed unspeakable, when we see protestors push ICE agents out of their neighborhood, when we see police stations burn" -> VERIFIED (FULL TEXT).

All other page locators to Dror & Hirji (2026) across pp. 1-14 (including fn. 4 on p. 2, fn. 55 and fn. 61 on p. 10, 66 footnotes, and Crossref's 92 reference count) were spot-checked and verified.

## 4. Coverage and Upstream Fidelity Check

Comparing 04_MANUSCRIPT.md against 00_BRIEF.md, 01_DECONSTRUCTION.md, 02_RESEARCH_SYNTHESIS.md, 03_ALGORITHMACY_ANALYSIS.md, and 03b_OUTLINE.md:

- Full cover-to-cover coverage: PASS. Covers the unnumbered introduction (pp. 1-2), Section 1 (pp. 2-4), Section 2 (pp. 4-5), Sections 3.1-3.3 (pp. 5-8), Section 4 (pp. 8-12), Section 5 and Conclusion (p. 12), all key footnotes (fn. 4, 5, 45, 53, 55, 61), and References (pp. 12-14).
- Fidelity to Stage 1-3 findings: PASS. Preserves all four documented evidential/bibliographic strains (Section 3 asymmetry, fn. 53 Ulfelder inversion, p. 12 missing Taylor reference, fn. 55/61 scope insulation), the perimeter-feed split, the 10-row comparative Table 1, the three keep / three revise-or-reject elements, four testable propositions, four objections and replies, and four open questions.
- No dropped concessions or unverified additions: PASS.

## 5. Algorithmacy Lab Grounding Check

All seven lab references (Algorithmacy Lab, 2026a through 2026g) are commit-pinned to commit 5711f970 (contrib branch) with zero AI-drafted lab memos or unmerged PRs cited. Every number in 04_MANUSCRIPT.md was checked directly against the raw summary.json files:

- 2026g (oracy_literacy_algorithmacy_phase_transition_in_triads, line 97): VERIFIED. 90 systems, 5 gates; direct coupling x=0 gives mass_TRUE_MACRO_strict 0.0000 and actual_share_H 1.0000; full coupling x=1 gives actual_share_H 0.5227 and mass_TRUE_MACRO_strict 0.4465. Conceptual tension between continuous coupling slider and numeracy refactoring is flagged explicitly.
- 2026b (asymmetric_cooption_phase_diagram, line 99): PARTIALLY IMPRECISE (m2). 50 feedback cells across AND and XOR verified; unilateral max macro_triad_WSC_mass = 0 verified; AND peak 0.8529 (0.852918) at (0.75, 1.00) verified; XOR value 0.3586 (0.358628) at (0.75, 1.00) verified, but phrasing it as "reaching" obscures XOR's true peak of 1.0000 at (0.50, 1.00). Model cooption vs coordinative cooptation distinction is explicitly stated.
- 2026a (ai_persuasion_framing_and_epistemic_anchoring_in_triads, line 101): VERIFIED. 90 systems; divergent_personalized_framing m=0 to m=1 drops alignment_P_W_eq_C from 0.7521 to 0.0950 and alpha_H from 0.6479 to 0.4961 while preserving E_pi_phi_s at 0.0695.
- 2026e (explainability_disclosures_and_legibility_illusion_in_triads, line 117): VERIFIED. 90 systems; PERFORMATIVE_LEGIBILITY x=0 to x=1 raises P_W_eq_C from 0.7654 to 0.9050, drops complex_mass.WSC from 0.6394 to 0.4395, and lowers actual_share_H from 0.6543 to 0.5306.
- 2026f (intent_specification_and_idempotent_integration_in_triads, line 117): VERIFIED. 90 systems; INTENT_SPECIFICATION x=0 to x=1 raises complex_mass.WSC from 0.1476 to 0.6595 and lowers actual_share_H from 0.6654 to 0.6459; noise-parameter limit is disclosed honestly.
- Zero-integration exit regimes (2026a, 2026e, 2026f, line 119): VERIFIED (steelman_counter_framing 0.7829, LEGIBILITY_PLUS_DIRECT_COUPLING 0.8520, IDEMPOTENT_INTEGRATION 0.7854, JOINT_ALGORITHMACY 0.7340, all with E_pi_phi_s = 0.0000).
- 2026d (counterfactual_accountability, line 121): VERIFIED. 24 systems; TM_strict_vs_RGI Spearman -0.1321, Pearson -0.3478; agreement_actualSingleton_vs_pearl Spearman -0.3841; agreement_pearl_vs_shapley Spearman 1.0000. Null result reported honestly.
- 2026c (collective_bargaining_union_triad_n5, line 123): VERIFIED. 72 configs; Worker_Solidarity_Only whole5_win_rate 1.04% (0.010417), platform_customer_dyad_win_rate 55.20% (0.551998); retaliation phi_drop_pct 30.36% (30.3555%), worker_inc_drop_pp 12.86 pp (12.8631); H2, H3, H5 refuted.

## 6. Theory Fidelity Check

- December 19, 2026 definitions (lines 69-75): PASS. Exact definitions of oracy (ostensive, parochial, directly dyadic; speaking/hearing; sensemaking; memory), literacy (symbolic, representational, moderated dyadic; reading/writing; deconstruction; text), and algorithmacy (opaque, cooptive, irreducible [fully mediated] triadic; intent specification and idempotent interpretation; governance tracking; platform). Line 75 properly flags one-to-one mapping of the three opening adjectives onto phenomenological, cognitive, and coordinative conditions as an interpretive reading rather than a settled rule.
- Numeracy model rather than Ong (lines 77, 107): PASS. Cites Peters et al. (2006) and Reyna & Brainerd (2023) and explicitly rejects Ong's media-evolution stacking.
- Algorithmacy distinct from legibility (lines 79, 117): PASS.
- Möbius form and coordinative cooptation (line 79): PASS. Attributes "Möbius-like topology" to Stark & Vanden Broeck (2024, p. 16) with explicit credit to Stark & Pais (2020) and Watkins & Stark (2018); defines conversion, joinder, and retained terms cleanly.
- Zero consciousness, sentience, or mind claims for AI, algorithms, platforms, or organizations (line 81 and throughout): PASS.

## 7. Adversarial Red-Team Review (Dror & Hirji's Defender / Noûs Referee)

Ranked from highest to lowest potential damage if left unaddressed:

1. Scope-shift objection (Medium-High): A Noûs referee could argue that Dror and Hirji explicitly bracket overall strategy and net public-opinion efficacy ("We won't go so far as to claim actions like this are good strategy", p. 2) in order to make a narrow conceptual point about how material contestation can carry communicative value in principle, especially for oppressed participants. Testing their paper against national polling (Monmouth 2020, Pew 2025, Gallup 2020) risks attacking a strategic claim they disavowed.
   What answers it: 04_MANUSCRIPT.md already anticipates this well on lines 21, 53, and 152 by quoting p. 2 verbatim and showing that Dror and Hirji themselves cross from conceptual possibility into empirical effectiveness claims on p. 8 ("was effective as an ideological intervention") and open on p. 1 with viral social-media clips. No change in claim strength is needed; keeping this concession prominent protects the review from unfairness.

2. Causal-attribution symmetry (Medium): A defender could note that while the review faults Dror and Hirji for attributing summer 2020 defund-the-police shifts to the Third Precinct burning without separating it from the George Floyd video and peaceful marches, the review's own polling citations (Monmouth 2020, Pew 2025) also cannot isolate the algorithmic-feed effect from offline partisan polarization or preexisting racial attitudes.
   What answers it: 04_MANUSCRIPT.md already flags the unresolved summer 2020 causal share as an open empirical question (line 156) and pairs polling with preregistered platform audits (Brady et al., 2021; Milli et al., 2025; Rathje et al., 2021). That balance is fair and non-polemical.

3. Right-wing and counter-movement symmetry (Low-Medium): A political philosophy referee might point out that Dror and Hirji's fn. 61 narrowing to progressive social change (noted on line 61) raises a deeper theoretical test: does the algorithmacy perimeter-feed split apply equally to right-wing material contestation (such as the January 6 Capitol riot or anti-lockdown occupations), or does engagement ranking favor certain ideological frames asymmetrically?
   What answers it: The review treats the framework symmetrically and avoids partisan polemic. Roger may optionally decide whether to keep the neutrality critique strictly scoped to Dror and Hirji's p. 4 vs fn. 61 tension (as drafted).

4. Validation gap of 3-node and 5-node Markov models (Low): A skeptical philosopher could dismiss small Boolean Markov circuits as irrelevant to human political action.
   What answers it: Lines 81, 97, 121, 123, and 154 explicitly state the in-silico boundary, report null and refuted hypotheses honestly, and frame the lab studies as diagnostic checks rather than empirical proof of crowd behavior. This objection is already neutralized.

Overall fairness assessment: No straw-manning, no political polemic, and no overstatement of claim strength. The review reconstructs Dror and Hirji charitably before critiquing their unmediated-transmission assumption.

## 8. Prose Hygiene and Substack Style Check (Reported Separately)

### 8.1 Prose Hygiene

- clean_prose.py --inspect on 04_MANUSCRIPT.md: PASS (0 flags, length 59,359).
- Em dashes and en dashes: PASS (0 em dashes, 0 en dashes; all page ranges use plain hyphens).
- Body bold: PASS (only `Keywords:` on line 7 is bolded; 0 body bold spans).
- Formulaic "not X, but Y": PASS (0 occurrences; natural "rather than" is used cleanly).
- Title without subtitle: PASS ("# Protests as World-Making Under Algorithmacy").
- Disclosure placeholder: PASS ("This review was drafted with AI assistance. [Roger to state his own review and changes]" intact on line 160).
- Double periods or formatting glitches: PASS (0 occurrences).
- Watched AI filler words: MINOR (h1) : four instances on lines 5 ("vital"), 39 ("Notably,"), 47 ("key footnote"), and 79 ("Crucially,"). (Technical uses of "leverage(s)" on lines 79, 93, and 123 are retained as domain terms.)

### 8.2 Substack Style Match (SUBSTACK_PROSE_MODEL.md and Book-Review Exemplars)

Checked against SUBSTACK_PROSE_MODEL.md (including Section 8) and same-mode exemplars (epistemic-ecology-under-algorithmacy.md, privacy-and-surveillance-under-algorithmacy.md):

- MAJOR style checks: PASS (0 "First,/Second,/Third," chains; 0 editorial "we/our/us" outside direct quotes; 0 praise or grading adjectives about the source; 0 process narration like "cover to cover"; opening scene on line 11 is grounded narrative rather than choppy imperatives; 0 negation setups denying an unmade claim; ending on line 158 synthesizes rather than grades).
- Roadmap on line 17: PASS ("Below, I reconstruct..." is explicitly permitted by SUBSTACK_PROSE_MODEL.md lines 181, 208, and 256).
- People-as-subject definitions on lines 69-73: PASS ("In oracy, people navigate...", "In literacy, people navigate...", "In algorithmacy, people navigate...").
- Front-loaded Because/When sentences > 40 words: PASS (0 occurrences).
- Rhetorical questions: PASS (0 occurrences).
- MINOR style findings:
  - s1: Line 117 opens with "A tempting reply is that" (flagged in ai-prose-hygiene.md Section 5), and lines 39 and 43 use "serve(s) as" instead of plain verbs (Section 18).
  - s2: Line 109 packs five Monmouth polling numbers and two demographic splits into a single 69-word sentence; splitting into two sentences matches the cadence of the Substack exemplars.

## 9. Detailed Findings and Concrete Revisions

### MAJOR Findings

#### M1. Missing sixth author in Milli et al. (2025) Reference entry
- Location: pipeline/04_MANUSCRIPT.md, line 212.
- Original text:
  Milli, S., Carroll, M., Wang, Y., Pandey, S., & Zhao, S. (2025). Engagement, user satisfaction, and the amplification of divisive content on social media. *PNAS Nexus*, 4(3), pgaf062. https://doi.org/10.1093/pnasnexus/pgaf062
- Evidence: Crossref (10.1093/pnasnexus/pgaf062), OpenAlex, and PMC11894805 confirm six authors, ending with Anca D. Dragan. APA 7 Section 9.8 requires listing all six authors.
- Concrete revision:
  Milli, S., Carroll, M., Wang, Y., Pandey, S., Zhao, S., & Dragan, A. D. (2025). Engagement, user satisfaction, and the amplification of divisive content on social media. *PNAS Nexus*, 4(3), pgaf062. https://doi.org/10.1093/pnasnexus/pgaf062

### MINOR Findings (Citation, Factual, and Lab Precision)

#### m1. "mediated" count and fn. 5 wording inaccuracy
- Location: pipeline/04_MANUSCRIPT.md, line 85 and Table 1 line 132.
- Original text (line 85):
  The word "mediated" appears only once, in footnote 5 on page 2, where the authors note that direct action is sometimes loosely called political action unmediated by elected representatives (Dror & Hirji, 2026, p. 2, fn. 5).
- Original text (line 132):
  social media appears once and mediated once
- Evidence: In source/dror_hirji_2026_protests_world_making.page-marked.txt, the standalone word "mediated" appears 0 times; "unmediated" appears once in fn. 5 on p. 2 ("L. A. Kauffman uses direct action to mean any kind of political action that is unmediated by representatives (2017)"). The word "elected" does not appear in fn. 5.
- Concrete revision (line 85):
  The standalone word "mediated" never appears, and "unmediated" appears only once, in footnote 5 on page 2, where the authors note that L. A. Kauffman uses direct action to mean political action unmediated by representatives (Dror & Hirji, 2026, p. 2, fn. 5).
- Concrete revision (line 132):
  social media appears once and unmediated appears once (while mediated never appears)

#### m2. Misleading "reaching" phrasing for XOR in Algorithmacy Lab (2026b)
- Location: pipeline/04_MANUSCRIPT.md, line 99.
- Original text:
  Bilateral asymmetric coupling concentrates triadic macro emergence off the diagonal, reaching 0.8529 macro triad mass for AND and 0.3586 (35.9 percent) for XOR at feedback weights 0.75 and 1.00 (Algorithmacy Lab, 2026b).
- Evidence: In foundations/asymmetric_cooption_phase_diagram/results/summary.json (commit 5711f970), 0.852918 is the peak for AND (at 0.75, 1.00), whereas XOR's peak is 1.0000 at (0.50, 1.00) and (1.00, 0.50), with 0.358628 occurring at (0.75, 1.00).
- Concrete revision:
  Bilateral asymmetric coupling concentrates triadic macro emergence off the diagonal, peaking at 0.8529 macro triad mass for AND at feedback weights 0.75 and 1.00 and at 1.0000 for XOR at feedback weights 0.50 and 1.00 (with XOR at 0.3586, or 35.9 percent, at 0.75 and 1.00) (Algorithmacy Lab, 2026b).

#### m3. Over-pinned single-page locator on Tufekci (2017)
- Location: pipeline/04_MANUSCRIPT.md, line 89.
- Original text:
  Tufekci documents how social media enables movements to scale horizontally at high speed without building durable organizational capacity, leaving them vulnerable to tactical freeze while making their visibility dependent on opaque platform algorithms (Tufekci, 2017, p. 132).
- Evidence: Stage 2 (02_RESEARCH_SYNTHESIS.md, line 165) notes p. 132 as the Chapter 6 opening page from the Table of Contents, whereas horizontal scaling and tactical freeze come from the Introduction and earlier chapters.
- Concrete revision:
  Replace "(Tufekci, 2017, p. 132)" with "(Tufekci, 2017)".

#### m4. Unverified page range on Mundt et al. (2018)
- Location: pipeline/04_MANUSCRIPT.md, line 218.
- Original text:
  Mundt, M., Ross, K., & Burnett, C. M. (2018). Scaling social movements through social media: The case of Black Lives Matter. *Social Media + Society*, 4(4), 1-14. https://doi.org/10.1177/2056305118807911
- Evidence: Crossref records no page range and lists article number 2056305118807911; Mundt et al. (2018) is ABSTRACT ONLY in Stage 2.
- Concrete revision:
  Mundt, M., Ross, K., & Burnett, C. M. (2018). Scaling social movements through social media: The case of Black Lives Matter. *Social Media + Society*, 4(4), 2056305118807911. https://doi.org/10.1177/2056305118807911

### MINOR Findings (Prose Hygiene)

#### h1. Four watched AI filler words
- Location: pipeline/04_MANUSCRIPT.md, lines 5, 39, 47, and 79.
- Original texts and concrete revisions:
  - Line 5: "form a vital epistemic audience" -> "form a central epistemic audience"
  - Line 39: "Notably, Dror and Hirji identify" -> "Dror and Hirji identify"
  - Line 47: "In a key footnote on belief revision" -> "In a footnote on belief revision"
  - Line 79: "Crucially, algorithmacy is not legibility." -> "Algorithmacy is not legibility."

### MINOR Findings (Substack Style)

#### s1. Staged objection opener and "serve(s) as" phrasing
- Location: pipeline/04_MANUSCRIPT.md, lines 39, 43, and 117.
- Original texts and concrete revisions:
  - Line 39: "Strikes serve as the nonviolent baseline" -> "Strikes are the nonviolent baseline"
  - Line 43: "May 28, 2020 serves as the hardest test case" -> "May 28, 2020 is the hardest test case"
  - Line 117: "A tempting reply is that movements simply need" -> "One reply is that movements simply need"

#### s2. Dense 69-word polling sentence
- Location: pipeline/04_MANUSCRIPT.md, line 109.
- Original text:
  On June 2, 2020, five days after the Third Precinct burned, the Monmouth University Polling Institute found that 57 percent of Americans viewed protester anger as fully justified, yet only 17 percent said protester actions including burning the precinct were fully justified, while 38 percent called those actions not at all justified, including 45 percent of White respondents and 21 percent of Black respondents (Monmouth University Polling Institute, 2020).
- Concrete revision:
  On June 2, 2020, five days after the Third Precinct burned, the Monmouth University Polling Institute found that 57 percent of Americans viewed protester anger as fully justified, while only 17 percent said protester actions including burning the precinct were fully justified. Another 38 percent called those actions not at all justified, including 45 percent of White respondents and 21 percent of Black respondents (Monmouth University Polling Institute, 2020).

## 10. Unverified Items and Access Limits

- 18 external references remain ABSTRACT ONLY (including Peters et al., 2006; Feinberg et al., 2020; Shuman et al., 2021; Gillespie, 2010, 2019; Mundt et al., 2018; Stephan & Chenoweth, 2008). No claim in 04_MANUSCRIPT.md exceeds those verified abstracts (once m4 is fixed).
- Dror (2026) DOI 10.5840/jphil202652020 resolved HTTP 200 via OpenAlex (Lidal Dror, 2026, *The Journal of Philosophy*, advance online); direct Crossref returned HTTP 429 rate-limit during the audit window.
- Causal share of summer 2020 defund-the-police discourse attributable specifically to the Third Precinct burning vs the George Floyd video and peaceful marches remains unresolved in the cited literature and is appropriately flagged as an open question (line 156).

## 11. Sign-Off Items for Roger

1. Replace the disclosure placeholder "[Roger to state his own review and changes]" on line 160 before publication.
2. Confirm whether to retain the explicit working-reading disclaimer on line 75 regarding one-to-one mapping of each mode's three opening adjectives onto the phenomenological, cognitive, and coordinative conditions.
3. Confirm acceptance of the 18 ABSTRACT ONLY secondary references (notably Peters et al., 2006; Feinberg et al., 2020; Shuman et al., 2021; Gillespie, 2010, 2019; Stephan & Chenoweth, 2008) where claims remain bounded by verified abstracts.
4. Confirm retaining the open conceptual tension between the lab's continuous coupling slider (Algorithmacy Lab, 2026g) and the numeracy-based refactoring model (lines 97 and 156), as well as treating zero-integration lab regimes as triad exit (line 119).
5. Confirm whether 7,924 words total (6,946 words before References) and the four open questions on line 156 fit the target Substack post.
