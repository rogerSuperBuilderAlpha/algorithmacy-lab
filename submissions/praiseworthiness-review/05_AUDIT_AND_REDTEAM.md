# Stage 5 Audit and Red-Team Review: Praiseworthiness Under Algorithmacy

- Project: praiseworthiness-review
- Mode: book-review (full cover-to-cover algorithmacy review of a monograph)
- Audited manuscript: pipeline/04_MANUSCRIPT.md (SHA-256 prefix 2241f926; 7,477 words total, 7,097 words before References; 196 lines)
- Primary source: Zoë Johnson King (2025), *Praiseworthiness: The Lighter Side of Moral Responsibility*, Oxford University Press (DOI 10.1093/oso/9780198919810.001.0001; source/johnson_king_2025_praiseworthiness.page-marked.txt, 225 PDF pages, printed = PDF - 11 from PDF p. 12)
- Verified upstream SHA-256 prefixes: 00_BRIEF.md 502e453d; SOURCE_NOTE.md add1b9fc; 01_DECONSTRUCTION.md 05700f12; 02_RESEARCH_SYNTHESIS.md 9290f3bc; 03_ALGORITHMACY_ANALYSIS.md 9030349d; 03b_OUTLINE.md d88af91c; 04_MANUSCRIPT.md 2241f926; HANDOFF_04.md 760e4365
- Lab commit verified: rogerSuperBuilderAlpha/algorithmacy-lab at contrib commit 1e41b0c3
- Audit date: December 30, 2026 (America/New_York)

## Verdict

REVISE (0 CRITICAL, 0 MAJOR, 6 MINOR: 4 citation/accuracy MINOR, 1 hygiene MINOR, 1 style MINOR).

The manuscript is thoroughly grounded, fair to Johnson King's two-tier theory and Chapter 6 ethics of praise, exact on all 46 quotations and all 10 Algorithmacy Lab data files at commit 1e41b0c3, faithful to Roger Hunt's December 19, 2026 definitions, and free of any consciousness or mind claims about software. Six targeted minor fixes are needed before acceptance.

## Findings by Severity

### CRITICAL (0)

None.

### MAJOR (0)

None.

### MINOR: Citations, APA 7, and Factual Accuracy (4)

#### m1 (L193): Stark and Vanden Broeck (2024) prints PDF page count 1-24 instead of Crossref article number
- Location: L193 (References)
- Original text: Stark, D., & Vanden Broeck, P. (2024). Principles of algorithmic management. *Organization Theory, 5*(2), 1-24. https://doi.org/10.1177/26317877241257213
- Evidence: Crossref API for 10.1177/26317877241257213 returns volume 5, issue 2, article-number 26317877241257213, and no page field. Sage's *Organization Theory* uses continuous article numbers rather than issue page ranges (24 is only the PDF page count). Under APA 7 Section 9.27, cite the article number.
- Concrete revision: Stark, D., & Vanden Broeck, P. (2024). Principles of algorithmic management. *Organization Theory, 5*(2), Article 26317877241257213. https://doi.org/10.1177/26317877241257213

#### m2 (L185, L195): Stanford Encyclopedia of Philosophy entries omit edition labels and archived URLs
- Location: L185 and L195 (References)
- Original text (L185): Nelkin, D. K. (2025). Moral luck. In E. N. Zalta & U. Nodelman (Eds.), *The Stanford Encyclopedia of Philosophy*. https://plato.stanford.edu/entries/moral-luck/
- Original text (L195): Talbert, M. (2024). Moral responsibility. In E. N. Zalta & U. Nodelman (Eds.), *The Stanford Encyclopedia of Philosophy*. https://plato.stanford.edu/entries/moral-responsibility/
- Evidence: Under APA 7 Section 10.3 and SEP's own citation metadata (archinfo.cgi), entries should cite a fixed archived edition rather than the unarchived rolling URL without a retrieval date. Live HTTP HEAD checks confirm HTTP 200 on both archived URLs below (Nelkin substantive revision January 20, 2025; Talbert substantive revision June 3, 2024).
- Concrete revision (L185): Nelkin, D. K. (2025). Moral luck. In E. N. Zalta & U. Nodelman (Eds.), *The Stanford Encyclopedia of Philosophy* (Fall 2025 ed.). https://plato.stanford.edu/archives/fall2025/entries/moral-luck/
- Concrete revision (L195): Talbert, M. (2024). Moral responsibility. In E. N. Zalta & U. Nodelman (Eds.), *The Stanford Encyclopedia of Philosophy* (Fall 2024 ed.). https://plato.stanford.edu/archives/fall2024/entries/moral-responsibility/

#### m3 (L73, L69, L33, L35): Same-author parenthetical merge, missing page pin on Elish quote, and quote-comma consistency
- Location: L73, L69, L33, L35
- Original text (L73): (Johnson King, 2024; Johnson King, 2025, pp. 106-107, 123)
- Original text (L69): what Madeleine Clare Elish terms "moral crumple zones," where human operators absorb blame for system-level failures they could neither inspect nor control (Elish, 2019).
- Original text (L33, L35): "healthy adult humans", and "my health or make money",
- Evidence: APA 7 Section 8.12 merges works by the same author in a parenthetical citation without repeating the surname. APA 7 Section 8.25 recommends a page number for direct quotations; Elish's open-access PDF verifies "moral crumple zone" / "Moral Crumple Zones" on p. 40. Commas sit inside quotation marks on L29, L33 ("working on yourself,"), L69, and L115, but outside on L33 ("healthy adult humans",) and L35 ("my health or make money",).
- Concrete revision (L73): (Johnson King, 2024, 2025, pp. 106-107, 123)
- Concrete revision (L69): (Elish, 2019, p. 40).
- Concrete revision (L33, L35): Move the commas inside the closing quotation marks ("healthy adult humans," and "my health or make money,") for uniform American punctuation.

#### m4 (L51, L43-L51): Printed slip count overstates by two metadata artifacts, and Section 3 tension count mismatches its ordinal labels
- Location: L51 and L43-L51
- Original text (L51): On a minor editorial note, the printed text and 204-entry reference list also contain twenty-eight minor bibliographic or typesetting slips (such as shifted publication years or minor typographical errors), though zero fabricated citations appear anywhere in the monograph.
- Original text (L43-L51): L43 announces "Yet six internal tensions strain the book's architecture", followed by L45 ("A second internal split" plus "A related tension surfaces around aggregation"), L47 ("A third strain"), L49 ("A fourth strain" plus "Similarly, Chapter 6 grades..."), and L51 ("A final unresolved tension").
- Evidence: Independent count of source/johnson_king_2025_praiseworthiness.layout.page-marked.txt pp. 195-201 confirms exactly 204 reference entries. However, Stage 2's 28 logged items (P01-P22 plus N1-N6) include two publisher/external metadata artifacts rather than printed text/reference slips: P01 (2025 publication vs 2026 copyright, already noted on L13) and P02 (Crossref string "Oxford University PressOxford" and the download PDF filename ISBN 9780198919827). Inside the printed text, reference list, and index, there are twenty-six (26) slips (P03-P22 plus N1-N6). Separately, L43-L51 announces six tensions, uses five ordinal labels, and actually introduces seven distinct points (two extra points tucked into L45 and L49).
- Concrete revision (L51): Change "twenty-eight minor bibliographic or typesetting slips" to "twenty-six minor bibliographic, typographical, or index slips".
- Concrete revision (L43): Change "Yet six internal tensions strain the book's architecture" to "Yet five core tensions strain the book's architecture" (keeping the aggregation corollary grouped under the second and the pandemic-fittingness corollary grouped under the fourth), or renumber explicitly across all seven.

### MINOR: Prose Hygiene (1)

#### h1 (L81): Watched AI-prose verb tell "leveraging"
- Location: L81
- Original text: Blackmail joins a threat to the form of a bargain by leveraging information or third-party evaluations to extract compliance in exchange for withholding harm.
- Evidence: /home/box/writing-shared/ai-prose-hygiene.md flags "leverage" / "leveraging" as a watched AI-prose verb tell. (The literal noun "leverage" on L81, L89, L117, L120, and L131 is idiomatic in blackmail analysis and does not require blanket removal.)
- Concrete revision: Blackmail joins a threat to the form of a bargain by turning information or third-party evaluations into pressure to extract compliance in exchange for withholding harm.

### MINOR: Substack Style Match (1)

#### s1 (L107): Mild grading adjective "careful" applied to the book
- Location: L107
- Original text: and her careful treatment of constitutive and circumstantial moral luck address intimate interpersonal ethics that stand outside platform mediation
- Evidence: SUBSTACK_PROSE_MODEL.md discourages grading or praise adjectives about the source book. Removing "careful" keeps the concession substantive without grading the author.
- Concrete revision: and her treatment of constitutive and circumstantial moral luck address intimate interpersonal ethics that stand outside platform mediation

## Detailed Verification Logs

### 1. Quotations and Page Locators (46/46 VERIFIED)

All 46 double-quoted spans in 04_MANUSCRIPT.md (L1-L148) were checked verbatim against primary sources using the printed = PDF - 11 offset (from PDF p. 12) and the unnumbered-page mapping in SOURCE_NOTE.md:
- 44 quotations from Johnson King (2025) (FULL TEXT READ, source/johnson_king_2025_praiseworthiness.page-marked.txt): 44/44 VERIFIED verbatim at their cited printed pages, including multi-sentence quotes on L21 (p. 5), L23 (p. 15), L31 (pp. 107, 123, 123 fn. 29), L35 (pp. 176, 181, 182, 188 with standard double-to-single inner-quote conversion for 'praise points,'), L47 (pp. 158-159 spanning page break, and p. 159), and L71 (p. 159 within pp. 158-159 sentence context). Spot-checks of paraphrase locators across Chapters 1-6 (pp. 1-2, 16-17, 44-52, 57-61, 85-92, 109-114, 134-137, 148-153, 157, 159-162, 175, 183, 192) all match.
- 1 quotation from Stark and Vanden Broeck (2024, p. 16) on L67: "Möbius-like topology with no inside or outside" VERIFIED verbatim (FULL TEXT READ, /workspace/conceptualising-concepts-review/source/theory/stark_vanden_broeck_2024.txt).
- 1 quotation from Elish (2019, p. 40) on L69: "moral crumple zones" VERIFIED verbatim against open-access ESTS PDF (https://estsjournal.org/index.php/ests/article/download/260/177, p. 40 title and abstract; FULL TEXT checked by auditor; Stage 2 held ABSTRACT ONLY; add p. 40 pin per m3).
- Note on Kaiserman (2021): L39 quotes "pie fallacy", which is VERIFIED verbatim both in Johnson King (2025, p. 157 n. 29) and in Kaiserman's (2021) Crossref title.

### 2. Fairness to Johnson King

PASS. The reconstruction accurately renders her attitude/behavior distinction (pp. 5-7), two-tier architecture (pp. 8-15), Partial Credit Approach for caring and trying (pp. 27-44, 62-75), Slow-Clap Phenomenon and "Yoda Was Wrong" (pp. 75-92), deliberateness and "getting the gist" (pp. 102-107), moral Frege puzzles and footnote 29 grasp disclaimer (p. 123), Extra Credit Approach and aretaic injustice (pp. 128-153), anti-bucketing and the calendar-app passage (pp. 155-159), and Chapter 6's pandemic case, placeholder praise, quasi-manipulation, value capture, and closing defense of public praise (pp. 163-193). Section 7 explicitly states where algorithmacy does not improve on her interpersonal ethics.

### 3. APA 7 Citation Audit and Live URL Verification

- Parity: Exact 23:23 one-to-one parity between in-text citations and References. Zero uncited references; zero missing reference entries.
- Slip-note discipline: PASS. Feinberg, McKenna, Kant, and Telech never appear in 04_MANUSCRIPT.md. Mentioned secondary names without separate references (Michael Smith L25, Knobe effect L31, Elinor Mason L43, Walter Ong L65, Stark and Pais / Watkins and Stark L67) carry no years or implied unverified citations and are grounded in cited works.
- Alphabetical order: PASS in References (23/23) and PASS across all multi-work parentheticals (APA 7 Section 8.12), with one same-author merge needed on L73 (m3).
- End-of-sentence placement: PASS (0 mid-sentence parenthetical citations).
- Crossref DOI and metadata check (11/11 DOIs HTTP 200 on Crossref API): 10/11 match Crossref exactly on authors, initials, years, titles, journals/publishers, volumes, issues, and pages. One issue found: Stark and Vanden Broeck (2024) uses article number 26317877241257213 rather than 1-24 (m1). Zero guessed author first names ("Thi Nguyen" on L41 matches C. Thi Nguyen's published name).
- Live URL check (23/23): Zero 404s. All 10 GitHub blob URLs at 1e41b0c3 return HTTP 200; both SEP URLs return HTTP 200 (archived edition URLs verified HTTP 200 per m2); 8/11 DOI URLs return HTTP 200 directly and 3/11 (OUP 10.1093, Wiley/SAGE 10.1111, SAGE 10.1177) hit publisher Cloudflare/bot 403 walls after doi.org resolution while returning HTTP 200 on Crossref.

### 4. Source Depth Compliance

PASS. Zero METADATA ONLY sources are cited. All six Stage 2 ABSTRACT ONLY sources stay strictly within their verified abstracts: Elish (2019, abstract and title on p. 40, also verified in full PDF by auditor), Johnson King (2024, Springer abstract explicitly names Elinor Mason and partial-understanding inconsistency), Lillehammer (2026, edited volume scope), Lippert-Rasmussen (2022, standing to praise), Nguyen (2024, value capture concept, also discussed by Johnson King pp. 188-189), and Peters et al. (2006, local PubMed XML abstract). Empirical classroom PBM and SDT studies in Johnson King's footnotes are explicitly declared unread beyond metadata on L91.

### 5. Algorithmacy Lab Grounding (Commit 1e41b0c3)

PASS. All 10 referenced data files were independently fetched from raw.githubusercontent.com at commit 1e41b0c3 and verified against every reported statistic on L97, L99, L101, and L103:
- 2026d (asymmetric_cooption_phase_diagram, 50 cells): unilateral (0.0, 1.0) micro 0.0000, actual causation 33.53% vs 17.06%; AND (0.75, 1.00) 85.3% (0.852918) macro triadic mass, 98.4% (0.984266) strict macro probability vs 16.4% (0.16375) at (1.00, 1.00); XOR peaks at 100.0% (1.0) at (0.50, 1.00) and reaches 35.9% (0.358628) at (0.75, 1.00) and (1.00, 0.75). Exact.
- 2026f (do_intervention_override_power, 36 combinations): E_pi_phi_s = 0.0000 across all 36 combinations. Exact.
- 2026e (counterfactual_accountability, 24 triads): TM_strict vs RGI Spearman -0.1321, Pearson -0.3478; phi_s vs RGI Spearman 0.1562, Pearson 0.0491; actualSingleton vs Pearl/Shapley Spearman -0.3841; Pearl vs Shapley Spearman 1.0000. Exact.
- 2026j (oracy_literacy_algorithmacy_phase_transition_in_triads, 90 systems): LITERACY_TO_ALGORITHMACY_COOPTATION E_pi_phi_WC 0.0423 to 0.0000, actual_share_H 0.6666 to 0.5227. Exact, and continuous-slider tension with refactoring is stated plainly.
- 2026g (explainability_disclosures_and_legibility_illusion_in_triads, 90 systems): PERFORMATIVE_LEGIBILITY actual_share_H 0.6543 to 0.5306, E_pi_phi_WC 0.0711 to 0.0000, E_pi_phi_s 0.0906; MECHANISM_SIMPLIFICATION E_pi_phi_s 0.1183 to 0.1414, actual_share_H 0.6543 to 0.6666. Exact.
- 2026c (algorithmic_opacity_and_human_observability_in_triads, 90 systems): asymmetric_transparency E_pi_phi_s 0.1074 to 0.1259, alignment 0.7521 to 0.5399. Exact.
- 2026i (intent_specification_and_idempotent_integration_in_triads, 90 systems): INTENT_SPECIFICATION E_pi_phi_s 0.0768 to 0.1072, actual_share_H 0.6654 to 0.6459, E_pi_phi_WC 0.1807 to 0.0682. Exact, and noise-only limit is stated plainly.
- 2026b (ai_reward_hacking_and_goodhart_proxy_drift_in_triads, 90 systems): human_agreement_gaming alignment 0.7521 to 0.9050, alpha_S 0.3521 to 0.4925, E_pi_phi_s 0.0555. Exact.
- 2026a (ai_persuasion_framing_and_epistemic_anchoring_in_triads, 90 systems): symmetric_anchor_framing alignment 0.9050, alpha_H 0.6479 to 0.5226; divergent_personalized_framing alignment 0.0950, alpha_H 0.4961. Exact.
- 2026h (human_ai_incentive_misalignment_and_gaming, 90 systems): all three regimes drop E_pi_phi_s from 0.0906 to 0.0000. Exact.
- Zero triad-exit regimes recommended (explicitly disclaimed on L103). Zero AI-drafted memos or unmerged PRs cited. Companion cooptation draft is never cited.

### 6. Theory Fidelity and Cooptation Proposal

- Roger Hunt's December 19, 2026 definitions of oracy, literacy, and algorithmacy: PASS (L55-L63), with explicit working-reading caveat on L63 for the adjective-to-condition alignment.
- Numeracy model (Peters et al., 2006; Reyna & Brainerd, 2023) rather than Ong: PASS (L65).
- Algorithmacy kept distinct from legibility: PASS (L67, L101).
- Möbius attribution: PASS (L67 accurately credits Stark & Vanden Broeck, 2024, p. 16, and notes their credit to Stark and Pais and Watkins and Stark).
- Four-modality cooptation proposal (threat, blackmail, inspiration, reason): PASS. Explicitly framed as Roger Hunt's proposal (L17, L77), never as Stark's or as established doctrine, with explicit anti-concept-stretching guards (conversion, joinder, retained terms on L77, L87, L133).
- Zero consciousness, mind, caring, trying, intent, or praiseworthiness attributed to software, platforms, or organizations: PASS (repeatedly and consistently enforced across L47, L67, L71, L77, L89, L95, L120, L127, L131, L137).

### 7. Prose Audit (Hygiene and Style Reported Separately)

Hygiene (1 MINOR: h1):
- clean_prose.py --inspect: 0 flags (length 58,327 chars).
- Em dashes: 0. En dashes: 0. Double periods: 0. Trailing whitespace: 0.
- Body bold: 0 outside Keywords: on L7.
- Formulaic "not X, but Y": 0. Natural "rather than" used cleanly.
- Title: "# Praiseworthiness Under Algorithmacy" (no subtitle).
- Disclosure placeholder: "This review was drafted with AI assistance. [Roger to state his own review and changes]" intact on L147.
- Watched AI tell: 1 verb instance of "leveraging" on L81 (h1).

Substack Style Match (0 MAJOR, 1 MINOR: s1):
- Compared against SUBSTACK_PROSE_MODEL.md (including Section 8) and same-mode exemplars (causation-under-algorithmacy.md and epistemic-ecology-under-algorithmacy.md).
- MAJOR style checks: 0 First/Second/Third chains; 0 editorial "we/our/us" outside direct quotes; 0 empty praise adjectives; 0 process narration; 0 staccato openings; 0 straw negations; 0 grading endings.
- MINOR style checks: 0 sentences >= 65 words (longest sentence is 62 words on L99); 0 front-loaded Because/When sentences > 40 words; 0 rhetorical questions; "Below, I" roadmap on L17 is permitted by SUBSTACK_PROSE_MODEL.md; 1 mild grading adjective "careful" on L107 (s1). Non-blocking observation: "hold up strongly" (L39) and "her sound observation" (L71) read as substantive evaluative judgments rather than empty praise, though Roger may tighten them if he prefers.

## Adversarial Red-Team Review (Defender of Johnson King / *Ethics* or *Philosophical Review* Referee)

Ranked from highest to lowest potential damage:

1. Scope and Category Shift (High damage): A defender of Johnson King would argue that *Praiseworthiness* is explicitly a foundational theory of interpersonal moral responsibility, not a sociology of platform labor. Treating her brief mention of star ratings (p. 5) or her deterministic calendar-app illustration (pp. 158-159) as theoretical failures risks faulting a monograph for not addressing a different domain. What answers it: Keep the critique framed as an external boundary condition on extending her framework to commercial platforms rather than an internal defect of the book; Section 7 already does much of this work.
2. Equivocation on "Gist" (Medium-High damage): A *Philosophical Review* referee would press the bridge from Johnson King's causal-explanation "getting the gist" (pp. 106-107) to Reyna and Brainerd's (2023) fuzzy-trace numeracy gist. Johnson King's gist is a threshold of veridical causal belief about what one is doing; fuzzy-trace gist is a qualitative cognitive representation of numerical risk that need not track causal truth. What answers it: L73 already marks this bridge as the reviewer's own analytical inference; noting explicitly that governance gist prioritizes relational orientation over causal veridicality would tighten the defense.
3. Philosophical Precision of "Blackmail" (Medium damage): An *Ethics* referee would ask whether platform de-ranking from missing five-star ratings is genuinely blackmail rather than a conditional penalty or structural exploitation, since philosophical accounts of blackmail typically center on threatening to disclose information one has a right to disclose unless paid. What answers it: The manuscript correctly presents the four-modality scheme as Roger Hunt's proposal bounded by conversion, joinder, and retained terms (L77, L133); a future companion paper should defend the blackmail/conditional-threat distinction directly.
4. Formal Over-Precision Across the Validation Gap (Medium-Low damage): Devoting four dense paragraphs of 4-decimal Boolean Markov statistics (L95-L103) inside a moral philosophy review may strike philosophers as formal over-precision given the wide gap between 3-node gates and human moral psychology. What answers it: The review's caveats (L95, L97, L99, L103, L139) are unusually candid and report negative and divergent results (Spearman -0.1321 and -0.3841) rather than overselling the models.
5. Pandemic Case Extrapolation (Low damage): Johnson King's Chapter 6 COVID-19 case mixes unmediated civic clapping with social media, outside any single platform's dispatch algorithm. What answers it: Already conceded and answered directly on L135.

## Unverified Items

- Empirical classroom positive behavior management (PBM) studies and self-determination theory (SDT) meta-analyses cited in Johnson King's footnotes were not read beyond metadata (explicitly disclosed on L91).
- Six secondary references were verified at ABSTRACT ONLY depth in Stage 2: Johnson King (2024), Lillehammer (2026), Lippert-Rasmussen (2022), Nguyen (2024), Peters et al. (2006), and Elish (2019) (though Elish p. 40 was independently checked in full PDF during Stage 5). All stay within their verified bounds.
- Three publisher DOI landing pages (OUP 10.1093, Wiley/SAGE 10.1111, SAGE 10.1177) returned HTTP 403 to automated fetches due to Cloudflare/bot protection, though all three DOIs resolved cleanly on Crossref API (HTTP 200).

## Items Requiring Roger Hunt's Sign-Off Before Publication

1. Replace the disclosure placeholder [Roger to state his own review and changes] on L147.
2. Confirm whether to keep the four-modality cooptation refinement (threat, blackmail, inspiration, reason) framed as Roger's proposal with conversion, joinder, and retained terms (L77-L91, L133).
3. Confirm keeping the L63 working-reading caveat on the one-to-one mapping of mode adjectives onto the three conditions.
4. Confirm keeping the L73 analytical-inference caveat bridging Johnson King's "getting the gist" to Reyna and Brainerd's fuzzy-trace numeracy gist.
5. Confirm accepting the five remaining ABSTRACT ONLY secondary citations (Johnson King, 2024; Lillehammer, 2026; Lippert-Rasmussen, 2022; Nguyen, 2024; Peters et al., 2006) and the L91 disclosure that Johnson King's classroom PBM and SDT footnote studies were not read.
6. Confirm length (7,477 words total, 7,097 words before References) and the five open questions on L141-L143 for the target Substack post.
