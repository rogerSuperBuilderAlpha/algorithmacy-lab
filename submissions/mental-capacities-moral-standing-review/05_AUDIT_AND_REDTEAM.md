# Stage 5 Audit and Adversarial Red-Team Review: Mental Capacities and Moral Standing Under Algorithmacy

Project: /workspace/mental-capacities-moral-standing-review/
Mode: book-review (full cover-to-cover algorithmacy article review)
Manuscript audited: pipeline/04_MANUSCRIPT.md (SHA-256 prefix ba0e30f0; 8,703 body words, 9,480 total words)
Primary source: Jaeger, B., & Bosten, M. (2026). Psychological Science, 37(4), 243-254. DOI 10.1177/09567976261425576
Audit date: December 30, 2026 (America/New_York)
Verdict: REVISE (minor revision)

## Executive Summary

This Stage 5 audit independently verified every quotation, statistical figure, citation, reference entry, URL, lab metric, theoretical definition, and prose requirement in pipeline/04_MANUSCRIPT.md against the primary published PDF text (source/jaeger_bosten_2026_published.page-marked.txt, pp. 243-254), the Supplemental Material (source/jaeger_bosten_2026_osf_supplement.page-marked.txt, pp. 1-29), the raw Open Science Framework CSVs (source/osf/Data/data long clean.csv and data subject clean.csv), live Crossref and HTTP checks, and live GitHub raw files from rogerSuperBuilderAlpha/algorithmacy-lab at commit 1e41b0c3.

Finding counts by severity:
- CRITICAL: 0
- MAJOR: 0
- MINOR: 6 total (5 factual/locator/APA/lab precision findings: m1-m5; 0 prose hygiene findings; 1 Substack style finding: s1)

The manuscript is unusually clean. All 34 quotations are verbatim accurate at their exact published or supplement pages with zero preprint wording presented as published text. APA 7 citation-reference parity is 32:32, all 21 DOIs resolve HTTP 200 on Crossref with matching metadata, both non-DOI web URLs and all 9 lab URLs at commit 1e41b0c3 resolve HTTP 200, zero METADATA ONLY sources or preprints are cited, the cooptation companion draft is not cited, theoretical fidelity to Roger Hunt's December 19, 2026 definitions and zero-consciousness boundaries is intact, and clean_prose.py --inspect returns 0 flags. Six surgical minor fixes are required before final acceptance.

## Input Verification (8-Character SHA-256 Prefixes)

| File | Expected prefix | Observed prefix | Match |
| --- | --- | --- | --- |
| pipeline/00_BRIEF.md | 382031e1 | 382031e1 | PASS |
| source/SOURCE_NOTE.md | 4bce121a | 4bce121a | PASS |
| pipeline/01_DECONSTRUCTION.md | 66c1f323 | 66c1f323 | PASS |
| pipeline/02_RESEARCH_SYNTHESIS.md | 3afb1438 | 3afb1438 | PASS |
| pipeline/03_ALGORITHMACY_ANALYSIS.md | da707ff0 | da707ff0 | PASS |
| pipeline/03b_OUTLINE.md | e53b4d1c | e53b4d1c | PASS |
| pipeline/04_MANUSCRIPT.md | ba0e30f0 | ba0e30f0 | PASS |
| pipeline/HANDOFF_04.md | c12cfec6 | c12cfec6 | PASS |

## Check 1: Quotation Verification (34 of 34 VERIFIED)

Every double-quoted string in L1-L175 was extracted and checked word-for-word against source/jaeger_bosten_2026_published.page-marked.txt (printed pp. 243-254) and source/jaeger_bosten_2026_osf_supplement.page-marked.txt (pp. 1-29), and cross-checked against source/jaeger_bosten_2026_psyarxiv_v3.page-marked.txt to ensure no preprint-only wording appeared as published text. Curly apostrophes and quotation marks in the PDF are cleanly normalized to ASCII straight quotes, and Q13 on L37 properly converts inner double quotes to single quotes.

| ID | Line | Locator in manuscript | Source match | Status | Access |
| --- | --- | --- | --- | --- | --- |
| Q1 | L13 | p. 243 | p. 243 | VERIFIED | FULL TEXT |
| Q2 | L23 | p. 243 | p. 243 | VERIFIED | FULL TEXT |
| Q3 | L23 | p. 243 | p. 243 | VERIFIED | FULL TEXT |
| Q4 | L23 | p. 243 | p. 243 | VERIFIED | FULL TEXT |
| Q5 | L23 | p. 243 | p. 243 | VERIFIED | FULL TEXT |
| Q6 | L25 | p. 244 | p. 244 | VERIFIED | FULL TEXT |
| Q7 | L27 | p. 244 | p. 244 | VERIFIED | FULL TEXT |
| Q8 | L27 | p. 244 | p. 244 | VERIFIED | FULL TEXT |
| Q9 | L27 | p. 244 | p. 244 | VERIFIED | FULL TEXT |
| Q10 | L27 | p. 244 | p. 244 | VERIFIED | FULL TEXT |
| Q11 | L29 | p. 244 | p. 244 | VERIFIED | FULL TEXT |
| Q12 | L35 | p. 246 | p. 246 | VERIFIED | FULL TEXT |
| Q13 | L37 | p. 247 | p. 247 | VERIFIED | FULL TEXT |
| Q14 | L51 | p. 251 | p. 251 | VERIFIED | FULL TEXT |
| Q15 | L59 | p. 247 | p. 247 | VERIFIED | FULL TEXT |
| Q16 | L61 | Supplemental Material, p. 11 | Supp. p. 11 | VERIFIED | FULL TEXT |
| Q17 | L63 | p. 252 | p. 252 | VERIFIED | FULL TEXT |
| Q18 | L65 | Supplemental Material, p. 4 | Supp. p. 4 | VERIFIED | FULL TEXT |
| Q19 | L71 | p. 248 | p. 248 | VERIFIED | FULL TEXT |
| Q20 | L71 | p. 251 | p. 251 | VERIFIED | FULL TEXT |
| Q21 | L71 | p. 251 | p. 251 | VERIFIED | FULL TEXT |
| Q22 | L71 | Supplemental Material, p. 4 | Supp. p. 4 | VERIFIED | FULL TEXT |
| Q23 | L93 | p. 246 | p. 246 | VERIFIED | FULL TEXT |
| Q24 | L93 | p. 246 | p. 246 | VERIFIED | FULL TEXT |
| Q25 | L99 | p. 247 | p. 247 | VERIFIED | FULL TEXT |
| Q26 | L105 | p. 243 | p. 243 | VERIFIED | FULL TEXT |
| Q27 | L105 | p. 246 | p. 246 | VERIFIED | FULL TEXT |
| Q28 | L105 | p. 249 | p. 249 | VERIFIED | FULL TEXT |
| Q29 | L107 | Supplemental Material, p. 28 | Supp. p. 28 | VERIFIED | FULL TEXT |
| Q30 | L115 | p. 246 | p. 246 | VERIFIED | FULL TEXT |
| Q31 | L139 | p. 247 | p. 247 | VERIFIED | FULL TEXT |
| Q32 | L142 | p. 246 | p. 246 | VERIFIED | FULL TEXT |
| Q33 | L152 | p. 251 | p. 251 | VERIFIED | FULL TEXT |
| Q34 | L166 | p. 243 | p. 243 | VERIFIED | FULL TEXT |

Zero preprint wording is presented as published text.

## Check 2: Statistical Verification

All reported sample sizes, exclusions, demographics, cultural-distance scores, reliabilities, descriptive means, regression slopes, standard errors, p-values, z-statistics, Table S7-S10 flip counts, and open-dataset recomputations were independently checked against the printed article, the supplement layout tables, and source/osf/Data/data long clean.csv and data subject clean.csv:
- Sample & exclusions (L31, L33): N = 1,255; 305 early dropouts; 1,336 completions; exclusions 41 residence, 28 English, 13 age, 5 pledge; country Ns 205 Brazil, 214 India, 212 Italy, 219 Nigeria, 211 Philippines, 194 Saudi Arabia (stopped after 20 weeks / 7 days without responses); cultural-distance scores 0.063, 0.074, 0.083, 0.116, 0.129, 0.157; age M = 29.64, SD = 8.32; gender 49.24% women, 48.92% men, 1.83% nonbinary; religion 36.44% Christian, 33.65% atheist/agnostic, 16.11% Muslim, 10.53% Hindu, 0.40% Buddhist, 2.87% other; Italy 65.40% and Philippines 42.18% nonreligious. All VERIFIED against pp. 245-246.
- Scale reliabilities & correlations (L35, L61): omegas .92, .89, .90 and within-entity correlations .55 to .69 (.69, .55, .66) VERIFIED on p. 247. Pooled correlations across the open dataset (.6536, .7579, .7603, n = 17,570) VERIFIED from data long clean.csv, but L61 and L97 need explicit open-dataset attribution because .654 to .760 do not appear on p. 247 or Supplemental Material pp. 11 and 28 (see m3).
- Means, tiers, and primary regressions (L39, L41, L43, L45): Religion means 5.70, 5.54, 5.37, 5.26 (p. 248); tiers 6.58, 5.41 (d = 1.07), 3.71 (d = 1.36), rho = .958, coma spread 0.28, embryo spread 1.36 (4.91 Italy to 6.27 Nigeria) (p. 249); general mind beta = 0.403, SE = 0.018, p < .001, range 0.280 India, 0.286 Nigeria, 0.491 Italy, 0.583 Brazil (p. 250); simultaneous sentience beta = 0.403, SE = 0.025, p < .001 (0.239 Nigeria, 0.245 Philippines, 0.576 Brazil), perceptual-cognitive agency beta = 0.012, p = .628, sociomoral agency beta = 0.063, p = .002 (Philippines 0.155, p = .002) (p. 250); z-tests 11.28, 10.65, Nigeria 1.77 (p = .076), Philippines 1.16 (p = .244) (p. 251; Supp. p. 15). All VERIFIED.
- Table S7-S10 flip audit (L51, L53, L55): Verified cell-by-cell against Table 2 layout (p. 248) and Tables S7-S10 layouts (Supp. pp. 18, 21, 25, 28): S7 = 1/49 (3c Full), S8 = 9/49, S9 = 6/28 (with 21 slope-comparison cells omitted), S10 = 21/49 (with 3b Sentience > SMA failing in 0/7 columns). Total = 37/175 (21.1%). All VERIFIED. The statistical note on L57 that omitting negative sampling covariances between positively correlated predictors makes independent-SE Paternoster/Clogg z-tests anticonservative is mathematically VERIFIED.
- Saudi nationality (L65): Verified from data subject clean.csv: 49 of 194 (25.26%), or 49 of 193 non-missing (25.39%), reported Saudi nationality; 74.61% non-Saudi (top: Pakistan 32, Egypt 28, India 19), contradicting Table S1 footnote 'ca. 30%' (Supp. p. 4). VERIFIED.
- Siri open-dataset statistics (L105, L107): Siri means and SDs (perceptual-cognitive agency M = 5.25, SD = 1.71; sentience M = 2.83, SD = 1.42; sociomoral agency M = 1.75, SD = 1.18), supplement Siri-only regression (sentience beta = 0.630, SE = 0.099, p < .001; sociomoral agency beta = 0.297, SE = 0.098, p = .002; perceptual-cognitive agency beta = -0.181, SE = 0.078, p = .020, Supp. p. 28), and raw correlations (r = +0.0335 -> +0.034; r = .4937 -> .494; rank r = -0.1615 -> -0.161) are VERIFIED. However, knows_siri in data long clean.csv has 1,115 (1), 132 (0), and 8 (NA), so 132 explicitly reported not knowing Siri and 8 were missing (140 did not report knowing Siri), and p. 249 does not print this count (see m1).
- Multi-AI external figures (L109): Ladak et al. (2024) 11 AI features, N = 1,163; Colombatto & Fleming (2024) N = 300, 67%, B = 4.94, p < .001; Pauketat & Anthis (2022) N = 300, substratism and techno-animism. All VERIFIED.

## Check 3: APA 7 and Live Citation Audit

- 1:1 Parity: 32 unique in-text citations and 32 reference entries. Zero uncited references and zero missing entries. PASS.
- Alphabetical order: References (L178-L240) are in strict alphabetical order (0 issues). All multi-work parenthetical citations satisfy APA 7 Section 8.12 alphabetical ordering, including lead-author disambiguation on L101 (H. M. Gray et al., 2007; K. Gray & Wegner, 2009; K. Gray et al., 2012; Schein & Gray, 2018) per Section 8.20. PASS.
- Author-list rules (Sections 9.8 and 9.47): All multi-author entries list every author up to 20 with exact verified initials and diacritics (e.g., Västfjäll, D.; Weisman et al., 2021 with all 10 authors). Zero guessed first names or initials (L111 uses verified initials A. M. Harris-Watson, C. Byun, and L. E. Larson). PASS.
- End-of-sentence placement: 0 mid-sentence parenthetical citations. PASS.
- Live Crossref and HTTP verification: All 21 DOIs resolved HTTP 200 via Crossref API with matching authors, titles, journals, volumes, issues, pages/article numbers, and years. Specifically confirmed: Jaeger & Wilks (2023) cites 10.1111/cogs.13362; Ladak et al. (2024) cites CHI '24 proceedings (10.1145/3613904.3642403); Weisman et al. (2021) cites 10.1038/s41562-021-01184-8; Stark & Vanden Broeck (2024) pages 1-24 verified on local PDF text. Both non-DOI web URLs (Jaworska & Tannenbaum SEP Spring 2023 archive and Malle 2019 Brown PDF) and all 9 GitHub lab URLs at commit 1e41b0c3 resolved HTTP 200. Zero 404 URLs.
- Two minor APA 7 items flagged: (1) L212 pairs year (2021) with (Spring 2023 ed.) on Jaworska & Tannenbaum (see m4); (2) 10 parentheticals repeat 'Jaeger & Bosten, 2026' twice inside the same parentheses when citing both main article and Supplemental Material (see m5).

## Check 4: Source Depth Boundaries and Companion Draft Check

- Of the 23 non-lab references in 04_MANUSCRIPT.md, 12 are FULL TEXT READ and 11 are ABSTRACT ONLY per Stage 2's verified registry. Zero METADATA ONLY sources are cited. Zero preprints are cited.
- Every ABSTRACT ONLY citation (Bigman & Gray, 2018; H. M. Gray et al., 2007; K. Gray & Wegner, 2009; Harris-Watson et al., 2026; Jaeger & Wilks, 2023; Peters et al., 2006; Piazza et al., 2014; Schein & Gray, 2018; Shank et al., 2019; Waytz et al., 2010; Weisman et al., 2021) stays strictly within its verified abstract claims. Potocka & Bielecki (2023, PLOS ONE, FULL TEXT READ) was independently re-checked via Europe PMC abstract and explicitly contrasts experience capacities with agency capacities ('referred to as anthropomorphization'), confirming L111.
- The cooptation companion draft is not cited as a published source. PASS.

## Check 5: Lab References at Commit 1e41b0c3

All 9 Algorithmacy Lab references (2026a-2026i) are pinned to commit 1e41b0c3 on the contrib branch, resolved HTTP 200 via raw.githubusercontent.com without cloning, cite only verified results/summary.json, FINDINGS.md, or README.md artifacts (no AI-drafted memos or unmerged PRs), are framed strictly as analogical 3-node Boolean models across an explicit validation gap, and explicitly warn against recommending zero-integration triad-exit regimes (2026b, 2026e, 2026g).
- 2026a: alpha_H 0.6479 -> 0.4494 under post_hoc_persuasive_rationalization. VERIFIED.
- 2026b: alpha_H 0.6479 -> 0.4961 under divergent_personalized_framing; 0.7829 and E_pi_phi_s = 0.0000 under steelman_counter_framing. VERIFIED.
- 2026c: unilateral feedback 0.0000 triadic mass; AND 85.3% (0.8529) at (0.75, 1.00); XOR 70.9% (0.7089) at (0.50, 0.75) and 35.9% (0.3586) at (0.75, 1.00). However, XOR's actual off-diagonal peak is 100.0% (1.0000) at (0.50, 1.00) and (1.00, 0.50), which L129 omits (see m2).
- 2026d: Pearl vs Shapley Spearman 1.0000; actual singleton vs Pearl/Shapley -0.3841; TM_strict vs RGI Spearman -0.1321, Pearson -0.3478. VERIFIED.
- 2026e: performative legibility alpha_H 0.6543 -> 0.5306, E_pi_phi_WC 0.0711 -> 0.0000; mechanism simplification E_pi_phi_s 0.1183 -> 0.1414, alpha_H 0.6543 -> 0.6666; legibility + direct coupling alpha_H 0.8520, E_pi_phi_s 0.0000. VERIFIED.
- 2026f: 40 sources, Fleiss' kappa 0.866 (0.87) to 1.00, zero links to 6-work coordination canon, 6/40 (15%) empirical real-data computation. VERIFIED.
- 2026g: intent specification complex_mass WSC 0.1476 -> 0.6595, E_pi_phi_s 0.0768 -> 0.1072, alpha_H 0.6654 -> 0.6459; idempotent and joint regimes drive E_pi_phi_s to 0.0000. VERIFIED.
- 2026h: Lean 4 formalization of McDowell's Mind and World with zero sorry/admit/axiom declarations, partitioning conceptual capacities (space of reasons) from bare causal relations (realm of law). VERIFIED.
- 2026i: 90-system continuous coupling slider lowering alpha_H to 0.5227 at full coupling, explicitly flagged as standing in tension with numeracy-based refactoring. VERIFIED.

## Check 6: Theory Fidelity

- December 19, 2026 definitions (L75-L81): Oracy (ostensive, parochial, directly dyadic; speaking/hearing; sensemaking; memory), literacy (symbolic, representational, moderated dyadic; reading/writing; deconstruction; text), and algorithmacy (opaque, cooptive, irreducible/fully mediated triadic; intent specification and idempotent interpretation; governance tracking; platform) match ARCHITECTURE.md verbatim. People-as-subject framing ('people navigate') is used throughout. L83 explicitly flags the one-to-one mapping of mode adjectives onto the three parallel conditions as an unconfirmed interpretive reading. PASS.
- Numeracy model rather than Ong (L85, L99, L131, L164): Grounded in Reyna & Brainerd (2023) and Peters et al. (2006) with refactoring rather than media determinism. PASS.
- Algorithmacy distinct from legibility (L89, L121, L125, L162): Maintained explicitly throughout. PASS.
- Möbius attribution (L87): Credits Stark & Vanden Broeck (2024, pp. 1, 16) and notes their citation of earlier work by Stark and Pais and by Watkins and Stark. PASS.
- Zero consciousness, sentience, or mind claims about AI/platforms/organizations, and strict separation of respondent attributions from system properties (L89, L107, L113, L142, L152, L160): Audited sentence by sentence across the entire manuscript. Zero sentences slide from 'participants attributed X' to 'the system has X'. PASS.

## Check 7: Fidelity to Upstream Stages

Comparison against 00_BRIEF.md, 01_DECONSTRUCTION.md, 02_RESEARCH_SYNTHESIS.md, 03_ALGORITHMACY_ANALYSIS.md, and 03b_OUTLINE.md confirms complete coverage of the 12-page published article and 29-page supplement, all five structural strains, conditional triadic scope tests (both commercial deployment and Toloka recruitment), all 9 lab studies, the comparative synthesis table, integrate/revise/reject recommendations, 4 propositions, 4 objections, and 3 open questions (explicitly recording the three unresolved Stage 2 technical gaps on L170). No unsupported claims were added.

## Check 8: Prose Hygiene and Substack Style (Reported Separately)

### 8A. Prose Hygiene (0 findings - PASS)
- clean_prose.py --inspect on pipeline/04_MANUSCRIPT.md: exitCode 0, total_flagged = 0.
- Em dashes: 0. En dashes: 0 (all page ranges use plain hyphens).
- Body bold: 0 outside structural label 'Keywords:' on L7.
- Double periods: 0.
- Formulaic 'not X, but Y': 0. Natural 'rather than' is used appropriately per SUBSTACK_PROSE_MODEL.md Section 8.
- Title: '# Mental Capacities and Moral Standing Under Algorithmacy' (zero subtitle).
- Disclosure placeholder: 'This review was drafted with AI assistance. [Roger to state his own review and changes]' intact on L174.
- Banned AI tells: 0 (only Roger's definitional verb 'navigate' appears in L77, L79, L81).

### 8B. Substack Style Match (1 MINOR finding: s1)
Checked against SUBSTACK_PROSE_MODEL.md (including Section 8) and same-mode exemplars (adaptationism-under-algorithmacy.md and epistemic-ecology-under-algorithmacy.md):
- MAJOR style checks: 0 First/Second/Third chains; 0 editorial 'we'; 0 process narration; 0 imperative/staccato openings (L11 opens with a grounded scenario); 0 straw negations; 0 endings that grade the source (L172 closes on the theoretical boundary).
- MINOR style checks: 0 front-loaded Because/When sentences over 40 words (longest is L11 at 39 words); 0 sentences of 65+ words (longest are L17 and L69 at 64 words); 0 rhetorical questions; L19 roadmap starts with 'Below, I reconstruct...', which SUBSTACK_PROSE_MODEL.md explicitly permits; people-as-subject definitions used on L77, L79, L81.
- One MINOR style finding (s1): L93 uses the mild praise adjective 'rigorous' ('a rigorous cross-cultural survey'), and L47 uses the mildly grading phrase 'set a high procedural bar for moral psychology'. Replacing 'rigorous' with 'broad' or 'carefully executed' and keeping L47 strictly descriptive removes all trace of source grading.

## Check 9: Adversarial Red-Team Read (Jaeger & Bosten Defender / Psychological Science Referee)

Ranked from highest to lowest potential damage:

1. Scope objection (High): Jaeger and Bosten set out to test cross-cultural folk moral psychology across 14 living and nonliving entities, not to construct an organizational theory of commercial AI platforms. Criticizing them for omitting Apple's terms of service or vendor governance faults them for not running a different study.
   - How the manuscript answers (and what holds): L166 already concedes this scope point directly and anchors the critique on the authors' own opening hook ('What is the moral status of advanced artificial intelligence systems?', p. 243) and their own supplement's Siri-only regression (Supp. p. 28). That anchor is fair and defensible.

2. Robustness-summary defense (Medium-High): A referee could note that in Table S10 (Supp. p. 28), Jaeger and Bosten explicitly wrote 'the country-specific results were more variable', and that pooling 175 cells across four heterogeneous checks (including binary extreme-value recoding in S8 and forced rank in S10) treats non-equivalent estimands as equal hypothesis flips.
   - How the manuscript answers: L51-L55 report each table's flip rate separately (1/49 in S7, 9/49 in S8, 6/28 in S9, 21/49 in S10) rather than hiding behind the aggregate 37/175, and quote the main article's unqualified p. 251 summary ('Across the different analyses, results were generally similar to the ones reported here'). The critique holds because p. 251 never alerts main-text readers that sentience > sociomoral agency fails in 0 of 7 samples under life-saving rank.

3. Analogical-gap objection (Medium): Three-node Boolean Markov models with IIT 4.0 causal metrics cannot empirically refute or confirm human cross-cultural survey results.
   - How the manuscript answers: L121, L123, L127, L150, and L166 explicitly frame the lab studies as strictly structural analogies across a wide validation gap, cite 2026f and 2026h to bound formal measures, and never claim lab models prove empirical facts about human survey respondents.

4. Minor factual/precision vulnerabilities (Low-Medium, directly fixable via m1-m3): A sharp Psychological Science referee checking the OSF CSV would catch that 132 (not 140) respondents answered 'No' to knows_siri (8 were NA), that 140 and .654-.760 are not printed on pp. 249 or 247, and that XOR peaks at 100.0% at (0.50, 1.00) in 2026c. Resolving m1-m3 closes all three openings completely.

## Detailed Findings Register

### m1 (MINOR - Statistical accuracy and page locator, L105)
- Location: L105
- Original text: 'Across the six countries, 140 of 1,255 respondents (11.16 percent) reported not knowing what Siri was, and Figure 1 places Siri second from the bottom on moral standing, just above a rock (Jaeger & Bosten, 2026, p. 249).'
- Evidence: In source/osf/Data/data long clean.csv, knows_siri = 1 for 1,115 respondents, knows_siri = 0 for 132 respondents (10.52%), and NA for 8 respondents (0.64%). Thus 132 explicitly reported not knowing Siri and 8 left the item blank (140 total, 11.16%, did not report knowing Siri). Printed p. 249 does not print the 140 or 132 count.
- Concrete revision: 'Across the six countries in the open dataset, 132 of 1,255 respondents (10.52 percent) reported not knowing what Siri was and 8 left the familiarity item blank (140 total, or 11.16 percent, did not report knowing Siri), while Figure 1 places Siri second from the bottom on moral standing, just above a rock (Jaeger & Bosten, 2026, p. 249).'

### m2 (MINOR - Lab metric completeness, L129)
- Location: L129
- Original text: 'In a fifty-cell asymmetric cooption phase diagram over AND and XOR logic gates, unilateral feedback from one counterpart yields 0.0000 triadic mass and captures a two-node complex excluding the worker, whereas bilateral feedback peaks off-diagonal: AND reaches 85.3 percent macro triadic mass at (0.75, 1.00), while XOR reaches 70.9 percent at (0.50, 0.75) and 35.9 percent at (0.75, 1.00) (Algorithmacy Lab, 2026c).'
- Evidence: Live foundations/asymmetric_cooption_phase_diagram/results/summary.json at commit 1e41b0c3 reports XOR macro_triad_WSC_mass = 1.0000 (100.0%) at (0.50, 1.00) and (1.00, 0.50), 0.7089 (70.9%) at (0.50, 0.75), and 0.3586 (35.9%) at (0.75, 1.00). Omitting the 100.0% peak makes 70.9% read like XOR's peak.
- Concrete revision: 'In a fifty-cell asymmetric cooption phase diagram over AND and XOR logic gates, unilateral feedback from one counterpart yields 0.0000 triadic mass and captures a two-node complex excluding the worker, whereas bilateral feedback peaks off-diagonal: AND reaches 85.3 percent macro triadic mass at (0.75, 1.00), while XOR peaks at 100.0 percent at (0.50, 1.00) and (1.00, 0.50), with 70.9 percent at (0.50, 0.75) and 35.9 percent at (0.75, 1.00) (Algorithmacy Lab, 2026c).'

### m3 (MINOR - Locator precision for OSF-recomputed correlations, L61 and L97)
- Location: L61 and L97
- Original text (L61): 'Within-entity dimension correlations run from .55 to .69, and pooled correlations across the dataset reach .654 to .760 (Jaeger & Bosten, 2026, p. 247).'
- Original text (L97): 'As shown earlier, exploratory factor analysis never recovers three dimensions for any entity, pooled inter-dimension correlations run from .654 to .760, and switching from Likert harm ratings to forced life-saving rankings flips 21 of 49 verdicts, erasing sentience's advantage over sociomoral agency in all six countries (Jaeger & Bosten, 2026, Supplemental Material, pp. 11, 28).'
- Evidence: Printed p. 247 reports only the within-entity averages (.69, .55, .66). Neither p. 247 nor Supplemental Material pp. 11 and 28 reports .654 to .760; those pooled correlations (.6536, .7579, .7603) come from source/osf/Data/data long clean.csv.
- Concrete revision (L61): 'Within-entity dimension correlations run from .55 to .69 on printed page 247, while pooled correlations recomputed across the open dataset reach .654 to .760 (Jaeger & Bosten, 2026, p. 247).'
- Concrete revision (L97): 'As shown earlier, exploratory factor analysis never recovers three dimensions for any entity, pooled inter-dimension correlations in the open dataset run from .654 to .760, and switching from Likert harm ratings to forced life-saving rankings flips 21 of 49 verdicts, erasing sentience's advantage over sociomoral agency in all six countries (Jaeger & Bosten, 2026, Supplemental Material, pp. 11, 28).'

### m4 (MINOR - APA 7 SEP edition-year alignment, L23 and L212)
- Location: L23 and L212
- Original text (L212): 'Jaworska, A., & Tannenbaum, J. (2021). The grounds of moral status. In E. N. Zalta & U. Nodelman (Eds.), *The Stanford encyclopedia of philosophy* (Spring 2023 ed.). https://plato.stanford.edu/archives/spr2023/entries/grounds-moral-status/'
- Evidence: The verified HTTP 200 URL is the Spring 2023 archive edition (substantive revision March 3, 2021). Under APA 7 Section 10.3 and SEP archive citation practice, citing the Spring 2023 archive edition aligns the year (2023) with (Spring 2023 ed.) and capitalizes the encyclopedia's proper title as *The Stanford Encyclopedia of Philosophy*.
- Concrete revision: Update L212 to 'Jaworska, A., & Tannenbaum, J. (2023). The grounds of moral status. In E. N. Zalta & U. Nodelman (Eds.), *The Stanford Encyclopedia of Philosophy* (Spring 2023 ed.). https://plato.stanford.edu/archives/spr2023/entries/grounds-moral-status/' and update L23 in-text citation to '(Jaeger & Bosten, 2026, p. 243; Jaworska & Tannenbaum, 2023)'.

### m5 (MINOR - Repeated author-year in same parenthetical, L5, L17, L45, L65, L67, L141, L142, L145, L166, L170)
- Location: L5, L17, L45, L65, L67, L141, L142, L145, L166, L170
- Original text (example L5): '(Jaeger & Bosten, 2026, pp. 245-252; Jaeger & Bosten, 2026, Supplemental Material, pp. 2-28)'
- Evidence: Under APA 7 Section 8.12, citing two locations of the same work within one parenthetical omits repeating the author and year.
- Concrete revision: Collapse repeated author-year strings across all 10 lines to '(Jaeger & Bosten, 2026, pp. 245-252; Supplemental Material, pp. 2-28)' (and analogously on L17, L45, L65, L67, L141, L142, L145, L166, L170).

### s1 (MINOR - Substack style: mild praise/grading phrasing, L47 and L93)
- Location: L47 and L93
- Original text (L93): 'Applying the phenomenological, cognitive, and coordinative conditions directly to Jaeger and Bosten's study shows why a rigorous cross-cultural survey still misses what happens when people interact with algorithmic systems.'
- Original text (L47): '...and inviting independent reproducibility verification for the main text set a high procedural bar for moral psychology (Jaeger & Bosten, 2026, pp. 245, 253-254).'
- Evidence: SUBSTACK_PROSE_MODEL.md flags praise or grading adjectives about the source. 'rigorous' on L93 and 'set a high procedural bar' on L47 lean toward grading rather than neutral description.
- Concrete revision (L93): 'Applying the phenomenological, cognitive, and coordinative conditions directly to Jaeger and Bosten's study shows why a large six-country survey still misses what happens when people interact with algorithmic systems.'
- Concrete revision (L47): '...and inviting independent reproducibility verification for the main text make the study's empirical steps unusually transparent (Jaeger & Bosten, 2026, pp. 245, 253-254).'

## Unverified Items

- Full texts of the 11 ABSTRACT ONLY secondary references (Bigman & Gray, 2018; H. M. Gray et al., 2007; K. Gray & Wegner, 2009; Harris-Watson et al., 2026; Jaeger & Wilks, 2023; Peters et al., 2006; Piazza et al., 2014; Schein & Gray, 2018; Shank et al., 2019; Waytz et al., 2010; Weisman et al., 2021) remain paywalled; every claim cited from them stays strictly within verified abstracts.
- Three open methodological items recorded explicitly on L170 (retrieving the 9 OpenAlex citing works under HTTP 429 rate-limiting, recomputing omitted item-level EFA loading matrices for all 14 entities, and recomputing covariance-adjusted slope z-test matrices) remain outside the current published record and are properly framed as future research.

## Roger Hunt Sign-Off Checklist

1. Replace the disclosure placeholder '[Roger to state his own review and changes]' on L174 before publication.
2. Confirm keeping the L83 working-reading caveat that aligning each mode's three opening adjectives one-to-one with the phenomenological, cognitive, and coordinative conditions remains an unconfirmed interpretive reading.
3. Confirm whether L87 keeps the general reference to 'earlier platform research by Stark and Pais and by Watkins and Stark' via Stark & Vanden Broeck (2024, p. 16) or adds Watkins and Stark (2018) and Stark and Pais (2020) as standalone references.
4. Confirm retaining the explicit lab caveats: analogical 3-node Boolean validation gap (L121), zero-integration regimes flagged as triad exit rather than remedies (L127, L150), and the tension between Wave 191's continuous coupling slider and numeracy-based refactoring (L131, L150).
5. Confirm accepting the 11 ABSTRACT ONLY secondary references (notably Peters et al., 2006, Harris-Watson et al., 2026, and Weisman et al., 2021) as abstract-bounded citations.
6. Confirm whether the length (8,703 body words; 9,480 total words) and the three open questions on L168-L170 fit the target Substack post.
