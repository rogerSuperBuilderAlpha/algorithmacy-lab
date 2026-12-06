---
key: yildirim2023investigating
apa: "Yildirim, N., Pushkarna, M., Goyal, N., Wattenberg, M., & Viégas, F. (2023). Investigating how practitioners use human-AI guidelines: A case study on the People + AI Guidebook. In *Proceedings of the 2023 CHI Conference on Human Factors in Computing Systems* (pp. 1–13). ACM. https://doi.org/10.1145/3544548.3580900"
authors: "Yildirim, Nur; Pushkarna, Mahima; Goyal, Nitesh; Wattenberg, Martin; Viégas, Fernanda"
year: 2023
title: "Investigating How Practitioners Use Human-AI Guidelines: A Case Study on the People + AI Guidebook"
venue: "Proceedings of the 2023 CHI Conference on Human Factors in Computing Systems (CHI ’23)"
volume: ""
issue: ""
pages: "1–13"
doi: "10.1145/3544548.3580900"
url: "https://arxiv.org/abs/2301.12243"
type: proceedings
facets: [F27]
claims: [p7]
role: support
load: exists
read_depth: full_text
object_read: "version: the arXiv copy (arXiv:2301.12243, fetched from https://arxiv.org/pdf/2301.12243 per FETCH_LOG.tsv, route openalex_location_pdf) of the CHI ’23 paper in ACM layout; the PDF carries no arXiv stamp, so the arXiv version number is not confirmed from the text [unverified]; pdfinfo: 13 pp., Creator 'Preview', Producer 'macOS Version 10.15.7 (Build 19H15) Quartz PDFContext', Title 'chi23guidebook.pdf', CreationDate 20 Apr 2023; p. 1 carries the ACM reference format ('CHI ’23, April 23–28, 2023, Hamburg, Germany', 'ACM ISBN 978-1-4503-9421-5/23/04', the DOI) and 'This work is licensed under a Creative Commons Attribution-NoDerivs International 4.0 License'; no printed page numbers, so locators are PDF pages with section numbers; whether it is byte-identical to the ACM Digital Library file is [unverified]; crossref.json gives the same five authors, title, pp. 1–13, published 2023-04-19, CC BY-ND 4.0; place: ~/iit-playground/dxd_animation_local/pdfs/yildirim2023investigating/ (PDF + .txt layout layer + .ro.txt reading-order layer made today with pdftotext + crossref.json + openalex.json + sha256.txt); date: 2026-12-04; sha256 of the PDF: 3372864d11e73fb21e9ca1ea4702d41afaf3368a98b91128d3455ca5d923f210 (recomputed with shasum -a 256; matches sha256.txt and FETCH_LOG.tsv); sha256 of .txt: b4f8315f2915e48ad028461d7a6e058a16661fed6ebbd7696e9c2581e8678adc; sha256 of .ro.txt: 6a86f4190b4e93eabd2341dd54bf759c6785d53c6a507b963e026122dfb4a0d8; both text layers render the fi/ff/fl ligatures as U+FFFD; card written by an Opus 5.5 writer (S5, run dxda-lib-2026-12e)"
verified: corrected
verified_against: "arXiv copy of the CHI '23 paper (sha256 3372864d…, recomputed, matches sha256.txt and FETCH_LOG.tsv; 13 pp.; no arXiv stamp, version [unverified]), pp. 1, 3 and 4 read in full with pdftotext; p. 2 and pp. 6, 9–10 searched for the passages the card relies on (Sections 2.1, 4.2.2, 5.1, 6), not read in full; all 28 loci rechecked per page with whitespace and hyphens normalized and fi/ff/fl/ffi/ffl allowed to match U+FFFD; Table 1 counted by hand; crossref.json; ../PAPER_v3.md §6 (P7) and §7; triage/RUN7_E.md row 3; 2026-12-04, S6 verifier, Opus 5.5"
prior_cards: []
status: candidate
added: 2026-12-04
run: dxda-lib-2026-12e
---

## What it argues

Nur Yildirim (Carnegie Mellon, interning at Google Research), Mahima Pushkarna, Nitesh Goyal, Martin Wattenberg and Fernanda Viégas (Google Research; Wattenberg and Viégas also Harvard) ask how industry practitioners use one set of human-AI guidelines, Google's People + AI Guidebook. The guidebook is "a set of methods, best practices, and examples for designing with AI" (locus 27, p. 3). It has six chapters, design patterns with anti-patterns, case studies, a workshop kit and a glossary (Section 2.3, p. 3). The study does not ask whether guidelines work: "Our focus was not on assessing whether guidelines are effective in improving the user experience of products" (locus 8, p. 1).

**Method.** Semi-structured interviews "with 31 practitioners across 23 AI product teams from 14 companies (9 large companies, 4 startups, 1 non profit)" (locus 4, p. 3), 30–60 minutes each, 18.5 hours of audio (locus 7, p. 4), analysed by affinity diagramming (Section 3.2, p. 4). Inclusion required prior use of the guidebook (Section 3.1, p. 3). Sixteen of the 31 worked at Google (locus 3, p. 3). Participants were designers, UX researchers, design managers and product managers; no engineers or data scientists were recruited (locus 5, p. 3). Two authors had helped develop industry guidelines but did not collect data (locus 6, p. 4).

**Findings.**
- **Uses beyond design.** Practitioners used the guidebook "not only for addressing AI’s design challenges, but also for education, cross-functional communication, and for developing internal resources" (locus 2, abstract, p. 1). Eleven of 23 teams had built their own internal resources, using the guidebook as a benchmark (locus 9, p. 5). They adapted it to their domain (locus 10, p. 5) and cited it to win arguments: "we should do this, because it’s tied to this guideline or principle" (locus 11, p. 5); "it levels the playing field" (locus 26, p. 5).
- **Roles.** Lead roles treated it as strategic and individual contributors as tactical (locus 20, p. 4).
- **Design use.** Teams used the chapters on mental models, explanations, feedback and control, and errors to change products: "we provided a lot of feedback and explanations, and a lot of control to users" (locus 23, p. 6). Explainability and trust was the most-cited chapter and data collection the least (locus 12, p. 7). Practitioners used "trust" loosely for many problems (locus 22, p. 7).
- **Timing.** Most practitioners found UX breakdowns "during testing or after launch" (locus 13, p. 6), and their work tended "to be reactive despite our best efforts" (locus 14, p. 6). One participant said that "The guidebook really focuses on optimizing a design you already have" (locus 15, p. 8). The authors conclude that guidelines help "in evaluating and refining human-AI interactions" (locus 28, p. 9) and call for early-phase support.
- **Constraints of role.** Many projects come "pre-baked with machine learning" (locus 24, p. 6), and only three of 20 individual contributors helped collect training data (locus 19, p. 7). The related work reports, from other studies, that designers "mostly join projects towards the end" (locus 21, p. 2).
- **Impact unmeasured.** Participants reported positive impact but struggled to measure it (locus 16, p. 7).

**Limits the authors state.** One resource only; a sample of people who already used it, possibly "unusually motivated" (locus 17); retrospective interviews over a short period (locus 18); designers and product managers only (all p. 10).

## What the paper uses it for

- **P7 (designers given the three competencies place techniques on the decision more often than designers given a list of principles): narrows the comparison arm and the measure; does not test the prediction.** The study has no comparison condition and no measure of placement, so it neither supports nor cuts against P7's direction. It does three things for P7 (my reading).
  1. It shows what P7's "list of principles" arm is like in use. A list such as the guidebook is a richer object than a list: six chapters, design patterns with anti-patterns, case studies, a workshop kit and a glossary (Section 2.3, p. 3), and participants shared worksheets and workshop materials of their own (Section 3.1, p. 3). Practitioners also adapt it to their domain (loci 9, 10). A P7 study that hands designers a bare list compares the competencies with something practitioners do not use.
  2. It narrows the measure. P7 codes placement in design briefs. The guidebook's uses include education, alignment and buy-in (loci 2, 11, 26), and its design uses arrive late, after testing or launch (loci 13, 14, 15). Coded briefs would miss those uses and would sample the early phase, where the guidebook helps least: one participant says so directly (locus 15), and the authors report a wider wish for early-phase support (abstract, p. 1; Section 5.1, p. 9).
  3. It bounds what any framing can change. When the model is pre-baked (locus 24) and designers join late (locus 21, reported from prior studies, not this one), where a designer can place a technique is set partly by role and timing, not by the framing given. A P7 effect could be real and still small in practice.
- **Counter-evidence and cautions for P7.** The list has social functions the competencies would have to match: it lends authority in team arguments (loci 11, 26). A framing that is right about the decision but carries no recognized authority may lose that contest even if it is better for placement (my reading). Practitioners also used guideline constructs loosely ("trust", locus 22), and the same could happen to the three competencies.
- **Against the triage note** (RUN7_E row 3). The triage's "Supports P7's premise and narrows its measure" is borne out. Two additions from the text: the sample was recruited by purposive and snowball sampling among people who had already used the guidebook, 16 of 31 of them at Google, the guidebook's home company (loci 3, 17; Section 3.1, p. 3), with two guideline developers among the authors (locus 6), so it says little about designers who do not use lists; and the triage's "OA status" names an ACM PDF and an arXiv copy, but the held copy came from arXiv (FETCH_LOG.tsv) and its version number is not printed on it.

## Loci

PDF page numbers (no printed page numbers). Each quotation was checked with `grep -F` against one-line copies of `yildirim2023investigating.ro.txt` and per-page `pdftotext` layers, with whitespace collapsed and end-of-line hyphens joined (scratch script, python3 -I, outside the repo): 28 of 28 found, each on the page given. The text layers render the fi, ff and fl ligatures as U+FFFD ("e�ective", "pro�t"); for the nine quotations containing a ligature I searched with the ligature letters replaced by U+FFFD, and they are given here in ordinary spelling. Curly quotes as in the source.

1. "We conducted interviews with 31 practitioners (i.e., designers, product managers)" Abstract, p. 1.
2. "practitioners use the guidebook not only for addressing AI’s design challenges, but also for education, cross-functional communication, and for developing internal resources" Abstract, p. 1.
3. "(16 out of 31 participants from Google)" Section 3.1, p. 3.
4. "We conducted semi-structured interviews with 31 practitioners across 23 AI product teams from 14 companies (9 large companies, 4 startups, 1 non profit)." Section 3.1, p. 3.
5. "we were not able to recruit any participants from those roles" Section 3.1, p. 3.
6. "Additionally, two of the authors were involved in the development of industry human-AI guidelines in their prior work [75], while they did not conduct interviews and data collection." Section 3.3, p. 4.
7. "Each interview lasted between 30 to 60 minutes, resulting in 18.5 hours of audio in total." Section 3.2, p. 4.
8. "Our focus was not on assessing whether guidelines are effective in improving the user experience of products" Section 1, p. 1.
9. "Many participants (11 teams out of 23) revealed that they have self-created AI design resources and guidelines for internal use" Section 4.1.2, p. 5.
10. "There is a strong need to appropriate it to your own domain, to your own industry, and to your own organization as you probably have very different needs." Section 4.1.2 (P30), p. 5.
11. "What’s a stronger pitch or recommendation is, we should do this, because it’s tied to this guideline or principle." Section 4.1.4 (P10), p. 5.
12. "Explainability and trust was the most referred chapter; data collection and evaluation was the least referred chapter." Section 4.2.3, p. 7.
13. "Most participants became aware of problematic issues and UX breakdowns during testing or after launch." Section 4.2.2, p. 6.
14. "tend to be reactive despite our best efforts" Section 4.2.2 (P6), p. 6.
15. "The guidebook really focuses on optimizing a design you already have . . . like diagnosing why something might not be working versus the envisioning step." Section 4.3.1 (P13), p. 8.
16. "However, several participants expressed challenges around measuring and evaluating the impact of guidelines on their products" Section 4.2.5, p. 7.
17. "Second, by recruiting participants who already have used the guidebook, we may have sampled practitioners who find AI guidelines useful and are unusually motivated to use such resources." Section 6, p. 10.
18. "Finally, our findings are based on retrospective interviews that were conducted over a limited period of time." Section 6, p. 10.
19. "Among the participants who were individual contributors (20 out of 31), only three were involved in the collection of initial training data." Section 4.2.3, p. 7.
20. "While all participants operationalized the guidebook in some way, lead roles described it as more of a strategic resource whereas individual contributor roles described it as a tactical resource." Section 4, p. 4.
21. "Designers mostly join projects towards the end for communicating the AI system’s output to end users, and are rarely involved in problem formulation" Section 2.1, p. 2.
22. "Interestingly, we observed that participants used “trust” as a broad term to describe many problematic situations." Section 4.2.3, p. 7.
23. "[Based on] the chapters in the guidebook, we provided a lot of feedback and explanations, and a lot of control to users." Section 4.2.2 (P29), p. 6.
24. "I’m definitely not a person who believes machine learning should be used for everything, but a lot of the projects that I work on are pre-baked with machine learning." Section 4.2.1 (P21), p. 6.
25. "Prior work investigating the application of guidelines in practice showed that practitioners often consider guidelines useful yet face challenges in selecting, prioritizing, or translating them for their work" Section 2.2, p. 3.
26. "Anytime we work from a principles based approach, it levels the playing field." Section 4.1.3 (P4), p. 5.
27. "a set of methods, best practices, and examples for designing with AI" Section 2.3, p. 3.
28. "Our study revealed that current AI guidelines are helpful in evaluating and refining human-AI interactions." Section 5.1, p. 9.

## Caution

- **Not a test of anything P7 predicts.** No comparison condition, no outcome measure, no coding of placement. It is an interview study of one resource's users (loci 8, 17).
- **Self-selected, Google-heavy sample.** All participants had used the guidebook; 16 of 31 were at Google (locus 3); two authors helped write guidelines (locus 6). The authors report no difference between internal and external users (Section 4, p. 4).
- **Self-report, retrospective** (locus 18). Impact on products is the participants' account, not measured (locus 16).
- **Before generative AI agents.** The teams' technology areas run from business analytics and fraud detection to recommender systems, code completion, text prediction and one conversational-AI team (Table 1, p. 4); the findings say nothing about streamed replies, agents acting for a user, or a counterpart.
- **Locus 21 is second-hand.** It reports earlier studies in the related work, not this study's data.
- **What I read.** The whole paper, pp. 1–10: abstract, Sections 1–7, Table 1, the acknowledgments heading. The reference list (pp. 10–13) was not checked entry by entry.

## Verification notes (S6)

- Metadata matches crossref.json: five authors in order (Yildirim, Pushkarna, Goyal, Wattenberg, Viégas), title, Proceedings of the 2023 CHI Conference, pp. 1–13, ACM, published 2023-04-19. Affiliations match p. 1. The held PDF carries no arXiv stamp (pdfinfo Creator "Preview"), so the arXiv version cannot be confirmed from the file; the card already labels this [unverified]. Hashes recomputed and match.
- Quotations: all 28 found verbatim on the stated page. Nine contain ligatures; for those I let each fi/ff/fl/ffi/ffl in the quotation match either the letters or U+FFFD.
- Numbers checked: 31 practitioners, 23 teams, 14 companies (9/4/1); 16 of 31 at Google; 30–60 min, 18.5 h; 11 of 23 teams. For "3 of 20 individual contributors" I counted Table 1 by hand: 11 leads (DM/PM) and 20 ICs (UXD/UXR). No differences between internal and external use (Section 4, p. 4). Table 1 technology areas, including one conversational-AI team (team 5), as stated.
- Corrected: the guidebook's components. Section 2.3 lists chapters, patterns, case studies, a workshop kit and a glossary; "worksheets" are artifacts participants shared (Section 3.1), not a guidebook part.
- Precision: the claim that the guidebook helps least in the early phase rested on one participant (locus 15); I added the authors' own wider statement (abstract; Section 5.1). Locus 21, used in the P7 argument, is now marked there as coming from prior studies (it was already flagged in Caution). "Self-selected users, half of them" became the recruitment method and the 16-of-31 count.
- Characterisation against PAPER_v3 §6 P7: the card says correctly that the study has no comparison condition and no placement measure and does not test P7's direction; the three design consequences are labelled as the writer's reading. No change.

