# Diagnosis: Why the JMS Paper Reads as Incomprehensible

Project: jms-corporate-transactions-redo
Built: December 31, 2026, about 9:35 AM ET

Compared texts:

- Current accepted paper: /workspace/jms-ai-corporate-transactions-paper/pipeline/06_FINAL.md (11,861 words, abstract 186 words).
- Roger's Gemini rewrite: /workspace/jms-corporate-transactions-redo/roger_inputs/roger_rewrite.txt (9,717 words including a line 1 note; abstract 183 words). Line 1 is a note from the rewrite tool, not part of the paper. It records that Figure 3 moves to sit immediately after Proposition 7.
- Standard: /workspace/jms-corporate-transactions-redo/JMS_STYLE_GUIDE.md.

Roger's verdict (December 31, 2026, 8:17 AM ET): "I have a rewrite, but this needs a top to bottom redo. It's incomprehensible. Review other articles from the journal to understand how it uses jargon, structures the argument, and other normative stylistic choices generally used by contributors to JMS:"

Line numbers below refer to each file as saved. "Final" means 06_FINAL.md. "Rewrite" means roger_rewrite.txt.

## 1. Main reasons a JMS management reader would find the paper incomprehensible

1. The central concept is named before it is explained, and the explanation itself uses undefined technical words. The abstract of the final paper says "communicating through explicit literate texts" and "irreducible triadic cooptation across a Möbius-like boundary" (Final L5) before any definition. The rewrite abstract is clearer on the deal setting but still says "three-party cooptation across a Möbius-like boundary" and "tied to conversion, joinder, and retained terms" (Rewrite L4) without saying what those terms mean.

2. Too many coined labels arrive together. Across the two drafts the reader meets oracy, literacy, algorithmacy, dyadic, triadic, triad, quad, Möbius, cooptation, conversion, joinder, retained terms, performative legibility, verbatim, literate codification, refactoring, gist, intent specification, idempotent interpretation, governance tracking, causal share, and barbell. JMS conceptual papers usually add one named concept or a small set and define each on first use (Siraz et al., 2023, PDF p. 2; Faulconbridge et al., 2025, PDF p. 6).

3. The definitions restate the theory's own vocabulary instead of translating it. Final L31: "people navigate an ostensive, parochial, directly dyadic environment." Final L35: "people navigate an opaque, cooptive, irreducible (fully mediated) triadic environment." A management reader does not know "ostensive", "parochial" in this sense, or "irreducible (fully mediated)". The rewrite improves this for oracy and literacy (Rewrite L16-L17) but keeps "opaque, cooptive, fully mediated three-party system" and "idempotent interpretation" in the algorithmacy definition (Rewrite L18).

4. Lab material interrupts the management argument. Both drafts cite "small-N" models, "integrated information", "Boolean" models, and "Shapley or Pearl blame attribution" (Final L47, L231, L241; Rewrite L24, L116, L121). These terms come from computational modelling and causal analysis, and the M&A reader does not need them to follow the theory.

5. Propositions are long and packed with labels. In the final paper, Propositions 1 to 7 run 45 to 62 words. In the rewrite they run 46 to 57 words. Proposition 6 in the rewrite is 57 words and joins two claims with a semicolon (Rewrite L86). JMS propositions and hypotheses are single, shorter relational sentences (Bauer and Friesl, 2024, PDF p. 25; Lou et al., 2025, PDF p. 11).

6. The voice does not match JMS. Both drafts use "I" (Final 24 times, Rewrite 16 times). Every article in the corpus uses "we".

7. The argument's scaffolding is heavier than the argument. The final introduction lists four research questions, two boundary questions, and one intermediary implication across two paragraphs (Final L17, L19). The rewrite uses a "First, ... Second, ... Third, ... Fourth," chain and then adds boundaries and a market consequence in the same paragraph (Rewrite L10). JMS introductions state the gap, the offer, and two or three contributions.

## 2. Jargon used before it is explained

| Term | First appearance before explanation | Where it is explained, if at all |
|---|---|---|
| literate texts / literate | Final L5 abstract: "explicit literate texts"; Final L13 "stable literate records" | Never defined as a term. The rewrite removes most uses, but its line 1 note mentions "literate texts". |
| Möbius-like boundary | Final L5 abstract; Rewrite L4 abstract | Final L37-L39 and Rewrite L19-L20 quote Stark and Vanden Broeck, but neither explains in plain words what "no inside or outside" means for a deal. |
| irreducible triadic cooptation | Final L5, L17, L21 | Defined only through more theory terms at Final L35. |
| conversion, joinder, retained terms | Rewrite L4 abstract | Defined in Section 3 (Rewrite L29-L32; Final L57-L63), long after the abstract. |
| performative legibility | Final L17 introduction; section title Final L75 and Rewrite L39 | The phrase is used as a section heading before the mechanism is explained. The rewrite reduces "performative" to 4 uses but keeps it in the Section 4 heading. |
| idempotent interpretation | Final L17, L35; Rewrite L10, L18 | Explained only in Section 6 (Final L143; Rewrite L73): "Borrowed from math and computing, an idempotent step returns the same structural result when run again." |
| verbatim | Final L15, L21, L41 | Used as a label for checklist-style review before the numeracy discussion explains verbatim versus gist. |
| refactor / refactoring | Final L5 abstract, L21, L41 | Used as a technical metaphor without a plain gloss. Rewrite L21: "cognitive change works by refactoring earlier skills." |
| phenomenological, cognitive, coordinative | Final L29; Rewrite L15 | Pointed to Note 1, which says the pairing "represents an interpretive reading" (Rewrite L120). The reader is sent to a note for the meaning. |
| quad | Final L23 roadmap; Rewrite L84 | Introduced in Section 7.1 as a four-node system, but the roadmap uses it earlier. |
| causal share | Final L167, L173; Rewrite L84, L86 | Never explained in deal terms. It comes from the lab models. |
| gist | Final L21; Rewrite L11 | Explained through quotations from Reyna and Brainerd in Section 2 (Final L41; Rewrite L21), after earlier use in the contributions paragraph. |

## 3. Lab-specific terms the reader does not need

These can be cut or reduced to one short plain note that says the formal models are analogies and do not test real deals.

- "small-N computational models" / "small-N formal models": Final L25, L65, L87, L115, L231, L241; Rewrite L13, L24, L33, L45, L58, L116, L121.
- "Boolean" models: Final L231, L241; Rewrite L58, L116, L121. Rewrite L58: "six-unit controller-intermediary-worker Boolean models".
- "integrated information": Final L47, L241; Rewrite L24, L121.
- "Shapley or Pearl blame attribution": Final L231, L241; Rewrite L116, L121. Rewrite L116: "mathematical causal irreducibility inside a mediated triad tracks poorly against Shapley or Pearl blame attribution".
- "in-silico analogies": Final L231; Rewrite L116.
- "human causal share" and "human actual-causation share": Final L87, L167, L173; Rewrite L45, L84, L86.
- "Author (2026)", the anonymized repository snapshot: cited 15 times in each draft. Keep anonymity, but cite it sparingly, and do not let it carry claims about real deals.
- "channel-noise opacity" and "structural causal irreducibility": Final L45; Rewrite L23. The distinction can be kept only if it is stated in deal terms, for example a broken search tool versus a platform whose rules neither side can change.
- "barbell": Final L161, L199, L223; Rewrite L81, L100, L112. Explain it as surplus gathering at both ends, scarce principals and platform vendors, or replace it.

## 4. Structural problems

1. The abstract and introduction carry theory labels before the theory section. See Section 2 above.
2. The introduction stacks questions. Final L17 and L19 pose seven questions. Rewrite L10 poses four numbered questions plus boundaries and a market consequence.
3. The roadmap is a list of section contents rather than a statement of the argument (Final L23; Rewrite L12).
4. Section 2 spends much of its space on quotations and on Ong, whom a management reader does not need. Ong is named in both drafts (Final L41 and L139; Rewrite L21 and L71). The standing theory says the move from literacy to algorithmacy follows the numeracy model, not Ong. The contrast can be dropped or reduced to a short clause.
5. Section 7 combines boundary conditions, a four-party case, market feedback, and intermediary economics under one heading, "Boundary Conditions and Market-Level Implications" (Final L159; Rewrite L80). Each subsection should open by saying how it relates to the core claim.
6. Figure placement. The final paper has no figure markers; only "INSERT TABLE I ABOUT HERE" appears (Final L205). The rewrite marks Figure 1 at L34, Figure 2 at L59, Figure 3 at L97 immediately after Proposition 7 (L93), and Table I at L103. Keep Roger's placement: Figure 3 immediately after Proposition 7.
7. The four cooptation modalities are framed as a proposal in the final paper (Final L103: "This four-modality taxonomy is a conceptual proposal developed here"). The rewrite says "I sort cooptation into four modalities" (Rewrite L52) without calling the four modalities a proposal. The redo must frame threat, blackmail, inspiration, and reason as Roger's proposal.
8. Length. The rewrite is about 9,700 words including its line 1 note, below the JMS floor of 10,000 words including references. The added length should come from plain explanation of the core concepts and stronger anchoring in the transactions literature, not from more labels.
9. Disclosure. The final paper has a placeholder that names Roger (Final L25). The rewrite states tool use in the introduction (Rewrite L13) and names Claude, Gemini, and Grok. Keep the disclosure, keep it anonymized for review, and keep Roger's placeholder for his own review.
10. Reference issue. Both drafts list Stark and Pais (2020) as Sociologica, 14, 57-80 (Final L321; Rewrite L161). The publisher page for DOI 10.6092/issn.1971-8853/12221 gives volume 14, issue 3, pages 47-72. See the citation table.

## 5. Citation check for Roger's rewrite

The rewrite has 43 reference entries (L125-L167). Its reference list is identical to the reference list of 06_FINAL.md, entry for entry. In-text citation keys and reference entries match one to one: 43 cited, 43 listed, none cited without an entry, none listed without a citation.

Method: each reference was matched to a DOI recorded in the earlier project's verified registry (/workspace/jms-ai-corporate-transactions-paper/pipeline/02_RESEARCH_SYNTHESIS.md) and looked up on Crossref by DOI, one request at a time, with curl -m 15. Crossref query searches returned HTTP 429 throughout, so DOI lookups were used. Where Crossref did not return a record, the DOI resolver or arXiv was checked. Crossref's "issued" year is sometimes the online-first year; the print year is given where it differs.

Result: no fabricated reference was found. 40 references resolve and match on authors, title, journal, volume, and pages, allowing for online-first years. One reference resolves but has a page mismatch (Stark and Pais, 2020). One resolves on arXiv (Hübers et al., 2026). One is a web page (Wiley, 2026). One is the anonymized lab source (Author, 2026), which cannot be checked externally. None is left UNCHECKED.

| Line | Reference in rewrite | Check | Result |
|---|---|---|---|
| 125 | Ananny and Crawford (2018), New Media & Society, 20, 973-989 | Crossref 10.1177/1461444816676645 | Resolves. Matches. Crossref issued year 2016 is online first; volume year 2018 matches. |
| 126 | Author (2026), Computational Models of Triadic Mediation and Cooptation, anonymized repository snapshot | No external record expected | Anonymized lab source. Not checkable externally. Keep anonymized and cite sparingly. |
| 127 | Boone and Mulherin (2007), The Journal of Finance, 62, 847-875 | Crossref 10.1111/j.1540-6261.2007.01225.x | Resolves. Matches. |
| 128 | Brauer and Wiersema (2018), Journal of Management, 44, 218-248 | Crossref 10.1177/0149206317734900 | Resolves. Matches. Issued 2017 online first; print year 2018. |
| 129 | Burrell (2016), Big Data & Society, 3, 1-12 | Crossref 10.1177/2053951715622512 | Resolves. Matches authors, title, journal, volume. |
| 130 | Campbell, Sirmon and Schijven (2016), Academy of Management Journal, 59, 163-187 | Crossref 10.5465/amj.2013.0663 | Resolves. Matches. |
| 131 | Cao, Jiang, Yang and Zhang (2023), The Review of Financial Studies, 36, 3603-3642 | Crossref 10.1093/rfs/hhad021 | Resolves. Matches. |
| 132 | Chalmers, Hunt, Pachidi, Potočnik and Townsend (2026), Journal of Management Studies, 63, 285-314 | Crossref 10.1111/joms.70063 | Resolves. Matches. Cite in the third person for anonymity. |
| 133 | Coff (1999), Organization Science, 10, 144-161 | Crossref 10.1287/orsc.10.2.144 | Resolves. Matches. |
| 134 | Dogruel, Masur and Joeckel (2022), Communication Methods and Measures, 16, 115-133 | Crossref 10.1080/19312458.2021.1968361 | Resolves. Matches. Issued 2021 online first; volume year 2022. |
| 135 | Doshi, Bell, Mirzayev and Vanneste (2025), Strategic Management Journal, 46, 583-610 | Crossref 10.1002/smj.3677 | Resolves. Matches. Issued 2024 online first; volume year 2025. |
| 136 | Feldman, Gilson and Villalonga (2014), Strategic Management Journal, 35, 1446-1463 | Crossref 10.1002/smj.2169 | Resolves. Matches. Issued 2013 online first; volume year 2014. |
| 137 | Gatrell, Muzio, Post and Wickert (2024), Journal of Management Studies, 61, 739-751 | Crossref 10.1111/joms.13045 | Resolves. Matches. |
| 138 | Graebner (2009), Academy of Management Journal, 52, 435-472 | Crossref 10.5465/amj.2009.41330413 | Resolves. Matches. |
| 139 | Graffin, Haleblian and Kiley (2016), Academy of Management Journal, 59, 232-252 | Crossref 10.5465/amj.2013.0288 | Resolves. Matches. |
| 140 | Heimeriks, Schijven and Gates (2012), Academy of Management Journal, 55, 703-726 | Crossref 10.5465/amj.2009.0572 | Resolves. Matches. |
| 141 | Hendershott, Jones and Menkveld (2011), The Journal of Finance, 66, 1-33 | Crossref 10.1111/j.1540-6261.2010.01624.x | Resolves. Matches. |
| 142 | Hübers et al. (2026), From Data Room to Report, arXiv:2611.34120v1 | arXiv abstract page, HTTP 200 | Resolves. Title matches. All 14 authors match in order, with diacritics. arXiv date 2026/11/25. |
| 143 | Jansen (2020), Journal of Accounting Research, 58, 1203-1248 | Crossref 10.1111/1475-679X.12335 | Resolves. Matches. |
| 144 | Kaul, Nary and Singh (2018), Strategic Management Journal, 39, 1268-1298 | Crossref 10.1002/smj.2759 | Resolves. Matches. |
| 145 | Kellogg, Valentine and Christin (2020), Academy of Management Annals, 14, 366-410 | Crossref 10.5465/annals.2018.0174 | Resolves. Matches. |
| 146 | Kumar, Dixit and Francis (2015), Strategic Management Journal, 36, 2111-2121 | Crossref 10.1002/smj.2349 | Resolves. Matches. |
| 147 | Long and Magerko (2020), CHI 2020 proceedings, 1-16 | Crossref 10.1145/3313831.3376727 | Resolves. Matches. |
| 148 | Lumineau, Long, Sitkin, Argyres and Markman (2023), Journal of Management Studies, 60, 1937-1961 | Crossref 10.1111/joms.12999 | Resolves. Matches. |
| 149 | Lumineau, Wang and Schilke (2021), Organization Science, 32, 500-521 | Crossref 10.1287/orsc.2020.1379 | Resolves. Matches. |
| 150 | March, Sproull and Tamuz (1991), Organization Science, 2, 1-13 | Crossref 10.1287/orsc.2.1.1 | Resolves. Matches. |
| 151 | Maula, Heimeriks and Keil (2023), Academy of Management Annals, 17, 546-585 | Crossref 10.5465/annals.2021.0073 | Resolves. Matches. |
| 152 | Mirzayev, Vanneste and Testoni (2025), SSRN Working Paper 5119314 | Crossref 10.2139/ssrn.5119314 | Resolves. Title and authors match. |
| 153 | Nary and Kaul (2023), Academy of Management Review, 48, 719-748 | Crossref 10.5465/amr.2020.0168 | Resolves. Matches. |
| 154 | Peters, Västfjäll, Slovic, Mertz, Mazzocco and Dickert (2006), Psychological Science, 17, 407-413 | Crossref 10.1111/j.1467-9280.2006.01720.x | Resolves. Matches. |
| 155 | Qu, Kumar and Tong (2026), Strategy Science, 11, 55-74 | Crossref 10.1287/stsc.2025.0418 | Resolves. Matches. |
| 156 | Rahman (2021), Administrative Science Quarterly, 66, 945-988 | Crossref 10.1177/00018392211010118 | Resolves. Matches. |
| 157 | Raisch and Krakowski (2021), Academy of Management Review, 46, 192-210 | Crossref 10.5465/amr.2018.0072 | Resolves. Matches. |
| 158 | Reyna and Brainerd (2023), Nature Reviews Psychology, 2, 421-439 | Crossref 10.1038/s44159-023-00188-7 | Resolves. Matches. |
| 159 | Schijven and Hitt (2012), Strategic Management Journal, 33, 1247-1268 | Crossref 10.1002/smj.1984 | Resolves. Matches. |
| 160 | Selznick (1948), American Sociological Review, 13, 25-35 | Crossref 10.2307/2086752 | Resolves. Authors, title, journal, and volume match. Crossref lists only the start page, 25. |
| 161 | Stark and Pais (2020), Sociologica, 14, 57-80 | Crossref DOI lookup returned 429; publisher page via doi.org 10.6092/issn.1971-8853/12221, HTTP 200 | Resolves. Authors, title, journal, and volume match. PAGE MISMATCH: publisher metadata gives pages 47-72, issue 3. The rewrite and the final paper give 57-80. Correct to 47-72 after Stage 2 confirms. |
| 162 | Stark and Vanden Broeck (2024), Organization Theory, 5, 1-24 | Crossref 10.1177/26317877241257213 | Resolves. Matches. The standing theory record uses the article number form; pages 1-24 are as printed in the earlier project. |
| 163 | Vuori, Laamanen and Zollo (2023), Journal of Management Studies, 60, 1341-1381 | Crossref 10.1111/joms.12891 | Resolves. Matches. Issued 2022 online first; print year 2023. |
| 164 | Watkins and Stark (2018), Sociologica, 12, 65-80 | Crossref DOI lookup returned 404; publisher page via doi.org 10.6092/issn.1971-8853/8364, HTTP 200 | Resolves at the publisher. Title, authors, volume 12, pages 65-80 match. |
| 165 | Welch, Pavićević, Keil and Laamanen (2020), Journal of Management, 46, 843-878 | Crossref 10.1177/0149206319886908 | Resolves. Matches. Issued 2019 online first; print year 2020. |
| 166 | Wiley (2026), Best Practice Guidelines on Research Integrity and Publishing Ethics | Web page, HTTP 200 | Resolves as a web page. Not a Crossref record. |
| 167 | Zollo and Singh (2004), Strategic Management Journal, 25, 1233-1256 | Crossref 10.1002/smj.426 | Resolves. Matches. |

Flags for the stages:

- Stark and Pais (2020): page range 57-80 does not match the publisher's 47-72. Treat as a metadata error to correct, not a fabricated source.
- Author (2026): anonymized and not externally checkable. Use only as analogy.
- Claims attributed to sources should still be checked against the sources in Stages 1 and 2. This check confirms that the references exist and that their bibliographic details match, except for the page mismatch above. It does not confirm that each in-text claim is supported.

## 6. Roger's figures and Table I

All four images are fixed. Do not change their content, labels, or layout.

Figure 1. From Dyadic Literacy to Triadic Algorithmacy in Corporate Transactions. Three panels in a left-to-right sequence, joined by arrows. Panel 1, "Oracy (Direct Dyad)": Party A (Seller) and Party B (Buyer) joined by a two-way arrow. Below: Environment: Ostensive, parochial; Skills: Speaking and hearing; Move: Sensemaking; Record: Memory. Panel 2, "Literacy (Moderated Dyad)": Party A (Seller) and Party B (Buyer) connected through a central box, "Static Text & Contracts". Below: Environment: Symbolic, representational; Skills: Reading and writing; Move: Deconstruction; Record: Text. Panel 3, "Algorithmacy (Möbius Triad)": Mediator S (AI VDR & Vendor) at the top, Party A (Seller) and Party B (Buyer) below, linked by arrows, with a Möbius loop labelled "No Clear Inside/Outside". Below: Conditions: Conversion, Joinder, Retained Terms; Skills: Intent specification, idempotent interpretation; Move: Governance tracking; Record: Platform. The rewrite's line 1 note says the header keeps "Literacy" as the label for the document-based mode.

Figure 2. Four Cooptation Modalities Across the Deal Lifecycle. Two columns. Left, "Coercive Blends (Proposition 3)": Threat, "Explicit rule penalties; hard VDR shutoffs and bid lockouts"; Blackmail, "Covert leverage: asymmetric dwell-time telemetry and Q&A throttling"; arrow down to "Short-Term Bidding Concessions" leading to "Deeper Trust Asymmetry & Integration Resistance". Right, "Deliberative Blends (Proposition 4)": Inspiration, "Curated synergy narratives, dashboards, and status framing"; Reason, "Jointly auditable materiality thresholds and verifiable triggers"; arrow down to "Shared Verification Norms" leading to "Sustained Cross-Boundary Coordination & Agency". Bottom bar: "Shared Triadic Anchor: Conversion | Joinder | Retained Terms (All Agency Remains Human)".

Figure 3. Boundary Topologies in AI-Mediated Corporate Transactions. Four panels. A, "Flagship Shared Triad (P1)": Seller and Buyer linked to each other and both linked to "Shared AI VDR"; caption "Asymmetric taxonomy and telemetry rules". B, "Dual-Copilot Quad (P6)": Buyer above Buyer Copilot, Seller above Seller Copilot/VDR, with a dashed "Agent-to-Agent Sync" link between the copilots; caption "Private focus vs. eroded human causal share". C, "Off-Platform Oracy Bypass (P6)": Buyer Executive and Seller Executive linked by a curved "Executive Backchannel" arrow, with a dashed "VDR Platform" box below; caption "Breaks Möbius closure; reintroduces trust risk". D, "Recursive Market Loop (P7)": "Acquirer AI Foresight & Machine-Readable Disclosures" and "Automated Market Readers & Algorithmic Pricing" linked by two curved arrows forming a loop; caption "Amplifies narrative herding and risk-taking". Placement: immediately after Proposition 7.

Table I. Comparative Differentiation of Algorithmacy Against Rival Explanations and Neighbor Constructs. Four columns: Construct or Rival; Category; Core Premise; Algorithmacy Discriminator. Nine rows. Rival 1, Information economics & TCE (Coff, 1999; Jansen, 2020): "AI lowers search and contracting costs" versus "Bargaining power shifts to VDR rule controller; earnouts persist". Rival 2, Human-in-the-loop augmentation (Hübers et al., 2026): "Provenance preserves lawyer judgment" versus "Anchoring rises and overrides fall under auction deadlines". Rival 3, Transparency & XAI remediation (Ananny & Crawford, 2018): "Audit logs restore counterparty symmetry" versus "Compliance rituals deepen reliance without shared control". Rival 4, Routine intermediary substitution (Nary & Kaul, 2023): "AI replaces advisory labor; dyad holds" versus "Mid-tier tasks commoditize; surplus shifts to principals & nodes". Neighbor 1, Algorithmic management (Stark & Vanden Broeck, 2024): "Platforms coopt labor via control rules" versus "Focuses on strategic principals negotiating firm boundaries". Neighbor 2, Algorithmic & AI literacy (Long & Magerko, 2020): "Technical rule knowledge empowers users" versus "Technical literacy fails without gist & governance tracking". Neighbor 3, Legibility & explainability (Burrell, 2016): "Opacity is a curable disclosure deficit" versus "Opacity is structural; legibility can shrink human agency". Neighbor 4, Automation-augmentation paradox (Raisch & Krakowski, 2021): "Focal manager balances AI takeover" versus "Widens unit to triad where shared tools coopt both sides". Neighbor 5, Blockchain governance (Lumineau et al., 2021): "Deterministic code enforces terms" versus "Addresses probabilistic AI governed by cooptation modalities".

Note: the table embedded in 06_FINAL.md (L335-L349) has five columns, including "Predicted Deal Outcome" and "Observable Discriminator", and differs in some citations from Roger's image. Roger's image is the fixed Table I for the redo.

## 7. What the redo should change

- Rebuild the opening so a JMS reader meets the deal problem and the transactions literature before the theory labels.
- Explain algorithmacy, the Möbius form, cooptation, and the numeracy model in plain management terms, with deal examples, before using them.
- Cut lab terms the reader does not need.
- Shorten propositions to single relational sentences.
- Use "we", as JMS contributors do.
- Keep Roger's rewrite as the content baseline, keep his figures and Table I fixed, and place Figure 3 immediately after Proposition 7.
- Frame the four cooptation modalities as Roger's proposal.
- Correct the Stark and Pais (2020) page range after confirmation.
