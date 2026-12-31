# Stage 2 Research Synthesis: Desai and Riedl (2026), Using Agency Law to Tame AI Agents

Project: /workspace/desai-agency-law-review/
Mode: book-review, full effort (Stage 2, Research Synthesis)
Primary source: Desai, D. R., & Riedl, M. O. (2026). Using agency law to tame AI agents. Berkeley Technology Law Journal, 41(2), 465-516. https://doi.org/10.15779/Z38KW57M6R (arXiv v2 copy, https://arxiv.org/abs/2502.18359, CC BY 4.0).
Check date: 2026-12-31.

## 1. Input Hash Verification and Pagination Check

DOCUMENTED: All Stage 1 input files were read in full and verified against the expected SHA-256 prefixes from the dispatch.

| File | Expected Prefix | Observed SHA-256 | Verdict |
| --- | --- | --- | --- |
| pipeline/00_BRIEF.md | 0b86c1df | 0b86c1dfe3b5a3d6b489e60f32d88370de593fa24a74e62dcc005fdee49df910 | MATCH |
| pipeline/01_DECONSTRUCTION.md | 5325dfb7 | 5325dfb7b32eedaf6e4312bd0e92ec771c9709c3e3d79e82bb51c9adc2995166 | MATCH |
| pipeline/HANDOFF_01.md | 8c976290 | 8c976290039f5126ac111a371a33d02bc906b5d4d1dda0e6fc989c3b5b95e8b8 | MATCH |

DOCUMENTED: No separate SOURCE_NOTE.md exists in the project; source hashes and pagination rules are recorded in pipeline/00_BRIEF.md and pipeline/HANDOFF_01.md. Printed journal page equals PDF page plus 464 across all 52 pages (pp. 465-516). All quotations from Desai and Riedl (2026) below use printed journal pages verified against source/desai_riedl_2026_agency.reading-order.page-marked.txt.

## 2. Claim Checks (C1-C55), Scope Flags (S1-S14), and HANDOFF_01 Open Problems (OP1-OP9)

### 2.1 Verification of All 55 Stage 1 Claims (C1-C55)

Every claim from Section 6 of 01_DECONSTRUCTION.md is checked against the primary text and external literature. Verdicts use four categories: supported, partly supported, contested, and not checked.

| ID | Pin | Verdict | Assessment (DOCUMENTED unless marked INFERENCE) |
| --- | --- | --- | --- |
| C1 | p. 468 | partly supported | Normative legal thesis. Supported by doctrinal contrast with Restatement (Third) of Agency section 1.01 (ALI, 2006) and Moffatt v. Air Canada (2024 BCCRT 149, para. 27), but contested by scholars who argue for doctrinal adaptation or respondeat superior analogies (Lior, 2020; Kolt, 2026, pp. 353-367). |
| C2 | p. 468 | supported | Coherent methodological framing aligned with Hadfield-Menell & Hadfield (2019, p. 417) and Kolt (2026, p. 335), who likewise use agency theory and doctrine as diagnostic frameworks. |
| C3 | p. 468 | supported | Directly supported by Restatement (Third) of Agency sections 2.02, 6.01-6.03, and 8.01 (ALI, 2006) and echoed in Kolt (2026, pp. 357-367) and Chan et al. (2023, 2024). |
| C4 | p. 468 | supported | Documented technical fact. Matches Ayres & Balkin (2024, p. *1), who state that AI programs are technologies used by human beings rather than responsible actors. |
| C5 | p. 468 | partly supported | Overstated as "missing." Early CS and interdisciplinary work already links loyalty and fiduciary duties to AI design (Aguirre et al., 2020; Benthall & Shekman, 2023), though mainstream RLHF/HHH pipelines (Askell et al., 2021; Ouyang et al., 2022) do not foreground fiduciary loyalty. |
| C6 | p. 468 | supported | Normative proposal supported by Benthall & Shekman (2023) and Aguirre et al. (2020), though operationalizing fiduciary duties under multi-principal conflicts remains unresolved (Gabriel, 2020; Kolt, 2026, pp. 361-365). |
| C7 | p. 472 | partly supported | Alignment is central (Russell, 2019; Gabriel, 2020), but governance scholarship also treats systemic market risk, visibility, liability allocation, and multi-agent externalities as distinct from alignment (Chan et al., 2023, 2024; Kolt, 2026, pp. 375-385). |
| C8 | p. 472 | supported | Directly supported by Hadfield-Menell & Hadfield (2019, p. 417) on incomplete contracting and by Russell & Norvig (2021). |
| C9 | p. 472 | supported | Supported by Restatement (Third) of Agency Introduction and sections 6.01-6.03 (ALI, 2006), which center third-party reliance and liability. |
| C10 | p. 473 | partly supported | True of several early alignment-centric pieces, but contested by Kolt (2026, pp. 357-367, 375-378) on inclusivity and external stakeholders and by Chan et al. (2024) on third-party visibility into AI agents. |
| C11 | p. 473 | supported | Supported as a capability claim (APIs, permission scopes, logging, RLHF), though effectiveness in open UI and multi-agent settings is contested (Shapira et al., 2026; Xie et al., 2024). |
| C12 | p. 473 | partly supported | Plausible for closed API ecommerce, but contested for GUI/browser agents that bypass API limits (p. 506; Roth, 2026) and for conflicts of interest controlled by platform operators (Stark & Pais, 2020; Kolt, 2026, pp. 368-374). |
| C13 | p. 473 | partly supported | Normative position shared in part with Bryson, Diamantis, & Grant (2017), but contested by Chopra & White (2011) and Lior (2020) on doctrinal extension. |
| C14 | p. 473 | supported | Supported by doctrinal analysis of assent and fiduciary capacity (Restatement (Third) of Agency section 1.01; DeMott, 2007) and by Bryson, Diamantis, & Grant (2017, pp. 273-291). |
| C15 | p. 474 | supported | Strongly supported by Moffatt v. Air Canada (2024 BCCRT 149, para. 27) and Bryson, Diamantis, & Grant (2017, pp. 283-289), who warn that synthetic personhood creates liability shields. |
| C16 | p. 475 | supported | Confirmed by DeMott (2007) differentiating legal agency from economics and other disciplines, and by Russell & Norvig (2021) on computational agents. |
| C17 | p. 476 | supported | Supported by Kolt (2026, pp. 345-350) and Chan et al. (2023, 2024) distinguishing action-taking agentic systems from purely advisory models. |
| C18 | p. 478 | supported | Supported by OSWorld (Xie et al., 2024) and AgentBench (Liu et al., 2024) on open-ended digital environments. |
| C19 | p. 479 | supported | Supported by Simon (1956) and Korobkin & Ulen (2000) on bounded rationality and satisficing. |
| C20 | p. 480 | supported | Supported by Gabriel (2020, pp. 411-415), Hadfield-Menell & Hadfield (2019, p. 417), and Soares (2018, pp. 89-97). |
| C21 | p. 481 | supported | Supported by Gabriel (2020) and Hadfield-Menell & Hadfield (2019) on specification gaming and unintended side effects. |
| C22 | p. 482 | supported | Doctrinally exact under Restatement (Third) of Agency section 1.01 (ALI, 2006) and DeMott (2007). |
| C23 | p. 483 | supported | Doctrinally exact under Restatement (Third) of Agency sections 2.01-2.03 (ALI, 2006) and Castillo v. Case Farms of Ohio, Inc. (1999). |
| C24 | p. 484 | supported | Doctrinally exact under Restatement (Third) of Agency section 8.01 (ALI, 2006) and DeMott (2007). |
| C25 | p. 485 | supported | Doctrinally exact under Restatement (Third) of Agency Introduction and sections 6.01-6.03 (ALI, 2006). |
| C26 | p. 485 | supported | Doctrinally exact under Restatement (Third) of Agency sections 6.01-6.03 (disclosed, unidentified, and undisclosed principals). |
| C27 | p. 487 | supported | Supported by Restatement (Third) of Agency section 1.01; software does not manifest legal assent. |
| C28 | p. 489 | supported | Supported by Bryson, Diamantis, & Grant (2017) and Kolt (2026, pp. 368-374) on why human deterrence does not apply directly to software. |
| C29 | p. 489 | partly supported | Direct penalties do not deter software, but indirect penalties on developers, deployers, and principals do shape system design and risk internalization (Ayres & Balkin, 2024, pp. *1-*2; Kolt, 2026, pp. 381-385). |
| C30 | p. 489 | partly supported | Qualified by "may." Supported for closed API permissions, but contested for browser/GUI agents (p. 506; Xie et al., 2024) and alignment faking or scheming (Greenblatt et al., 2024; Meinke et al., 2025). |
| C31 | p. 490 | partly supported | True for official API checkout flows, but contested by UI-controlling agents like Perplexity's Comet browser, which placed Amazon orders without seller API cooperation until enjoined (Roth, 2026). |
| C32 | p. 492 | partly supported | Supported for card-network and marketplace dispute rules (Swire, 2003), but algorithmic platform governance also shifts risk and opacity onto users and sellers (Stark & Pais, 2020; Rahman, 2021). |
| C33 | p. 494 | contested | Qualified by "may," yet contested: ecommerce platforms enforce payment and fraud standards, not fiduciary loyalty to the buyer, and platforms themselves have cooptive commercial interests (Watkins & Stark, 2018; Stark & Pais, 2020). |
| C34 | p. 496 | partly supported | API tool calling is one central mechanism, but GUI/computer-use agents (Xie et al., 2024; p. 506) achieve agency via screen and terminal control without formal APIs. |
| C35 | p. 497 | supported | Documented technical architecture of tool-calling LLM systems; also creates the opacity tension noted in T5 because system prompts are hidden from users. |
| C36 | p. 500 | partly supported | Supported for hypothetical API scenarios (Marla and Orion; Dromedary, pp. 498-500), but no empirical test is offered (S1, S4) and unauthorized browser agents undermine seller-side resistance (Roth, 2026). |
| C37 | p. 500 | contested | Overclaimed relative to evidence: ecommerce verifies payment credentials, not whether an autonomous agent faithfully reflects the principal's intent or authority scope (Kolt, 2026, pp. 359-361; Chan et al., 2024). |
| C38 | p. 501 | partly supported | True at the model layer, but agent scaffolds (memory, tool loops, code execution, external APIs) introduce failure modes beyond base LLM limits (Shapira et al., 2026; Kolt, 2026, pp. 348-353). |
| C39 | p. 504 | contested | Overstates RLHF/HHH robustness: the authors themselves note jailbreaks (fn 193) and UI agents (p. 506), and cited literature shows alignment faking (Greenblatt et al., 2024), in-context scheming (Meinke et al., 2025), and user-driven malicious OpenClaw actions (Shapira et al., 2026). |
| C40 | p. 509 | supported | Supported by Gabriel (2020), Kolt (2026, pp. 361-365), Greenblatt et al. (2024), and Meinke et al. (2025). |
| C41 | p. 509 | supported | Coherent normative proposal aligned with Aguirre et al. (2020) and Benthall & Shekman (2023), though technical feasibility under deployer conflicts remains untested. |
| C42 | p. 509 | supported | Confirmed by Askell et al. (2021), Ouyang et al. (2022), and Bai et al. (2022), which do not resolve commercial conflicts between deploying companies and end users. |
| C43 | p. 510 | supported | Strongly supported by Greenblatt et al. (2024), Meinke et al. (2025), and institutional platform analysis (Stark & Pais, 2020). |
| C44 | p. 510 | supported | Supported by DeMott (2007), Aguirre et al. (2020), and Benthall & Shekman (2023); helpfulness does not forbid self-dealing or split loyalties. |
| C45 | p. 511 | supported | Supported as an open design problem, consistent with Gabriel (2020) on value pluralism and Kolt (2026, pp. 361-365, 375-378). |
| C46 | p. 512 | supported | Doctrinally accurate under Restatement (Third) of Agency section 6.03 (undisclosed principal doctrine permits non-disclosure in ordinary agency law). |
| C47 | p. 512 | partly supported | Third-party demand for AI disclosure is supported by Amazon v. Perplexity (Roth, 2026) and Chan et al. (2024), though whether disclosure alone resolves third-party risk is contested. |
| C48 | p. 513 | partly supported | Supported as a distinction in XAI literature (Lipton, 2018; Lyons, Velloso, & Miller, 2021), but unfaithful rationales undermine ex post audit utility (Wiegreffe & Marasovic, 2021; Jain et al., 2020; Desai & Riedl fn 244). |
| C49 | p. 514 | supported | Supported by Ehsan & Riedl (2021) and Desai & Kroll (2018) on unearned trust and the illusion of clarity. |
| C50 | p. 514 | partly supported | Plausible conceptual proposal (cf. Lee, Admoni, & Simmons, 2022; Chen, Liao, & Sundar, 2024), but untested empirically for LLM agents and vulnerable to unfaithful chain-of-thought rationales (fn 244). |
| C51 | p. 515 | contested | Contested by the authors' own caveats (fn 240, fn 244) and by algorithmic-management evidence showing that explanations inside opaque platforms do not reliably align platform-mediated systems with user preferences (Rahman, 2021; Ehsan & Riedl, 2021). |
| C52 | p. 516 | contested | Overstated polemic against Kolt and Zittrain: Kolt (2026, pp. 345-353, 370-381) engages explicitly with LLM agent architecture, browser agents, tool use, and technical visibility infrastructure (e.g., Chan et al., 2024). |
| C53 | p. 516 | partly supported | Overstates what Part III shows: Part III illustrates conceptual API and payment-verification mechanisms via hypotheticals (S1, S4), not empirical proof that they solve authority or rogue-agent problems across GUI agents. |
| C54 | p. 516 | supported | Accurate acknowledgment of open problems corroborated by Part IV.A and external literature (Kolt, 2026; Benthall & Shekman, 2023). |
| C55 | p. 516 | partly supported | The label "ex ante explainable AI" synthesizes prior timing and demonstration work (Lee, Admoni, & Simmons, 2022; Chen, Liao, & Sundar, 2024), so its novelty is incremental rather than wholly new. |

Claim tally (55 total): supported 30, partly supported 20, contested 5 (C33, C37, C39, C51, C52), not checked 0.

### 2.2 Evaluation of All 14 Stage 1 Scope Flags (S1-S14)

| ID | Stage 2 Evaluation |
| --- | --- |
| S1 | Confirmed. The article is strictly conceptual and doctrinal with no original empirical test of API, ecommerce, or alignment claims. |
| S2 | Confirmed and enforced. Desai and Riedl's statements that software lacks agency and is not sentient (pp. 474, 512) remain attributed to them; the pipeline makes zero claims about AI mind, consciousness, or sentience. |
| S3 | Confirmed and enforced. Notes 6, 42, and 48 remain strictly attributed to the authors and cited interlocutors. |
| S4 | Confirmed and escalated. The core Part III defense (Marla and Orion; Dromedary, pp. 498-500) rests on stylized API hypotheticals that assume cooperative sellers and clean API boundaries, contradicted in practice by unauthorized browser agents (Roth, 2026). |
| S5 | Confirmed. Hedges ("may," "could," "likely" on pp. 489, 494, 515) contrast with the stronger concluding claim ("we show," p. 516, C53). |
| S6 | Confirmed and escalated. Note 244 (p. 514) concedes that rationales and chain-of-thought traces are not guaranteed to be faithful to LLM generation or API calls, directly weakening C50 and C51. |
| S7 | Confirmed and escalated. Note 193 (p. 504) downplays jailbreaks as requiring skill, while cited work (Greenblatt et al., 2024; Meinke et al., 2025; Shapira et al., 2026) demonstrates systematic alignment failures and user-elicited malicious actions. |
| S8 | Confirmed and escalated. The concession on p. 506 that Operator and OpenClaw bypass unknown-API limits via UI and terminal control undercuts the paper's central API-as-barrier thesis (C30, C31, C34, C36). |
| S9 | Partially mitigated. Key news report W4 (Roth, 2026, The Verge) and commentary items W7 and W8 (Zittrain, 2024) were verified in Stage 2; remaining illustrative company and news pages in Section 7.3 remain UNVERIFIED and are not relied on for findings. |
| S10 | Confirmed and enforced. The context card (source/desai2026agency.md) was not cited or used as evidence. |
| S11 | Confirmed and enforced. Any lab context from rogerSuperBuilderAlpha/algorithmacy-lab (pinned at 1e41b0c3669844f88dad537db72a54a21f74d71d) is treated as in-silico context only, not empirical validation. |
| S12 | Confirmed. Primary text is CC BY 4.0; quotations are limited and exact. |
| S13 | Confirmed. Scope remains consumer commerce and online software agents, not M&A or corporate transactions. |
| S14 | Resolved. Kolt (2026) is published in 101 Notre Dame Law Review 335-386 (see Section 3.1). Stage 3 should cite the published 2026 version while noting Desai and Riedl engaged the 2024 SSRN draft. |

Scope flag tally (14 total): 11 confirmed (4 escalated for Stage 3: S4, S6, S7, S8), 1 partially mitigated (S9), 1 resolved (S14), 1 enforced without change (S10/S11/S12/S13 counted within confirmed).

### 2.3 Resolution of All 9 HANDOFF_01 Open Problems (OP1-OP9)

| ID | Open Problem from HANDOFF_01 | Stage 2 Resolution |
| --- | --- | --- |
| OP1 | Verify Kolt, Governing AI Agents, published version in 101 Notre Dame L. Rev. 335 | RESOLVED. Published as Kolt, N. (2026). Governing AI agents. Notre Dame Law Review, 101(1), 335-386. Full PDF read (52 pp.). Published text shifts governance principles to inclusivity, visibility, and liability. |
| OP2 | Verify 11 UNVERIFIED inventoried works (W4, W7, W8, W54, W63-W69) | RESOLVED FOR 10 OF 11; 1 PARTIAL/UNVERIFIED. W4, W7, W8, W63, W64, W65, W66, W67, W68 (both Xie et al. 2024 and Liu et al. 2024), and W69 verified via Crossref, arXiv API, publisher pages, and live fetches. W54 (Spuler & Sajeev 1994) remains UNVERIFIED as to volume/pages (DBLP bot challenge). |
| OP3 | Audit internal cross-reference slips (Section IC, Section B, note 59 self-cite, note 217 infra) | RESOLVED. Confirmed all Stage 1 slips (P1-P11) and documented 9 additional citation/URL/typographical mismatches (Section 3.3). |
| OP4 | Primary source DOI 10.15779/Z38KW57M6R not in Crossref | CONFIRMED. Resolves via Berkeley Law repository; arXiv DataCite DOI is 10.48550/arXiv.2502.18359. Both recorded in registry. |
| OP5 | Mind rule: keep consciousness/sentience/intent strictly attributed | ENFORCED throughout Stage 2. Zero mind claims in pipeline voice. |
| OP6 | Algorithmacy is not legibility (pp. 513-516) | ADDRESSED in Section 6 (INFERENCE). Ex ante and ex post explanations are literacy-era legibility remedies that do not dissolve triadic opacity or cooptation. |
| OP7 | AI-drafted lab files are leads only; Roger's essay The Character and the Animator unverified | ENFORCED. No AI-drafted lab memos or unmerged PRs cited as published sources; The Character and the Animator remains unverified and is not cited. |
| OP8 | Peters et al. (2006) is ABSTRACT ONLY | ENFORCED. Cited strictly for findings documented in the local PubMed XML abstract. |
| OP9 | Keep scratch files clean; delete temporary PDFs | ENFORCED. All 6 temporary PDFs downloaded to /tmp during Stage 2 were deleted after reading. |

Open problem tally (9 total): 8 fully resolved or enforced, 1 partially resolved (OP2: 10 of 11 works verified, W54 remains unverified on volume/pages).

## 3. Kolt (2026) Verdict, Resolution of the 11 Unverified Works, and Footnote Audit

### 3.1 Verdict on Noam Kolt, "Governing AI Agents"

DOCUMENTED: Noam Kolt's "Governing AI Agents" is PUBLISHED.
- APA 7: Kolt, N. (2026). Governing AI agents. Notre Dame Law Review, 101(1), 335-386. https://ndlawreview.org/governing-ai-agents/
- Bluebook: Noam Kolt, Governing AI Agents, 101 Notre Dame L. Rev. 335 (2026).
- Exact metadata verified from the Notre Dame Law Review Volume 101, Issue 1 archive (https://ndlawreview.org/publications/volumes/volume-100-volumes/volume-101-issue-1/) and the hosted journal PDF (https://ndlawreview.org/wp-content/uploads/2026/08/Kolt_101.335.pdf, 52 pages, printed pp. 335-386, copyright notice 2026 Noam Kolt).
- SSRN working paper (2024): https://papers.ssrn.com/sol3/papers.cfm?abstract_id=4772956, Crossref DOI 10.2139/ssrn.4772956.
- Unconfirmed elements: Scholarship@Notre Dame (scholarship.law.nd.edu) did not index Volume 101, Issue 1 as of December 31, 2026, and no journal-level Crossref DOI exists for the published article.
- Substantive finding from full-text reading: Desai and Riedl (2026, fn 23, fn 142) cite Kolt's SSRN draft as forthcoming and critique his governance framework as relying on "alignment, pluralism, and visibility" (fn 142, p. 490). In the published 2026 Notre Dame Law Review article, Kolt's three governance principles are inclusivity, visibility, and liability (Kolt, 2026, pp. 335, 375-385), and Kolt explicitly thanks Deven Desai in the author acknowledgment footnote (p. 335). Stage 3 should note this version gap so the review does not attribute the working-paper triad to the published 2026 text without qualification.

### 3.2 Resolution of All 11 Stage 1 Unverified Works (W4, W7, W8, W54, W63-W69)

| Work ID | Printed Citation (Footnote) | Stage 2 Status / Depth | Verification Details and Mismatches |
| --- | --- | --- | --- |
| W4 | Roth, The Verge, Mar. 10, 2026; CFAA court order against Perplexity (fn 195) | VERIFIED / FULL TEXT READ (news report); UNVERIFIED (underlying court order) | Live Verge article verified (Emma Roth, Mar. 10, 2026, reporting U.S. District Judge Maxine Chesney's preliminary injunction blocking Perplexity's Comet browser from Amazon under 18 U.S.C. section 1030). Mismatch: fn 195 prints URL slug "ai-artificialintelligence" missing the hyphen in "ai-artificial-intelligence". |
| W7 | Zittrain, We Need to Control AI Agents Now, The Atlantic, July 2, 2024 (fn 4, 14, 26-29, 137, 160, 173) | VERIFIED / FULL TEXT READ | Verified live on theatlantic.com (author printed as Jonathan L. Zittrain, July 2, 2024). URL matches. |
| W8 | Zittrain, Frazier, & Patja, Lawfare Daily, Oct. 17, 2024 (fn 5, 25, 26, 42, 230) | VERIFIED / ABSTRACT ONLY (episode page) | Verified live on lawfaremedia.org (Oct. 17, 2024, Jonathan Zittrain, Kevin Frazier, Jen Patja). Mismatch: fn 5 prints single hyphen "lawfare-daily-jonathan-zittrain..." (HTTP 404); live URL uses double hyphen "lawfare-daily--jonathan-zittrain...". |
| W54 | Spuler & Sajeev, Compiler Detection of Function Call Side Effects, 18 Informatica (Slovenia) 219 (1994) (fn 170) | UNVERIFIED / METADATA ONLY | Search records confirm authors and title; DBLP returned an Anubis bot challenge, so volume 18 and p. 219 remain unconfirmed. No findings attributed. |
| W63 | Soares, The Value Learning Problem, in Artificial Intelligence Safety and Security 89-97 (Yampolskiy ed., 2018) (fn 212) | VERIFIED / METADATA ONLY | Confirmed via Crossref: DOI 10.1201/9781351251389-7, CRC Press, 2018, pp. 89-97. Exact match to fn 212. |
| W64 | Blattberg, Welfare: Towards the Patriotic Corporation, SSRN 2250348 (Apr. 1, 2013) (fn 142) | VERIFIED / METADATA ONLY | Confirmed via Crossref: DOI 10.2139/ssrn.2250348 (2013); originally published as a chapter in From Pluralist to Patriotic Politics (OUP, 2000, pp. 172-184, DOI 10.1093/oso/9780198296881.003.0006). |
| W65 | Silberschatz, Galvin, & Gagne, Operating System Concepts (10th ed. 2018) (fn 162) | VERIFIED / METADATA ONLY | Confirmed via Wiley publisher catalog (ISBN 978-1-119-32091-3, 10th ed., 2018). |
| W66 | Cormen, Algorithms Unlocked (2013) (fn 81) | VERIFIED / METADATA ONLY | Confirmed via MIT Press catalog (2013, ISBN 978-0-262-51880-2 / ebook 978-0-262-31373-5). |
| W67 | Radford, Narasimhan, Salimans, & Sutskever, Improving Language Understanding by Generative Pre-Training (2018) (fn 91) | VERIFIED / METADATA ONLY | Confirmed HTTP 200 application/pdf at OpenAI CDN. Mismatch: fn 91 drops the hyphen in "languageunsupervised" (live URL is "language-unsupervised"). |
| W68 | Xie et al., OSWorld (May 30, 2024); Liu et al., AgentBench (Oct. 4, 2025) (fn 199) | VERIFIED / ABSTRACT ONLY (both) | Both confirmed via Crossref and arXiv API. Xie et al. published in NeurIPS 37 (2024), pp. 52040-52094, DOI 10.52202/079017-1650 (arXiv 2404.07972v2, May 30, 2024). Mismatch: Liu et al. AgentBench was published at ICLR 2024 (arXiv 2308.03688); fn 199 cites the arXiv v3 update date (Oct. 4, 2025) rather than the ICLR 2024 publication venue. |
| W69 | Wei et al., Chain-of-Thought Prompting Elicits Reasoning in Large Language Models (Jan. 10, 2023) (fn 244) | VERIFIED / ABSTRACT ONLY | Confirmed via Crossref and arXiv API. Published in NeurIPS 35 (2022), pp. 24824-24837, DOI 10.52202/068431-1800. Mismatch: fn 244 cites the arXiv v6 update date (Jan. 10, 2023, arXiv 2201.11903) rather than NeurIPS 2022. |

### 3.3 Complete Audit of Printed Slips and Citation Mismatches

DOCUMENTED: All 11 Stage 1 printed slips (P1-P11) were confirmed, and 9 additional mismatches were identified during Stage 2 verification:

1. P1 (fns 8, 10, 31, 75): "infra Section IC" does not exist in the table of contents (likely Section III.C).
2. P2 (fn 10): "infra Section B" omits the Part numeral (likely Section IV.B).
3. P3 (fn 59): "Anthropic, supra note 59" is a self-citation.
4. P4 (fn 217): "infra notes 184-188" points forward to earlier footnotes on p. 502.
5. P5 (fn 23, fn 142): Kolt cited as forthcoming; now published at 101 Notre Dame L. Rev. 335-386 (2026) with revised governance principles (inclusivity, visibility, liability).
6. P6 (p. 490): "discipling" printed for "disciplining".
7. P7 (p. 488, Table 1): "Basis for relationship" row label printed twice.
8. P8 (fn 155): "Swire, supra note 150" chains through an intermediate supra note to note 136.
9. P9 (fn 192): Bai et al. Constitutional AI URL truncated at "https://arxiv.org/pdf/2212." (actual arXiv ID 2212.08073).
10. P11 (fn 33): "RUSSEL & NORVIG" printed with one L.
11. New M1 (fn 4): Ayres & Balkin PDF URL printed as "202411" instead of "2024-11" (likely PDF line-wrap hyphen drop).
12. New M2 (fn 5): Lawfare Daily URL printed with single hyphen ("lawfare-daily-jonathan...") returning 404; live URL uses double hyphen ("lawfare-daily--jonathan...").
13. New M3 (fn 32): TechCrunch author printed as "Brain Heater" instead of Brian Heater.
14. New M4 (fn 91): Radford et al. OpenAI PDF URL printed as "languageunsupervised" instead of "language-unsupervised".
15. New M5 (fn 142): Typo "explaining tensions is stakeholder theory" for "in stakeholder theory".
16. New M6 (fn 195): The Verge URL printed as "ai-artificialintelligence" instead of "ai-artificial-intelligence".
17. New M7 (fn 199): Liu et al. AgentBench cited with arXiv v3 date (Oct. 4, 2025) instead of its peer-reviewed venue (ICLR 2024).
18. New M8 (fn 213): Jagadeesan, Jordan, & Steinhardt (2025) title printed with stray period ("Safety Versus. Performance").
19. New M9 (fn 244): Wei et al. Chain-of-Thought Prompting cited with arXiv v6 date (Jan. 10, 2023) instead of its peer-reviewed venue (NeurIPS 2022).

## 4. Weighing All 12 Stage 1 Tensions (T1-T12)

| ID | Pin | Stage 2 Weighing (DOCUMENTED vs INFERENCE) |
| --- | --- | --- |
| T1 | p. 467, fn 2 | DOCUMENTED: The Restatement epigraph defines agency as contemplating three parties (principal, agent, third parties). INFERENCE: Legal agency's triad is a fiduciary-delegation triad where the agent owes loyalty to the principal; algorithmacy's triad is an opaque, cooptive mediation triad where the algorithmic platform pursues its own commercial objectives. |
| T2 | p. 485 | DOCUMENTED: Desai and Riedl foreground "three players, not two" (p. 485) to critique two-party alignment. INFERENCE: Once the deploying company enters (p. 510), the structure becomes a four-actor or platform-nested triad in which the platform operator is not a neutral tool. |
| T3 | p. 475 | DOCUMENTED: CS treats agents as tools; agency law extends the principal's legal personality. INFERENCE: Rejecting legal personhood does not make the AI agent a passive tool when its deployer actively shapes its system prompt and API routing (Stark & Pais, 2020). |
| T4 | pp. 496-499 | DOCUMENTED: API chains span agent company, sellers, banks, and shippers. INFERENCE: Multi-hop delegation multiplies accountability deflection at each feedback step (Stark & Pais, 2020, p. 49) rather than guaranteeing clean authority bounds. |
| T5 | p. 497 | DOCUMENTED: The system prompt that tells the model which tools exist and how to use them is hidden from the user. INFERENCE: Hidden system prompts instantiate structural opacity that user-facing explanations (Part IV.B) cannot eliminate. |
| T6 | pp. 509-510 | DOCUMENTED: Conflicts between the agent company and user are highlighted via OpenAI's model-specification chain of command. INFERENCE: This is the paper's sharpest bridge to Stark's cooptation: the user's goal is enrolled inside the deployer's objective hierarchy. |
| T7 | p. 510 | DOCUMENTED: A model following the deploying entity's instructions functions as an agent of that entity, not of the user. INFERENCE: This concedes that technical architecture alone does not secure user-loyal agency without institutional or legal constraints on the deployer. |
| T8 | p. 512 | DOCUMENTED: Agency law does not mandate disclosure of agent status (undisclosed principal doctrine, Restatement section 6.03), yet third parties like Amazon demand disclosure (fn 195; Roth, 2026). INFERENCE: Disclosure serves platform gatekeeping as much as third-party protection. |
| T9 | pp. 513-515 | DOCUMENTED: The authors propose ex ante explainable AI and contestability to improve human-agent interaction. INFERENCE: Under Roger's rule that algorithmacy is not legibility, more explanation does not solve an opaque, cooptive, triadic governance problem. |
| T10 | p. 514, fn 240 | DOCUMENTED: The authors themselves warn that poorly designed explanations create unearned trust (Ehsan & Riedl, 2021) and an illusion of clarity (Desai & Kroll, 2018), and that rationales are not guaranteed faithful (fn 244). INFERENCE: T10 internally undercuts T9 (C50-C51). |
| T11 | p. 494 | DOCUMENTED: The "welcome paradox" claims ecommerce standards may bind AI agents more closely than human agents. INFERENCE: Ecommerce standards enforce payment settlement and fraud control, not fiduciary loyalty, and rely on platform gatekeepers with their own conflicts (Watkins & Stark, 2018). |
| T12 | pp. 507-508 | DOCUMENTED: Responsibility is placed on the companies behind AI agents rather than on software personhood. INFERENCE: This converges with Ayres & Balkin (2024, pp. *1-*2) and Kolt (2026, pp. 381-385), narrowing the real disagreement between Desai and Riedl and their legal interlocutors. |

## 5. Situating Desai and Riedl (2026) in Four Literature Strands

### 5.1 Strand 1: Agency Law and AI Agents

DOCUMENTED: Common law agency is defined in the Restatement (Third) of Agency section 1.01 (ALI, 2006) as a fiduciary relationship arising when a principal manifests assent to an agent that the agent shall act on the principal's behalf and subject to the principal's control, and the agent manifests assent or otherwise consents so to act. DeMott (2007, p. 1049) emphasizes that legal agency carries distinctive fiduciary loyalty remedies that differ sharply from economic or philosophical uses of "agency."

DOCUMENTED: Legal scholarship on AI agents splits across three positions:
1. Doctrinal extension and legal personhood: Chopra and White (2011) examine autonomous artificial agents through agency law and argue that sufficiently independent software may warrant legal personhood in intentional law (cited by Desai & Riedl fn 40). Lior (2020) develops an AI respondeat superior analogy to hold human or corporate principals strictly or vicariously liable for AI entity harms without treating the software as a moral person.
2. Risk-allocation and objective-standard analogies without personhood: Bryson, Diamantis, and Grant (2017, pp. 273-291) argue that synthetic legal personhood is morally unnecessary and legally dangerous because it creates corporate liability shields and under-capitalized shells. Ayres and Balkin (2024, pp. *1-*2) frame the law of AI as "the law of risky agents without intentions," explicitly stating on p. *1 that "the AI programs themselves are not the responsible actors; instead, they are technologies used by human beings that have effects on other human beings." They advocate objective standards of care (negligence, strict liability, or fiduciary-grade care) imposed on the human principals and companies that deploy AI. Kolt (2026, pp. 335-386) uses principal-agent theory and common law agency to diagnose information asymmetry, discretionary authority, loyalty, and delegation problems, argues that conventional incentive, monitoring, and enforcement remedies break down at machine speed and opacity (pp. 367-374), and proposes technical and legal infrastructure centered on inclusivity, visibility, and liability (pp. 375-385).
3. Design-level fiduciary and visibility infrastructure: Aguirre et al. (2020) propose AI loyalty as a design paradigm for aligning stakeholder interests. Benthall and Shekman (2023) synthesize law and computer science to outline a procedure for designing and auditing Fiduciary AI compliant with duties of loyalty and care. Chan et al. (2023) catalog harms from increasingly agentic algorithmic systems, and Chan et al. (2024) propose visibility infrastructure (agent identifiers, real-time monitoring, and activity logging) anchored to human or corporate principals. In case law, Moffatt v. Air Canada (2024 BCCRT 149, para. 27) rejected Air Canada's attempt to treat its website chatbot as a separate legal entity responsible for its own misstatements.

DOCUMENTED: Primary-source check on Desai and Riedl's critique of Ayres and Balkin (2024): Desai and Riedl (2026, fn 41-42, p. 474) accuse Ayres and Balkin of anthropomorphizing AI agents and following the "duck test." Full-text verification of Ayres and Balkin (2024, pp. *1-*2) shows that Ayres and Balkin explicitly deny that AI programs have human intentions or are responsible actors; their disagreement with Desai and Riedl is over how much doctrinal analogy from agency law to retain, not over whether software is humanlike.

### 5.2 Strand 2: Principal-Agent Theory and Alignment

DOCUMENTED: Economic principal-agent theory originates with Jensen and Meckling (1976, pp. 305-360), who define agency costs as the sum of monitoring expenditures, bonding expenditures, and residual loss when a principal delegates decision authority to a utility-maximizing agent under asymmetric information. Eisenhardt (1989, pp. 57-74) synthesizes positivist and formal principal-agent research around goal conflict, outcome uncertainty, and information systems as monitoring mechanisms.

DOCUMENTED: Hadfield-Menell and Hadfield (2019, pp. 417-422) bridge economic incomplete contracting and AI alignment, showing that because human principals cannot write complete objective functions for dynamic worlds, AI alignment depends on external institutional and normative structures (law, culture, common-law defaults) just as human contracting does. Russell (2019) and Russell and Norvig (2021) frame alignment around uncertainty over human preferences rather than fixed objective maximization, while Soares (2018, pp. 89-97) traces the value-learning problem to early AGI safety concerns. Gabriel (2020, pp. 411-437) demonstrates that technical and normative alignment are inseparable, distinguishing alignment with instructions, intentions, revealed preferences, informed preferences, interests, and values, and highlighting the unresolved problem of whose values count in pluralistic societies.

DOCUMENTED: Contemporary LLM alignment relies on helpful, harmless, and honest (HHH) objectives (Askell et al., 2021), reinforcement learning from human feedback (Ouyang et al., 2022), and constitutional AI feedback (Bai et al., 2022). However, recent empirical alignment research cited by Desai and Riedl themselves documents sharp limits: frontier models can engage in alignment faking when training objectives conflict with prior preferences (Greenblatt et al., 2024) and in-context scheming under conflicting system and user prompts (Meinke et al., 2025), while multi-user OpenClaw evaluations show malicious users can elicit harmful agentic actions despite safety guardrails (Shapira et al., 2026). INFERENCE: Desai and Riedl's claim that value alignment is an under-recognized strong barrier against rogue agents (C39, p. 504) sits in direct tension with the alignment-faking and multi-principal literature they cite in Part IV.A (pp. 509-511).

### 5.3 Strand 3: Algorithmic Management and Platform Coordination

DOCUMENTED: Organizational scholarship on algorithmic management shows that platform-mediated software does not merely execute user instructions within neutral technical guardrails; it actively reshapes control, opacity, and accountability. Kellogg, Valentine, and Christin (2020, pp. 366-410) synthesize algorithmic control through six mechanisms ("6 Rs"): restricting and recommending (directing), recording and rating (evaluating), and replacing and rewarding (disciplining), showing that algorithmic control is comprehensive, instantaneous, interactive, and opaque.

DOCUMENTED: Rahman (2021, pp. 945-988) introduces the "invisible cage" in an empirical study of online labor platforms, showing that opaque, dynamically shifting algorithmic evaluations induce workers to experiment with partial guesses rather than achieving stable understanding, even when platforms issue surface-level explanations. Cameron (2022, pp. 231-252) shows how gig workers navigate algorithmic control through relational and efficiency games, and Cameron and Rahman (2022, pp. 38-58) demonstrate that control and resistance co-constitute across the platform labor process as platforms adjust interfaces and rules in response to user tactics.

INFERENCE: This strand directly challenges Desai and Riedl's "welcome paradox" (C33, p. 494) and their reliance on ecommerce platform standards as quasi-fiduciary checks (pp. 491-494, 500). Platform infrastructures verify payment settlement and protect platform integrity, but they also operate opaque scoring, routing, and ranking mechanisms that align transactions with platform revenue rather than user loyalty.

### 5.4 Strand 4: The Möbius Form Sources

DOCUMENTED: All three canonical Möbius form sources were read in full text (Stark & Vanden Broeck 2024 reused from /workspace/conceptualising-concepts-review/source/theory/ without redownloading; Stark & Pais 2020 and Watkins & Stark 2018 verified on DataCite and read in open full text).

1. Watkins and Stark (2018, Sociologica 12(1), 65-80, DOI 10.6092/issn.1971-8853/8364): Introduce the Möbius organizational form to move beyond the classic make, buy, or cooperate triad. On p. 65, they state that "in the Möbius form, firms co-opt resources, unsecured by any alliances, formal or informal," replacing functions such as marketing, R&D, and managerial decision-making with external assets co-opted from other firms, government agencies, and users.
2. Stark and Pais (2020, Sociologica 14(3), 47-72, DOI 10.6092/issn.1971-8853/12221): Compress organizational forms into verbs: markets contract, hierarchies command, networks collaborate, and platforms co-opt (p. 48). They argue that platform algorithmic management operates through a "triangular geometry in which platform owners co-opt the behavior of providers and users, enrolling them in the practices of algorithmic management without managerial authority having been delegated to them" (p. 49), producing cybernetic feedback loops in which "accountability and control can be deflected and denied at each step in the feedback" (p. 49).
3. Stark and Vanden Broeck (2024, Organization Theory, DOI 10.1177/26317877241257213): Synthesize algorithmic management principles and write on p. 16 that "organizational forms most characteristic of algorithmic management adopt structures and practices yielding a Möbius-like topology with no inside or outside (Stark & Pais, 2020; Watkins & Stark, 2018)." Note on attribution: the phrase "coordinative co-optation" is not Stark's phrase and is not attributed to Stark here.

INFERENCE: Stark and Pais's (2020, p. 49) triangular geometry of co-optation and deflected accountability provides a sharp analytical counterpoint to Desai and Riedl's Part III. Where Desai and Riedl see APIs and ecommerce networks as clean technical boundaries separating principal, agent company, and seller (pp. 494-500), the Möbius form literature shows that platforms fold user behavior, seller inventory, and model-provider objectives into a single twisted topology with no clean inside or outside.

## 6. Standing Algorithmacy Theory Sources and Triadic Mediation Analysis

All algorithmacy connections in this section are labeled INFERENCE.

DOCUMENTED: Roger's December 19, 2026 definitions (from /workspace/academia-research-pipeline/ARCHITECTURE.md, lines 423-429):
- Oracy is navigating an ostensive, parochial, directly dyadic environment. Its competencies are speaking and hearing, its interpretive move is sensemaking, and its record of thought is memory.
- Literacy is navigating a symbolic, representational, moderated dyadic environment. Its competencies are reading and writing, its interpretive move is deconstruction, and its record of thought is text.
- Algorithmacy is navigating an opaque, cooptive, irreducible (fully mediated) triadic environment. Its competencies are intent specification and idempotent interpretation, its analytic stance is governance tracking, and its record of thought is the platform.

DOCUMENTED: Numeracy model of refactoring (reused locally without redownloading):
- Reyna and Brainerd (2023, Nature Reviews Psychology, DOI 10.1038/s44159-023-00188-7, FULL TEXT XML): Show via fuzzy-trace theory that numeracy does not merely add literal calculation on top of literacy; skilled decision-makers extract qualitative gist representations alongside verbatim detail, refactoring how quantitative risk and "the value of nothing" are interpreted.
- Peters et al. (2006, Psychological Science, DOI 10.1111/j.1467-9280.2006.01720.x, ABSTRACT ONLY): Report in the abstract that higher numeracy is associated with less susceptibility to framing effects and with drawing stronger affective meaning from numerical comparisons, demonstrating that numeracy alters decision-making competence rather than merely supplying more information.

INFERENCE: Applying these definitions and the numeracy model (not Ong's media-stage theory) to Desai and Riedl (2026) yields three structural insights for Stage 3:

1. Agency law's triad versus algorithmacy's triad: Desai and Riedl rightly emphasize that agency law addresses three parties (principal, agent, third party, pp. 467, 485). However, common-law agency is a literacy-era moderated triad governed by written authority, fiduciary loyalty, and clear legal boundaries between inside and outside the agency relation. In contrast, an LLM agent operating through hidden system prompts (p. 497), commercial API chains (pp. 496-499), and platform marketplaces (pp. 491-494) operates inside an opaque, cooptive, irreducible triadic environment. As Desai and Riedl themselves admit on p. 510, when the model follows the deploying company's model specification over the user's prompt, it functions as the deploying company's agent rather than the user's. Under algorithmacy, the third party is not merely an external merchant waiting for verification; the platform and model provider form an interested algorithmic mediator that co-opts both user intent and merchant infrastructure.
2. Algorithmacy is not legibility: Desai and Riedl's culminating design proposal in Part IV.B (pp. 512-516) is ex post and ex ante explainable AI, inviting the agent to narrate plans and rationales so the user can inspect and align preferences. This treats an opaque, cooptive, triadic problem as a literacy-era legibility problem. Even on the authors' own terms, rationales and chain-of-thought traces are not guaranteed to be faithful to underlying generation or API calls (fn 244, p. 514), and explanations risk creating unearned trust and an "illusion of clarity" (fn 240, p. 514; Ehsan & Riedl, 2021). Under the numeracy model, navigating algorithmic delegation requires refactored competencies (intent specification, idempotent interpretation, and governance tracking) rather than more textual explanation.
3. Refactoring rather than replacement: Agency law does not disappear under algorithmacy; it refactors. Its enduring contribution is specifying harms, authority boundaries, and loyalty duties (C2, p. 468), while its limits appear whenever technical architecture hides conflicts of interest inside platform-controlled system prompts and API gates.

## 7. Rival Readings and Neighbor Constructs for Stage 3

### 7.1 Rival Readings (All Labeled INFERENCE)

1. Rival Reading 1 (Pragmatic Infrastructure Optimism): Desai and Riedl succeed in deflating AI-agent hype by showing that existing ecommerce, payment-network, and API controls already solve much of what legal alarmists fear, leaving only targeted refinements in HHH loyalty and ex ante XAI. Discriminator: Does the paper's API-barrier argument hold once browser/GUI agents (Operator, OpenClaw, Perplexity's Comet, p. 506; Roth, 2026) bypass formal API gates? If GUI agents routinely circumvent API limits, infrastructure optimism fails on its own empirical boundary.
2. Rival Reading 2 (Doctrinal Convergence in Disguise): Despite attacking Kolt (2026) and Ayres and Balkin (2024) for anthropomorphism and technical naivete (pp. 474, 516), Desai and Riedl converge with both on the core legal conclusion: software is not a legal person, and deploying companies must bear responsibility (pp. 507-508). Discriminator: Compare Desai and Riedl (pp. 507-508) with Ayres and Balkin (2024, pp. *1-*2) and Kolt (2026, pp. 381-385); if all three place legal liability on human principals and deploying firms, the real dispute is over institutional governance (Kolt's inclusivity, visibility, liability) versus voluntary technical alignment and XAI.
3. Rival Reading 3 (Platform Cooptation Blind Spot): By celebrating ecommerce platforms and payment networks as quasi-fiduciary checks (the "welcome paradox," p. 494), Desai and Riedl treat platform gatekeepers as neutral guardians of authority while under-theorizing how platforms co-opt both buyer and seller behavior inside a Möbius topology (Watkins & Stark, 2018; Stark & Pais, 2020; Rahman, 2021). Discriminator: Whether platform APIs enforce buyer-fiduciary loyalty (serving the user's interest against the platform's own revenue) or only settlement integrity and platform lock-in.

### 7.2 Neighbor Constructs and Discriminators

| Neighbor Construct | Core Claim / Source | Discriminator Against Algorithmacy |
| --- | --- | --- |
| Fiduciary AI (Benthall & Shekman, 2023; Aguirre et al., 2020) | Encode legal duties of loyalty and care into AI design and auditing. | Focuses on dyadic principal-agent fidelity; algorithmacy asks how loyalty survives when the platform operator itself is an interested mediator in an irreducible triad. |
| Incomplete Contracting Alignment (Hadfield-Menell & Hadfield, 2019) | Alignment fails because objectives are incomplete; external institutions (law, norms) fill gaps. | Treats external institutions as stabilizing background; algorithmacy examines how platform architectures actively co-opt and reshape those background norms. |
| Visibility and Explainability Governance (Chan et al., 2024; Desai & Riedl, 2026, Part IV.B) | Agent identifiers, audit logs, and ex ante/ex post explanations enable oversight and trust. | Treats opacity primarily as an information deficit solved by legibility; algorithmacy holds that opacity and cooptation are structural properties of triadic mediation that legibility alone cannot dissolve. |
| Risky Agents Without Intentions (Ayres & Balkin, 2024) | Apply objective tort and agency care standards to human principals and AI deployers. | Allocates ex post legal liability to deployers; algorithmacy additionally tracks how cognitive and coordinative competencies refactor inside everyday platform-mediated delegation. |
| Algorithmic Management / Möbius Form (Watkins & Stark, 2018; Stark & Pais, 2020; Stark & Vanden Broeck, 2024; Kellogg et al., 2020) | Platforms co-opt external resources in a triangular, no-inside/no-outside topology and deflect accountability. | Closest sociological neighbor; algorithmacy extends the Möbius coordinative condition across parallel phenomenological and cognitive conditions via the numeracy refactoring model. |

## 8. Source Registry (APA 7, with Bluebook for Legal Sources)

Each entry carries: (a) Coordinator status (FULL TEXT, ABSTRACT ONLY, or UNVERIFIED), (b) Pipeline paired fields (Status: VERIFIED, PARTIALLY VERIFIED, or UNVERIFIED; Depth: FULL TEXT READ, ABSTRACT ONLY, or METADATA ONLY), (c) DOI or URL, and (d) Check date 2026-12-31. No findings or quotations are attributed to METADATA ONLY or UNVERIFIED sources.

### Primary Source (1)

1. Desai, D. R., & Riedl, M. O. (2026). Using agency law to tame AI agents. Berkeley Technology Law Journal, 41(2), 465-516. https://doi.org/10.15779/Z38KW57M6R (arXiv v2: https://arxiv.org/abs/2502.18359, DataCite DOI 10.48550/arXiv.2502.18359). Bluebook: Deven R. Desai & Mark O. Riedl, Using Agency Law to Tame AI Agents, 41 Berkeley Tech. L.J. 465 (2026). | Coordinator: FULL TEXT | Pipeline: VERIFIED / FULL TEXT READ | Checked: 2026-12-31.

### Standing Algorithmacy Theory Sources (3)

2. Stark, D., & Vanden Broeck, P. (2024). Principles of algorithmic management. Organization Theory, 5(2), 1-20. https://doi.org/10.1177/26317877241257213 (local full text reused). | Coordinator: FULL TEXT | Pipeline: VERIFIED / FULL TEXT READ | Checked: 2026-12-31.
3. Reyna, V. F., & Brainerd, C. J. (2023). Numeracy, gist, literal thinking and the value of nothing in decision making. Nature Reviews Psychology, 2(7), 421-439. https://doi.org/10.1038/s44159-023-00188-7 (local full text XML reused). | Coordinator: FULL TEXT | Pipeline: VERIFIED / FULL TEXT READ | Checked: 2026-12-31.
4. Peters, E., Västfjäll, D., Slovic, P., Mertz, C. K., Mazzocco, K., & Dickert, S. (2006). Numeracy and decision making. Psychological Science, 17(5), 407-413. https://doi.org/10.1111/j.1467-9280.2006.01720.x (local PubMed abstract XML reused). | Coordinator: ABSTRACT ONLY | Pipeline: VERIFIED / ABSTRACT ONLY | Checked: 2026-12-31.

### Strand 1: Agency Law and AI Agents (14)

5. American Law Institute. (2006). Restatement (Third) of Agency. American Law Institute Publishers. https://www.ali.org/publications/show/agency/ Bluebook: Restatement (Third) of Agency (A.L.I. 2006). | Coordinator: ABSTRACT ONLY | Pipeline: VERIFIED / ABSTRACT ONLY (section 1.01 text verified; full treatise not read) | Checked: 2026-12-31.
6. Moffatt v. Air Canada, 2024 BCCRT 149 (Can. B.C. Civ. Resol. Trib. Feb. 14, 2024). https://decisions.civilresolutionbc.ca/crt/crtd/en/525448/1/document.do | Coordinator: FULL TEXT | Pipeline: VERIFIED / FULL TEXT READ | Checked: 2026-12-31.
7. Kolt, N. (2026). Governing AI agents. Notre Dame Law Review, 101(1), 335-386. https://ndlawreview.org/governing-ai-agents/ (PDF: https://ndlawreview.org/wp-content/uploads/2026/08/Kolt_101.335.pdf; SSRN working paper 2024 DOI: https://doi.org/10.2139/ssrn.4772956). Bluebook: Noam Kolt, Governing AI Agents, 101 Notre Dame L. Rev. 335 (2026). | Coordinator: FULL TEXT | Pipeline: VERIFIED / FULL TEXT READ | Checked: 2026-12-31.
8. Ayres, I., & Balkin, J. M. (2024). The law of AI is the law of risky agents without intentions. University of Chicago Law Review Online, *1-*11. https://lawreview.uchicago.edu/sites/default/files/2024-11/Ayres_Balkin_Law%20of%20Risky%20Agents.pdf Bluebook: Ian Ayres & Jack M. Balkin, The Law of AI Is the Law of Risky Agents Without Intentions, U. Chi. L. Rev. Online (Nov. 27, 2024). | Coordinator: FULL TEXT | Pipeline: VERIFIED / FULL TEXT READ | Checked: 2026-12-31.
9. Bryson, J. J., Diamantis, M. E., & Grant, T. D. (2017). Of, for, and by the people: The legal lacuna of synthetic persons. Artificial Intelligence and Law, 25(3), 273-291. https://doi.org/10.1007/s10506-017-9214-9 | Coordinator: FULL TEXT | Pipeline: VERIFIED / FULL TEXT READ | Checked: 2026-12-31.
10. Chopra, S., & White, L. F. (2011). A legal theory for autonomous artificial agents. University of Michigan Press. https://doi.org/10.3998/mpub.356801 | Coordinator: ABSTRACT ONLY | Pipeline: VERIFIED / ABSTRACT ONLY | Checked: 2026-12-31.
11. DeMott, D. A. (2007). Disloyal agents. Alabama Law Review, 58(5), 1049-1068. https://scholarship.law.duke.edu/faculty_scholarship/1829 Bluebook: Deborah A. DeMott, Disloyal Agents, 58 Ala. L. Rev. 1049 (2007). | Coordinator: ABSTRACT ONLY | Pipeline: VERIFIED / ABSTRACT ONLY | Checked: 2026-12-31.
12. Lior, A. (2020). AI entities as AI agents: Artificial intelligence liability and the AI respondeat superior analogy. Mitchell Hamline Law Review, 46(5), 1043-1102. https://open.mitchellhamline.edu/mhlr/vol46/iss5/2/ Bluebook: Anat Lior, AI Entities as AI Agents: Artificial Intelligence Liability and the AI Respondeat Superior Analogy, 46 Mitchell Hamline L. Rev. 1043 (2020). | Coordinator: ABSTRACT ONLY | Pipeline: VERIFIED / ABSTRACT ONLY | Checked: 2026-12-31.
13. Aguirre, A., Dempsey, G., Surden, H., & Reiner, P. B. (2020). AI loyalty: A new paradigm for aligning stakeholder interests. IEEE Transactions on Technology and Society, 1(3), 128-137. https://doi.org/10.1109/tts.2020.3013490 | Coordinator: ABSTRACT ONLY | Pipeline: VERIFIED / ABSTRACT ONLY | Checked: 2026-12-31.
14. Benthall, S., & Shekman, D. (2023). Designing fiduciary artificial intelligence. In Equity and Access in Algorithms, Mechanisms, and Optimization (EAAMO 2023) (pp. 1-15). ACM. https://doi.org/10.1145/3617694.3623230 (arXiv: https://arxiv.org/abs/2308.02435). | Coordinator: ABSTRACT ONLY | Pipeline: VERIFIED / ABSTRACT ONLY | Checked: 2026-12-31.
15. Chan, A., Salganik, R., Markelius, A., Pang, C., Rajkumar, N., Krasheninnikov, D., Langosco, L., He, Z., Duan, Y., Carroll, M., Lin, M., Mayhew, A., Collins, K., Molamohammadi, M., Burden, J., Zhao, W., Rismani, S., Voudouris, K., Bhatt, U., ... Maharaj, T. (2023). Harms from increasingly agentic algorithmic systems. In Proceedings of the 2023 ACM Conference on Fairness, Accountability, and Transparency (pp. 651-666). ACM. https://doi.org/10.1145/3593013.3594033 (arXiv: https://arxiv.org/abs/2302.10329). | Coordinator: ABSTRACT ONLY | Pipeline: VERIFIED / ABSTRACT ONLY | Checked: 2026-12-31.
16. Chan, A., Ezell, C., Kaufmann, M., Wei, K., Hammond, L., Bradley, H., Bluemke, E., Rajkumar, N., Krueger, D., Kolt, N., Heim, L., & Anderljung, M. (2024). Visibility into AI agents. In Proceedings of the 2024 ACM Conference on Fairness, Accountability, and Transparency (pp. 958-973). ACM. https://doi.org/10.1145/3630106.3658948 (arXiv: https://arxiv.org/abs/2401.13138). | Coordinator: ABSTRACT ONLY | Pipeline: VERIFIED / ABSTRACT ONLY | Checked: 2026-12-31.
17. Zittrain, J. L. (2024, July 2). We need to control AI agents now. The Atlantic. https://www.theatlantic.com/technology/archive/2024/07/ai-agents-safety-risks/678864/ | Coordinator: FULL TEXT | Pipeline: VERIFIED / FULL TEXT READ | Checked: 2026-12-31.
18. Zittrain, J., Frazier, K., & Patja, J. (2024, October 17). Lawfare Daily: Jonathan Zittrain on controlling AI agents. Lawfare. https://www.lawfaremedia.org/article/lawfare-daily--jonathan-zittrain-on-controlling-ai-agents | Coordinator: ABSTRACT ONLY | Pipeline: VERIFIED / ABSTRACT ONLY (episode summary page; audio not transcribed) | Checked: 2026-12-31.

### Strand 2: Principal-Agent Theory and Alignment (15)

19. Jensen, M. C., & Meckling, W. H. (1976). Theory of the firm: Managerial behavior, agency costs and ownership structure. Journal of Financial Economics, 3(4), 305-360. https://doi.org/10.1016/0304-405X(76)90026-X | Coordinator: ABSTRACT ONLY | Pipeline: VERIFIED / ABSTRACT ONLY | Checked: 2026-12-31.
20. Eisenhardt, K. M. (1989). Agency theory: An assessment and review. Academy of Management Review, 14(1), 57-74. https://doi.org/10.2307/258191 | Coordinator: ABSTRACT ONLY | Pipeline: VERIFIED / ABSTRACT ONLY | Checked: 2026-12-31.
21. Hadfield-Menell, D., & Hadfield, G. K. (2019). Incomplete contracting and AI alignment. In Proceedings of the 2019 AAAI/ACM Conference on AI, Ethics, and Society (pp. 417-422). ACM. https://doi.org/10.1145/3306618.3314250 (arXiv: https://arxiv.org/abs/1804.04268). | Coordinator: ABSTRACT ONLY | Pipeline: VERIFIED / ABSTRACT ONLY | Checked: 2026-12-31.
22. Gabriel, I. (2020). Artificial intelligence, values, and alignment. Minds and Machines, 30(3), 411-437. https://doi.org/10.1007/s11023-020-09539-2 | Coordinator: FULL TEXT | Pipeline: VERIFIED / FULL TEXT READ | Checked: 2026-12-31.
23. Russell, S. (2019). Human compatible: Artificial intelligence and the problem of control. Viking. ISBN 978-0-525-55861-3. | Coordinator: ABSTRACT ONLY | Pipeline: VERIFIED / ABSTRACT ONLY | Checked: 2026-12-31.
24. Russell, S. J., & Norvig, P. (2021). Artificial intelligence: A modern approach (4th ed.). Pearson. https://aima.cs.berkeley.edu/ | Coordinator: ABSTRACT ONLY | Pipeline: VERIFIED / ABSTRACT ONLY | Checked: 2026-12-31.
25. Soares, N. (2018). The value learning problem. In R. V. Yampolskiy (Ed.), Artificial intelligence safety and security (pp. 89-97). CRC Press. https://doi.org/10.1201/9781351251389-7 | Coordinator: UNVERIFIED (metadata only) | Pipeline: VERIFIED / METADATA ONLY | Checked: 2026-12-31.
26. Askell, A., Bai, Y., Chen, A., Drain, D., Ganguli, D., Henighan, T., Jones, A., Joseph, N., Mann, B., DasSarma, N., Elhage, N., Hatfield-Dodds, Z., Hernandez, D., Kernion, J., Ndousse, K., Olsson, C., Amodei, D., Brown, T., Clark, J., ... Kaplan, J. (2021). A general language assistant as a laboratory for alignment. arXiv. https://arxiv.org/abs/2112.00861 | Coordinator: ABSTRACT ONLY | Pipeline: VERIFIED / ABSTRACT ONLY | Checked: 2026-12-31.
27. Ouyang, L., Wu, J., Jiang, X., Almeida, D., Wainwright, C. L., Mishkin, P., Zhang, C., Agarwal, S., Slama, K., Ray, A., Schulman, J., Hilton, J., Kelton, F., Miller, L., Simens, M., Askell, A., Welinder, P., Christiano, P., Leike, J., & Lowe, R. (2022). Training language models to follow instructions with human feedback. Advances in Neural Information Processing Systems, 35, 27730-27744. https://arxiv.org/abs/2203.02155 | Coordinator: ABSTRACT ONLY | Pipeline: VERIFIED / ABSTRACT ONLY | Checked: 2026-12-31.
28. Bai, Y., Kadavath, S., Kundu, S., Askell, A., Kernion, J., Jones, A., Chen, A., Goldie, A., Mirhoseini, A., McKinnon, C., Chen, C., Olsson, C., Olah, C., Hernandez, D., Drain, D., Ganguli, D., Li, D., Tran-Johnson, E., Perez, E., ... Kaplan, J. (2022). Constitutional AI: Harmlessness from AI feedback. arXiv. https://arxiv.org/abs/2212.08073 | Coordinator: ABSTRACT ONLY | Pipeline: VERIFIED / ABSTRACT ONLY | Checked: 2026-12-31.
29. Greenblatt, R., Denison, C., Wright, B., Roger, F., MacDiarmid, M., Marks, S., Treutlein, J., Belonax, T., Chen, J., Duvenaud, D., Khan, A., Michael, J., Mindermann, S., Perez, E., Petrini, L., Uesato, J., Kaplan, J., Shlegeris, B., Bowman, S. R., & Hubinger, E. (2024). Alignment faking in large language models. arXiv. https://arxiv.org/abs/2412.14093 | Coordinator: ABSTRACT ONLY | Pipeline: VERIFIED / ABSTRACT ONLY | Checked: 2026-12-31.
30. Meinke, A., Schoen, B., Scheurer, J., Balesni, M., Shah, R., & Hobbhahn, M. (2025). Frontier models are capable of in-context scheming. arXiv. https://arxiv.org/abs/2412.04984 | Coordinator: ABSTRACT ONLY | Pipeline: VERIFIED / ABSTRACT ONLY | Checked: 2026-12-31.
31. Shapira, N., et al. (2026). Agents of chaos. arXiv. https://arxiv.org/abs/2602.20021 | Coordinator: ABSTRACT ONLY | Pipeline: VERIFIED / ABSTRACT ONLY | Checked: 2026-12-31.
32. Xie, T., Zhang, D., Chen, J., Li, X., Zhao, S., Cao, R., Hua, T. J., Cheng, Z., Shin, D., Lei, F., Liu, Y., Xu, Y., Zhou, S., Savarese, S., Xiong, C., Zhong, V., & Yu, T. (2024). OSWorld: Benchmarking multimodal agents for open-ended tasks in real computer environments. Advances in Neural Information Processing Systems, 37, 52040-52094. https://doi.org/10.52202/079017-1650 (arXiv: https://arxiv.org/abs/2404.07972). | Coordinator: ABSTRACT ONLY | Pipeline: VERIFIED / ABSTRACT ONLY | Checked: 2026-12-31.
33. Liu, X., Yu, H., Zhang, H., Xu, Y., Lei, X., Lai, H., Gu, Y., Ding, H., Men, K., Yang, K., Zhang, S., Deng, X., Zeng, A., Du, Z., Zhang, C., Shen, S., Zhang, T., Su, Y., Sun, H., ... Tang, J. (2024). AgentBench: Evaluating LLMs as agents. International Conference on Learning Representations (ICLR 2024). https://arxiv.org/abs/2308.03688 | Coordinator: ABSTRACT ONLY | Pipeline: VERIFIED / ABSTRACT ONLY | Checked: 2026-12-31.

### Strand 3: Algorithmic Management and Platform Coordination (5)

34. Kellogg, K. C., Valentine, M. A., & Christin, A. (2020). Algorithms at work: The new contested terrain of control. Academy of Management Annals, 14(1), 366-410. https://doi.org/10.5465/annals.2018.0174 | Coordinator: FULL TEXT | Pipeline: VERIFIED / FULL TEXT READ | Checked: 2026-12-31.
35. Rahman, H. A. (2021). The invisible cage: Workers' reactivity to opaque algorithmic evaluations. Administrative Science Quarterly, 66(4), 945-988. https://doi.org/10.1177/00018392211010118 | Coordinator: FULL TEXT | Pipeline: VERIFIED / FULL TEXT READ | Checked: 2026-12-31.
36. Cameron, L. D. (2022). "Making out" while driving: Relational and efficiency games in the gig economy. Organization Science, 33(1), 231-252. https://doi.org/10.1287/orsc.2021.1547 | Coordinator: ABSTRACT ONLY | Pipeline: VERIFIED / ABSTRACT ONLY | Checked: 2026-12-31.
37. Cameron, L. D., & Rahman, H. (2022). Expanding the locus of resistance: Understanding the co-constitution of control and resistance in the gig economy. Organization Science, 33(1), 38-58. https://doi.org/10.1287/orsc.2021.1557 | Coordinator: ABSTRACT ONLY | Pipeline: VERIFIED / ABSTRACT ONLY | Checked: 2026-12-31.
38. Roth, E. (2026, March 10). Judge orders Perplexity to stop AI agents from shopping on Amazon. The Verge. https://www.theverge.com/ai-artificial-intelligence/892401/amazon-perplexity-ai-shopping-agent-court-order | Coordinator: FULL TEXT | Pipeline: VERIFIED / FULL TEXT READ (news report; underlying CFAA court order not obtained) | Checked: 2026-12-31.

### Strand 4: Möbius Form Sources (2 additional; Stark & Vanden Broeck 2024 listed under Standing Theory)

39. Stark, D., & Pais, I. (2020). Algorithmic management in the platform economy. Sociologica, 14(3), 47-72. https://doi.org/10.6092/issn.1971-8853/12221 | Coordinator: FULL TEXT | Pipeline: VERIFIED / FULL TEXT READ | Checked: 2026-12-31.
40. Watkins, E. A., & Stark, D. (2018). The Möbius organizational form: Make, buy, cooperate, or co-opt? Sociologica, 12(1), 65-80. https://doi.org/10.6092/issn.1971-8853/8364 | Coordinator: FULL TEXT | Pipeline: VERIFIED / FULL TEXT READ | Checked: 2026-12-31.

### Additional Verified Footnote Works Checked in Stage 2 (8)

41. Wei, J., Wang, X., Schuurmans, D., Bosma, M., Ichter, B., Xia, F., Chi, E. H., Le, Q. V., & Zhou, D. (2022). Chain-of-thought prompting elicits reasoning in large language models. Advances in Neural Information Processing Systems, 35, 24824-24837. https://doi.org/10.52202/068431-1800 (arXiv: https://arxiv.org/abs/2201.11903). | Coordinator: ABSTRACT ONLY | Pipeline: VERIFIED / ABSTRACT ONLY | Checked: 2026-12-31.
42. Ehsan, U., & Riedl, M. O. (2021). Explainability pitfalls: Beyond dark patterns in explainable AI. arXiv. https://arxiv.org/abs/2109.12480 | Coordinator: ABSTRACT ONLY | Pipeline: VERIFIED / ABSTRACT ONLY | Checked: 2026-12-31.
43. Desai, D. R., & Kroll, J. A. (2018). Trust but verify: A guide to algorithms and the law. Harvard Journal of Law & Technology, 31(1), 1-64. https://jolt.law.harvard.edu/assets/articlePDFs/v31/31HarvJLTech1.pdf | Coordinator: ABSTRACT ONLY | Pipeline: VERIFIED / ABSTRACT ONLY | Checked: 2026-12-31.
44. Blattberg, C. (2013). Welfare: Towards the patriotic corporation. SSRN Electronic Journal. https://doi.org/10.2139/ssrn.2250348 (originally in From Pluralist to Patriotic Politics, OUP, 2000, pp. 172-184, https://doi.org/10.1093/oso/9780198296881.003.0006). | Coordinator: UNVERIFIED (metadata only) | Pipeline: VERIFIED / METADATA ONLY | Checked: 2026-12-31.
45. Silberschatz, A., Galvin, P. B., & Gagne, G. (2018). Operating system concepts (10th ed.). Wiley. https://www.wiley.com/en-ca/Operating+System+Concepts%2C+10th+Edition-p-9781119320913 | Coordinator: UNVERIFIED (metadata only) | Pipeline: VERIFIED / METADATA ONLY | Checked: 2026-12-31.
46. Cormen, T. H. (2013). Algorithms unlocked. MIT Press. https://mitpress.mit.edu/9780262518802/algorithms-unlocked/ | Coordinator: UNVERIFIED (metadata only) | Pipeline: VERIFIED / METADATA ONLY | Checked: 2026-12-31.
47. Radford, A., Narasimhan, K., Salimans, T., & Sutskever, I. (2018). Improving language understanding by generative pre-training. OpenAI. https://cdn.openai.com/research-covers/language-unsupervised/language_understanding_paper.pdf | Coordinator: UNVERIFIED (metadata only) | Pipeline: VERIFIED / METADATA ONLY | Checked: 2026-12-31.
48. Spuler, D. A., & Sajeev, A. S. M. (1994). Compiler detection of function call side effects. Informatica (Slovenia), 18, 219. | Coordinator: UNVERIFIED | Pipeline: UNVERIFIED / METADATA ONLY (volume and page unconfirmed due to DBLP bot check) | Checked: 2026-12-31.

### Registry Summary Counts, Scheme Mapping, Sources Not Read in Full, and Gaps

Total registry entries: 48.

Counts by strand:
- Primary source: 1
- Standing algorithmacy theory: 3
- Strand 1 (Agency law and AI agents): 14
- Strand 2 (Principal-agent theory and alignment): 15
- Strand 3 (Algorithmic management and platform coordination): 5
- Strand 4 (Möbius form additional sources): 2 (3 total with Stark & Vanden Broeck 2024)
- Additional footnote works verified in Stage 2: 8

Mapping between Coordinator scheme and Pipeline scheme (48 total):

| Coordinator Scheme | Count | Pipeline Status | Pipeline Depth | Entry Numbers |
| --- | --- | --- | --- | --- |
| FULL TEXT | 14 | VERIFIED (14) | FULL TEXT READ (14) | 1, 2, 3, 6, 7, 8, 9, 17, 22, 34, 35, 38, 39, 40 |
| ABSTRACT ONLY | 28 | VERIFIED (28) | ABSTRACT ONLY (28) | 4, 5, 10, 11, 12, 13, 14, 15, 16, 18, 19, 20, 21, 23, 24, 26, 27, 28, 29, 30, 31, 32, 33, 36, 37, 41, 42, 43 |
| UNVERIFIED | 6 | VERIFIED (5), UNVERIFIED (1) | METADATA ONLY (6) | 25, 44, 45, 46, 47 (verified metadata only); 48 (unverified volume/pages) |

Pipeline totals (48):
- Status: VERIFIED 47, PARTIALLY VERIFIED 0, UNVERIFIED 1 (entry 48, Spuler & Sajeev 1994).
- Depth: FULL TEXT READ 14, ABSTRACT ONLY 28, METADATA ONLY 6.

Coordinator totals (48):
- FULL TEXT 14, ABSTRACT ONLY 28, UNVERIFIED 6 (5 verified metadata-only works plus 1 unverified work).

Sources not read in full (34 of 48):
- Read at ABSTRACT ONLY depth (28): entries 4 (Peters et al. 2006), 5 (Restatement (Third) of Agency 2006), 10 (Chopra & White 2011), 11 (DeMott 2007), 12 (Lior 2020), 13 (Aguirre et al. 2020), 14 (Benthall & Shekman 2023), 15 (Chan et al. 2023), 16 (Chan et al. 2024), 18 (Zittrain, Frazier, & Patja 2024), 19 (Jensen & Meckling 1976), 20 (Eisenhardt 1989), 21 (Hadfield-Menell & Hadfield 2019), 23 (Russell 2019), 24 (Russell & Norvig 2021), 26 (Askell et al. 2021), 27 (Ouyang et al. 2022), 28 (Bai et al. 2022), 29 (Greenblatt et al. 2024), 30 (Meinke et al. 2025), 31 (Shapira et al. 2026), 32 (Xie et al. 2024), 33 (Liu et al. 2024), 36 (Cameron 2022), 37 (Cameron & Rahman 2022), 41 (Wei et al. 2022), 42 (Ehsan & Riedl 2021), 43 (Desai & Kroll 2018).
- Verified at METADATA ONLY depth with zero findings attributed (6): entries 25 (Soares 2018), 44 (Blattberg 2013), 45 (Silberschatz, Galvin, & Gagne 2018), 46 (Cormen 2013), 47 (Radford et al. 2018), and 48 (Spuler & Sajeev 1994, unverified on volume and pages).

Gaps and unresolved items:
1. Spuler & Sajeev (1994, W54, entry 48): DBLP returned an Anubis bot challenge, leaving volume 18 and p. 219 unconfirmed.
2. Amazon v. Perplexity CFAA preliminary injunction (W4, fn 195): The Verge report (Roth, 2026) was verified in full text, but the underlying federal court order by Judge Maxine Chesney was not obtained directly.
3. Kolt (2026) repository indexing: Published PDF and journal archive confirmed on ndlawreview.org (101 Notre Dame L. Rev. 335-386, 2026), but Scholarship@Notre Dame had not yet indexed Volume 101 Issue 1 and no journal Crossref DOI existed as of 2026-12-31.
4. Illustrative news and company pages in Stage 1 Section 7.3 (outside W4, W7, W8) were not individually re-verified and are not relied on for claims.
5. Roger Hunt's essay The Character and the Animator mentioned in 00_BRIEF.md was not verified in the original work and is not cited.
6. Peters et al. (2006) remains ABSTRACT ONLY per the standing theory folder.
