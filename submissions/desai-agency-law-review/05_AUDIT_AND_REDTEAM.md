# Stage 5 Audit and Red Team: Desai and Riedl (2026), Using Agency Law to Tame AI Agents

- Project: `/workspace/desai-agency-law-review/`
- Mode: `book-review` (open-access review of a published law article)
- Target manuscript: `pipeline/04_MANUSCRIPT.md` (SHA-256 prefix `3df7c58d`)
- Audited against: `00_BRIEF.md` (`0b86c1df`), `01_DECONSTRUCTION.md` (`5325dfb7`), `02_RESEARCH_SYNTHESIS.md` (`dc6d1e62`), `03_ALGORITHMACY_ANALYSIS.md` (`32003f6c`), `03b_OUTLINE.md` (`855f1fb8`), `HANDOFF_04.md` (`e91c01e6`), primary text `source/desai_riedl_2026_agency.reading-order.page-marked.txt` (`32b92b67`, printed page = PDF page + 464), theory texts in `/workspace/conceptualising-concepts-review/source/theory/`, and `rogerSuperBuilderAlpha/algorithmacy-lab` at commit `1e41b0c3`.
- Audit date: December 31, 2026 (ET)

## Verdict and Summary Counts

- Verdict: **REVISE**
- CRITICAL: 0
- MAJOR: 2 (`M1`, `M2`)
- MINOR: 5 (`m1`, `m2`, `m3`, `m4`, `m5`)
- Word count: 6,444 words before References (7,713 total words), matching Stage 4.
- Reference parity: 49:49 bidirectional parity (0 uncited references, 0 unmatched in-text citations).
- Quotation tally: 28 verbatim quotation occurrences (26 unique verbatim quotations: 25 unique from Desai & Riedl, 2026 with 2 quoted twice, plus 1 from Stark & Vanden Broeck, 2024, p. 16). All 28 of 28 are VERIFIED verbatim at their printed pages; Stage 4's reported count of 29 resulted from nested double quotes on L33 (`m4`).
- Kolt (2026) verification: CONFIRMED directly from the published *Notre Dame Law Review* PDF (`https://ndlawreview.org/wp-content/uploads/2026/08/Kolt_101.335.pdf`), Volume 101, Issue 1, pp. 335-386 (52 pages, copyright 2026 Noam Kolt).

## 1. Findings List

### MAJOR Findings (2)

#### M1 (Style - Process Narration): L11 and L3
- Rule: `/workspace/academia-research-pipeline/SUBSTACK_PROSE_MODEL.md` (L265) and `/workspace/review-style-corpus/STYLE_GUIDE.md` classify process narration about reading the source ("cover to cover", "read in full across all 52 printed pages...") as a MAJOR style defect.
- Original (L11): `That commercial triangle frames my review of Deven R. Desai and Mark O. Riedl's published *Berkeley Technology Law Journal* article, which I read in full across all 52 printed pages (pp. 465-516), Parts I through V, Table 1, Figure 1, and all 249 footnotes (Desai & Riedl, 2026, pp. 465-516).`
- Original (L3): `This review reconstructs all 52 pages of the published *Berkeley Technology Law Journal* article, credits its rejection of synthetic personhood and its diagnosis of the loyalty gap in value alignment, and tests its infrastructure claims against the triadic structure of algorithmic platforms.`
- Concrete revision (L11): `That commercial triangle frames my review of Deven R. Desai and Mark O. Riedl's *Berkeley Technology Law Journal* article (Desai & Riedl, 2026, pp. 465-516).`
- Concrete revision (L3): `This review reconstructs the *Berkeley Technology Law Journal* article, credits its rejection of synthetic personhood and its diagnosis of the loyalty gap in value alignment, and tests its infrastructure claims against the triadic structure of algorithmic platforms.`

#### M2 (Style - Praise/Grading Adjectives and Grading Conclusion): L33, L37, L69, and L132
- Rule: `SUBSTACK_PROSE_MODEL.md` (L265) and `STYLE_GUIDE.md` flag praise or grading adjectives about the source and endings that grade the source as MAJOR style defects.
- Original (L132): `Deven R. Desai and Mark O. Riedl deliver an important legal-technical intervention that strips away anthropomorphic confusion, keeps liability anchored on deploying firms, and exposes how helpful, harmless, and honest alignment leaves fiduciary loyalty unaddressed (Desai & Riedl, 2026, pp. 468, 474, 507-511).`
- Concrete revision (L132): `Deven R. Desai and Mark O. Riedl's article strips away anthropomorphic confusion, keeps liability anchored on deploying firms, and exposes how helpful, harmless, and honest alignment leaves fiduciary loyalty unaddressed (Desai & Riedl, 2026, pp. 468, 474, 507-511).`
- Original (L33): `The authors define an API cleanly:`
- Concrete revision (L33): `The authors define an API directly:`
- Original (L37): `There the authors make their most revealing concession:`
- Concrete revision (L37): `There the authors make a direct concession:`
- Original (L69): `Testing these four modalities against Desai and Riedl's commerce scenarios shows clear differentiation.`
- Concrete revision (L69): `Testing these four modalities against Desai and Riedl's commerce scenarios separates them along concrete lines.`

### MINOR Findings (5)

#### m1 (Citation Formatting - Markdown Star-Pagination Rendering): L85 and L164
- Issue: `Ayres & Balkin (2024)` uses star-pagination (`*1` through `*11`) in its PDF, but writing `pp. *1-*2` (L85) and `*1-*11` (L164) in Markdown causes Markdown renderers to parse `*1-*` as italicized `1-` followed by unitalicized `2` or `11`.
- Original (L85): `(Ayres & Balkin, 2024, pp. *1-*2).`
- Original (L164): `*University of Chicago Law Review Online*, *1-*11.`
- Concrete revision (L85): `(Ayres & Balkin, 2024, pp. 1-2).` (or escaped `pp. \*1-\*2` if star-pagination is preferred).
- Concrete revision (L164): `*University of Chicago Law Review Online*, 1-11.` (or escaped `\*1-\*11`).

#### m2 (Quotation Section Attribution): L25
- Issue: The quoted definition on p. 467 appears in Part I (Introduction), not Section II.A (which begins on p. 475 and quotes a different definition on p. 475). The page pin `p. 467` is accurate, but the section label misplaces it.
- Original (L25): `Section II.A defines an AI agent as "software that perceives the world, has reasoning capabilities, and can act autonomously to carry out a user's instructions" (Desai & Riedl, 2026, p. 467). It then surveys commercial deployments including OpenAI's Operator, Google and Microsoft tools, AWS workflows, the Air Canada chatbot dispute, and Anthropic's simulated vending shop (Desai & Riedl, 2026, pp. 475-478; *Moffatt v. Air Canada*, 2024).`
- Concrete revision (L25): `Part I defines an AI agent as "software that perceives the world, has reasoning capabilities, and can act autonomously to carry out a user's instructions" (Desai & Riedl, 2026, p. 467). Section II.A then surveys commercial deployments including OpenAI's Operator, Google and Microsoft tools, AWS workflows, the Air Canada chatbot dispute, and Anthropic's simulated vending shop (Desai & Riedl, 2026, pp. 475-478; *Moffatt v. Air Canada*, 2024).`

#### m3 (Quotation Section Attribution): L39
- Issue: The first quotation (`"existing technical and socio-legal governance..."`) appears in the Abstract on p. 466, not in Part V (p. 516), where the second quotation appears.
- Original (L39): `Part V concludes that "existing technical and socio-legal governance coupled with continual improvements in value alignment can enable them to meet the demands of law and society," while admitting that "open questions around conflicts of interest and improving safeguards around undesired AI Agent actions remain" (Desai & Riedl, 2026, pp. 466, 516).`
- Concrete revision (L39): `The Abstract states that "existing technical and socio-legal governance coupled with continual improvements in value alignment can enable them to meet the demands of law and society," and Part V concludes by admitting that "open questions around conflicts of interest and improving safeguards around undesired AI Agent actions remain" (Desai & Riedl, 2026, pp. 466, 516).`

#### m4 (Quotation Mechanics - Nested Double Quotes): L33
- Issue: Double quotation marks around `"agentic"` sit inside double quotation marks, which violates APA 7 / standard prose punctuation and caused automated quote counting to split one quotation into two (yielding 29 instead of 28 occurrences).
- Original (L33): `They explain that "What makes an LLM "agentic" is its ability to call APIs to other systems"`
- Concrete revision (L33): `They explain that "What makes an LLM 'agentic' is its ability to call APIs to other systems"`

#### m5 (Hygiene - Capitalization Typo): L65
- Issue: Lowercase `in` opens the second sentence.
- Original (L65): `Two in-silico analogies parallel this structural squeeze. in Wave 92's asymmetric cooption phase diagram,`
- Concrete revision (L65): `Two in-silico analogies parallel this structural squeeze. In Wave 92's asymmetric cooption phase diagram,`

## 2. Citation and Reference Audit (APA 7)

- Bidirectional parity: 49 references in `## References` (L140-L236), 49 cited in the body (219 parenthetical citation segments), 0 uncited, 0 unmatched.
- Kolt (2026) verification: Downloaded and inspected `https://ndlawreview.org/wp-content/uploads/2026/08/Kolt_101.335.pdf`. Confirmed 52 pages, printed pp. 335-386, *Notre Dame Law Review*, Volume 101, Issue 1, copyright 2026 Noam Kolt. Confirmed TOC and page pins used in manuscript: Part I AI Agents (pp. 345-353), Part II.B Authority (pp. 359-361), Part III.B Monitoring (p. 370), Part IV Implications for AI Design and Regulation (pp. 375-385: Inclusivity, Visibility, Liability). All Kolt claims in L61, L87, L102, L106, L108, and L126 are supported.
- Desai & Riedl (2026) DOI: `10.15779/Z38KW57M6R` verified via DataCite API (HTTP 200, resolves to `https://lawcat.berkeley.edu/record/1336911`, 2026).
- APA 7 Section 9.8 author-list verification (checked directly against arXiv metadata):
  - `Askell et al. (2021)` (`2112.00861v3`): 22 authors -> 19 + `...` + Kaplan, J. PASS.
  - `Bai et al. (2022)` (`2212.08073`): 51 authors -> 19 + `...` + Kaplan, J. PASS.
  - `Ehsan & Riedl (2021)` (`2109.12480v1`): 2 authors -> Ehsan, U., & Riedl, M. O. PASS.
  - `Greenblatt et al. (2024)` (`2412.14093v2`): 20 authors -> all 20 listed through Hubinger, E. PASS.
  - `Liu et al. (2024)` (`2308.03688`): 22 authors -> 19 + `...` + Tang, J. PASS.
  - `Meinke et al. (2025)` (`2412.04984v2`, v2 posted Jan 14, 2025): 6 authors -> all 6 listed. PASS.
  - `Ouyang et al. (2022)` (`2203.02155`): 20 authors -> all 20 listed through Lowe, R. PASS.
  - `Shapira et al. (2026)` (`2602.20021v1`): 38 authors -> 19 + `...` + Bau, D. PASS.
  - `Xie et al. (2024)` (`2404.07972`): 17 authors -> all 17 listed through Yu, T. PASS.
- Crossref / publisher checks: `Bryson et al. (2017)`, `Cameron (2022)`, `Gabriel (2020)`, `Hadfield-Menell & Hadfield (2019)`, `Rahman (2021)`, and `Stark & Vanden Broeck (2024)` verified live via Crossref; `Ayres & Balkin (2024)` verified via live UCLR Online PDF (11 pages, pp. *1-*11; full text confirms L85 summary); `Roth (2026)` verified HTTP 200. Remaining Crossref DOIs hit HTTP 429 rate limits during batch polling and match Stage 2's verified DOI records; `Moffatt v. Air Canada (2024)` returned HTTP 403 to automated HEAD and relies on Stage 2's verified BCCRT record.
- Lab citation ruling: `Algorithmacy Lab (2026a)` through `(2026i)` retained with commit and repo paths per coordinator ruling; not raised as a finding.

## 3. Quotation Verification Table (28 of 28 VERIFIED)

All 27 Desai & Riedl (2026) quotations verified verbatim against `source/desai_riedl_2026_agency.reading-order.page-marked.txt` (FULL TEXT; printed page = PDF page + 464). Quotation 23 verified verbatim against `/workspace/conceptualising-concepts-review/source/theory/stark_vanden_broeck_2024.txt` (FULL TEXT, p. 16).

1. L11 (p. 468): "We argue that agency law provides insights about potential problems AI Agents raise..." - VERIFIED (p. 468, FULL TEXT).
2. L11 (p. 468): "treat the law of agency and how to manage human agents as a specification of harms to avoid and goals to meet" - VERIFIED (p. 468, FULL TEXT).
3. L21 (p. 465): "asks how computer science can solve those problems rather than trying to take rules for humans and impose them on software" - VERIFIED (p. 465, FULL TEXT).
4. L23 (p. 472): "Alignment is about how well software performs given a specification by the programmer of the software" - VERIFIED (p. 472, FULL TEXT).
5. L23 (p. 474): "Anthropomorphizing software confuses issues and could lead to a world where software has legal personhood, related rights, and liability shields" - VERIFIED (p. 474, FULL TEXT).
6. L25 (p. 467): "software that perceives the world, has reasoning capabilities, and can act autonomously to carry out a user's instructions" - VERIFIED (p. 467, FULL TEXT; section misattributed to II.A instead of Part I, see `m2`).
7. L27 (p. 475): "In computer science, agents are tools or instruments that augment our capacity" - VERIFIED (p. 475, FULL TEXT).
8. L27 (p. 480): "The variance between true preferences and specified objectives is called the value alignment problem" - VERIFIED (p. 480, FULL TEXT).
9. L29 (p. 482): "In law, agency is a fiduciary relationship between two actors, the principal and the agent" - VERIFIED (p. 482, FULL TEXT).
10. L29 (p. 475): "legal agency extends the principal's legal personality" - VERIFIED (p. 475, FULL TEXT).
11. L29 (p. 484): "requires the agent to put the principal's interests ahead of any agent's interests" - VERIFIED (p. 484, FULL TEXT).
12. L31 (p. 494): "welcome paradox: Ecommerce amenable to AI Agents may end up creating standards that force AI Agent software to adhere to human agency law's fiduciary and information disclosure with greater fealty than a human agent" - VERIFIED (p. 494, FULL TEXT).
13. L33 (p. 495): "An API is a specification that states that if one program provides information structured in a particular way then it will receive information in return that is structured in a particular way" - VERIFIED (p. 495, FULL TEXT).
14. L33 (p. 496): "What makes an LLM 'agentic' is its ability to call APIs to other systems" - VERIFIED (p. 496, FULL TEXT; nested double quotes flagged in `m4`).
15. L33 (p. 497): "The system prompt is hidden from the user but vital for the end result because it tells the LLM what tools are available and how to correctly format the information needed to invoke them" - VERIFIED (p. 497, FULL TEXT).
16. L35 (p. 502): "the notion that AI systems should be incapable of creating content or carrying out actions that are inconsistent with human values" - VERIFIED (p. 502, FULL TEXT).
17. L35 (p. 504): "value-alignment is a strong, under-recognized barrier to rogue AI Agents" - VERIFIED (p. 504, FULL TEXT).
18. L37 (p. 510): "If this LLM were an AI Agent, it would in the legal sense be an agent of the deploying entity, and not an agent of the user" - VERIFIED (p. 510, FULL TEXT).
19. L39 (p. 513): "the concept that AI systems should be able to produce post-hoc, human-understandable justifications for their behavior" - VERIFIED (p. 513, FULL TEXT).
20. L39 (p. 514): "the ability for a user to look at AI Agent's action, understand it, and reverse it if need be" - VERIFIED (p. 514, FULL TEXT).
21. L39 (p. 466): "existing technical and socio-legal governance coupled with continual improvements in value alignment can enable them to meet the demands of law and society" - VERIFIED (p. 466 Abstract, FULL TEXT; misattributed to Part V, see `m3`).
22. L39 (p. 516): "open questions around conflicts of interest and improving safeguards around undesired AI Agent actions remain" - VERIFIED (p. 516, FULL TEXT).
23. L49 (Stark & Vanden Broeck, 2024, p. 16): "a Möbius-like topology with no inside or outside" - VERIFIED (p. 16, FULL TEXT).
24. L63 (p. 510, repeat of Q18 clause): "would in the legal sense be an agent of the deploying entity, and not an agent of the user" - VERIFIED (p. 510, FULL TEXT).
25. L75 (p. 506): "OpenClaw, in particular, can directly manipulate the user's computer via the terminal..." - VERIFIED (p. 506, FULL TEXT).
26. L79 (p. 504, repeat of Q17): "value-alignment is a strong, under-recognized barrier to rogue AI Agents" - VERIFIED (p. 504, FULL TEXT).
27. L81 (p. 514, fn 244): "Being able to inspect the thought chains can allow a user to pinpoint errors in reasoning..." - VERIFIED (p. 514, FULL TEXT).
28. L87 (p. 516): "Calls to stop AI Agents, or more mildly, to govern them, have not engaged with the technical realities of AI Agents, and by extension, the technical realities of the internet" - VERIFIED (p. 516, FULL TEXT).

## 4. Metadata-Only / Unverified Source Discipline, Coverage, and Lab Grounding

- Metadata-only and unverified sources: PASS. Zero citations, quotations, or findings come from W54 (`Spuler & Sajeev, 1994`), `The Character and the Animator`, or any of Stage 2's other five metadata-only entries (`Soares, 2018`, `Blattberg, 2013`, `Silberschatz et al., 2018`, `Cormen, 2013`, `Radford et al., 2018`). Abstract-only works (`Peters et al., 2006`, `Greenblatt et al., 2024`, `Meinke et al., 2025`, `Shapira et al., 2026`) are bounded to abstract-level claims (L47, L79, L130).
- Coverage and upstream fidelity: PASS. All 52 printed pages (pp. 465-516), Parts I-V, Sections II.A-II.D, III.A-III.C, IV.A-IV.B, Table 1 (p. 488), Figure 1 (p. 497), and key footnotes (193, 195, 240, 244) are reconstructed accurately against `01_DECONSTRUCTION.md` and `03b_OUTLINE.md`. Table 1 (L93-L102) has 8 rows, zero bold, zero dashes, and end-of-sentence parenthetical citations.
- Lab grounding at commit `1e41b0c3`: PASS. All 9 `Algorithmacy Lab (2026a-i)` paths (`results/summary.json`, `README.md`, `FINDINGS.md`) return HTTP 200 at commit `1e41b0c3`. Every reported statistic matches the committed files: Wave 207 (0.6479 -> 0.4494 / 0.6978), 4-node PA (304 networks, 1 of 6 pass, 5 refuted, 0.0000 across 54 cells), Wave 92 (`(0.00, 1.00)` -> 0.0000, XOR `(0.50, 1.00)` 100.0%, `(0.75, 1.00)` 35.9% from 0.358628), Wave 124 (24 triads, Spearman -0.1321, Pearson -0.3478, Spearman -0.3841, Pearl/Shapley 1.0000), Wave 176 (0.6137 -> 0.4015 / 0.3247), Wave 107 (36 of 36 zeroed), Wave 183 (0.6543 -> 0.5306, `{W, C}` 0.0000, direct coupling 0.0000), Wave 190 (0.6459, idempotent 0.0000), and PyPhi2 4-mode Möbius (threat/blackmail 0.0000 / +1.00, reason 0.7750, inspiration 0.0703, equal mix 0.0000 / +0.3086). Nulls and triad-exit boundaries are explicitly reported.

## 5. Theory Fidelity Check

- Roger Hunt's December 19, 2026 definitions of oracy, literacy, and algorithmacy: PASS (L43, people-as-subject parallel frames; three parallel conditions with explicit working-reading caveat at L45).
- Numeracy model rather than Ong: PASS (L45, L47 citing `Peters et al., 2006` at abstract depth and `Reyna & Brainerd, 2023` at full-text depth).
- Möbius attribution: PASS (L49, L51 crediting `Stark & Vanden Broeck, 2024`, p. 16, `Stark & Pais, 2020`, and `Watkins & Stark, 2018` with full name Elizabeth Anne Watkins).
- Algorithmacy distinct from legibility: PASS (L51, L81, L99, L114, L126, L132).
- Zero AI-mind, consciousness, sentience, or intent claims in the review's voice: PASS (L53, L67, L130).
- Four cooptation modalities (threat, blackmail, inspiration, reason) framed as Roger's proposal: PASS (L67-L73, L101, L114, L128, with conversion, joinder, and retained-terms bounds and negative boundary on inspiration).

## 6. Fairness Assessment and Adversarial Red Team

- Fairness to Desai & Riedl (2026): PASS. The review accurately credits their four core contributions (L13-L15, L132), quotes their thesis and concessions verbatim, and aims every structural critique at documented claims (p. 474, p. 494, p. 504, p. 506, p. 510, fn 240/244, p. 516).
- Ranked adversarial objections (highest to lowest damage):
  1. **Contractual/market-competition defense of commercial agents (High)**: A law-and-economics reviewer will argue that buyers can choose subscription-funded, zero-commission shopping agents, so hidden-prompt loyalty splits reflect a business-model choice rather than an irreducible feature of platform triads. *Answer*: Even zero-commission agents run over merchant APIs, payment networks, and model-provider safety hierarchies whose terms remain unilaterally revisable by the platform (retained terms); competition changes who holds the commission, not the triadic mediation geometry.
  2. **Scope of the OpenClaw / browser-agent critique (Medium-High)**: Desai & Riedl themselves flag OpenClaw (p. 506) and Amazon v. Perplexity (fn 195), so a defender could argue the review overstates how much their API-barrier thesis "collapses" rather than merely acknowledging an edge case that CFAA litigation already polices. *Answer*: Once legal exclusion (CFAA injunctions) replaces technical API schemas as the binding constraint, the authors' core claim that computer science infrastructure replaces legal governance is inverted: law is doing the containment work.
  3. **Idempotent execution vs. commercial irreversibility (Medium)**: A commercial-law reviewer will note that real-world purchases (perishable goods, dynamic airline fares, time-sensitive trades) are often non-idempotent by nature, making "reversible, idempotent execution protocols" (L106, L116) impractical outside narrow ecommerce checkouts. *Answer*: Frame idempotency as a staged pre-commitment protocol (draft cart, escrow hold, or confirmation window) rather than claiming every physical delivery can be undone.
  4. **Lab-to-law analogy distance (Medium)**: Despite the honest validation-gap caveats (L55, L128), a legal scholar may still view nine 3-node to 6-node Boolean network studies as decorative formalism that adds little to doctrinal analysis. *Answer*: Already well-mitigated by treating the lab studies strictly as formal stress-tests of triadic mediation and reporting Wave 124 and PA-n4 nulls alongside positive patterns.
  5. **Kolt (2026) edition timing (Low)**: Desai & Riedl drafted their paper while Kolt's 2024 SSRN draft was the public version, so faulting them on p. 516 for missing Kolt's 2026 published framing could look slightly anachronistic. *Answer*: L87 already notes that Desai & Riedl cited Kolt's 2024 SSRN draft, and even that 2024 draft engaged LLM agent architectures and visibility infrastructure.

## 7. Prose Audit: Hygiene and Style (Reported Separately)

### Hygiene (1 MINOR defect: `m5`)
- `clean_prose.py --inspect`: 0 flags (`total_flagged: 0`, length 55,932 chars).
- Em dashes / en dashes: 0 em dashes, 0 en dashes, 0 prose double-hyphens (only L94 Markdown table divider `| --- | --- | --- |`).
- Body bold: 0 violations (bold appears only on headings and L5 `**Keywords:**`).
- Formulaic `not X, but Y` / `not only... but also`: 0 instances. Natural `rather than` appears 3 times outside quotes (L45, L67, L79), allowed under Section 8 of `SUBSTACK_PROSE_MODEL.md`, alongside 15 instances of `instead of`.
- Subtitle in title: None (`# Agency Law Under Algorithmacy`).
- Typo: L65 lowercase `in` after period (`m5`).

### Style (2 MAJOR defects: `M1`, `M2`)
- Passing style checks against `/workspace/review-style-corpus/STYLE_GUIDE.md` and `SUBSTACK_PROSE_MODEL.md` Section 8: 0 `Below, I` or `In what follows` roadmaps; 0 `First,/Second,/Third,` ordinal chains; 0 editorial `we` outside quotes; 0 rhetorical questions; 0 front-loaded `Because` sentences over 40 words; 0 imperative or staccato scene openings; 0 negation setups; concessions, citations, and quotations preserved.
- Failing style checks: `M1` (process narration on L11 and L3) and `M2` (praise/grading adjectives on L33, L37, L69, and grading conclusion on L132).
- Residual style note (not counted as a defect): L13 uses `deserve plain credit`, which Roger may optionally trim to `merit attention` or `stand out` on final pass.

## 8. Unverified Items (Zero Findings Relied On)

1. Underlying federal preliminary injunction order by U.S. District Judge Maxine Chesney in *Amazon v. Perplexity* (all facts bounded to Emma Roth's verified March 10, 2026 *Verge* report and Desai & Riedl fn 195).
2. `Moffatt v. Air Canada` (2024 BCCRT 149) direct tribunal URL returned HTTP 403 to automated HEAD check (relies on Stage 2's verified BCCRT record).
3. Abstract-only references (`Peters et al., 2006`, `Greenblatt et al., 2024`, `Meinke et al., 2025`, `Shapira et al., 2026`, and Stage 2's other abstract-only citations), all bounded strictly to abstract-level claims.
4. Upstream unverified / metadata-only sources (`Spuler & Sajeev, 1994` / W54, `The Character and the Animator`, and Stage 2's five verified metadata-only works) are confirmed absent from `04_MANUSCRIPT.md`.

## 9. Sign-Off Items for Roger (Logged, Not Counted)

1. L136 AI-use disclosure placeholder (`[Roger to state his own review and changes]`).
2. Framing of the four cooptation modalities (threat, blackmail, inspiration, reason) as Roger's own theoretical proposal (L67-L73, L101, L114, L128).
3. Interpretive working-reading caveat pairing environment adjectives with the three parallel conditions (L45).
4. Four open formal and empirical questions in declarative form (L118-L120).
5. Optional style preference on L13 (`deserve plain credit`) and the 3 remaining natural `rather than` instances (L45, L67, L79) if Roger prefers `instead of` everywhere.
6. Length: 6,444 words before References (within Roger's late Substack range of 6,200-7,200 words).
7. Figures/visuals at Review Desk (Table 1 is in-text; Review Desk handles any figures before publishing).
