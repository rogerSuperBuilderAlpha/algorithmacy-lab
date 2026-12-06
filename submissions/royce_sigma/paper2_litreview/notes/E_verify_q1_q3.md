# E. Verification of Gemini leads, Q1–Q3 (run 2, 4 Dec 2026)

Source checked: `gemini/GEMINI_REPORT_2026-12-04.md`, lines 9–104 (Q1, Q2, Q3 sections and tables).
Every field below comes from a record or text fetched on 4 Dec 2026 in this task. Nothing is from
model memory. Local copies: `/private/tmp/claude-501/s/162770708013/scratchpad/src/run2/E/`
(scratchpad; PDFs plus `pdftotext -layout` .txt files). Quotes were matched by script against the
.txt (ignoring line-break hyphenation and whitespace) and every match then read in context by eye.
Page locators are the printed page of the copy named. Nothing here enters a draft until hand-checked.

Status keys. Record: CONFIRMED / CORRECTED / NOT FOUND. Quote: VERBATIM / DIFFERS / NOT LOCATED.
"Verbatim" tolerates only straight-vs-curly quotes and a nested-quote change from " to ' (noted).

---

## 1. Scorecard

| Lead | Gemini claim (short) | Record status | Read depth (mine) | Quote status | Notes |
|---|---|---|---|---|---|
| Torrecilla-Pinero 2026 | P&T 39(3) Art. 135; Theorem 1 quote p. 17 | CONFIRMED | Full text (Springer VoR PDF) | VERBATIM; locator wrong (p. 16, §4.1, not p. 17) | |
| Stader 2024 | P&T 37(1) Art. 21; 3 quotes via Lindia | CONFIRMED | Full text (Springer VoR PDF) | Main quote DIFFERS (spliced); "range…" quote DIFFERS (extra comma; Lindia's wording); "reflected prejudiced use" VERBATIM | Gemini's main "Stader p. 15" quote does not exist in Stader or Lindia |
| Lindia 2024 | P&T 37(1) Art. 38; simulacrum quote §3 pp. 4–5 | CONFIRMED | Full text (Springer VoR PDF) | VERBATIM (§3, p. 4 only) | |
| Goshu & Ridwan 2026 | LingLit 7(3):190–200; DOI "…231148421" | CORRECTED (DOI) | Full text (journal PDF) | §4.1 quote VERBATIM (nested quotes changed); Table 1 cells VERBATIM; locator wrong (p. 195, not 196) | Gemini DOI string does not resolve; correct DOI 10.5281/zenodo.23114842. "Architecting Human Oversight, 2026" has no entry in the reference list |
| Goodlad 2023 | Critical AI 1(1–2); epigraph quote preprint p. 1 | CONFIRMED | Full text of preprint PDF (criticalai.org); VoR blocked | VERBATIM (nested quotes changed) | Quote is an epigraph from the journal proposal, not Goodlad's own sentence (Gemini says so) |
| Grozdanovski | IJLET, n.d., no DOI, pp. 156–181+, footnotes to 2022 | CORRECTED (journal name, year, issue, DOI, pages) | Full text (journal PDF) | VERBATIM (p. 181) | Journal is *International Journal of Law, Ethics, and Technology*, vol. 2024 no. 2, pp. 156–263, DOI 10.55574/tqcg5204; footnotes cite Jan 2024 |
| Smith 2019 | MIT Press, ISBN 9780262043045, 179 pp., ebook 9780262355216 | CONFIRMED (title, author, publisher, year, print ISBN); page count and ebook ISBN DIFFER | Record only | not checked (not opened) | Crossref DOI 10.7551/mitpress/12385.001.0001 lists electronic ISBN 9780262355209; Open Library 184 pp. |
| Razeghi 2026 | arXiv:2609.00334v1; quote §§1.2–1.3 pp. 4–6 | CONFIRMED | Full text (arXiv PDF v1) | VERBATIM; locator wrong (Abstract, p. 1) | "cover date 2 Sept 2026" not in arXiv record (submitted 2 Aug 2026) |
| de Souza et al. 2026 | arXiv:2606.04152; "verify any claim" quote §4 pp. 3–4 as authors' instruction | CONFIRMED | Full text (arXiv PDF v1) | VERBATIM, but MISATTRIBUTED: the words are Claude's "verdict" quoted by the authors | "Do not infer approval from silence" VERBATIM (§6 p. 8); "fluency is not fidelity" VERBATIM (Abstract p. 1; §6 p. 8) |
| Papyshev 2025 | Data & Policy 7, e30; DOI "10.1017/dap.2025.95" | CORRECTED (DOI) | Full text (Cambridge VoR PDF) | Both quotes VERBATIM; main quote locator wrong (e30-2, not e30-1) | "…95" returns DOI Not Found; correct DOI 10.1017/dap.2025.9 |
| Ferrario 2026 | M&M 36(1) Art. 5, online 15 Dec 2025; "Peirce, Dewey, James absent"; "ordinary practical sense" | CONFIRMED (record); Gemini's content claim WRONG | Full text (Springer VoR PDF) | Main quote VERBATIM (§1, pp. 2–3) | Peirce cited 3 times; author says "pragmatic" means "an orientation rooted in the pragmatist tradition" (§3.1, pp. 7–8). Dewey and James absent (0 hits) |
| Romele, Severo & Furia | AI & Society 35(1):73–86 (online 2018) | CONFIRMED | Full text (HAL MS, 31 pp. PDF) | VERBATIM (MS p. 4) | HAL copy is labelled submitted version by OpenAlex; Gemini calls it "accepted" |
| Romele 2019/2020 | Routledge, 2020 [published Oct 2019], 176 pp. | CORRECTED (date per record: 10 Oct 2019; 167 pp. per Open Library) | Record only | not checked | Ebook DOI 10.4324/9780429331893 |
| Henrickson & Meroño-Peñuela 2022 | Configurations 30(2):115–139 | CONFIRMED (record lists "Meroño-Peñuela", hyphenated) | Full text (White Rose AAM) | VERBATIM (PDF p. 14 of 31) | |
| Scanlan 2010 | TCSPS 46(2):178–201; abstract quote | CONFIRMED | Abstract only (OpenAlex) | Near-VERBATIM: "Ph.D." not "Ph. D."; "∑-system" (summation sign) | Gemini's gloss (F/O relations; "proving Royce could not") goes beyond the abstract |
| Crouch 2010 | TCSPS 46(2):155–177 | CONFIRMED | Abstract only | none given | |
| Burch 2010 | TCSPS 46(2):221–241 | CONFIRMED | Abstract only | none given | SEP: no full exposition of Σ exists; Gemini's "formally completing System Σ" is not supported by SEP |
| Pratt 2010 "Politics of Disjunction" | MUSE 396807, no DOI | CONFIRMED; DOI found: 10.2979/tra.2011.46.2.202, pp. 202–220 | Abstract only | VERBATIM except OpenAlex text reads "System ΣΣ" (encoding artefact) | |
| Pratt 2007 HPL | 28(2):133–150 | CONFIRMED (title per Crossref: "'New continents': The logical system of Josiah Royce") | Abstract only | none given | SEP bibliography gives a different subtitle ("The Future of Royce's Logic") |
| HPL addenda 2007 | author unknown, vol. 28 | CORRECTED (author found) | Metadata only | none given | Author: I. Grattan-Guinness; HPL 28(3):265–266 |
| Burch 1987 | TCSPS 23(2):173–204 | CONFIRMED via SEP bibliography + OpenAlex W157933464 (year only) | Metadata only | none given | JSTOR stable URL NOT FOUND (JSTOR and PhilPapers blocked bots) |
| Lewis 1916 | Phil Review 25(3):407–419 | CONFIRMED; DOI found: 10.2307/2178272 | Metadata only | none given | Crossref gives first page 407 only; 407–419 from SEP bibliography |
| SEP "Josiah Royce" | §3.1 quote; Sheffer critique | CONFIRMED (Parker & Pratt; substantive revision 15 Jan 2026) | Full text of §3 and notes | §3.1.1 quote VERBATIM | SEP says Sheffer "challenged", not "disproved" (note 13) |

Counts. Records (23 leads): 18 CONFIRMED (two of them with a DOI found that Gemini lacked: Pratt
2010, Lewis 1916; Smith 2019 confirmed with differing page count and ebook ISBN), 5 CORRECTED (Goshu &
Ridwan DOI; Grozdanovski journal/year/issue/pages/DOI; Papyshev DOI; Romele book year and pages;
HPL addenda author), 0 NOT FOUND (only Burch 1987's JSTOR URL was not found).
Quotes checked (23): 20 VERBATIM, of which 4 leads carry a wrong locator (Torrecilla p. 16 not 17;
Goshu & Ridwan p. 195 not 196; Razeghi Abstract p. 1 not §§1.2–1.3; Papyshev e30-2 not e30-1) and 1
is misattributed (de Souza: Claude's verdict, not the authors' instruction); 3 DIFFERS (Stader
spliced thesis; Stader comma; Scanlan "Ph. D."/"Σ"); 0 NOT LOCATED. Not checkable: Smith Preface
quote, Romele book-review quote (no text opened).

---

## 2. Per-lead entries

### Q1

**Torrecilla-Pinero, Jesús A. (2026).** Judgment Cannot Be Delegated: A Subject-Preserving Framework
for AI Governance. *Philosophy & Technology*, 39(3), Article 135. Published online 7 Jul 2026; issue
Sept 2026 (Crossref). CC BY 4.0. DOI 10.1007/s13347-026-01140-2. Read: full text, Springer VoR PDF
(29 pp.).
- Theorem 1, §4.1 "Theorem 1: Non-Delegability", p. 16 (Gemini: p. 17): "In any domain where a
  decision bears constitutively on the dignity of a person—where what is at stake is the treatment of
  someone as a person rather than a thing—the decision may not be delegated to an algorithmic system.
  The system may inform, recommend, or flag; it may not decide." VERBATIM.
- Verification as a human task? The paper frames the line as assistance vs delegation, not checking.
  p. 15: "An AI system has been delegated to when the institutional arrangement is such that the model
  output functions as the effective decision—when the human “in the loop” is there as a formality, and
  deviation from the algorithmic recommendation requires justification while compliance does not."
  The word "verif-" appears only in the author's own methodological check (§3 close). Gemini's
  reading (targets delegation, not generate-then-verify) holds on this text.

**Stader, Daniel (2024).** Algorithms Don't Have A Future: On the Relation of Judgement and
Calculation. *Philosophy & Technology*, 37(1), Article 21. Published online 15 Feb 2024. CC BY 4.0.
DOI 10.1007/s13347-024-00705-3. Read: full text, Springer VoR PDF (29 pp.; primary text opened this run).
- Gemini's main quote "Algorithms, as purpose-embedded entities, can only be used in a prejudiced
  way" (attributed to Stader p. 15): DIFFERS. It splices Stader's second and third theses:
  - p. 14 (second thesis): "Algorithms, as purpose-embedded entities, emerge from clusters of
    judgements."
  - p. 15 (third thesis): "The outputs of algorithms can only be used in a prejudiced way."
  Lindia (p. 3) quotes both correctly, so the splice is Gemini's.
- "the range, the transparency, and the possibilities of judgement" (Gemini, citing Stader p. 3):
  DIFFERS. Stader p. 3 reads "computational infrastructures alter the range, the transparency
  and the possibilities of judgement" (no comma after "transparency"). Lindia p. 1 adds the comma
  when quoting.
- "reflected prejudiced use": VERBATIM, pp. 22 and 25; e.g., p. 25: "To use the tool in a reflected
  prejudiced way means to be aware of these conditions, limitations and problems".
- Gemini's "purpose-embedded (p. 13)": the thesis is on p. 14; p. 13 holds the first thesis (per
  Lindia p. 3).
- Verification? No hit for "verif" or "check" in the text. Abstract (p. 1): "it is argued that human
  judgement is not and cannot be replaced by calculation, but that it is human judgement that
  contextualises computational structures and gives them meaning and purpose." Gemini's reading
  (no verificationist model named) holds.

**Lindia, Matthew S. (2024).** Algorithms Don't Have A Past: Beyond Gadamer's Alterity of the Text
and Stader's Reflected Prejudiced Use. *Philosophy & Technology*, 37(1), Article 38 (Commentary).
Published online 4 Mar 2024. CC BY 4.0. DOI 10.1007/s13347-024-00728-w. Read: full text (6 pp.).
- §3 "Calculation and Plurality", p. 4: "There is no original judgement to which the output of the
  algorithm can be traced; in this sense, the output is an ossification of a matrix of judgements,
  not any single item in particular. In this sense, the algorithmic judgement is a simulacrum, the
  production of a copy without original." VERBATIM (all on p. 4; Gemini: pp. 4–5).
- Structural/exemplary prejudices: Abstract p. 1 and §4 "Otherwise than Transparency: Structural and
  Exemplary Prejudices", pp. 4–5. Confirmed.
- No hit for "verif" or "check".

**Goshu, Belay Sitotaw, & Ridwan, Muhammad (2026).** The Humanities in the Loop: Critical
Perspectives on Artificial Intelligence and the Future of Language and Literature. *LingLit Journal:
Scientific Journal of Linguistics and Literature*, 7(3), 190–200 (PDF header: "Vol. 7, No. 3,
September 2026"; OJS citation_date 2026/10/03). DOI **10.5281/zenodo.23114842** (DataCite record
resolves; DOI printed in PDF header). Gemini's "10.5281/zenodo.231148421" returns DOI Not Found.
Publisher per DataCite: Britain International for Academic Research Publisher (BIAR-Publisher).
Read: full text, journal PDF (11 pp.).
- §4.1 "The Stakes of 'Humanities in the Loop'", p. 195 (Gemini: p. 196): "Where conventional
  approaches position human oversight as verification of outputs and exception handling within
  operational layers, a "governance checkbox" that risks becoming what recent scholarship identifies
  as an external layer rather than a first-class architectural concern (Architecting Human
  Oversight, 2026), Goodlad (2023) advocates constitutive participation in design and evaluation.
  The epistemic shift from technical verification to parole-centered analysis and vouloir-dire
  reframes the risk addressed: not merely automation bias or unsafe autonomy, but the reduction of
  judgment to calculation that Weizenbaum (1976) and Arendt both diagnosed." Gemini's excerpt is
  VERBATIM (it changed the inner double quotes to single and elided with "...").
- Table 1, p. 195, column "Conventional 'Human in the Loop'": Primary function "Verification of
  outputs; exception handling"; Epistemic foundation "Technical verification; accuracy metrics".
  VERBATIM.
- "Architecting Human Oversight, 2026" is cited in-text three times (pp. 191, 195) but has no entry
  in the reference list. Gemini's "could not be traced" stands.
- The authors are at a physics department (Dire Dawa) and an Islamic university (UIN Sumatera
  Utara) per the PDF; the piece is a review of Goodlad (2023).

**Goodlad, Lauren M. E. (2023).** Editor's Introduction: Humanities in the Loop. *Critical AI*, 1(1–2).
Duke University Press, Oct 2023. DOI 10.1215/2834703X-10734016. Read: full text of the preprint PDF
`criticalai.org/wp-content/uploads/2023/09/CAI112_01Goodlad_1pp-1-1.pdf` (11 pp., typeset proof,
header "08/22/23"). VoR at read.dukeupress.edu blocked (Cloudflare 403). UNVERIFIED against VoR.
- Preprint p. 1, epigraph: "Although there is increasing talk of making AI “ethical,”
  “democratic,” “human-centered,” and “responsible,” these conversations suffer from a lack of
  cross-disciplinary dialogue, critical understanding, and public engagement." attributed to
  "—Excerpt from the proposal for a new interdisciplinary journal to be named Critical AI". VERBATIM
  (Gemini nested quotes changed). Not Goodlad's own sentence.
- Title pun, p. 1: "You will of course recognize the pun on “human in the loop,” a common feature in
  the design of automated systems." Footnote 2 (p. 6): "Golden’s (2022) wiki deﬁnes human in the loop
  as the incorporation of “human intelligence in the process of creating and testing machine
  learning-based models.”" "verif" does not occur in the preprint.

**Grozdanovski, Ljupcho (2024).** The Explanations One Needs for the Explanations One Gives—The
Necessity of Explainable AI (XAI) for Causal Explanations of AI-Related Harm: Deconstructing the
'Refuge of Ignorance' in the EU's AI Liability Regulation. *International Journal of Law, Ethics, and
Technology*, vol. 2024, no. 2, 156–263 (Crossref: issued 28 May 2024; publisher La Nouvelle Jeunesse;
ISSN 2769-7150). DOI **10.55574/tqcg5204** (printed on ijlet.org/a425 article page; resolves).
Archive page lists it under "VOL 2024 NO 2 SPRING 2024" and states "Volumes in IJLET PDFs and on
this website use the issue year." Read: full text PDF (108 pp.).
- CORRECTIONS to Gemini: journal name ("International Journal of Law and Emerging Technologies" is
  wrong); year 2024, not n.d.; DOI exists; pages 156–263; footnotes run to Jan 2024 (e.g., "last
  accessed on 23 Jan. 2024"), not 2022.
- §I.A.1, p. 181: "This penchant for objectivism is particularly visible in the verificationist
  strands on explanations. However superficial they might seem - compared to the cognitive depths
  that knowledge proper aspires to reach - explanations remain fact-correspondent that is, pertain to
  an object of explanation that is material, tangible and verifiable" VERBATIM. (I did not confirm the
  §I.A.1 heading by eye; page confirmed.)

**Smith, Brian Cantwell (2019).** *The Promise of Artificial Intelligence: Reckoning and Judgment*.
MIT Press. Crossref book DOI 10.7551/mitpress/12385.001.0001, issued 8 Oct 2019, electronic ISBN
9780262355209. Open Library (ISBN 9780262043045): MIT Press, 2019, 184 pp. Record only; no text
opened; Gemini's Preface quote UNVERIFIED. Gemini's "179 pp." and ebook ISBN "9780262355216" are not
supported by either record.

### Q3

**Razeghi, Behrooz (2026).** Human–AI Co-Interpretation for Responsible AI: A Hermeneutic
Perspective. arXiv:2609.00334v1 (submitted 2 Aug 2026, per arXiv API). Read: full text, v1 PDF.
- Abstract, p. 1 (Gemini: §§1.2–1.3, pp. 4–6): "LLM outputs are treated as candidate readings,
  whereas hermeneutic understanding is reserved for accountable human interpreters situated in
  disciplinary historical-linguistic traditions." VERBATIM; appears only in the abstract.
- §1.2, p. 5: "LLMs are better described as proposal-generating instruments within a two-stage
  interpretive loop (model generation followed by human appropriation)". VERBATIM.
- Verification retained? Yes. §1.1, p. 3: "users over-accept fluent outputs and under-exercise
  interpretive responsibility—for example, by not checking supporting passages, not soliciting
  alternative readings, and not contesting scope or value assumptions." §6.5, p. 30: "similar
  guidelines can embed these interpretive skills into routine tasks such as verifying the provenance
  of AI-generated content". Gemini's reading holds.

**de Souza, Clarisse; Barbosa, Gabriel; Barbosa, Simone Diniz Junqueira; Betts, Bárbara; Cerqueira,
Renato; Ferreira, Juliana Jansen (2026).** Thinking Through Signs: PEEL as a Semiotic Scaffolding for
Epistemically Accountable AI-Enabled Research. arXiv:2606.04152v1 (submitted 2 Jun 2026; comment
"10 pages, 5 figuras"). PDF's ACM reference block: "ACM Trans. Manag. Inform. Syst. 00, 0, Article
111 (November 2026), 10 pages" (placeholder volume). Abstract calls it a "commentary". Read: full text.
- "researchers should treat AI-3 outputs as structured finding aids and verify any claim they intend
  to cite against the original." §4, pp. 3–4: VERBATIM, but it is the closing sentence of a long
  quotation introduced as "We start PEEL’s description with Claude’s verdict when asked to compare the
  three summarizations:" (p. 3). The authors then write (p. 4): "In section 6 we provide evidence from
  Voyant’s analyses showing that Claude’s verdict is confirmed." Gemini's "explicitly instructs
  researchers" misattributes an AI output to the authors; cite as Claude's verdict, quoted and endorsed.
- §6, p. 8: "The instruction encoded in the skill — “Do not infer approval from silence” — is a design
  principle, not a prompt engineering trick." VERBATIM.
- §6, p. 8: "The second design implication is, thus: fluency is not fidelity, and the evaluation
  criteria applied to AI-enabled research outputs must go beyond coherence and readability to include
  measurable fidelity to source material." Also in Abstract, p. 1. VERBATIM.
- Verification retained? Yes, as measurement against source: Abstract, p. 1: "deterministic
  instruments must accompany AI tools; fluency is not fidelity; epistemic authority must be designed
  in, not assumed." Gemini's reading holds.

**Papyshev, Gleb (2025).** Reversing the logic of generative AI alignment: a pragmatic approach for
public interest. *Data & Policy*, 7, e30 (pp. e30-1–e30-15). Published online 10 Mar 2025. CC BY 4.0.
DOI **10.1017/dap.2025.9** (Gemini's "10.1017/dap.2025.95" returns DOI Not Found). Read: full text.
- p. e30-2 (Gemini: e30-1): "the key proposition being the introduction of inductive evidence-based
  principle derivation instead of the deductive normative rule-applications as a guiding
  principle." VERBATIM.
- p. e30-5: "the perception of the process of inquiry as the transformation of something
  indeterminate into something determined" VERBATIM.
- Gemini's "democratic verification of observed harms remains a core human role (p. e30-1)": the
  nearest text is the Policy Significance Statement, p. e30-1: "By analyzing instances where AI
  systems have failed or caused harm, developers can establish actionable, experience-based
  principles in a bottom-up manner. … This democratic process ensures accountability". The actors
  are developers deriving alignment principles from incidents, not humans checking outputs. The
  paper is about alignment design, not output oversight. Gemini's reading is a stretch; treat as
  UNSUPPORTED.

**Ferrario, Andrea (2026; published online 15 Dec 2025).** Being Pragmatic About Reliance and Trust
in Artificial Intelligence. *Minds and Machines*, 36(1), Article 5. CC BY 4.0. PDF header "Minds and
Machines (2026) 36:5"; Crossref issued 15 Dec 2025 (BibTeX year 2025). Cite as 2026 with online
date. DOI 10.1007/s11023-025-09754-9. Read: full text (21 pp.).
- §1, pp. 2–3: "We show that efficiency of appropriate reliance relations is equivalent to having
  high levels of trust in the AI due to either the optimization of invested resources, called
  ‘monitoring,’ or a strong confidence in the reliability of the system." VERBATIM (not in the
  abstract; Gemini's locator "Abstract / main text" is half wrong).
- §1, p. 3: "anchoring the concept in the longstanding tradition that sees it antithetical to
  monitoring (Baier, 1986; Dasgupta, 1988; Keren, 2014)." Confirmed.
- **Gemini error.** Gemini says Peirce, Dewey and James are "absent from the text" and "pragmatic"
  is used "in the ordinary practical/operational sense". Search of the full text: Peirce 3 hits,
  Dewey 0, James 0. §3.1 "Our Approach: Overview", pp. 7–8: "By ‘pragmatic’ we do not mean linguistic
  pragmatics, but an orientation rooted in the pragmatist tradition, where concepts are assessed by
  their relation and consequences for action—see Peirce’s idea of belief as action (Peirce, 1940) as
  well as more recent work on pragmatic ethics of AI (Coeckelbergh, 2020; Van Wynsberghe & Robbins,
  2014)." Reference list: "Peirce, C.S. (1940). How to make our ideas clear." So it is not a false
  positive for pragmatism; the engagement is thin (one sentence) but explicit. Gemini's claim that it
  does not recast oversight as interpretation holds: "interpret" and "oversight" do not occur.

**Romele, Alberto; Severo, Marta; Furia, Paolo (2020).** Digital hermeneutics: from interpreting with
machines to interpretational machines. *AI & Society*, 35(1), 73–86. Published online 30 Jun 2018;
issue Mar 2020. DOI 10.1007/s00146-018-0856-2. Read: full text of HAL hal-01824173v1 (submitted
26 Jun 2018; OpenAlex labels it submittedVersion). VoR not opened (paywalled).
- MS p. 4: "demonstrating how dealing with digital methods and digital objects for approaching
  specific entities such as political opinion is still a form of interpretation, no matter how
  automated and quantified these methods are." VERBATIM.
- MS p. 21 (autonomy claim): "The digital and hermeneutics are then entangled: the former questions
  the autonomy of the interpreter," Confirmed location.
- Verification? One hit, MS p. 15, about verifying tweet–candidate correlation (a research
  method, not oversight). Gemini's reading (does not make verification the core task) holds.

**Romele, Alberto (2019).** *Digital Hermeneutics: Philosophical Investigations in New Media and
Technologies*. Routledge. Crossref: ebook DOI 10.4324/9780429331893, issued 10 Oct 2019. Open
Library (ISBN 9780367353667): Taylor & Francis Group, 2019, 167 pp. Record only. Gemini's year 2020
and 176 pp. not supported by these records (the copyright-page year was not checked). Gemini's quote
is from a review; UNVERIFIED.

**Henrickson, Leah; Meroño-Peñuela, Albert (2022).** The Hermeneutics of Computer-Generated Texts.
*Configurations*, 30(2), 115–139. DOI 10.1353/con.2022.0008. Read: full text of White Rose AAM
(eprints 182902, "Accepted Version", 31-page PDF, no printed page numbers; page 1 is the repository
cover).
- PDF p. 14: "Computer-generated texts make clear that it is not enough to only consider authorial
  intention. Perhaps these texts necessitate another kind of approach: one that includes
  beyond-intention meaning." VERBATIM.
- "anticipation of perfection" and "participation in shared meaning": both on PDF p. 8.
- "verif" does not occur. Gemini's reading holds.

### Q2

**Scanlan, M. (2010).** Sheffer's Criticism of Royce's Theory of Order. *Transactions of the Charles
S. Peirce Society*, 46(2), 178–201. DOI 10.2979/tra.2011.46.2.178 (Crossref year 2010; DOI string
carries 2011). Read: abstract only (OpenAlex; Project MUSE 396806 blocked by captcha).
- Abstract: "Henry Sheffer in his 1908 Ph.D. thesis disproves the claim of his teacher Josiah Royce
  that he had shown how to define an asymmetric order relation in terms of a symmetric relation of
  incompatibility in his 1905 ∑-system." Gemini: "Ph. D." and "Σ-system": minor DIFFERS.
- Wording point. The abstract says Sheffer disproves Royce's claim *that he had shown how to define*
  the asymmetric relation from the symmetric one. Gemini's table turns this into "proving Royce could
  not formally define" it, and its prose maps it onto F- and O-relations. Neither the F/O labels nor
  an impossibility result appear in the abstract. UNVERIFIED beyond the abstract.

**Crouch, J. Brent (2010).** Between Frege and Peirce: Josiah Royce's Structural Logicism. TCSPS
46(2), 155–177. DOI 10.2979/tra.2011.46.2.155. Abstract only (OpenAlex): "Josiah Royce’s neglected
logical views provide a potentially viable alternative to the strict logicism of Russell and
Whitehead. This paper explores Royce’s logic, paying particular attention to its structure."

**Pratt, Scott L. (2010).** The Politics of Disjunction. TCSPS 46(2), 202–220. DOI
**10.2979/tra.2011.46.2.202** (found via Crossref; Project MUSE 396807). Pages: first page 202 per
Crossref; 202–220 per Semantic Scholar and SEP bibliography. Abstract only (OpenAlex). Gemini's
quoted sentence matches the abstract except that OpenAlex renders "System ΣΣ" (encoding artefact).

**Burch, Robert W. (2010).** Royce, Boolean Rings, and the T-Relation. TCSPS 46(2), 221–241. DOI
10.2979/tra.2011.46.2.221. Pages: 221 per Crossref; 221–241 per Semantic Scholar and SEP. Abstract
only (OpenAlex): "the paper proves correct Royce's major mathematical claims about the T-Relation …
Royce develops the concept of a Boolean Ring as well as an algebra that is in essence identical to
the Zhegalkin Algebra". SEP §3.4: "While Burch suggests the possibility of a full exposition of
System \(\Sigma\), apart from Royce’s own there is currently no such treatment available." This
contradicts Gemini's "formally completing System Σ" (sourced by Gemini to *The Relevance of Royce*,
which I did not check).

**Pratt, Scott L. (2007).** ‘New continents’: The logical system of Josiah Royce. *History and
Philosophy of Logic*, 28(2), 133–150 (Crossref, May 2007). DOI 10.1080/01445340701204175. Abstract
only. SEP's bibliography gives the title as "New Continents: The Future of Royce’s Logic"; use the
Crossref title.

**Grattan-Guinness, I. (2007).** From A.B. Kempe to Josiah Royce via C.S. Peirce: Addenda to a recent
paper by Pratt. *History and Philosophy of Logic*, 28(3), 265–266 (Aug 2007). DOI
10.1080/01445340701437031. Author found (Gemini: unprinted). Metadata only.

**Burch, Robert W. (1987).** An Unpublished Logic Paper by Josiah Royce. *Transactions of the C. S.
Peirce Society*, 23(2), 173–204. Source: SEP bibliography; OpenAlex W157933464 (title, Burch, 1987;
no venue fields; landing page philpapers.org/rec/BURAUL, which returned 403). No DOI in Crossref.
JSTOR stable URL NOT FOUND (JSTOR search blocked). SEP §3.4 on its content: "This paper, Burch
argues, both demonstrates Royce’s familiarity with developments in modern logic at the time and
presents an alternative resolution of the paradox similar to Frege’s response while also offering a
non-foundational set theory (1987)."

**Lewis, C. I. (1916).** Types of Order and the System Σ. *The Philosophical Review*, 25(3), 407–419
(May 1916). DOI **10.2307/2178272** (Crossref/JSTOR; first page 407; last page from SEP
bibliography). Metadata only.

**Parker, Kelly A., & Pratt, Scott (2026).** Josiah Royce. *Stanford Encyclopedia of Philosophy*.
First published 3 Aug 2004; substantive revision 15 Jan 2026. https://plato.stanford.edu/entries/royce/
Read: §3 (3.1–3.4) and notes in full (HTML fetched 4 Dec 2026). Authors from the entry's copyright
line.
- §3.1.1 "Modes of Action": "Hence the subject matter of logic is “objects” understood not as fixed
  entities but as “modes of action.” Note that for Royce, a ‘rational being’ is a purposive being:
  that is, an agent understood as something capable of action toward a purpose." Gemini VERBATIM
  (quote marks normalised).
- §3.1.2 "Fundamental Operations": "Royce’s logic is founded on the relation that expresses the
  operation of judgment, that is, the selection by an agent of one alternative over another where the
  alternatives are incompatible. System \(\Sigma\) is a logic of modes of action and a logic of
  agency."
- §3.2, O-relation: "Royce proposed that such relations could be expressed as a single ordering
  relation, the obverse or \(O\)-relation. Represented ‘\(O(A \: B)\)’, the \(O\)-relation marks two
  possible courses or modes of action, \(A\) and \(B\), and indicates that these courses of action
  are incompatible". Note 7: "Royce noted that the \(O\)-relation was initially proposed as the
  “symmetrical copula” of “inconsistency” in the logical algebra developed by Christine Ladd-Franklin
  in 1883 (1905, 384)."
- §3.2, F-relation: "Royce proposes the F-relation for this purpose. An \(F\)-relation (like the
  symmetrical \(E\)-relation) represents the terms of the original \(O\)-relation modified so that they
  are compatible. It also adds an additional symbol (the vertical stroke) to mark the place of the
  antecedent term that makes the \(F\)-relation asymmetrical." And: "While \(O\)-relations are
  indeterminate as to outcome, since the terms are symmetrically related, F-relations mark the
  selection of possible courses of action and so establish the linear, asymmetrical relations of
  agential action."
- **Sheffer.** Note 13 (attached to the F-relation sentence in §3.2): "Royce argued that the
  \(F\)-relation is simply an \(O\)-relation in another form (1905, 387). From an agency perspective,
  this seems incorrect since the \(F\)-relation also represents action carried out and alternative
  possibilities lost. … His student, Henry Sheffer challenged this conclusion (Sheffer, 1908;
  Scanlan, 2011; Pratt, 2011)." §3.4: "Other important assessments of Royce’s work in mathematics and
  logic include early reviews by Sheffer (1908), De Laguna (1906), and C. I. Lewis (1916), and more
  recent assessments in papers by Crouch (2011) and Scanlan (2011)."
- **Answer to the question asked:** No. The SEP does not say Sheffer *disproved* the O→F definition.
  Its word is "challenged" (note 13). "Disproves" comes from Scanlan's abstract, and there it applies
  to Royce's claim to have shown the definition.

---

## 3. Novelty search log (Q2: Royce applied to AI)

Date: 4 Dec 2026. No name or email in User-Agent or mailto.

| # | Source | Query | Results reported | Read |
|---|---|---|---|---|
| 1 | OpenAlex `works?search=` | Josiah Royce artificial intelligence | count 210 | top 50 titles screened |
| 2 | OpenAlex | Royce community of interpretation algorithm | count 2415 | top 50 screened (almost all off-topic) |
| 3 | OpenAlex | Royce System Sigma | count 5089 | top 50 screened (mostly Six Sigma / Rolls-Royce noise) |
| 4–6 | Semantic Scholar `paper/search` | same three queries | FAILED: HTTP 429 (Too Many Requests, no API key) on every attempt, 2 rounds, up to 6 retries per query with 12–45 s backoff | none |

Hits that apply Royce to AI or computing (held Graves 2017/2021/2022 and Anderson 2023 excluded):
- **NEW: Graves, Mark (2024).** Modeling Exemplary Practical Wisdom and Discernment in Sociotechnical
  Communities. In Eric Yang (ed.), *Exemplars, Imitation, and Character Formation: A Philosophical,
  Psychological, and Christian Inquiry*, Routledge, pp. 136–156. DOI 10.4324/9781032648392-12
  (Crossref, issued 10 Jul 2024). Abstract (OpenAlex): "This draws upon Josiah Royce's pragmatic
  philosophy of interpretive community, an Aristotelian/Thomistic understanding of practical wisdom,
  and a Neoplatonic approach to discernment." It frames AI-affected "sociotechnical systems within
  spiritual communities". Abstract only. Not in Gemini's report and not one of the held Graves items.
  It applies Royce's interpretive community to sociotechnical/AI settings, not to oversight of AI
  outputs, but Paper 2's Q2 novelty statement must name it.
- Auxier, Randall E. (2023). Real Deletion, Time, and Possibility. *Analiza i Egzystencja*, 62.
  DOI 10.18276/aie.2023.62-01. Abstract opens on AI ("In artificial intelligence studies,
  researchers have offered a moving target…"); Auxier is a Royce scholar, but "Royce" is not in
  the abstract. Abstract only; check the full text for Royce before ruling it in or out.
- Goodpaster, Kenneth E. (2022). Conscience and the Moral Insight. In *Times of Insight*, Springer.
  DOI 10.1007/978-3-031-09712-6_2. Uses Royce's "moral insight" for business ethics; no AI in the
  abstract. Not a hit on this abstract.
- Anderson, Marc M. (2019). The Relation of Royce’s System Sigma to Hyperthematics and the Origins of
  Dyadic Logic. SUNY Press chapter, DOI 10.1515/9781438475356-017. System Σ, formal; no abstract in
  OpenAlex; AI link unknown. A Q2 formal-literature item Gemini missed.
- Bell, Jason (2019). Lotze’s System SIGMA. DOI 10.28937/1000108364. Formal/historical; not AI.
- Other AI-titled results in query 1 (Roszak & Gaitán 2026; Sutapa Yuliana et al. 2026; Anam 2025;
  Hanna & Kazim 2021; Schiller 2025; Baskorvil 2026): "Royce" not in their abstracts; matched on
  full text or loose terms. Not hits on this evidence.

Incidental Q1 lead (found while resolving Smith 2019 in Crossref, not part of the brief):
Smith, Thomas A. (2026). The Death of Judgment? Artificial Agency and the Surrender of Human Agency.
SSRN, DOI 10.2139/ssrn.7677259. Abstract (Crossref): "This essay takes up the harder case, in which a
machine’s advice is reliably better than the decision-maker’s own. … it may erode the capacities on
which meaningful human control depend". Abstract only.

---

## 4. UNVERIFIED list

1. Goodlad 2023, VoR text and pagination: read.dukeupress.edu returned Cloudflare 403. The preprint
   proof was read instead.
2. Smith 2019: no text opened. Gemini's Preface quote ("I claim only that judgment is the standard…")
   is UNVERIFIED (paywall; not attempted). Page count 179 vs 184 and the ebook ISBN are unresolved.
3. Romele 2019 book: record only. Gemini's quote from a book review is UNVERIFIED (review not
   fetched). Copyright year (2020?) not checked.
4. Romele et al., Henrickson & Meroño-Peñuela: read in repository versions (submitted / accepted);
   VoR wording and pages UNVERIFIED (paywall).
5. Scanlan, Crouch, Burch 2010, Pratt 2010: abstract only (Project MUSE captcha). Gemini's
   O-/F-relation gloss of Scanlan is UNVERIFIED.
6. Pratt 2007, Grattan-Guinness 2007, Lewis 1916, Burch 1987: metadata/abstract only (Taylor &
   Francis and JSTOR not attempted beyond records; JSTOR search blocked). Burch 1987 JSTOR stable URL
   not found; PhilPapers 403.
7. Last pages of Burch 2010 (241) and Pratt 2010 (220) come from Semantic Scholar and SEP, not
   Crossref (Crossref gives first page only). Lewis 1916 last page (419) from SEP only.
8. Grozdanovski: the "§I.A.1" section label for p. 181 was not confirmed by eye.
9. Graves 2024 and Thomas A. Smith 2026: abstract only.
10. Semantic Scholar novelty queries were not run (HTTP 429 every time). The Q2 novelty check therefore rests on OpenAlex alone; rerun S2 with an API key.
