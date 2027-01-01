# Stage 5 Audit and Adversarial Red-Team Review: AI Personhood Under Algorithmacy

- Project: /workspace/leibo-ai-personhood-review/
- Mode: book-review (Substack alphaXiv set, item 2 of 5), effort full
- Target manuscript: pipeline/04_MANUSCRIPT.md (SHA-256 prefix 51db6271)
- Source primary text: source/leibo_2025_pragmatic.reading-order.page-marked.txt (SHA-256 prefix e4d741eb); PDF source/leibo_2025_pragmatic.pdf (SHA-256 prefix 3812e92d, used for p. 28 right column)
- Auditor: Manuscript Auditor (Stage 5)
- Date: December 31, 2026 (America/New_York)
- Verdict: REVISE
- Finding counts: 0 CRITICAL, 0 MAJOR, 4 MINOR (3 citation/evidence precision MINOR, 0 hygiene MINOR, 1 style MINOR)

## 1. Input Hash Verification (8-Character Prefixes Only)

| File | Expected Prefix | Computed Prefix | Status |
| --- | --- | --- | --- |
| pipeline/00_BRIEF.md | eefe77b2 | eefe77b2 | MATCH |
| pipeline/01_DECONSTRUCTION.md | 424bd6f1 | 424bd6f1 | MATCH |
| pipeline/02_RESEARCH_SYNTHESIS.md | 823421b9 | 823421b9 | MATCH |
| pipeline/03_ALGORITHMACY_ANALYSIS.md | 877356c9 | 877356c9 | MATCH |
| pipeline/03b_OUTLINE.md | ae6076eb | ae6076eb | MATCH |
| pipeline/04_MANUSCRIPT.md | 51db6271 | 51db6271 | MATCH |
| pipeline/HANDOFF_04.md | 48260b78 | 48260b78 | MATCH |
| source/leibo_2025_pragmatic.reading-order.page-marked.txt | e4d741eb | e4d741eb | MATCH |
| source/leibo_2025_pragmatic.pdf | 3812e92d | 3812e92d | MATCH |

Manuscript metrics verified independently: 7,173 words before References (8,008 total words, 243 lines, References heading on L168), 37 references, 22 verbatim quotations (plus 1 single-word lexical mention of "legible"), and an 18-row Table 1.

## 2. Executive Verdict and Findings Summary

Verdict: REVISE (0 CRITICAL, 0 MAJOR, 4 MINOR).

The manuscript is rigorous, fair to Leibo et al. (2025), and clean on prose hygiene (clean_prose.py --inspect reports 0 flags; 0 em dashes; 0 en dashes; 0 body bold outside Keywords; 0 double periods; 37:37 citation-reference parity; 22 of 22 quotations verified verbatim; 18 of 18 Table 1 rows verified; 0 consciousness, mind, or intent claims in the review's voice). Four MINOR items require targeted revisions before ACCEPT:

- m1 (MINOR, Citation/Name Spelling, L61): "Elizabeth Ann Watkins" omits the final "e" in Elizabeth Anne Watkins (verified on Sociologica publisher metadata for DOI 10.6092/issn.1971-8853/8364).
- m2 (MINOR, Evidence/Slip Count, L51): "14 minor typographical slips" double-counts P14 from 01_DECONSTRUCTION.md Section 9.2 (which is the R50 SSRN title/year update on p. 35 already reported in the preceding sentence). Across pp. 7, 12, 15, 18, 20, 23, 28-32, there are 13 minor typographical slips (P1 through P13).
- m3 (MINOR, Lab Precision, L81): Wave 92 (Algorithmacy Lab, 2026c) reports 35.9 percent true-macro rate for XOR and 48.2 percent mediator vs. 19.9 percent worker actual causation for AND without naming the specific asymmetric cells. In results/summary.json at commit 1e41b0c3, 35.9 percent (pi_TM = 0.358628) is specifically the (0.75, 1.00) peak-micro cell (whereas (0.50, 1.00) reaches 100.0 percent), and 48.2 percent vs. 19.9 percent is specifically the AND (0.25, 1.00) cell.
- s1 (MINOR, Style, L3 and L162): "sharp vocabulary" (L3) and "clear pragmatic vocabulary" (L162) are mild evaluative adjectives about the source. Replacing them with plain descriptive wording aligns the prose fully with SUBSTACK_PROSE_MODEL.md and STYLE_GUIDE.md.

## 3. Detailed Findings (with Re-Verified Concrete Revisions)

### m1 (MINOR, Name Spelling): L61
- Original text: "In making that point, they credit the Möbius topology phrasing to earlier work by David Stark and Ivana Pais and by Elizabeth Ann Watkins and David Stark (Stark & Pais, 2020, pp. 47-72; Stark & Vanden Broeck, 2024, p. 16; Watkins & Stark, 2018, pp. 65-80)."
- Evidence: Sociologica publisher metadata for DOI 10.6092/issn.1971-8853/8364 (HTTP 200 at https://sociologica.unibo.it/article/view/8364) lists citation_author as "Elizabeth Anne Watkins" and "David Stark".
- Concrete revision: Change "Elizabeth Ann Watkins" to "Elizabeth Anne Watkins".

### m2 (MINOR, Printed-Slip Count): L51
- Original text: "The unrefereed v1 text also contains 14 minor typographical slips, including doubled words on page 28, that do not affect its claims (Leibo et al., 2025, pp. 7, 12, 15, 18, 20, 23, 28-32)."
- Evidence: In 01_DECONSTRUCTION.md Section 9.2, P1 through P13 are the 13 body-text typographical and grammatical slips across pp. 7, 12, 15, 18, 20, 23, 28-32 (verified in source/leibo_2025_pragmatic.reading-order.page-marked.txt and PDF p. 28). P14 is the R50 Eyal & Broyde bibliographic title/year mismatch on p. 35, which L51 already reports in the immediately preceding two sentences.
- Concrete revision: Change "14 minor typographical slips" to "13 minor typographical slips".

### m3 (MINOR, Lab Metric Cell-Scope Precision): L81
- Original text: "Under asymmetric bidirectional feedback in Wave 92, XOR gates yield a 35.9 percent true-macro rate in the summary data, and AND gates concentrate 48.2 percent of actual causation in the mediator against 19.9 percent in the worker (Algorithmacy Lab, 2026c)."
- Evidence: Verified directly against foundations/asymmetric_cooption_phase_diagram/results/summary.json and FINDINGS.md at commit 1e41b0c3 (HTTP 200). For XOR, pi_TM = 0.358628 (35.9 percent) occurs at the peak-micro asymmetric cell (0.75, 1.00) (and its mirror (1.00, 0.75)), whereas (0.50, 1.00) reaches 100.0 percent. For AND, actual_S_pct = 48.2 and actual_W_pct = 19.9 occur at the asymmetric cell (0.25, 1.00).
- Concrete revision: "Under asymmetric bidirectional feedback in Wave 92, XOR gates yield a 35.9 percent true-macro rate at the peak-micro (0.75, 1.00) cell in the summary data, and AND gates at the (0.25, 1.00) cell concentrate 48.2 percent of actual causation in the mediator against 19.9 percent in the worker (Algorithmacy Lab, 2026c)."

### s1 (MINOR, Style, Mild Evaluative Adjectives): L3 and L162
- Original text (L3): "While the authors offer a sharp vocabulary for companion dark patterns and cloning friction, their framework rests on dyadic legal habits that obscure the corporate operator behind the interface and expose polycentric bundles to strategic liability capture (Bryson et al., 2017; Stark & Vanden Broeck, 2024)."
- Original text (L162): "Leibo, Vezhnevets, Cunningham, and Bileschi contribute a clear pragmatic vocabulary that separates relational protections from operational accountability, diagnoses companion dark patterns without invoking inner machine experience, and places cloning and identity friction at the center of agent governance (Leibo et al., 2025, pp. 4, 13-16, 24-26)."
- Evidence: SUBSTACK_PROSE_MODEL.md and STYLE_GUIDE.md instruct reviewers to describe contributions plainly without evaluative adjectives about the source. Neither "sharp" nor "clear" is a MAJOR banned praise word, so both are logged together as a single MINOR style finding.
- Concrete revision (L3): Change "a sharp vocabulary" to "a specific vocabulary". Concrete revision (L162): Change "a clear pragmatic vocabulary" to "a pragmatic vocabulary".

## 4. Citation Audit (37 References)

- Citation-reference parity: 37:37 (100 percent 1:1 in both directions; 0 uncited references; 0 missing references).
- Alphabetical order: References (L170-L242) are 100 percent alphabetical under APA 7, including Section 9.47 same-author ordering (Algorithmacy Lab 2026a-j alphabetical by title; Bryson 2018 before Bryson et al. 2017; Chan et al. 2024 before Chan et al. 2025; Kurki 2019 before Kurki 2023; Stark & Pais 2020 before Stark & Vanden Broeck 2024). All multi-work parenthetical citations follow APA 7 Section 8.12 alphabetical order.
- Placement: 0 mid-sentence citations, 0 narrative-year citations; every citation sits at the end of its sentence.
- Live URL and DOI verification: All 37 entries live-checked with 0 HTTP 404s. All 19 non-arXiv DOIs resolved via Crossref/OpenAlex/Sociologica and doi.org/api/handles (responseCode 1). All 8 arXiv DOIs resolved via arxiv.org/abs/ (HTTP 200) and doi.org (HTTP 200). All 10 Algorithmacy Lab entries (2026a-j) resolved via raw.githubusercontent.com at commit 1e41b0c3 (HTTP 200) and the GitHub repository URL returned HTTP 200.
- Source-depth compliance: 0 METADATA ONLY sources are cited. Of the 27 scholarly references, 14 are FULL TEXT READ, 11 are ABSTRACT ONLY (Peters et al. 2006; Naffine 2003; Kurki 2019, 2023; Chesterman 2020; Eyal & Broyde 2025; Alexander et al. 2025; Schwitzgebel & Garza 2015; Gunkel 2020; Shevlin 2021), and 2 are credited via Stark & Vanden Broeck (2024, p. 16) (Stark & Pais 2020; Watkins & Stark 2018). Every ABSTRACT ONLY source supports only abstract-level claims with 0 invented page pins.

### Specific Reference Rulings
- Chan et al. (2025) (L200): VERIFIED PASS. Live-checked on arxiv.org/abs/2501.10114v3. Exact 8 authors (Chan, A., Wei, K., Huang, S., Rajkumar, N., Perrier, E., Lazar, S., Hadfield, G. K., & Anderljung, M.), exact title (Infrastructure for AI agents), v3 submitted June 19, 2025 (2025 is exact). Stage 4 properly corrected Stage 2's erroneous 10-author list.
- Adler et al. (2024) (L170): VERIFIED PASS. Live-checked on arxiv.org/abs/2408.07892. Total 32 authors. Exact APA 7 Section 9.8 format with the exact first 19 authors in exact arXiv order (Adler, S. through Falcon, R.), followed by "..." and final author Zick, T. Note: arXiv citation_date metadata is 2024/08/15 (v1-v3 August 2024; v4 posted January 17, 2025), so (2024) matches arXiv metadata and DOI 10.48550/arXiv.2408.07892; Roger may optionally pin v3 or leave unversioned.
- Eyal & Broyde (2025) (L51, L206): VERIFIED PASS. Crossref (10.2139/ssrn.5372560) and SSRN index confirm current title Mind, Body, and Law: Due Process for Embodied Artificial Beings, posted July 30, 2025 (written May 8, 2024; last revised April 14, 2026). L51 documents the earlier 2024 working title printed in Leibo et al. (pp. 6, 35) verbatim, and L206 cites the current SSRN title in APA 7 format.
- Hammond et al. (2025) (L212): VERIFIED PASS. 44 total authors; exact first 19 + "..." + Rahwan, I., with exact diacritics (Gavenčiak, Kovařík).

### Lab Grounding Verification (Commit 1e41b0c3)
All 10 Algorithmacy Lab references (2026a-j) were fetched raw at commit 1e41b0c3 without cloning. Every cited metric matches the pinned FINDINGS.md and results/summary.json files (2026a: 304 networks, 1 of 6 hypotheses passing, 0.00 percent inclusion across 54 cells, 87.1 to 91.5 percent dyad fracture; 2026b: 90 triads, 0.1074 to 0.1259, 0.3362 mediator share, 0.0000 exits; 2026c: 35.9 percent, 48.2 percent, 19.9 percent, subject to cell-scope precision in m3; 2026d: 24 triads, Spearman -0.1321, Pearson -0.3478, Spearman -0.3841, Pearl-Shapley 1.0000; 2026e: 0.6137, 0.4015, 0.3247; 2026f: 0.0000 in 36 of 36 cases; 2026g: 90 triads, 0.6543 to 0.5306, 0.0000 exit; 2026h: 3 of 40 org theory, 6 of 40 empirical; 2026i: 0.0000 threat/blackmail, +1.0000 asymmetry, 0.7750 reason, 0.0703 inspiration, 0.0000 braided with +0.3086 asymmetry; 2026j: 0.4011 and 0.5920 nested vs. 0.0000 unaccountable federation). All lab studies are used strictly as in-silico analogies with explicit validation gaps and zero triad-exit remedies.

## 5. Quotation and Table 1 Verification

All 22 quotations are VERIFIED verbatim at their cited pages (access level: FULL TEXT READ for Leibo et al. 2025 reading-order text, PDF p. 28 right column, and Stark & Vanden Broeck 2024 p. 16):

1. L15 (Leibo et al., 2025, p. 1): "not as a metaphysical property to be discovered, but as a flexible bundle of obligations (rights and responsibilities) that societies confer upon entities" - VERIFIED (reading-order p. 1).
2. L15 (p. 1): "this traditional bundle can be unbundled, creating bespoke solutions for different contexts" - VERIFIED (reading-order p. 1).
3. L19 (p. 5): "when confronted with a proposition to evaluate, the pragmatist does not ask whether it is true but rather asks instead whether it is useful for some purpose" - VERIFIED (reading-order p. 5).
4. L19 (p. 8): "an entity is a person when it is appropriate for strangers to regard the entity as having certain rights and responsibilities" - VERIFIED (reading-order p. 8).
5. L21 (p. 9): "Legal persons are created by explicit norms while moral persons are created by implicit norms" - VERIFIED (reading-order p. 9).
6. L23 (p. 13): "interfaces that exploit human psychological biases to steer users toward detrimental actions they would not otherwise take" - VERIFIED (reading-order p. 13).
7. L23 (p. 18): "the specific, and particularly weighty, form of recognition respect that is owed to an entity by virtue of its collectively enacted status as a person" - VERIFIED (reading-order p. 18).
8. L25 (p. 21): "the instrumental theory cannot be applied since there may be no human operator" - VERIFIED (reading-order p. 21).
9. L25 (p. 22): "collapse entirely in scenarios where no identifiable human sponsor exists," - VERIFIED (reading-order p. 22; US comma inside closing quote).
10. L27 (p. 24): "Human identity systems rest upon natural scarcity: it is difficult and costly to change one's biometrics and social relationships to evade sanctions" - VERIFIED (reading-order p. 24).
11. L27 (p. 24): "any institution for ensuring accountability must, if it is to be effective, artificially reconstruct the friction that biology and society provide for humans automatically" - VERIFIED (reading-order p. 24).
12. L29 (p. 29): "consciousness is mostly being used as a rhetorical tool, not as a stable conceptual foundation" - VERIFIED (reading-order p. 29).
13. L29 (p. 32): "Extending personhood to AIs need not entail parity with human persons" - VERIFIED (reading-order p. 32).
14. L29 (p. 32): "a polycentric understanding of AI personhood" - VERIFIED (reading-order p. 32).
15. L39 (p. 28): "A rhetorical problem the pragmatist faces is that, with regard to accountability, the appeal to consciousness often functions as a debate stopper (like our previous discussion of 'dignity' in Section 5.2)" - VERIFIED (PDF p. 28 right column).
16. L41 (p. 28): "Our point is, whether or not the AI is a good executor is a difference that makes a difference to accountability; whether it can intend (or suffer) is not" - VERIFIED (PDF p. 28 right column).
17. L45 (p. 31): "The pragmatic approach does not resolve these power struggles, but it provides a clearer framework for analyzing them by focusing on the concrete" - VERIFIED (reading-order p. 31).
18. L51 (p. 35): "Making machines human: Legal and ethical lessons from jewish thought" - VERIFIED (reading-order p. 35, reference 50).
19. L61 (Stark & Vanden Broeck, 2024, p. 16): "a Möbius-like topology with no inside or outside" - VERIFIED (PDF p. 16 right column, directly followed by Stark & Pais, 2020 and Watkins & Stark, 2018).
20. L85 (p. 19): "creating addressable and accountable entities that can be legible to our social and legal systems" - VERIFIED (reading-order p. 19).
21. L85 (p. 22): "making an AI's bundle of obligations legible to legal systems" - VERIFIED (reading-order p. 22).
22. L85 (p. 26): "Blockchain frameworks address AI lineage: parent AIs creating new AIs have creator addresses permanently recorded, making responsibility chains legible" - VERIFIED (reading-order p. 26).

Exhaustive scan of source/leibo_2025_pragmatic.reading-order.page-marked.txt confirms "legible" appears exactly 3 times (pp. 19, 22, 26), matching L85.

Table 1 (L119-L138): All 18 rows (7 core dimensions/cases, 5 rival readings, 6 neighbor constructs) verified against the primary source page pins and manuscript prose. Zero bold, zero dashes, end-of-sentence citations only.

## 6. Theory Fidelity Check

- Roger Hunt's December 19, 2026 definitions of oracy, literacy, and algorithmacy: PASS (L55, people-as-subject parallel frames; algorithmacy kept strictly distinct from legibility at L61, L85-L93, L137, L154).
- Numeracy model rather than Ong: PASS (L57, L59, L89 citing Peters et al., 2006 at abstract depth and Reyna & Brainerd, 2023 at full-text depth).
- Interpretive mapping caveat: PASS (L57 explicitly marks mapping the three environment adjectives onto the three parallel conditions as an interpretive working reading).
- Möbius attribution: PASS (L61 credits Stark & Vanden Broeck, 2024, p. 16 crediting Stark & Pais, 2020 and Watkins & Stark, 2018; minor spelling fix in m1).
- Four cooptation modalities: PASS (L101-L111, L156 framed strictly as Roger's own theoretical proposal with conversion, joinder, and retained-terms bounds and explicit negative boundaries for inspiration and blackmail).
- Zero consciousness, mind, or intent claims in the review's voice: PASS (full 167-line body scan confirms every consciousness, sentience, moral-patiency, or personhood position is attributed to its named author, and intent is assigned solely to humans and institutions).
- Lab analogy discipline: PASS (strictly formal in-silico analogies with explicit validation gap and zero triad-exit remedies).

## 7. Fairness Assessment and Adversarial Red Team

### Fairness to Leibo et al.'s Pragmatism
The review is fair and does not straw-man Leibo et al. (2025). It reconstructs all 4 parts and 12 sections accurately in order (L15-L29), credits 4 concrete contributions plainly (L31, L162), and grounds its central T7 capture critique in the authors' own p. 31 concession that pragmatism does not resolve power struggles.

### Legal-Personhood Scholar Assessment of the T7 Liability-Shell Argument
The T7 liability-shell critique (L45, L69, L152) is substantively grounded in Bryson et al. (2017, pp. 283-289) and Chesterman (2020) and properly engages corporate veil-piercing (L152). A legal-personhood scholar would still press a sharp doctrinal nuance: corporate law already uses non-human legal personhood as an asset-partitioning and liability vehicle without granting full human rights, pairing it with mandatory insurance, capitalization, fiduciary duties, and veil-piercing. The manuscript's L152 response partly anticipates this but slightly overstates veil-piercing's practical reliability in multinational subsidiary chains and elides that Leibo et al.'s ownerless-agent case (p. 3, p. 22) posits no human principal to pierce back to. This is a strong adversarial objection to record rather than a factual defect, because L144 and L160 already pair the critique with capitalization floors and compute/payment/registry perimeter enforcement for ownerless software.

### Ranked Adversarial Objections
1. High Damage (Legal-Personhood Scholar, e.g., Kurki / corporate-law functionalist): Legal personhood is a modular legal vehicle (asset partitioning, standing to sue/be sued) that does not entail full human rights; liability shields arise from under-capitalization, not from legal personality itself, and veil-piercing already struggles with complex corporate groups. Answer: For commercial platform deployments that already have identifiable corporate principals, personifying the mediating software adds an unnecessary extra veil; for genuinely ownerless agents where no principal exists to pierce, unbacked synthetic personhood cannot compel restitution either, so perimeter enforcement on compute, payment rails, and registries is required.
2. Medium-High Damage (Leibo et al.): Our paper explicitly rejects parity with human persons (p. 32), emphasizes that obligations of an entity can be tailored locally without creating rights-bearing shells, and never endorses uncapitalized liability shields. Answer: The review concedes that Leibo et al. reject parity, yet because Section 11 concedes pragmatism cannot resolve power struggles (p. 31), unconstrained polycentricity supplies no institutional mechanism to prevent corporate deployers from forum-shopping toward jurisdictions that omit capitalization floors and residual deployer liability.
3. Medium Damage (Philosopher of Mind / AI Welfare Scholar, e.g., Long et al. / Sebo & Long): Bracketing consciousness and moral patiency entirely via pragmatism or triadic governance risks institutionalizing moral blind spots if future systems exhibit credible welfare indicators. Answer: L43, L130, and L156 explicitly preserve empirical revision triggers while refusing to let unverified mind claims distort current corporate accountability or justify personifying commercial interfaces.

## 8. Prose Hygiene and Substack Style Audit (Reported Separately)

### Prose Hygiene (0 Defects)
- clean_prose.py --inspect on pipeline/04_MANUSCRIPT.md: PASS (exit 0, length 59,332, total_flagged: 0).
- Em dashes: 0. En dashes: 0. Spaced hyphens used as dashes: 0.
- Bold in body prose: 0 (bold appears only on L5 "Keywords:").
- Double periods: 0.
- Formulaic "not X, but Y" outside verbatim quotations: 0.
- Banned AI tells (delve, tapestry, underscore, leveraging, crucial, pivotal, nuanced, multifaceted, testament, beacon, interplay, landscape, realm, foster, intricate, robust, seamless): 0.

### Substack Style Match (1 MINOR Defect: s1)
- Checked against /workspace/review-style-corpus/STYLE_GUIDE.md, /workspace/academia-research-pipeline/SUBSTACK_PROSE_MODEL.md (including Section 8), and book-review exemplars (epistemic-ecology-under-algorithmacy.md, causation-under-algorithmacy.md).
- Title has no subtitle: PASS.
- No "Below, I" or "Next, I" roadmaps: PASS (0).
- No "First,/Second,/Third," chains: PASS (0).
- No editorial "we"/"our"/"us": PASS (0).
- No process narration, staccato openings, straw negations, or grading endings: PASS.
- Sentence length: mean 25.8 to 27.6 words (in published band 23.8 to 29.7); 0 sentences >= 60 words (max 58 words on L162); 0 front-loaded Because/When sentences > 40 words.
- Mild evaluative adjectives: 1 MINOR finding (s1: "sharp vocabulary" on L3, "clear pragmatic vocabulary" on L162).
- Note on score_review.py: Band score 83.3 percent; its two automated hard-rule flags are expected pre-Review-Desk states (the disclosure placeholder for Roger on L166, and Figure 1-3 placeholders which Review Desk inserts during its final pass per 00_BRIEF.md).

### Ruling on the Four Open Research Questions (L158 and L160)
- Locations: L158 (2 questions: "Formally, can small Boolean governance models... (Algorithmacy Lab, 2026a, 2026j)?" and "Empirically, across emerging agent-commerce registries... (Chan et al., 2025)?") and L160 (2 questions: "Psychologically, applying fuzzy-trace theory, do users and lay jurors... (Peters et al., 2006; Reyna & Brainerd, 2023)?" and "Institutionally, what perimeter-enforcement rules... one platform gatekeeper?").
- Ruling: KEEP AS-IS (NOT A DEFECT). SUBSTACK_PROSE_MODEL.md targets rhetorical questions in argumentative prose (where the writer implies an obvious answer). STYLE_GUIDE.md does not ban genuine open research questions in the closing Open Questions section, and 3 of 10 published late algorithmacy reviews in /workspace/review-style-corpus/published_text/ (causal-theory-under-algorithmacy.md, scaffolding-minds-under-algorithmacy.md, hegel-and-marx-under-algorithmacy.md) use interrogative open research questions in that closing section. All four questions on L158 and L160 are genuine, unanswered research questions placed strictly in the closing Open Questions paragraphs. Logged below as an optional sign-off preference for Roger if he prefers declarative phrasing.

## 9. Unverified Items

- Direct HTTP fetch of SSRN 5372560 (papers.ssrn.com) returned Cloudflare HTTP 403; metadata (authors, current 2025 title, abstract, posting date July 30, 2025, revision date April 14, 2026) was independently verified via Crossref DOI 10.2139/ssrn.5372560 and web search index of SSRN 5372560. Full PDF text of Eyal & Broyde (2025) was not read (ABSTRACT ONLY).
- Eleven scholarly references remain at ABSTRACT ONLY depth (Peters et al., 2006; Naffine, 2003; Kurki, 2019, 2023; Chesterman, 2020; Eyal & Broyde, 2025; Alexander et al., 2025; Schwitzgebel & Garza, 2015; Gunkel, 2020; Shevlin, 2021) and two (Stark & Pais, 2020; Watkins & Stark, 2018) are cited via Stark & Vanden Broeck (2024, p. 16). None of these sources is over-claimed beyond its verified access level.
- Secondary quotations inside Leibo et al. (2025) from non-open-access monographs were not independently retrieved (consistent with Stage 2's log); the manuscript does not reproduce those secondary quotations.

## 10. Sign-Off Items for Roger Hunt

- Replace the AI-use disclosure placeholder on L166 ([Roger to state his own review and changes]) and confirm the approved disclosure text with Review Desk.
- Confirm that the four-modality cooptation account (L101-L111, L156) stays framed as Roger's own theoretical proposal with the conversion, joinder, and retained-terms bounds.
- Confirm keeping the interpretive working-reading caveat on L57 for mapping the three environment adjectives onto the three parallel conditions.
- Confirm whether to keep the 4 genuine open research questions on L158 and L160 in interrogative form (auditor ruling: compliant as-is) or convert them to declarative sentences.
- Confirm whether to keep Adler et al. (2024) as unversioned arXiv:2408.07892 (matching arXiv citation_date 2024/08/15) or pin arXiv:2408.07892v3.
- Accept or replace the 11 ABSTRACT ONLY secondary references (all currently bounded strictly to abstract-level claims).
- Confirm body length (7,173 words before References, inside the 6,200 to 7,200 band) and Review Desk handling of Figure 1-3 placeholders during the final pass.
