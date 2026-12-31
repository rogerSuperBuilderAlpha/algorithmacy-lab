# Stage 5 Audit and Red-Team Review: jms-ai-corporate-transactions-paper

- Project: jms-ai-corporate-transactions-paper
- Target venue: Journal of Management Studies, Special Issue "Corporate Transactions in the Age of AI: Digital Infrastructures, Strategic Processes, and Market Dynamics" (deadline June 1, 2027)
- Mode: paper (full effort)
- Target manuscript: pipeline/04_MANUSCRIPT.md (SHA-256 prefix 6f2d4e88)
- Auditor: Manuscript Auditor (Stage 5)
- Date: December 30, 2026 (America/New_York)

## Verdict

REVISE

Summary counts:
- CRITICAL: 0
- MAJOR: 1 (Citation/Reference: M1)
- MINOR: 6 (Citation/Evidence/Anonymization: m1, m2, m3, m4; Prose Hygiene: 0; Substack Style: s1, s2)

Known sign-off items for Roger (logged below and excluded from defect totals):
1. AI-use disclosure placeholder on L25 (including removing the bracketed first-name prompt before blinded upload).
2. Unconfirmed list of AI tools (Claude, Gemini, and Grok).
3. AI disclosure version-date conflict between JMS Generative AI reference guidance and Roger's standing no-version-number disclosure rule.

## 1. Input Verification (8-Character SHA-256 Prefixes)

All upstream files matched expected prefixes prior to audit:
- pipeline/00_BRIEF.md: 38a3c718 (PASS)
- pipeline/01_DECONSTRUCTION.md: 329988f8 (PASS)
- pipeline/02_RESEARCH_SYNTHESIS.md: 36064fae (PASS)
- pipeline/03_ALGORITHMACY_ANALYSIS.md: 2abad661 (PASS)
- pipeline/03b_OUTLINE.md: 8fa4dcd3 (PASS)
- pipeline/04_MANUSCRIPT.md: 6f2d4e88 (PASS)
- pipeline/HANDOFF_01.md: b1b58394 (PASS)
- pipeline/HANDOFF_02.md: f75b25c1 (PASS)
- pipeline/HANDOFF_03.md: 0c12843d (PASS)
- pipeline/HANDOFF_04.md: c475869b (PASS)

## 2. Citation and Reference Audit

Independent verification was run across all 43 reference entries using Crossref, OpenAlex, DataCite, arXiv, and Wiley publisher pages.

### 2.1 Parity, Ordering, and JMS House Style

- Reference count: 43 entries (L249-L333).
- Forward parity (references cited in body, notes, or Table I): 43/43 (100 percent).
- Reverse parity (in-text citations present in reference list): 43/43 (100 percent; 0 unmatched citations).
- Reference list alphabetical order: 43/43 strictly alphabetical (0 errors).
- Multi-work parenthetical alphabetical order (JMS house rule): 0 errors across all parenthetical groups.
- JMS house style compliance: consistent single-quoted article titles, italicized journal names, volume and plain-hyphen page ranges, "and" without Oxford comma, end-of-sentence parentheticals, Roman numeral Table I placed at the end with "INSERT TABLE I ABOUT HERE" (L205), and four substantive endnotes under NOTES (L237-L245).
- Live URL and DOI checks: 42/42 external scholarly works verified as real publications with matching titles, venues, volumes, and page ranges (0 fabricated sources, 0 dead 404 URLs). Wiley ethics URL returned HTTP 200 (redirects to authors.wiley.com). arXiv 2611.34120v1 HTML and abstract pages returned HTTP 200. SSRN 5119314 verified via Crossref DOI 10.2139/ssrn.5119314 (SSRN web endpoint returns HTTP 403 to automated HTTP clients). Sociologica entries (Stark and Pais, 2020, DOI 10.6092/issn.1971-8853/12221; Watkins and Stark, 2018, DOI 10.6092/issn.1971-8853/8364) verified via OpenAlex and DataCite.
- Note on Sage electronic pagination: Burrell (2016) (L257, pp. 1-12) and Stark and Vanden Broeck (2024) (L323, pp. 1-24) match the printed PDF page ranges (confirmed on the local PDF for Stark and Vanden Broeck, 2024, "Volume 5: 1-24"); Crossref stores the DOI suffixes as article numbers. No defect.
- Note on Watkins and Stark (2018) (L327): DataCite records "Elizabeth Anne Watkins", while Stark and Vanden Broeck (2024) cites "Watkins, E.". Keeping "Watkins, E." is acceptable; adding the middle initial ("Watkins, E. A.") is optional.

### 2.2 Citation Findings

#### M1 (MAJOR) - Truncated Author List Dropping 7 of 14 Co-Authors on Hubers et al. (2026)

- Location: L283 (and in-text surname spelling at L11, L55, L79, L81, L137, L141, L199, L219, L229, L233, L342; law firm spelling at L55, L79).
- Original text (L283): "Hubers, J. R., Uedelhoven, D., Bergau, M., Beyer, M., Weber, L., Riethmuller, T. and Rzepka, A. (2026). 'From Data Room to Report: End-to-End AI Support for M&A Legal Due Diligence'. arXiv:2611.34120v1. Available at: https://arxiv.org/html/2611.34120v1 (accessed 30 December 2026)."
- Evidence: Live arXiv metadata for arXiv:2611.34120v1 lists 14 authors: Johannes R. Hübers, Daniel Uedelhoven, Manuela Bergau, Markus Beyer, Lars Weber, Tobias Riethmüller, Arkadiusz Rzepka, Tobias Schuh, Maximilian Glaß, Omer Faruk Aydin, Jens Henneberg, Thiago Bell Felix de Oliveira, Lars Hillebrand, and Rafet Sifa. L283 silently omits the final seven co-authors without "et al." and drops diacritics from Hübers and Riethmüller. In addition, the paper refers to the law firm as "GÖRG" (8 occurrences, 0 as "GORG").
- Concrete revision (L283): "Hübers, J. R., Uedelhoven, D., Bergau, M., Beyer, M., Weber, L., Riethmüller, T., Rzepka, A., Schuh, T., Glaß, M., Aydin, O. F., Henneberg, J., de Oliveira, T. B. F., Hillebrand, L. and Sifa, R. (2026). 'From Data Room to Report: End-to-End AI Support for M&A Legal Due Diligence'. arXiv:2611.34120v1. Available at: https://arxiv.org/html/2611.34120v1 (accessed 30 December 2026)." Update in-text "Hubers" to "Hübers" and "GORG" (L55, L79) to "GÖRG".

#### m1 (MINOR) - Incorrect Section Locator for Verbatim Quotations from Hübers et al. (2026)

- Location: L79.
- Original text: "Its designers explicitly structure outputs to pass between workflow stages "in a controlled form" so that reviewing lawyers can inspect and correct classifications and extractions while they "retain responsibility for legal assessments, recommendations, risk ratings and final report wording" (Hubers et al., 2026, Section 4)."
- Evidence: Full-text inspection of https://arxiv.org/html/2611.34120v1 shows that both quoted phrases occur exactly once in the paper, inside the Abstract, not in Section 4 (Conclusion). By contrast, L81's four empirical points (classification evaluated on two data rooms, extraction limited to 41 reviewed predictions, report preparation not yet evaluated, planned work on chain-of-title analysis) do appear in Section 4.
- Concrete revision (L79): Replace "(Hubers et al., 2026, Section 4)" with "(Hübers et al., 2026, Abstract)". Keep "(Hübers et al., 2026, Section 4)" on L81.

#### m2 (MINOR) - Stripped Author Diacritics in Three Journal Reference Entries

- Location: L263, L307, L329.
- Original text:
  - L263: "Potocnik, K."
  - L307: "Vastfjall, D."
  - L329: "Pavicevic, S."
- Evidence: Crossref records for DOIs 10.1111/joms.70063, 10.1111/j.1467-9280.2006.01720.x, and 10.1177/0149206319886908 spell these surnames Potočnik, Västfjäll, and Pavićević. Because the manuscript already preserves UTF-8 diacritics in "Möbius", dropping author diacritics is inconsistent.
- Concrete revision: Restore "Potočnik, K." (L263), "Västfjäll, D." (L307), and "Pavićević, S." (L329).

#### m3 (MINOR) - Slight Abstract-Bound Drift on Peters et al. (2006)

- Location: L43.
- Original text: "Their findings also include a caution: sharper affective salience from numbers can occasionally worsen decisions when irrelevant numerical cues dominate attention (Peters et al., 2006)."
- Evidence: Peters et al. (2006) is held at ABSTRACT ONLY depth (/workspace/conceptualising-concepts-review/source/theory/peters_2006_pubmed_abstract.xml). The verified PubMed abstract states that highly numerate individuals draw stronger or more precise affective meaning from numbers and that "Although generally helpful, this tendency may sometimes lead to worse decisions. The less numerate were influenced more by competing, irrelevant affective considerations." The abstract does not state that "irrelevant numerical cues dominate attention" for the highly numerate.
- Concrete revision (L43): "Their findings also include a caution: stronger affective meaning from numerical comparisons can sometimes lead to worse decisions, whereas less numerate individuals are more influenced by competing, irrelevant affective considerations (Peters et al., 2006)."

## 3. Quotation and Source-Depth Verification

All 10 direct scholarly quotations in 04_MANUSCRIPT.md were checked word-for-word against full texts:

1. L37: "on platforms they are co-opted" (Stark and Vanden Broeck, 2024, p.1) - VERIFIED (FULL TEXT READ, PDF p. 1).
2. L37: "will not be managed by supervisory ordering within the firm; cannot be negotiated by contracts across firms; and are of a scale, scope, and type too complex and vastly too large to be amenable to relations of trust and practices of reciprocity. Entirely different, the co-optation of actors, assets, and activities is undertaken by algorithmic management" (Stark and Vanden Broeck, 2024, p.6) - VERIFIED (FULL TEXT READ, PDF p. 6).
3. L37: "AI-assisted decision-making (sometimes known as augmented decision-making)" (Stark and Vanden Broeck, 2024, p.6) - VERIFIED (FULL TEXT READ, PDF p. 6).
4. L39: "Unlike organizations with clear boundaries demarcating who and what are inside or outside, the organizational forms most characteristic of algorithmic management adopt structures and practices yielding a Möbius-like topology with no inside or outside" (Stark and Vanden Broeck, 2024, p.16) - VERIFIED (FULL TEXT READ, PDF p. 16).
5. L41: "Paradoxically, an important implication of this research is that a literal focus on objective numbers and mechanical number crunching is misguided" (Reyna and Brainerd, 2023, p.421) - VERIFIED (FULL TEXT READ, EuropePMC XML Abstract, p. 421).
6. L41: "Verbatim representations (verbatim is only surface form, not meaning) treat numbers as data as opposed to information" (Reyna and Brainerd, 2023, p.421) - VERIFIED (FULL TEXT READ, p. 421).
7. L41: "gist extraction: organizing numbers meaningfully, interpreting them qualitatively and making meaningful inferences about them" (Reyna and Brainerd, 2023, p.421) - VERIFIED (FULL TEXT READ, p. 421).
8. L41: "gist training facilitates transfer to new contexts and, because it is more durable, longer-lasting improvements in decision making" (Reyna and Brainerd, 2023, p.421) - VERIFIED (FULL TEXT READ, p. 421).
9. L79: "in a controlled form" (cited as Hubers et al., 2026, Section 4) - VERIFIED verbatim, locator corrected to Abstract (FULL TEXT READ, arXiv HTML; see m1).
10. L79: "retain responsibility for legal assessments, recommendations, risk ratings and final report wording" (cited as Hubers et al., 2026, Section 4) - VERIFIED verbatim, locator corrected to Abstract (FULL TEXT READ, arXiv HTML; see m1).

Source-depth discipline:
- Zero METADATA ONLY sources are cited (Stage 2 S06 Yang et al., 2024 was properly omitted).
- Across the 38 ABSTRACT ONLY sources, claims stay within abstract-level findings with the sole minor drift logged in m3 (Peters et al., 2006, L43).

## 4. Theory Fidelity Check

- December 19, 2026 definitions: PASS. Oracy (ostensive, parochial, directly dyadic; speaking/hearing; sensemaking; memory), literacy (symbolic, representational, moderated dyadic; reading/writing; deconstruction; text), and algorithmacy (opaque, cooptive, irreducible/fully mediated triadic; intent specification and idempotent interpretation; governance tracking; platform) appear verbatim in substance in human-subject frames (L29-L35), with Endnote 1 (L239) preserving the interpretive reading caveat.
- Algorithmacy distinct from legibility: PASS (L45, L89, L211).
- Numeracy model rather than Ong: PASS (L21, L41, L139).
- Möbius attribution: PASS. L39 and L65 credit Stark and Vanden Broeck (2024, p.16) explicitly crediting Stark and Pais (2020) and Watkins and Stark (2018), confirmed verbatim against PDF p. 16.
- Four cooptation modalities: PASS. Threat, blackmail, inspiration, and reason are framed explicitly as the author's conceptual proposal (L103) and anchored to conversion, joinder, and retained terms (L105) to prevent concept stretching.
- Zero consciousness, mind, or intent claims for AI or organizations: PASS (explicitly disavowed at L47, L103, and Note 2 L241).

## 5. Venue Fit, Anonymization, Overlap, and Lab Check

- Word count: 11,835 words total (whitespace-split, inclusive of Abstract, Keywords, body, Notes, References, and Table I) - PASS (within 10,000-13,000 JMS limit).
- Abstract: 186 words - PASS (<= 200 words).
- Keywords: 6 keywords in strict alphabetical order (algorithmacy, cooptation, corporate transactions, due diligence, platform governance, virtual data rooms) - PASS (4-6 required).
- Notes: 4 endnotes under NOTES, 0 footnotes - PASS.
- Conceptual fit to CFP themes: PASS. The paper is strictly conceptual (not a literature review) and maps directly to CFP Theme 1 (AI-mediated deal infrastructures and VDR asymmetry: Sections 3-4, P1-P2), Theme 2 (pre-deal bargaining, cooptation modalities, and post-merger integration: Section 5, P3-P4), Theme 3 (refactoring acquisition capabilities and due diligence learning: Section 6, P5), and Theme 4 (quad bypass, recursive market feedback under machine readership, and intermediary barbell restructuring: Section 7, P6-P7).
- Overlap check against "Who Guards the Border?": PASS (0 shared 8-grams). Tested against all 8 text/md/tex files in submissions/royce_sigma/paper2/ (including v3/main.tex), all 6 files in submissions/jms_organizing_truth_arbiter/, and both archived copies in /workspace/royce-paper/ (who-guards-the-border-rewrite.md and inputs/roger-final-version-raw.txt). Zero shared 8-grams, zero recycled propositions, and zero recycled figures.
- Lab pinning and analogy discipline: PASS. Commit 1e41b0c3 verified on rogerSuperBuilderAlpha/algorithmacy-lab via public GitHub API (December 30, 2026). All lab references in 04_MANUSCRIPT.md are strictly qualitative analogies (no raw numbers imported from unverified paths, no AI-drafted memos or unmerged PRs cited, and Endnote 2 explicitly rejects triad-exit regimes as governance cures).
- Anonymization: Clean across running prose (zero mentions of rogerSuperBuilderAlpha, algorithmacy-lab, Substack, Ludwitt, Bentley, Hult, "my lab", or first-person self-citation; Chalmers et al., 2026 cites Richard Hunt in the third person). Two items require pre-submission handling:
  1. L25 contains "[Roger to state his own review and changes]" inside the AI-use disclosure placeholder (logged under Roger's sign-off items, not counted as a defect).
  2. L251 prints a live public GitHub commit prefix (logged as m4 below).

#### m4 (MINOR) - Live Public GitHub Commit Hash in Blinded Reference Entry

- Location: L251.
- Original text: "Author (2026). *Computational Models of Triadic Mediation and Cooptation*. Anonymized repository for double-blind review, commit 1e41b0c3."
- Evidence: Searching "1e41b0c3" on GitHub resolves directly to rogerSuperBuilderAlpha/algorithmacy-lab and exposes the author's identity to any curious referee during double-blind review.
- Concrete revision: Retain "commit 1e41b0c3" in internal pipeline records and handoffs for audit traceability, but in the blinded submission manuscript (L251) replace "commit 1e41b0c3" with "anonymized commit snapshot for double-blind review" (or link to an anonymous OSF/Zenodo review snapshot stripped of git history and owner metadata).

## 6. Prose Hygiene and Substack Style Audit (Reported Separately)

### 6.1 Prose Hygiene - PASS (0 Findings)

- clean_prose.py --inspect on pipeline/04_MANUSCRIPT.md: 0 flags (total_flagged: 0, length: 90,776 chars).
- Em dashes: 0.
- En dashes: 0 (all page ranges use plain hyphens).
- Body bold: 0 outside the Keywords label on L7.
- Double periods: 0.
- Trailing whitespace lines: 0.
- Title subtitle: None ("# Algorithmacy in Corporate Transactions").
- Spelling consistency: 100 percent consistent US English throughout.
- Banned AI tells: 0 (occurrences of "synergy" on L111, L115, L127, L233 are domain-standard M&A terminology; "compelling" on L111 modifies "shared story" rather than praising a source).

### 6.2 Substack and Scholarly Style - 2 MINOR Findings (0 MAJOR)

Checked against /workspace/academia-research-pipeline/SUBSTACK_PROSE_MODEL.md (including Section 8) and paper-mode exemplars:
- Authorial "I": Consistent throughout; 0 editorial "we/our/us" outside quotations.
- Formulaic "not X, but Y": 0 occurrences.
- Ordinal chains ("First,/Second,/Third,"): 0 occurrences.
- Praise adjectives grading sources: 0 occurrences.
- Process narration, straw negations, staccato scene openings: 0 occurrences.
- Roadmap (L23): Uses permitted "In what follows, I ..." phrasing.

#### s1 (MINOR - Style) - Two Sentences Exceeding 65 Words

- Location: L183 (67 words) and L241 (76 words). (Note: L25 is 67 words solely due to the bracketed AI-use disclosure placeholder, which is a logged sign-off item and not counted here.)
- Original text (L183): "Meanwhile, emerging strategic management studies examine predictive AI evaluation directly: researchers test agreement between large language models and human strategic assessments, show that multi-agent AI conditions achieve substantive predictive power for public M&A value creation where single-agent prompts fall short, and formalize AI foresight as probabilistic prediction of market reactions that can guide target selection (Doshi et al., 2025; Mirzayev et al., 2025; Qu et al., 2026)."
- Concrete revision (L183): "Meanwhile, emerging strategic management studies examine predictive AI evaluation directly. Researchers test agreement between large language models and human strategic assessments, show that multi-agent AI conditions achieve substantive predictive power for public M&A value creation where single-agent prompts fall short, and formalize AI foresight as probabilistic prediction of market reactions that can guide target selection (Doshi et al., 2025; Mirzayev et al., 2025; Qu et al., 2026)."
- Original text (L241): "Three technical cautions govern their analogical use here: pure channel-noise opacity degrades the mediator and pushes integration back to the human dyad (motivating the separation from structural causal irreducibility); zero-integration regimes under hard overrides, pure gaming, or bypass represent exits from the triad rather than viable governance cures; and counterfactual accountability comparisons yield null or inverse rank correlations between formal causal irreducibility and Shapley or Pearl blame attribution, warning against equating structural mediation with legal liability."
- Concrete revision (L241): "Three technical cautions govern their analogical use here. Pure channel-noise opacity degrades the mediator and pushes integration back to the human dyad, motivating the separation from structural causal irreducibility. Zero-integration regimes under hard overrides, pure gaming, or bypass represent exits from the triad rather than viable governance cures. Finally, counterfactual accountability comparisons yield null or inverse rank correlations between formal causal irreducibility and Shapley or Pearl blame attribution, warning against equating structural mediation with legal liability."

#### s2 (MINOR - Style) - Front-Loaded "When" Sentence Over 40 Words

- Location: L185 (41 words).
- Original text: "When acquirers use predictive AI models to pre-test deal announcements and rewrite disclosures for institutional machine readers, while algorithmic trading systems and AI-equipped funds price those same disclosures in real time, internal transaction design and external capital-market valuation become mutually cooptive."
- Concrete revision: "Internal transaction design and external capital-market valuation become mutually cooptive once acquirers pre-test deal announcements and rewrite disclosures for institutional machine readers while algorithmic trading systems and AI-equipped funds price those filings in real time."

## 7. Adversarial Red-Team Review (JMS Guest Editor and Two Referees)

Ranked from highest to lowest potential damage in JMS double-blind review:

### Objection 1 (Highest Damage - Referee 1: Construct Redundancy and Value-Added Beyond Existing Theory)
- Critique: A senior strategy referee will argue that "algorithmacy" repackages three well-established literatures under a new neologism: two-sided platform governance and gatekeeper control (Parker/Van Alstyne, Stark and Vanden Broeck, 2024), algorithmic control and reactivity (Kellogg et al., 2020; Rahman, 2021), and behavioral M&A / fuzzy-trace judgment (Reyna and Brainerd, 2023; Vuori et al., 2023). Why does strategy scholarship need "algorithmacy" when "asymmetric third-party platform governance in M&A" plus "heuristic due diligence" could express Propositions 1 through 7 without introducing a new construct?
- What answers it: Section 8 and Table I already do solid work separating neighbors, but the strongest defense in revision is to sharpen the single joint prediction that none of the neighbors makes alone: that surface legibility (provenance + XAI) combined with high individual AI literacy *still* degrades counterparty agency under auction deadlines unless firms combine cognitive gist refactoring (idempotent interpretation) with structural governance tracking over retained terms. Emphasizing that joint interaction makes the construct load-bearing rather than decorative.

### Objection 2 (High Damage - Guest Editor: Small-N Boolean Triad Analogies vs. Organizational Realism)
- Critique: Even though Author (2026) is framed strictly as analogical motivation, a JMS guest editor may ask why a management-theory paper cites an unpublished, anonymized suite of n = 3 to n = 6 Boolean network models at all (L47, L65, L87, L115, L141, L147, L167, L169, L199, L219, L231, L241). Real M&A deals involve dozens of legal entities, multi-tier investment banking teams, fiduciary boards, and Delaware case law; a three-node Boolean gate cannot validate organizational behavior, and citing it eleven times risks inviting skeptical "toy model" dismissal rather than strengthening the propositions.
- What answers it: The manuscript already states the in-silico validation gap honestly (L25, L231, Note 2), which is a major asset. To harden it further in a future R&R, ensure every proposition stands 100 percent on its own management-theory and institutional logic (which Propositions 1-7 largely already do) and consider trimming redundant "(Author, 2026)" tags in body paragraphs where the management-theory warrant is already self-sufficient, keeping the formal analogy concentrated in Section 2, Section 7.1, and Note 2.

### Objection 3 (Moderate-High Damage - Referee 2: Operationalization, Endogeneity, and Testability of Propositions 1-7)
- Critique: Propositions 1, 3, and 4 hinge on unobservable or proprietary constructs: VDR dwell-time telemetry use, sell-side Q&A throttling, and the distinction between "coercive" and "deliberative" cooptation blends. In live M&A auctions, sellers choose aggressive VDR terms endogenously when targets are scarce or when they hold private negative information. How can an empirical researcher separate VDR governance asymmetry (P1/P3) from baseline target quality, deal-maker bargaining power, or seller's-market competition?
- What answers it: The falsifying observations (L73, L97, L125, L131, L157, L177, L193) are unusually concrete for a conceptual JMS paper. In revision, adding two sentences in Section 9 naming quasi-experimental identification strategies (for example, exogenous VDR platform AI-feature rollouts across comparable deal cohorts, or law-firm-level staggered adoption of private legal-AI copilots for P6) would preempt the endogeneity critique decisively.

### Objection 4 (Moderate Damage - Referee 1: Concept Stretching on "Reason" and "Blackmail" as Cooptation)
- Critique: Calling VDR dwell-time monitoring "blackmail" may strike finance and corporate-law scholars as overly pejorative for standard auction-design signaling, while calling jointly audited materiality thresholds "reason" under "cooptation" stretches Selznick (1948) and Stark and Vanden Broeck (2024) beyond recognition.
- What answers it: L105 already anticipates and guards against the "reason" objection by anchoring all four modalities to conversion, joinder, and retained terms. For "blackmail", clarifying in one clause on L109 that the term is used analytically in the political-sociology sense of asymmetric informational leverage rather than criminal extortion will prevent legal-scholarly misreading without weakening the moral dimension.

### Objection 5 (Low-Moderate Damage - Guest Editor: Heavy Reliance on One Preprint Exemplar and 38 Abstract-Only Sources)
- Critique: The manuscript's sole concrete legal-AI VDR engineering exemplar is a single November 2026 arXiv preprint (Hübers et al., 2026) evaluated on two German data rooms and 41 predictions. If a referee checks whether canonical M&A claims (Coff, 1999; Graebner, 2009; Heimeriks et al., 2012; Zollo and Singh, 2004) are engaged at full-text depth, thin secondary engagement could invite "surface literature engagement" comments.
- What answers it: Before final June 1, 2027 submission, complete institutional full-text checks on the core M&A anchor articles (Coff, 1999; Graebner, 2009; Heimeriks et al., 2012; Vuori et al., 2023; Zollo and Singh, 2004) and, if available by early 2027, add one peer-reviewed legal-AI or VDR empirical study alongside Hübers et al. (2026).

## 8. Unverified Items and Pre-Submission Sign-Off List for Roger

### Unverified Items
- 38 canonical management and finance articles verified at ABSTRACT ONLY depth in Stage 2 (no full-text PDFs on box); claims in 04_MANUSCRIPT.md stay within abstract bounds except m3 (Peters et al., 2006).
- Table 1 of Gatrell et al. (2024, DOI 10.1111/joms.13045) returned HTTP 403 to automated fetches; requires institutional/browser verification prior to submission.
- SSRN 5119314 (Mirzayev et al., 2025) web page returned HTTP 403; bibliographic metadata verified via Crossref DOI 10.2139/ssrn.5119314.

### Known Sign-Off Items for Roger (Not Counted as Defects)
1. Replace the AI-use disclosure placeholder on L25 and remove "[Roger to state his own review and changes]" before blinded ScholarOne upload so your first name does not appear in the anonymized file.
2. Confirm the exact list of AI tools named in L25 (currently Claude, Gemini, and Grok).
3. Resolve the AI disclosure version-date conflict: JMS Manuscript Preparation Guidelines show a Generative AI reference example with a version date, whereas your standing rule omits version numbers. Check Table 1 of Gatrell et al. (2024) via library access and decide whether JMS requires a dated Generative AI reference entry.
4. Before ScholarOne upload, anonymize the public commit hash in L251 (m4) and verify whether to complete institutional full-text checks on the core M&A anchors.
