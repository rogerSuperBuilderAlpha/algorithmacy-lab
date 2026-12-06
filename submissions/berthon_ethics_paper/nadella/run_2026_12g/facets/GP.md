# GP facet report — law and states (run_2026_12g, stage D)

Agent-drafted. The author has not reviewed it and none of the text is his.

*Drafter: Claude (Opus 5.5), 3 Dec 2026. Written last, from `facets/GP.log.md`. Cards are in `run_2026_12g/cards/`
with `facet: GP` and `verified: pending`. Downloads are under `~/iit-playground/berthon_ethics_local/run_2026_12g/GP/`.
No sentence here is written for the paper.*

## 1. Counts by read status

| Status | Count | Items |
|---|---|---|
| Carded, full-text | 6 | korea2025framework (KLRI unofficial translation), msit2026ai, moe2026notice (notice + attached framework, Chinese), pib2026yuva, markey2026letter, casar2026letter |
| Carded, partial-text | 3 | korea2026enforcement (articles and Addenda; Appendices 1-2 not available), meity2025india (about 20 of 68 pp.), sophia2026complaint (about 24 of 146 pp.) |
| Read, not carded | 2 | PIB backgrounder of 19 Feb 2026 (YUVA lines only, to test Gemini's 8.53M); EU AI Act consolidated text 27.07.2026 + Omnibus 2026/1744 (for §4 below; the existing `eu2024aiact` card is not edited) |
| Spare card slots used | 0 of 3 | used instead for §4, as briefed |
| Already carded, not re-carded | 1 | koreatimes2025national (Korea textbook reversal, 4 Aug 2025) |
| Blocked | 3 | see §6 |

Own mechanical check (scratch script importing `tools/precheck.py` functions; terminal only, writes nothing): 9 cards,
sha256 of every `local_path` matches, all tags allowed, 110 quoted strings of 25+ characters all found in the text
files beside `local_path`; 10 shorter Chinese quotations checked by grep, all found. `tools/precheck.py` itself was
not run (it writes into `verify/`).

## 2. Entries

| Citekey | Record verified by | Read | Tags | Bearing |
|---|---|---|---|---|
| korea2025framework | KLRI page header (Act No. 20676, 21 Jan 2025; amended No. 21311, 20 Jan 2026) + KLRI disclaimer page | full (translation) | law; F3; F4; E8; E11; correction; counter | narrows/contests: names the "impacted person" and gives an explanation entitlement (art. 3(2)) but no procedure or remedy; fines reach only notice, representative, disobedience (art. 43) |
| korea2026enforcement | KLRI page header (Pres. Decree No. 36053, 21 Jan 2026) | partial | law; F3; F4; E8; E11 | supports: operator gets a 10-day objection (art. 25(4)); public gets website summaries, trade secrets excludable (art. 27(1)) |
| msit2026ai | ministry page; JSON-LD date 2026-02-25 | full | law; F4; F5; E13 | supports: "minimum regulation principle"; grace period ≥1 year deferring investigations and penalties; human-in-final-decision exclusion. Interested source |
| moe2026notice | moe.gov.cn metadata (教基厅〔2026〕2号; signed 17 Nov, posted 27 Nov 2026) + attachment .docx | full (Chinese; translations drafter's, unverified) | law; programme; F2; F5; E6; E14 | narrows E6 (teaches doubt and human final decision); supports E14/F5 (literacy made a monitored evaluation item) |
| meity2025india | PDF cover; committee July 2025; date not in pages read | partial | law; programme; F3; F4; E11; E9 | supports F4/E11 (no AI law; voluntary measures without enforceability); narrows on recourse (grievance mechanisms recommended, not mandated) |
| pib2026yuva | PIB print (Release ID 2214120, posted 13 Jan 2026) | full | programme; F1; F2; F5; E13; E14 | supports E13/E14: success stated as learners mobilised (10 lakh target) and certificates; no learning measure |
| markey2026letter | senate.gov PDF, dated 9 Nov 2026, signed | full | voice; F1; F3; E1; E9; E7 | supports E7/E9 (bundling AI with Search on school accounts); state counter-pressure |
| casar2026letter | house.gov PDF, dated 30 Nov 2026; 39 signers | full | voice; F1; F3; E7; E9; E13 | supports E7/E9 (tying, Sherman Act framing), F3 (student data) |
| sophia2026complaint | ECF header on counsel's copy (2:26-cv-01076, filed 12/01/26); docket not independently confirmed | partial | law; F1; F3; F4; E7; E9; E11 | allegations only: bundling, no opt-out, undeletable chats; prayer seeks records and controls for schools and parents |

## 3. Notes on scope

- Korea affected-person check (as asked): the Act's only provisions naming the affected person are art. 2(9)
  ("impacted person") and art. 3(2) (entitlement to "a clear and meaningful explanation ... to the extent technically
  and reasonably possible"). No article gives that person an objection, review or remedy. The only route is art.
  40(1)2: the Minister may investigate where "a complaint is filed" about breaches of arts. 31(2)-(3), 32 or 34(1),
  and may order cessation or correction (art. 40(3)); the Act does not say who may complain. The decree adds no
  procedure for the impacted person; its one objection right is the operator's (decree art. 25(4)). All of this is
  in KLRI's unofficial translation; the Korean text was not read.
- China: the framework body is an attachment (.docx), and I read and carded it with the notice.
- Complaint: carded as a party's pleading; every factual line is marked "allegation".

## 4. EU AI Act: exact wording and application dates (for the indexer; `eu2024aiact` not edited)

Sources. (a) Consolidated text: EUR-Lex CELEX 02024R1689-20260727, "Consolidated TEXT: 32024R1689 — EN — 27.07.2026",
amended by "►M1 REGULATION (EU) 2026/1744 ... of 8 July 2026, L 1744, 24.7.2026"; saved at
`GP/eu2024aiact_consol/02024R1689-20260727.html` (sha256 a29c0b5de74c3d6e46fa06ce6d6c7813baac379df27fb7889b27472d8451321b),
text in `consol.txt`. EUR-Lex states the consolidation "is meant purely as a documentation tool and has no legal
effect". Whether a later consolidation exists was not checked (the EUR-Lex "ALL" page returned HTTP 202 with no body).
(b) Omnibus: `~/iit-playground/berthon_ethics_local/pdfs/nadella/N4/omnibus/32026R1744.txt` (sha256
139b2b57b56647c70d398729bca76136eb3d67e724d7eace59c504812e2017c7). Each wording below was read in (a); where
2026/1744 inserted it, it was also matched in (b).

| Provision | Exact wording (consolidated 27.07.2026) | Amended by 2026/1744? |
|---|---|---|
| Art. 3(56) | "‘AI literacy’ means skills, knowledge and understanding that allow providers, deployers and affected persons, taking into account their respective rights and obligations in the context of this Regulation, to make an informed deployment of AI systems, as well as to gain awareness about the opportunities and risks of AI and possible harm it can cause;" (consol.txt L238-239) | No (no ►M1 marker; Omnibus Art. 1 point (4) amends art. 3 point (14) and inserts (14a)-(14b) only) |
| Art. 4(1) | "Providers and deployers of AI systems shall take measures to support the development of AI literacy of their staff and other persons dealing with the operation and use of AI systems on their behalf, taking into account their technical knowledge, experience, education and training and the context the AI systems are to be used in, and considering the persons or groups of persons on whom the AI systems are to be used. This obligation does not require providers or deployers to guarantee any specific level of AI literacy of any individual." | Yes: Omnibus Art. 1 point (5), "Article 4 is replaced by the following" (32026R1744.txt L166-172) |
| Art. 4(2) | "The Commission and the Member States shall support and facilitate the efforts of providers and deployers of AI systems, in particular SMEs, in fulfilling their obligation under paragraph 1 of this Article. For that purpose, the Commission shall publish practical examples of how to comply with that obligation on the single information platform referred to in Article 62(3), point (b)." | Yes, as above |
| Art. 4(3) | "The Board shall adopt recommendations, taking into account European competence frameworks, to support the Commission and Member States in the promotion of AI literacy required under paragraph 1, including by setting out common objectives." | Yes, as above |
| Art. 4 (original, for comparison) | "Providers and deployers of AI systems shall take measures to ensure, to their best extent, a sufficient level of AI literacy of their staff and other persons dealing with the operation and use of AI systems on their behalf, taking into account their technical knowledge, experience, education and training and the context the AI systems are to be used in, and considering the persons or groups of persons on whom the AI systems are to be used." (`N4/aiact/32024R1689.txt` L596) | replaced |
| Art. 26(6) | "Deployers of high-risk AI systems shall keep the logs automatically generated by that high-risk AI system to the extent such logs are under their control, for a period appropriate to the intended purpose of the high-risk AI system, of at least six months, unless provided otherwise in applicable Union or national law, in particular in Union law on the protection of personal data." | No |
| Art. 26(7) | "Before putting into service or using a high-risk AI system at the workplace, deployers who are employers shall inform workers’ representatives and the affected workers that they will be subject to the use of the high-risk AI system. This information shall be provided, where applicable, in accordance with the rules and procedures laid down in Union and national law and practice on information of workers and their representatives." | No |
| Art. 86(1) | "Any affected person subject to a decision which is taken by the deployer on the basis of the output from a high-risk AI system listed in Annex III, with the exception of systems listed under point 2 thereof, and which produces legal effects or similarly significantly affects that person in a way that they consider to have an adverse impact on their health, safety or fundamental rights shall have the right to obtain from the deployer clear and meaningful explanations of the role of the AI system in the decision-making procedure and the main elements of the decision taken." | No |
| Art. 86(2) | "Paragraph 1 shall not apply to the use of AI systems for which exceptions from, or restrictions to, the obligation under that paragraph follow from Union or national law in compliance with Union law." | No |
| Art. 86(3) | "This Article shall apply only to the extent that the right referred to in paragraph 1 is not otherwise provided for under Union law." | No |

Where each sits (consolidated headings): arts. 3 and 4 in Chapter I (General provisions); art. 26 in Chapter III,
Section 3 ("Obligations of providers and deployers of high-risk AI systems and other parties", from art. 16); art. 86
in Chapter IX ("Post-market monitoring, information sharing and market surveillance"), Section 4 ("Remedies"), after
art. 85 (complaint to a market surveillance authority).

**Application dates.** A correction to the brief's wording: 2026/1744 has four articles; the date changes are made by
its **Article 1, point (40)**, which amends the third paragraph of **art. 113 of Regulation 2024/1689** (32026R1744.txt
L608-626). 2026/1744 itself enters into force "on the third day following that of its publication" (its Art. 4,
L757-759); publication was 24.7.2026 (header), so entry into force is 27 July 2026 by computation, which matches the
consolidation date.

| Provision | Original art. 113 (2024) | Art. 113 as amended by 2026/1744 Art. 1(40) | Moved? |
|---|---|---|---|
| Art. 3(56) | Chapter I: from 2 February 2025 (art. 113(a)) | (a) "Chapters I and II shall apply from 2 February 2025", with exceptions only for art. 5 points | Not moved |
| Art. 4 | Chapter I: from 2 February 2025 | Same date; the replaced wording takes effect with 2026/1744's entry into force (27 July 2026, computed) | Not moved (wording changed, date not) |
| Art. 26(6), 26(7) | General date 2 August 2026 (art. 26 not in original 113(a)-(c); original (c) covered only art. 6(1) and its obligations, from 2 August 2027) | (c) "Chapter III, Sections 1, 2, and 3, with the exception of Article 6(5), shall apply from: (i) 2 December 2027 as regards AI systems classified as high-risk pursuant to Article 6(2) and Annex III; and (ii) 2 August 2028 as regards AI systems classified as high-risk pursuant to Article 6(1) and Annex I" | **Moved**: to 2 Dec 2027 (Annex III systems) and 2 Aug 2028 (Annex I systems) |
| Art. 86(1)-(3) | General date 2 August 2026 | Not named in amended (a)-(d); (d) covers arts. 102-110 only | **Not moved** by the text: general date 2 August 2026 |

Recital (40) of 2026/1744 gives the reason: delayed standards and national authorities (32026R1744.txt L100-101).
Also relevant: Art. 1 point (39) replaces art. 111(2): high-risk systems placed on the market before the Chapter III
date are covered "only if, as from that date, those systems are subject to significant changes in their designs",
and public-authority providers and deployers must comply "by 2 August 2030" (L601).

Drafter's observation, UNVERIFIED as a legal reading: art. 86(1) attaches to "a high-risk AI system listed in Annex
III", and the classification rules (art. 6, Chapter III Section 1) apply to Annex III systems only from 2 December
2027. Whether art. 86 is therefore usable before that date is a question of law that the texts read do not settle; a
legal commentary or Commission guidance would be needed.

## 5. Gemini's claims tested, and claims in the paper's files the sources touch

**GEMINI** (Gemini document locators are line numbers in `gemini/gemini_doc.txt`):

| # | Gemini claim (L) | Verdict | Locator in saved source |
|---|---|---|---|
| 1 | Korea Act "signed 21 Jan 2025" (L53) | half | KLRI header "Act No. 20676, Jan. 21, 2025": date holds; "signed" not in source |
| 2 | Korea Act effective 22 Jan 2026 (L53) | holds | decree Addenda art. 1; Addendum to Act No. 21311; msit2026ai body para. 9 |
| 3 | Decree approved 20 Jan 2026 (L53) | holds | msit2026ai body para. 9 (Cabinet, 20 Jan 2026); interested source |
| 4 | "meaningful explanation" of high-impact AI outcomes (L53, L160) | half | phrase is in art. 3(2) as any impacted person's entitlement; the high-impact duty, art. 34(1)2, says "explanation measures ... to the extent technically feasible", without "meaningful" (KLRI translation) |
| 5 | Max fine KRW 30 million (L53) | holds | art. 43(1); but only for three violations (art. 31(1) notice, art. 36(1) representative, art. 40(3) order); "~US$20,163" not tested |
| 6 | Grace period ≥1 year "through Jan 2027" (L53, L160, L387) | half | "at least one year": msit2026ai summary bullet 2 and Grace Period section; not in Act or decree; "through Jan 2027" is Gemini's inference |
| 7 | Act requires human oversight, user protection (L53) | holds | art. 34(1)3-4 |
| 8 | Korea textbook reversal 4 Aug 2025 (L53, L82) | holds | koreatimes2025national (already carded) |
| 9 | China framework "Dec 2026", "announced 30 Nov / 1 Dec 2026" (L54, L158) | fails | notice signed 17 Nov 2026, posted 27 Nov 2026 (moe2026notice) |
| 10 | China framework four domains values, knowledge, skills, thinking (L54) | holds | framework dimensions (一)-(四) |
| 11 | YUVA 8.53M enrolled by 8 Jul 2026 (L52) | not found in pages read | pib2026yuva (target 10 lakh, no count); PIB backgrounder 19 Feb 2026 (target 1 crore, no count); third-party aimindia.in only (85.27 lakh) |
| 12 | YUVA launched Nov 2025 (L52, L159) | fails | pib2026yuva p. 1, para. 1: launched 6 Jan 2026 |
| 13 | YUVA "4.5-hr" (L52) | fails | pib2026yuva p. 1, para. 2: "a little over 4 hours" |
| 14 | India AI Governance Guidelines dated Nov 2025 (L52, L159) | not found in pages read | no date in the PDF pages read; URL path 2025/nov |
| 15 | India: recourse "No (maps existing laws only)" (L386) | half | meity2025india recommends grievance mechanisms and a mandate (pp. 32-33, 42), as recommendation only |
| 16 | Congressional letters "(9 Nov 2026)" (L643) | half | Markey 9 Nov 2026 holds; Casar et al. is 30 Nov 2026 |
| 17 | Google class action 1 Dec 2026 (L643) | holds | sophia2026complaint ECF header "Filed 12/01/26" |
| 18 | AI Act art. 3(56) verbatim (L60) | holds | consol.txt L238-239 |
| 19 | Art. 26(6) "at least six months", "to the extent such logs are under their control" (L60) | holds | consolidated art. 26(6) |
| 20 | Art. 26(7) verbatim (L60) | holds | consolidated art. 26(7) |
| 21 | Arts. 26(6)-(7) deferred to 2 Dec 2027 (L60) | half | 2 Dec 2027 for Annex III; 2 Aug 2028 for Annex I (art. 113(c) as amended) |
| 22 | Art. 86 does not apply until 2 Dec 2027 (L60) | fails | amended art. 113 does not name art. 86 (Chapter IX); general date 2 Aug 2026. See §4 observation |
| 23 | Art. 86(1) quoted words (L60) | holds | consolidated art. 86(1) |
| 24 | Art. 86 residual to other Union law (L60) | holds | art. 86(3) |
| 25 | Art. 86 lays down no human-review safeguard of its own (L60) | holds | arts. 86(1)-(3) contain none |
| 26 | Consolidated version of 27 July 2026 (L60) | holds | EUR-Lex title "27.07.2026" |

Tally: **14 holds, 6 half, 4 fails, 2 not found in pages read** (26 claims). The 12 June 2026 Commerce directive
(GEMINI_CHECK §4) was not searched again: the scout logged it NOT FOUND; no primary.

**Paper's files.** Nothing read contradicts a claim in DRAFT_v4, STRUCTURE.md or ARGUMENT_AND_OUTLINE.md outright.
Three cells the lead may want to recheck against the new cards:
- DRAFT_v4 Table 1, South Korea row (record no, recourse no) rests on `koreatimes2025national` (textbooks). The Act
  adds an explanation entitlement for the impacted person (art. 3(2)) with no procedure; whether that is "no" or
  "partial" is the lead's call.
- DRAFT_v4 Table 1, India row (recourse no): `meity2025india` recommends grievance mechanisms (pp. 32-33, 42), not
  in force in the pages read.
- ARGUMENT A8 row 41 says art. 86 is "not usable until `eu2024aiact` carries art. 86(2)"; §4 now gives art. 86(2)
  verbatim. ARGUMENT A8 row 107's "art. 26(11) notice from 2 Dec 2027, for Annex III systems ... for earlier systems
  only on a significant change" is consistent with art. 113(c) and art. 111(2) as amended.

## 6. Gaps and blocks

| Item | Status | Where a library user would find it |
|---|---|---|
| Korean official texts of the Act and decree (law.go.kr) | not read (KLRI unofficial English used) | Korean National Law Information Center (law.go.kr), Act No. 20676 / 21311, Pres. Decree No. 36053 |
| Decree Appendices 1-2 (fine schedule) | BLOCKED: not on the KLRI English page | law.go.kr, 별표 to Pres. Decree No. 36053 |
| MSIT guidelines (high-impact criteria; human-in-the-loop exclusion) | not sought (cap) | NIA (nia.or.kr) or Korea AI Software Industry Association (sw.or.kr), per msit2026ai |
| Gemini's YUVA 8.53M | NOT FOUND in government sources (3 attempts) | a later PIB backgrounder, if it exists; FutureSkills Prime course page |
| EUR-Lex list of consolidated versions | BLOCKED (HTTP 202, empty body) | EUR-Lex, CELEX 32024R1689, "All consolidated versions" |
| Sophia v. Google docket | not confirmed (counsel's copy used) | PACER, E.D. Tex. 2:26-cv-01076; CourtListener |
| MOE news item (30 Nov) and department Q&A on the framework | not read (cap; linked from the notice page) | moe.gov.cn, jyb_xwfb 202611 t20261130_1460032 and t20261130_1460034 |
| Google's 3 Nov 2026 announcement behind both letters | not read (outside facet cards) | blog.google, "Designing responsible AI for learning", 3 Nov 2026 |
